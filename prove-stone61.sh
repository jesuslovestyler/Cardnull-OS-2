#!/bin/sh
# prove-stone61.sh — the proof of Stone 61: Escape
# Closes the Tunes.
#
# The Escape road's chain of closings ended at
# the picture window (fr == 13): the tunes window,
# fourteenth on the face since Stone 51, had no
# Escape close, though its close mark served. The
# chain now carries an fr == 14 block in the
# picture block's own shape — the open flag
# cleared, the same first reckoning (welcome,
# feather, files, settings), the same fallback
# reckoning with the picture window standing
# first in it, and one painting of the windows.
#
# Two boots:
#   boot 1  the word 'tunes' opens the window
#           forward, its chip on the bar; Escape
#           puts it away, chip and all, and the
#           welcome — open since the rising, and
#           forward before the tunes came — stands
#           forward again in its place; the word
#           opens the tunes a second time, and
#           Escape puts it away a second time.
#   boot 2  the fallback reckoning exercised:
#           the welcome and the feather are closed
#           by Escape in turn (the terminal coming
#           forward in the feather's place, by the
#           shared reckoning of the first chains),
#           the help window and the tunes window
#           are opened by their words, and Escape
#           on the tunes leaves the help window
#           forward — the fallback tests the
#           terminal before the help window, and
#           its successive settlings leave the
#           last-named open window standing, which
#           is the help.
#
# The honest limit, recorded in the README: no
# speaker code stands in this closing. A hymn
# sings synchronously and never polls the keys,
# so an Escape pressed during a hymn waits in
# the keyboard's keeping and is read on the
# first loop pass after the hymn ends — the
# close lands just after the hymn finishes.
# These scenarios close the window while the
# desktop is listening, which is the road the
# stone mends.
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
    # $1 = scenario, $2 = socket tag.
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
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
    python3 tools/pixels.py "$1" "$SOCK" "$DUMP"
    RC=$?
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    QEMU_PID=""
    sleep 1
    return $RC
}

echo "--- boot 1 (Escape closes the tunes; the welcome returns) ---"
boot proofs/stone61-boot1.py 1 || exit 1

echo "--- boot 2 (the fallback reckoning: the help window returns) ---"
sleep 5
boot proofs/stone61-boot2.py 2 || exit 1

echo "PASS"
