#!/bin/sh
# Stone 75 proof: the door reckons the signature.
# The feather door now verifies a feather's Ed25519
# signature itself — SHA-512 and the curve reckoning
# of RFC 8032, in the sigok floor of
# src/featherdoor.nifla, spending the maker's public
# key — after the checksum and after the seal, on
# every visit. A signature that does not reckon true
# over maker‖program is refused at the door with its
# own return word (5) and its own plain words. This
# closes the limit Stone 74 named and proved in its
# third boot.
#
#   GATE (before any disc boot): first the ground
#     truth proves itself — tools/makerkey.py run as
#     a program agrees with RFC 8032's first test
#     vector. Then a scratch bare program built here
#     in the work dir, carrying the feather door as
#     its prelude, runs the door's own sigok floor
#     over synthetic feather images laid in memory —
#     each real feather's maker value, program bytes
#     and signature text, taken from the built
#     feathers — and paints each verdict to the text
#     screen for proofs/stone75-gate.py to read:
#     the four true feathers must reckon TRUE; the
#     paint feather's signature over the welcome
#     feather's bytes, one flipped program byte, and
#     one flipped signature letter must reckon
#     FALSE. ANY gate mismatch fails the stone
#     before a disc is built.
#   Boot 1: the shipped disc; all four feathers are
#     visited and each visit stands; the Shield's
#     reckoning shows four let in, none turned away
#     (proofs/stone75-boot1.py).
#   Boot 2: THE SWAPPED SIGNATURE — the welcome
#     feather carrying the paint feather's signature
#     (built exactly as prove-stone74.sh built its
#     boot-3 variant). Stone 74's door let this in
#     on its seal; this door refuses it with the
#     signature's own plain words, no visit stands,
#     and the Shield shows one turned away
#     (proofs/stone75-boot2.py).
#   Boot 3: THE RE-SEALED FORGERY — a welcome
#     feather with one program byte flipped AND its
#     checksum and seal lines honestly recomputed
#     over the tampered bytes, its signature left
#     stale. Every reckoning a reader of the public
#     source can re-make reckons true; the signature
#     speaks where the seal cannot, and refuses it
#     (proofs/stone75-boot3.py).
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

echo "--- gate: Ed25519 against RFC 8032's first test vector ---"
python3 tools/makerkey.py || { echo "FAIL: Ed25519 does not agree with the RFC vector — the stone does not ship in this shape"; exit 1; }

echo "--- building the feathers for the gate ---"
./build.sh >/dev/null || { echo "FAIL: build.sh failed"; exit 1; }

echo "--- gate: the door's sigok floor against the ground truth ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: gate program build failed"; exit 1; }
import sys
work = sys.argv[1]

def card(path):
    data = open(path, "rb").read()
    blank = data.index(b"\n\n")
    vals = {}
    for ln in data[:blank].split(b"\n"):
        if b": " in ln:
            k, v = ln.split(b": ", 1)
            vals[k] = v
    return vals[b"maker"], data[blank + 2:], vals[b"signature"]

names = ["welcome", "paint", "calculator", "face"]
img = bytearray()
layout = {}
for n in names:
    maker, prog, sig = card(f"build/{n}.feather")
    mpos = len(img); img += maker
    ppos = len(img); img += prog
    spos = len(img); img += sig
    layout[n] = (mpos, len(maker), ppos, len(prog), spos)

lines = ["""// Stone 75 gate program (built by prove-stone75.sh in
// its work dir): runs the door's sigok floor over
// synthetic feather images laid in memory and paints
// each verdict to the text screen, one reckoning to
// a row — every row paints the verdict block's first
// eight cells, so the last row painted carries every
// verdict at its columns.
make paintrow(block, off, row) {
    floor(block, off, row) {
        mov rsi, [r10]
        mov rcx, [r10 + 8]
        imul rcx, 160
        mov rdx, 0xB8000
        add rdx, rcx
        lea rdi, [rbx + rsi]
        mov rcx, 0
    pv_loop:
        cmp rcx, 8
        jae pv_done
        mov al, byte ptr [rdi + rcx]
        mov byte ptr [rdx + rcx * 2], al
        mov byte ptr [rdx + rcx * 2 + 1], 7
        inc rcx
        jmp pv_loop
    pv_done:
    }
}"""]
lines.append(f"let img = makebytes({len(img)})")
lines.append("let res = makebytes(64)")
for i, b in enumerate(img):
    if b:
        lines.append(f"img[{i}] = {b}")

def call(row, n, sigof=None):
    mpos, mlen, ppos, plen, spos = layout[n]
    ss = layout[sigof or n][4]
    lines.append(f"res[{row}] = 48 + sigok(img, {ppos}, {plen}, {mpos * 4096 + mlen}, {ss})")
    lines.append(f"paintrow(res, 0, {row})")

