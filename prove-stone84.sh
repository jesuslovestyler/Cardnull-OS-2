#!/bin/sh
# Stone 84 proof: the desktop gets its picture.
#
# Tyler's stained-glass art rides the disc as a
# seventh file (DESKPIC.BIN — a palette and its runs,
# made by tools/make-deskpic.py from the art he
# approved) and a sixth module. The low megabyte had
# no room for it, and this stone's own growth carried
# the system's loadable end across Stone 81's wall —
# so the doorman stages BOTH the system and the
# picture in windows of 32 KiB and carries each window
# up the firmware's block move (int 15h AH=87) to its
# high home: the system to 0x400000, the picture to
# 0x340000. The system lifts the picture in its first
# breath, unpacks it at the rising, and lays it as
# the desktop's ground; a window's vacated ground is
# washed with the picture, not a plain fill.
#
#   Boot: the shipped disc, booted from the ISO
#     file. The scenario (proofs/stone84-boot1.py)
#     decodes deskpic.bin itself and holds the
#     screen against it: the ground at the rising is
#     the picture sample for sample, the bar stands
#     at the foot, and the ground the welcome window
#     stood on is the picture again after the drag.
#
# Before this stone the desktop's ground was plain
# black everywhere, and no picture rode the disc.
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
./build.sh >/dev/null || { echo "FAIL: build.sh failed"; exit 1; }
./build-iso.sh >/dev/null || { echo "FAIL: build-iso.sh failed"; exit 1; }

echo "--- boot 1 (the shipped disc: the desktop's picture) ---"
SOCK="$WORK/monitor.sock"
DUMP="$WORK/dump.ppm"
ISO="$PWD/dist/cardnull-os-2.iso"
if [ -n "${QEMU:-}" ]; then
    # shellcheck disable=SC2086
    $QEMU -drive "file=$ISO,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
        -boot order=d -display none -m 4096 -nic none \
        -rtc base=2026-11-15T00:00:00 \
        -monitor "unix:$SOCK,server,nowait" &
    QEMU_PID=$!
elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
    "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
        --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
        "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
        -drive "file=$ISO,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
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
python3 tools/pixels.py proofs/stone84-boot1.py "$SOCK" "$DUMP" || exit 1
[ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
QEMU_PID=""

echo "PASS"
