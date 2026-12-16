#!/bin/sh
# prove-stone107.sh — the proof of Stone 107:
# The Pictures Window Joins the Round.
#
# Since Stone 104 the pictures feather's window
# stood fifteenth on the face but outside the
# desktop's rounds: the Tab round's reckoning
# still counted fourteen, the Escape road's chain
# of closings ended at the tunes window (fr == 14),
# and the bar's chips stopped at the tunes window's
# slot. This stone joins the window the way Stones
# 56 and 61 joined the tunes window: the round now
# counts fifteen — its bound, its wrap, and its
# success exit all fifteen, counted as Stone 54's
# lesson taught — with the fifteenth place reading
# the pictures window's standing at desk 552; the
# Escape chain carries an fr == 15 block in the
# tunes block's own shape; and the bar carries a
# thirteenth chip (slot 12, "Pictures"), painted
# and pressed by the same reckonings as its sisters.
#
# Two boots:
#   boot 1  the word 'pictures' opens the window
#           forward, its chip on the bar; the tunes
#           and help windows are opened over it, and
#           Tab alone walks the round — help to the
#           terminal, to the tunes, then to the
#           pictures window (the step this stone
#           adds), on to the welcome, and once more
#           to the feather: the round whole at
#           fifteen.
#   boot 2  Escape closes the pictures window:
#           first with the welcome standing open
#           (the block's first reckoning brings it
#           forward again, chip gone with the
#           window), a second time by the same road;
#           and then by the fallback reckoning —
#           the welcome and the feather closed by
#           Escape in turn, the help window opened,
#           and Escape on the pictures leaving the
#           help window forward, the fallback
#           settling the terminal first and the help
#           window after it, the later settling
#           standing.
#
# On the Stone 106 tree this proof fails: Tab
# never lands on the pictures window (the round
# wraps from the tunes to the welcome), Escape
# does not close it, and no "Pictures" chip stands
# on the bar.
#
# The bench's SeaBIOS wedges roughly half of
# boots: a wedged boot is no verdict, so a
# scenario that meets one leaves by exit 2 and
# the boot is relaunched, up to five tries. Any
# other failure stands as a failure at once.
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
    # $1 = scenario, $2 = socket tag
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    try=0
    RC=1
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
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
        if [ "$RC" -ne 2 ]; then
            return $RC
        fi
        echo "--- wedged boot (SeaBIOS); relaunching (try $try of 5) ---"
    done
    echo "FAIL: every boot wedged"
    return 1
}

echo "--- boot 1 (the Tab round walked whole through the pictures window; its chip on the bar) ---"
boot proofs/stone107-boot1.py 1 || exit 1

echo "--- boot 2 (Escape closes the pictures window, by the first reckoning and by the fallback) ---"
boot proofs/stone107-boot2.py 2 || exit 1

echo "PASS"
