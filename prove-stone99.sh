#!/bin/sh
# Stone 99 proof: stepping through the verses. The
# shipped disc is booted at the BIOS door (the face
# of light), twice, with no disk fitted, the bench
# clock pinned at 2026-11-15T00:00:00 on the world's
# standard time — with the disc's Eastern choice, the
# date the desktop shows is November 14, 2026, whose
# day count around the kept set of twelve verses
# stands at the twelfth verse, 1 John 5:13:
#
#   Boot 1: the word 'verse' opens the window on
#     today's verse — its reference and its foot,
#     "Verse 12 of 12", DECODED letter by letter
#     against the system's own letter shapes
#     (proofs/stone99-boot1.py, through
#     tools/pixels.py). The right arrow steps to the
#     verse after it, wrapping at the set's end:
#     Genesis 1:1, "Verse 1 of 12". The right arrow
#     again: Psalm 23:1, "Verse 2 of 12". The left
#     arrow steps back: Genesis 1:1 stands again.
#   Boot 2: the word opens the window on today's
#     verse; the left arrow steps to the verse before
#     it: Hebrews 11:1, "Verse 11 of 12". Escape
#     closes the window and the word opens it again:
#     today's verse stands again — the stepping was
#     a sitting-only standing and nothing was kept.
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

boot() {
    # $1 = scenario, $2 = socket tag.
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

echo "--- boot 1 (today's verse; Right wraps to the first, Right again, Left back) ---"
boot proofs/stone99-boot1.py 1 || exit 1

echo "--- boot 2 (Left to the verse before today's; close and reopen lands on today's again) ---"
boot proofs/stone99-boot2.py 2 || exit 1

echo "PASS"
