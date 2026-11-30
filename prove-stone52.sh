#!/bin/sh
# Stone 52 proof: the companion grows. The shipped
# disc is booted at the BIOS door (the face of light)
# four times, the bench's clock pinned to a known
# morning (Tuesday, November 24, 2026):
#
#   Boot 1 (a second adapter fitted, no disk): the
#     companion stands on the day's verse — its head
#     (the name, the date, the clock's face), the
#     day's verse for the pinned morning wrapped in
#     centered lines with its reference, and the
#     Psalm 127 foot, every line decoded. The
#     settings window carries the new choice — "Second
#     screen shows:", "The day's verse" standing
#     picked, "The kept picture" — and the keeping
#     word on its new rows. A press on "The kept
#     picture" with no picture kept leaves the verse
#     standing and the page says so plainly at its
#     foot; a press on "The day's verse" takes the
#     word away again (proofs/stone52-boot1.py).
#   Boot 2 (a second adapter and a keeping disk
#     whose card an older shape laid — its companion
#     byte standing 0): the companion rises on the
#     verse; the bench's mouse draws Stone 48's Red
#     and Blue cells in Paint so a picture stands
#     kept; a press on "The kept picture" in the
#     settings window turns the companion to the
#     picture page at once — the Red and Blue cells
#     standing at the companion's own measure, an
#     untouched cell on the canvas ground, the
#     clock's face and the Psalm still standing
#     (proofs/stone52-boot2.py).
#   Boot 3 (boot 2's disk again, a second adapter):
#     the companion rises already on the picture —
#     the choice the press wrote through to the card
#     stands across the reboot — the settings window
#     shows "The kept picture" standing picked, and
#     when the minute turns the page is painted
#     again, the picture standing whole under the
#     new minute (proofs/stone52-boot3.py).
#   Boot 4 (no second adapter, no disk): there is
#     no second head to read, the desktop stands
#     exactly as before, and the settings window's
#     new choice stands and takes a press with no
#     companion anywhere — nothing anywhere changes
#     for the screen that is not there
#     (proofs/stone52-boot4.py).
#
# Prints PASS or FAIL.

set -u
cd "$(dirname "$0")"

WORK="$HOME/workspace/os2-scratch/stone52-work"
rm -rf "$WORK"
mkdir -p "$WORK"
QEMU_PID=""
cleanup() {
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    rm -rf "$WORK"
}
trap cleanup EXIT

echo "--- building the shipped disc ---"
./build-iso.sh >/dev/null || { echo "FAIL: build-iso.sh failed"; exit 1; }

echo "--- laying the keeping disk: the Eastern card, its companion byte unwritten ---"
python3 - "$WORK/disk.img" <<'PYEOF'
import sys
img = bytearray(8 * 1024 * 1024)
# The settings card (sector 8): C, N, and the offset
# byte — Eastern, 59 — so the disk stands as the
# system's own keeping disk at boot. The chime, size,
# and companion bytes stand 0, as a card laid before
# Stone 52 leaves them.
img[8 * 512 + 0] = 67
img[8 * 512 + 1] = 78
img[8 * 512 + 2] = 59
with open(sys.argv[1], "wb") as f:
    f.write(img)
print("ok: the disk stands prepared with its card")
PYEOF

boot() {
    # $1 = scenario, $2 = socket tag, $3 = "disk" or
    # "nodisk", $4 = "two" or "one" (adapters fitted)
    SCEN="$1"
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    DISKARGS=""
    if [ "$3" = "disk" ]; then
        DISKARGS="-drive file=$WORK/disk.img,format=raw,if=ide,index=0"
    fi
    TWOARGS=""
    if [ "$4" = "two" ]; then
        TWOARGS="-device secondary-vga,id=vga2"
    fi
    if [ -n "${QEMU:-}" ]; then
        # shellcheck disable=SC2086
        $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            $DISKARGS $TWOARGS \
            -boot order=d -display none -m 4096 -nic none \
            -rtc base=2026-11-24T12:00:00 \
            -monitor "unix:$SOCK,server,nowait" &
        QEMU_PID=$!
    elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
        # shellcheck disable=SC2086
        "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
            --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
            "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
            -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            $DISKARGS $TWOARGS \
            -boot order=d -display none -m 4096 -nic none \
            -rtc base=2026-11-24T12:00:00 \
            -monitor "unix:$SOCK,server,nowait" \
            -L "$HOME/qemu10-root/usr/share/qemu" \
            -L "$HOME/qemu10-root/usr/share/seabios" \
            >/dev/null 2>&1 &
        QEMU_PID=$!
    else
        echo "FAIL: no QEMU found (looked for ~/qemu10-root; set QEMU to a qemu-system-x86_64 command)" >&2
        exit 1
    fi
    python3 tools/pixels.py "$SCEN" "$SOCK" "$DUMP"
    RC=$?
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    QEMU_PID=""
    sleep 1
    return $RC
}

echo "--- boot 1 (a second adapter, no disk: the verse page, the new choice, the honest word) ---"
boot proofs/stone52-boot1.py one nodisk two || exit 1

echo "--- boot 2 (a second adapter and a keeping disk: the picture drawn, the choice pressed, the picture page) ---"
boot proofs/stone52-boot2.py two disk two || exit 1

echo "--- boot 3 (boot 2's disk again: the choice kept across the reboot, the minute turning over the picture) ---"
boot proofs/stone52-boot3.py three disk two || exit 1

echo "--- boot 4 (no second adapter: the desktop as before, the choice standing with no companion) ---"
boot proofs/stone52-boot4.py four nodisk one || exit 1

echo "PASS"
