#!/bin/sh
# Stone 66 proof: signed feathers at the door. The
# maker's seal — a keyed SHA-256 seal standing in the
# feather's card (maker: and seal: lines, Stone 66) —
# is reckoned by the door on every visit, after the
# checksum and before the feather runs.
#
#   GATE (before any disc boot): a scratch bare
#     program built here in the work dir, carrying
#     the feather door as its prelude, runs the
#     door's SHA-256 floor over the FIPS 180-4
#     vectors — the empty message, "abc", and the
#     56-byte "abcdbcde...nopq" (the two-block
#     padding edge) — and paints each hex to the text
#     screen for proofs/stone66-gate.py to read. ANY
#     mismatch fails the stone here: the vectors are
#     the ground truth, and no disc is booted on an
#     unverified hash.
#   Boot 1: the shipped disc; all four feathers are
#     visited (welcome, paint, calculator, face) and
#     each visit stands; the Shield's reckoning shows
#     four let in, none turned away
#     (proofs/stone66-boot1.py).
#   Boot 2: THE DECISIVE FORGERY — a welcome feather
#     with one program byte flipped AND its checksum:
#     line rewritten with the correctly recomputed
#     FNV-1a over the tampered bytes, its seal: line
#     left stale. Every earlier door would let this
#     in. This door refuses it with the seal's own
#     plain words, no panel stands, and the Shield
#     shows one turned away (proofs/stone66-boot2.py).
#   Boot 3: the classic tamper — one program byte
#     flipped, the card untouched — refused with the
#     existing "not whole" words, the checksum still
#     speaking first (proofs/stone66-boot3.py).
#
# The bench's SeaBIOS wedges roughly half of disc
# boots (720x400 = wedged): a wedged boot is no
# verdict, the scenario leaves by exit 2, and the
# boot is relaunched, up to five tries.
#
# Prints PASS or FAIL.

set -u
cd "$(dirname "$0")"

WORK=$(mktemp -d)
QEMU_PID=""
cleanup() {
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    rm -rf "$WORK"
}
trap cleanup EXIT

NIFLA_REPO="${NIFLA_REPO:-$HOME/workspace/nifla-repo}"

echo "--- gate: the SHA-256 floor against the FIPS 180-4 vectors ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: gate program build failed"; exit 1; }
import sys
work = sys.argv[1]
vec = b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq"
assert len(vec) == 56
lines = ["""// Stone 66 gate program (built by prove-stone66.sh in its
// work dir): runs the door's SHA-256 floor over the
// FIPS 180-4 vectors and paints each resulting hex to
// the text screen, one vector to a row.
make painthex(block, off, row) {
    floor(block, off, row) {
        mov rsi, [r10]
        mov rcx, [r10 + 8]
        imul rcx, 160
        mov rdx, 0xB8000
        add rdx, rcx
        lea rdi, [rbx + rsi]
        mov rcx, 0
    ph_loop:
        cmp rcx, 64
        jae ph_done
        mov al, byte ptr [rdi + rcx]
        mov byte ptr [rdx + rcx * 2], al
        mov byte ptr [rdx + rcx * 2 + 1], 7
        inc rcx
        jmp ph_loop
    ph_done:
    }
}

let msg = makebytes(256)
let h0 = sha256hex(msg, 0, 0, 128)
painthex(msg, 128, 0)
msg[0] = 97
msg[1] = 98
msg[2] = 99
let h1 = sha256hex(msg, 0, 3, 128)
painthex(msg, 128, 1)"""]
for i, b in enumerate(vec):
    lines.append(f"msg[{i}] = {b}")
