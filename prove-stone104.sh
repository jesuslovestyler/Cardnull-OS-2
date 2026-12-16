#!/bin/sh
# Stone 104 proof: the pictures feather. The shipped
# disc is booted at the BIOS door (the face of light),
# twice:
#
#   Boot 1 (no disk fitted): the word 'pictures'
#     opens the pictures feather's own window — the
#     fifteenth window, not the host's picture
#     window — and the feather visits through the
#     door: its name stands in its own painting,
#     DECODED, and with no picture kept anywhere,
#     the plain telling stands where the picture
#     would: "No picture stands kept yet.",
#     DECODED. The window's close mark then closes
#     it, and the Shield's reckoning tells the
#     opening's whole conversation: 2 let in (the
#     opening visit and the no-picture answering
#     visit), 0 turned away (proofs/
#     stone104-boot1.py).
#   Boot 2 (one keeping disk, prepared below with
#     the settings card and one known kept picture
#     named "garden", as Stone 26's harness
#     prepares its disks): the word 'pictures'
#     opens the window, the host couriers the kept
#     picture into the feather's keeping, and the
#     feather paints it: the picture's name stands
#     on its line, DECODED — "Picture: garden" —
#     and the canvas stands cell for cell as the
#     disk's picture store holds it, every letter
#     DECODED and every empty cell's ground color
#     read off the glass against the store's own
#     bytes (proofs/stone104-boot2.py).
#
# On the Stone 103 tree this proof fails at its
# first boot: the word 'pictures' is not known
# there, no window opens, and no feather visits.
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

echo "--- laying the keeping disk: the Eastern card and one known kept picture ---"
python3 - "$WORK/disk.img" "$WORK/expected.bin" <<'PYEOF'
import sys
img = bytearray(8 * 1024 * 1024)
# The settings card (sector 8), as Stone 26's
# harness lays it: C, N, and the Eastern byte.
img[8 * 512 + 0] = 67
img[8 * 512 + 1] = 78
img[8 * 512 + 2] = 59
# The kept picture (sectors 80 to 83): the header
# — C, N, P, kept, the chosen figure '0', the
# name's length and its letters ("garden") — and
# the body: Paint's painted region verbatim,
# eleven rows of fifty-two cells, a letter byte
# and a color byte to a cell. Every cell stands
# on the canvas ground (a space, color 119) but
# the ones named below.
body = bytearray()
for i in range(572):
    body += bytes((32, 119))

def setcell(r, c, letter, attr):
    off = (r * 52 + c) * 2
    body[off] = letter
    body[off + 1] = attr

# The canvas stands at region rows 4 to 10,
# columns 2 to 49. On its first row, JESUS in
# white on blue; a white X on green at (3, 10);
# a white Z on red at (6, 47); and one empty
# cell standing on green ground at (2, 20).
for k, ch in enumerate(b"JESUS"):
    setcell(4, 2 + k, ch, 31)
setcell(4 + 3, 2 + 10, 88, 47)
setcell(4 + 6, 2 + 47, 90, 79)
setcell(4 + 2, 2 + 20, 32, 32)
img[80 * 512 + 0] = 67
img[80 * 512 + 1] = 78
img[80 * 512 + 2] = 80
img[80 * 512 + 3] = 1
img[80 * 512 + 4] = 48
name = b"garden"
img[80 * 512 + 5] = len(name)
img[80 * 512 + 6:80 * 512 + 6 + len(name)] = name
img[81 * 512:81 * 512 + 1144] = body
with open(sys.argv[1], "wb") as f:
    f.write(img)
with open(sys.argv[2], "wb") as f:
    f.write(body)
print("ok: the disk stands prepared with its card and its kept picture")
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
        PIC104_EXPECT="$WORK/expected.bin" python3 tools/pixels.py "$1" "$SOCK" "$DUMP"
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

echo "--- boot 1 (no disk: the feather visits and says no picture stands kept) ---"
boot proofs/stone104-boot1.py 1 "" || exit 1

echo "--- boot 2 (keeping disk: the kept picture stands rendered in the feather's window) ---"
boot proofs/stone104-boot2.py 2 disk || exit 1

echo "PASS"
