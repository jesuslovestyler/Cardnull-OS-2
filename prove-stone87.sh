#!/bin/sh
# Stone 87 proof: the keys belong to the focused
# window. The shipped disc is booted at the BIOS door
# (the face of light), and a session is walked
# (proofs/stone87-boot1.py, through tools/pixels.py):
# at the rising the word 'usb' is typed and answered
# in the terminal, as it always has been; then the
# bare ground is pressed — a click on the picture
# clear of every window and icon — and 'calculator'
# is typed and Entered, and NOTHING must open: the
# word never reaches the typing line. (Before this
# stone, the calculator opens: every letter typed
# anywhere fed the face's one line, and Stone 38
# raised the terminal at a line's first key.) Then
# the terminal window's body is pressed, 'calculator'
# is typed again, and the calculator must open — the
# face's words work when the terminal is genuinely
# in use. Last, the calculator's 7 key still
# reckons, a press on the bare ground takes the
# keys even with the window open, and 'usb' typed
# then adds no answer to the terminal's keeping
# (read once Escape has closed the calculator and
# revealed it); and Escape brings the keys home —
# 'usb' typed again, with no click at all, is
# answered again.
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
./build-iso.sh || { echo "FAIL: build-iso.sh failed"; exit 1; }

SOCK="$WORK/monitor.sock"
DUMP="$WORK/dump.ppm"
if [ -n "${QEMU:-}" ]; then
    # shellcheck disable=SC2086
    $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
        -boot order=d -display none -m 4096 -nic none \
        -rtc base=2026-11-15T00:00:00 \
        -monitor "unix:$SOCK,server,nowait" &
    QEMU_PID=$!
elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
    "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
        --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
        "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
        -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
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
python3 tools/pixels.py proofs/stone87-boot1.py "$SOCK" "$DUMP" || exit 1

echo "PASS"