for i, n in enumerate(names):
    call(i, n)
call(4, "welcome", sigof="paint")
wp = layout["welcome"][2]
lines.append(f"img[{wp + 100}] = img[{wp + 100}] + 1")
call(5, "welcome")
lines.append(f"img[{wp + 100}] = img[{wp + 100}] - 1")
ws = layout["welcome"][4]
first = img[ws]
lines.append(f"img[{ws}] = {49 if first != 49 else 48}")
call(6, "welcome")
open(work + "/gate.nifla", "w").write("\n".join(lines) + "\n")
print("Gate images laid: " + ", ".join(
    f"{n} (maker at {layout[n][0]}, program {layout[n][3]} bytes at {layout[n][2]}, signature at {layout[n][4]})"
    for n in names))
PYEOF
"$NIFLA_REPO/niflac" --bare "$WORK/gate.nifla" --prelude src/featherdoor.nifla -o "$WORK/gate.elf" >/dev/null || { echo "FAIL: gate program did not compile"; exit 1; }
SOCK="$WORK/monitor-gate.sock"
QEMU_PID=$(tools/launch.sh "$WORK/gate.elf" "$SOCK" 96 "")
python3 tools/screen.py proofs/stone75-gate.py "$SOCK" || { echo "FAIL: the door's signature reckoning does not match the ground truth — the stone does not ship in this shape"; exit 1; }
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

echo "--- boot 1 (sound signatures: all four feathers visit) ---"
boot proofs/stone75-boot1.py 1 dist/cardnull-os-2.iso || exit 1

echo "--- building the swapped-signature disc (the paint feather's signature on the welcome feather) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: swapped-signature build failed"; exit 1; }
import sys
work = sys.argv[1]
welcome = bytearray(open("build/welcome.feather", "rb").read())
paint = open("build/paint.feather", "rb").read()
# The true signature line under its word (Stone 95):
# a 'signature: ' line 139 long in all (11 + 128);
# the 64-hex seal line under the same word is 75.
def sigof(data):
    for ln in data.split(b"\n"):
        if ln.startswith(b"signature: ") and len(ln) == 139:
            return ln[len(b"signature: "):]
    raise AssertionError("no signature line stood in the feather")
def sigat(data):
    pos = 0
    for ln in bytes(data).split(b"\n"):
        if ln.startswith(b"signature: ") and len(ln) == 139:
            return pos + len(b"signature: ")
        pos += len(ln) + 1
    raise AssertionError("no signature line stood in the feather")
at = sigat(welcome)
welcome[at:at + 128] = sigof(paint)
open(work + "/feather-swappedsig.feather", "wb").write(welcome)
print("Swapped signature: the welcome feather now carries the paint feather's signature.")
PYEOF
ISO_OUT="$WORK/cardnull-swappedsig.iso" FEATHER_FILE="$WORK/feather-swappedsig.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 2 (the swapped signature, refused by the door's reckoning) ---"
boot proofs/stone75-boot2.py 2 "$WORK/cardnull-swappedsig.iso" || exit 1

echo "--- building the re-sealed forgery disc (byte flipped, checksum and seal honestly recomputed, signature stale) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: re-sealed forgery build failed"; exit 1; }
import hashlib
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
# The maker's seal over the tampered bytes, honestly
# recomputed with Cardnull's own published phrase —
# the re-sealing Stone 66 named as the seal's limit.
seal = hashlib.sha256(
    b"Cardnull seals its feathers by the maker's hand"
    + b"Cardnull" + program).hexdigest()
lines = bytes(feather[:start]).split(b"\n")
for i, ln in enumerate(lines):
    if ln.startswith(b"checksum: "):
        lines[i] = b"checksum: " + ("%016x" % h).encode()
    # The seal line under its current word (Stone 95):
    # a 'signature: ' line 75 long in all (11 + 64) is
    # the seal; the 128-hex signature line is 139 long.
    # The old word is accepted too, for robustness.
    if ln.startswith(b"signature: ") and len(ln) == 75:
        lines[i] = b"signature: " + seal.encode()
    if ln.startswith(b"seal: "):
        lines[i] = b"seal: " + seal.encode()
feather = bytearray(b"\n".join(lines) + bytes(feather[start:]))
open(work + "/feather-resealed.feather", "wb").write(feather)
print("Re-sealed forgery: one program byte flipped, checksum recomputed to %016x, seal recomputed to %s, signature left stale." % (h, seal))
PYEOF
ISO_OUT="$WORK/cardnull-resealed.iso" FEATHER_FILE="$WORK/feather-resealed.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 3 (the re-sealed forgery, refused by the signature) ---"
boot proofs/stone75-boot3.py 3 "$WORK/cardnull-resealed.iso" || exit 1

echo "PASS"
