#!/bin/sh
# prove-stone55.sh — the proof of Stone 55: the
# Tunes Sound Again.
#
# Until this stone the bench had never measured a
# note's length: Stone 51's proof watched the
# desktop stand whole after a sleep of its own and
# passed, while the speaker library's waits — read
# off the timer's first channel with its wrap
# reckoned at 65536, as the BIOS leaves it — ran
# some five times too fast, the language's runtime
# having set that channel's divisor to 11932 for
# its own hundred-a-second tick before the
# program's first word ran. Every hymn was spent
# in under two seconds of blips, and through a
# virtual machine's speaker road blips that short
# are swallowed whole: the tunes stood silent in
# Tyler's UTM. The waits now ride the runtime's
# own tick counter, which cannot lie that way.
#
# The bench still cannot hear. What it proves is
# the singing's length, by the clock: a press on a
# tune's row paints the pick and holds the desktop
# for the tune's whole sounding; a word typed
# during the singing is only answered when the
# singing ends. The scenario measures that span
# for two of the three hymns against the lengths
# their own tables reckon. The hearing itself
# still waits for Tyler's ears in UTM, as every
# stone's true witness does.
#
# One boot. Prints PASS or FAIL.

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

echo "--- boot 1 (two hymns, measured by the clock) ---"
python3 tools/pixels.py proofs/stone55-boot1.py "$SOCK" "$DUMP" || exit 1

echo "PASS"
