#!/bin/sh
# Stone 86 proof: the doorstep kept clear. The shipped
# disc is booted in a machine shaped like Tyler's own:
# a network card STANDS in it. Every other proof boots
# with -nic none, and on that barest shape the heap
# happens to stop short of the feathers' doorstep (the
# half megabyte at 0x200000 where every guest is laid
# and wiped clean at every visit) — so the whole bench
# stood green while, on any machine whose rising
# allocates a little more, the heap grew up through
# the doorstep and the system's own blocks (the
# desktop picture's kept pixels, the feathers' three
# cell blocks) stood inside it, wiped by every visit.
# Tyler witnessed the wreckage in UTM on December 14,
# 2026: the calculator's keys vanishing at a press and
# its sums forgetting themselves, Paint losing its
# strokes, and the ground repainted from the picture's
# zeroed numbers standing the palette's first cream.
#
# This proof therefore does NOT pass -nic none: the
# card is the shape under test. It walks Tyler's
# session (proofs/stone86-boot1.py, through
# tools/pixels.py): the calculator reckons 7 add 5 is
# 12 across four presses and its keys still stand
# after them; Paint keeps its first red cell when the
# second is laid; and the ground a drag of the welcome
# window vacates stands as the desktop picture
# itself, sample for sample against deskpic.bin.
#
# Before the stone, stage 1 fails: the Add press reads
# a wiped keeping and the line answers "0 add", never
# "7 add 5 is 12", and the keys are gone. Prints PASS
# or FAIL.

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
./build-iso.sh || { echo "FAIL: build-iso.sh failed"; exit 1; }

SOCK="$WORK/monitor.sock"
DUMP="$WORK/dump.ppm"
if [ -n "${QEMU:-}" ]; then
    # shellcheck disable=SC2086
    $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
        -boot order=d -display none -m 4096 \
        -rtc base=2026-11-15T00:00:00 \
        -monitor "unix:$SOCK,server,nowait" &
    QEMU_PID=$!
elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
    "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
        --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
        "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
        -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
        -boot order=d -display none -m 4096 \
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
python3 tools/pixels.py proofs/stone86-boot1.py "$SOCK" "$DUMP" || exit 1

echo "PASS"
