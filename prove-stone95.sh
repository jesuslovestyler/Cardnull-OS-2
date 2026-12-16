#!/bin/sh
# Stone 95 proof: the seal takes the name Signature.
# At Tyler's call the feather card's seal line is now
# written under the word 'signature:' — the card
# carries two 'signature:' lines, told apart by their
# values' lengths (64 hex = the Stone 66 seal, written
# first; 128 hex = the Stone 74 true signature). The
# door reckons a 'signature:' line by its length, and
# still honors the old word: a card whose seal line
# reads 'seal:' is reckoned exactly as before, since
# neither reckoning covers the card word itself.
#
#   Boot 1: the shipped disc as built (new-word
#     cards); all four feathers are visited (welcome,
#     paint, calculator, face) and each visit stands;
#     the Shield's reckoning shows four let in, none
#     turned away (proofs/stone95-boot1.py).
#   Boot 2: THE OLD WORD — the shipped welcome
#     feather with its seal line's word rewritten
#     from 'signature:' back to 'seal:', its value
#     untouched. The door lets it in and its panel
#     stands: legacy cards reckon exactly as before
#     (proofs/stone95-boot2.py).
#   Boot 3: THE NEW-WORD FORGERY — a welcome feather
#     with one program byte flipped AND its checksum:
#     line honestly recomputed, its seal line (under
#     the new word) left stale. The door refuses it
#     with the seal's own plain words, no panel
#     stands, and the Shield shows one turned away
#     (proofs/stone95-boot3.py).
#   Boot 4: THE DAMAGED CARD — the shipped welcome
#     feather with its seal line dropped entirely
#     (bytes: and checksum: cover the program only,
#     so they stay true). The door refuses it as a
#     damaged card, in the "not whole" words, no
#     panel stands (proofs/stone95-boot4.py).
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

echo "--- boot 1 (new-word cards: all four feathers visit) ---"
boot proofs/stone95-boot1.py 1 dist/cardnull-os-2.iso || exit 1

echo "--- building the old-word disc (the seal line's word rewritten back to 'seal:') ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: old-word feather build failed"; exit 1; }
import sys
work = sys.argv[1]
feather = open("build/welcome.feather", "rb").read()
start = feather.index(b"\n\n") + 2
lines = feather[:start].split(b"\n")
done = False
for i, ln in enumerate(lines):
    # The seal line under its new word: a 'signature: '
    # line 75 long in all (11 + 64). Its value is
    # untouched; only the word changes back.
    if ln.startswith(b"signature: ") and len(ln) == 75:
        lines[i] = b"seal: " + ln[len(b"signature: "):]
        done = True
assert done, "no new-word seal line stood in the shipped feather"
open(work + "/feather-oldword.feather", "wb").write(
    b"\n".join(lines) + feather[start:])
print("Old-word feather: the seal line reads 'seal:' again, value untouched.")
PYEOF
ISO_OUT="$WORK/cardnull-oldword.iso" FEATHER_FILE="$WORK/feather-oldword.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 2 (the old word, let in as before) ---"
boot proofs/stone95-boot2.py 2 "$WORK/cardnull-oldword.iso" || exit 1

echo "--- building the forged-feather disc (byte flipped, checksum honestly recomputed, seal stale under the new word) ---"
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

echo "--- boot 3 (the new-word forgery, refused by the seal) ---"
boot proofs/stone95-boot3.py 3 "$WORK/cardnull-forged.iso" || exit 1

echo "--- building the damaged-card disc (the seal line dropped entirely) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: damaged feather build failed"; exit 1; }
import sys
work = sys.argv[1]
feather = open("build/welcome.feather", "rb").read()
start = feather.index(b"\n\n") + 2
lines = feather[:start].split(b"\n")
kept = [ln for ln in lines
        if not (ln.startswith(b"signature: ") and len(ln) == 75)]
assert len(kept) == len(lines) - 1, "the seal line was not dropped"
open(work + "/feather-damaged.feather", "wb").write(
    b"\n".join(kept) + feather[start:])
print("Damaged feather: the seal line dropped; bytes: and checksum: still reckon true over the program.")
PYEOF
ISO_OUT="$WORK/cardnull-damaged.iso" FEATHER_FILE="$WORK/feather-damaged.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 4 (the damaged card, refused as not whole) ---"
boot proofs/stone95-boot4.py 4 "$WORK/cardnull-damaged.iso" || exit 1

echo "PASS"
