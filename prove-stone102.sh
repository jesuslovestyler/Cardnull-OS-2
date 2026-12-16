#!/bin/sh
# Stone 102 proof: Paint learns to erase. The shipped
# disc is booted at the BIOS door (the face of light),
# twice:
#
#   Boot 1 (no disk fitted): the word 'paint' opens
#     the paint feather (Stone 24); beside the six
#     color swatches stands Erase — a block on the
#     canvas's ground color carrying the letter E,
#     DECODED. Red paints a cell; a press on Erase
#     chooses it (the words read "Color: Erase",
#     DECODED, and the chosen star stands on Erase's
#     block, DECODED); the Red cell is pressed and
#     stands ground again; a never-painted cell is
#     pressed and stays ground; Blue is chosen and
#     the erased cell paints Blue (proofs/
#     stone102-boot1.py, through tools/pixels.py).
#   Boot 2 (one keeping disk, prepared below with
#     the settings card and one known note, as Stone
#     26's harness prepares it): two cells are
#     painted, Clear empties the whole canvas (Clear
#     unharmed), two cells are painted again, one is
#     erased, and the kept picture is opened again
#     from the files window within the sitting: the
#     erased cell stands ground, the still-painted
#     cell stands painted, and the words still read
#     "Color: Erase" (proofs/stone102-boot2.py). The
#     disk's own bytes are then read: the picture
#     store's region carries the erased cell on the
#     canvas ground (119) and the painted cell in Red
#     (68), and its header carries the chosen figure
#     '6' — the keeping holds the erasure whole.
#
# The presses travel the feather door's contract, as
# at Stone 24: the host carries each press across the
# desk as a checked visit, and the feather itself
# reckons what each press means. A held drag's steps
# arrive as press visits too, so an erase drag is the
# same road, cell by cell; this proof presses single
# cells, as Stone 24's proof presses and drags for
# painting.
#
# The bench's SeaBIOS wedges roughly half of boots:
# a wedged boot is no verdict, so a scenario that
# meets one leaves by exit 2 and the boot is
# relaunched, up to five tries. Any other failure
# stands as a failure at once.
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

echo "--- laying the keeping disk: the Eastern card and one known note ---"
python3 - "$WORK/disk.img" <<'PYEOF'
import sys
img = bytearray(8 * 1024 * 1024)
img[8 * 512 + 0] = 67
img[8 * 512 + 1] = 78
img[8 * 512 + 2] = 59
note = b"remember the garden"
img[64 * 512 + 0] = 67
img[64 * 512 + 1] = 78
img[64 * 512 + 2] = 78
img[64 * 512 + 3] = 1
img[65 * 512] = len(note)
img[65 * 512 + 1:65 * 512 + 1 + len(note)] = note
with open(sys.argv[1], "wb") as f:
    f.write(img)
print("ok: the disk stands prepared with its card and its note")
PYEOF

boot() {
    # $1 = scenario, $2 = socket tag, $3 = "disk" or ""
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    try=0
    RC=1
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        DISKARGS=""
        if [ "$3" = "disk" ]; then
            DISKARGS="-drive file=$WORK/disk.img,format=raw,if=ide,index=0"
        fi
        if [ -n "${QEMU:-}" ]; then
            # shellcheck disable=SC2086
            $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                $DISKARGS \
                -boot order=d -display none -m 4096 -nic none \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                $DISKARGS \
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

echo "--- boot 1 (Erase stands, chooses, erases one cell, and painting stands unharmed) ---"
boot proofs/stone102-boot1.py 1 "" || exit 1

echo "--- boot 2 (Clear unharmed; the keeping holds the erasure across a reopening) ---"
boot proofs/stone102-boot2.py 2 disk || exit 1

echo "--- the disk's own bytes: the kept picture carries the erasure ---"
python3 - "$WORK/disk.img" <<'PYEOF'
import sys
with open(sys.argv[1], "rb") as f:
    data = f.read()
head = data[80 * 512:80 * 512 + 5]
assert head[0] == 67 and head[1] == 78 and head[2] == 80, \
    "the picture header's letters C, N, P stand on sector 80"
assert head[3] == 1, f"the header says a picture stands kept (found {head[3]})"
assert head[4] == 54, \
    f"the header carries the chosen figure for Erase, '6' (found {head[4]})"

def cellattr(row, col):
    off = ((row - 10) * 52 + (col - 14)) * 2
    return data[81 * 512 + off], data[81 * 512 + off + 1]

letter, attr = cellattr(16, 30)
assert letter == 32 and attr == 119, \
    f"the erased cell stands on the canvas ground in the kept picture (letter {letter}, color {attr}; want 32, 119)"
letter, attr = cellattr(15, 20)
assert letter == 32 and attr == 68, \
    f"the still-painted cell stands Red in the kept picture (letter {letter}, color {attr}; want 32, 68)"
letter, attr = cellattr(18, 40)
assert attr == 119, \
    f"the cleared cell stands on the canvas ground in the kept picture (color {attr}; want 119)"
card = data[8 * 512:8 * 512 + 3]
assert card[0] == 67 and card[1] == 78 and card[2] == 59, \
    "the settings card still stands on sector 8"
nhead = data[64 * 512:64 * 512 + 4]
assert nhead[0] == 67 and nhead[1] == 78 and nhead[2] == 78 and nhead[3] == 1, \
    "the CNN3 header still counts its one note on sector 64"
print("ok: the kept picture carries the erasure, and its neighbours stand")
PYEOF
[ $? -eq 0 ] || { echo "FAIL: the kept picture does not carry the erasure as drawn"; exit 1; }

echo "PASS"
