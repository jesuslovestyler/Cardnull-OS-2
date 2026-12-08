#!/bin/sh
# prove-stone62.sh — the proof of Stone 62: The
# Succession Made Whole.
#
# Stone 61 recorded the sibling gap: in the
# Escape chain, the closings of the eighth
# through the thirteenth windows never brought
# the tunes window forward when it alone stood
# open besides the window being closed. The
# Bible, Shield and picture closings carry
# fallback reckonings of single settlings that
# never tested the tunes window's flag (desk
# 516); the calculator, help and terminal
# closings carry no fallback at all — their
# chains name only their own windows and end at
# nothing. This stone adds the tunes test to
# all six: at the head of each fallback list,
# and, for the three chain-only closings, as a
# guarded settling after the chain, in the
# shared reckoning's own shape.
#
# Two boots:
#   boot 1  the help window's closing (a
#           chain-only block): the rising's
#           welcome and feather are closed by
#           Escape in turn, the help window and
#           the tunes are opened by their words,
#           Tab walks to the terminal, Escape on
#           the terminal leaves the help
#           forward with the tunes its only
#           companion, and Escape on the help
#           brings the tunes forward in its
#           place.
#   boot 2  the Shield window's closing (a
#           fallback block): the Shield and the
#           tunes opened by their words, the
#           terminal closed away by Tab and
#           Escape, Tab brings the Shield
#           forward with the tunes its only
#           companion, and Escape on the Shield
#           brings the tunes forward — the
#           fallback's new head settling stands,
#           every later settling naming a closed
#           window.
#
# The control was run before the mend: on the
# unmodified tree both boots fail at the final
# Escape — no window stands forward in the
# closed window's place (recorded in the
# README).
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

echo "--- boot 1 (Escape closes the help window; the tunes comes forward) ---"
boot proofs/stone62-boot1.py 1 || exit 1

echo "--- boot 2 (Escape closes the Shield; the tunes comes forward) ---"
sleep 5
boot proofs/stone62-boot2.py 2 || exit 1

echo "PASS"