lines.append("""let h2 = sha256hex(msg, 0, 56, 128)
painthex(msg, 128, 2)""")
open(work + "/gate.nifla", "w").write("\n".join(lines) + "\n")
PYEOF
"$NIFLA_REPO/niflac" --bare "$WORK/gate.nifla" --prelude src/featherdoor.nifla -o "$WORK/gate.elf" >/dev/null || { echo "FAIL: gate program did not compile"; exit 1; }
SOCK="$WORK/monitor-gate.sock"
QEMU_PID=$(tools/launch.sh "$WORK/gate.elf" "$SOCK" 96 "")
python3 tools/screen.py proofs/stone66-gate.py "$SOCK" || { echo "FAIL: the SHA-256 floor does not match the FIPS vectors — the stone does not ship in this shape"; exit 1; }
[ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
QEMU_PID=""
sleep 1

echo "--- building the shipped disc ---"
./build-iso.sh >/dev/null || { echo "FAIL: build-iso.sh failed"; exit 1; }

boot() {
    # $1 = scenario, $2 = socket tag, $3 = the disc image
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        if [ -n "${QEMU:-}" ]; then
            # shellcheck disable=SC2086
            $QEMU -drive "file=$3,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 -nic none \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -drive "file=$3,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 -nic none \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" \
                -L "$HOME/qemu10-root/usr/share/qemu" \
                -L "$HOME/qemu10-root/usr/share/seabios" \
                >/dev/null 2>&1 &
            QEMU_PID=$!
        else
            echo "FAIL: no QEMU found (looked for ~/qemu10-root; set QEMU to a qemu-system-x86_64 command)" >&2
            exit 1
        fi
        python3 tools/pixels.py "$1" "$SOCK" "$DUMP"
        RC=$?
        [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
        QEMU_PID=""
        sleep 1
        if [ "$RC" -ne 2 ]; then
            return $RC
        fi
        echo "--- wedged boot (SeaBIOS); relaunching (try $try of 5) ---"
    done
    echo "FAIL: every boot wedged"
    return 1
}

echo "--- boot 1 (sound seals: all four feathers visit) ---"
boot proofs/stone66-boot1.py 1 dist/cardnull-os-2.iso || exit 1

echo "--- building the forged-feather disc (byte flipped, checksum honestly recomputed, seal stale) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: forged feather build failed"; exit 1; }
import sys
work = sys.argv[1]
feather = bytearray(open("build/welcome.feather", "rb").read())
start = feather.index(b"\n\n") + 2
feather[start + 100] ^= 0xFF
program = bytes(feather[start:])
# The FNV-1a 64-bit reckoning over the tampered bytes,
# honestly recomputed — the forgery's card reckons true.
h = 0xCBF29CE484222325
for b in program:
    h ^= b
    h = (h * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
lines = bytes(feather[:start]).split(b"\n")
for i, ln in enumerate(lines):
    if ln.startswith(b"checksum: "):
        lines[i] = b"checksum: " + ("%016x" % h).encode()
feather = bytearray(b"\n".join(lines) + bytes(feather[start:]))
open(work + "/feather-forged.feather", "wb").write(feather)
print("Forged feather: one program byte flipped, checksum recomputed to %016x, seal left stale." % h)
PYEOF
ISO_OUT="$WORK/cardnull-forged.iso" FEATHER_FILE="$WORK/feather-forged.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 2 (the decisive forgery, refused by the seal) ---"
boot proofs/stone66-boot2.py 2 "$WORK/cardnull-forged.iso" || exit 1

echo "--- building the classic-tamper disc (byte flipped, card untouched) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: tampered feather build failed"; exit 1; }
import sys
work = sys.argv[1]
feather = bytearray(open("build/welcome.feather", "rb").read())
start = feather.index(b"\n\n") + 2
feather[start + 100] ^= 0xFF
open(work + "/feather-tampered.feather", "wb").write(feather)
PYEOF
ISO_OUT="$WORK/cardnull-tampered.iso" FEATHER_FILE="$WORK/feather-tampered.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 3 (the classic tamper, refused as not whole) ---"
boot proofs/stone66-boot3.py 3 "$WORK/cardnull-tampered.iso" || exit 1

echo "PASS"
