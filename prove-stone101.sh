#!/bin/sh
# Stone 101 proof: the Bible names its verses. The
# shipped disc is booted at the BIOS door (the face
# of light), two times, with no disk fitted:
#
#   Boot 1: the word 'bible' opens the window;
#     Enter reads Jonah 1, whose first page is
#     DECODED letter by letter against the system's
#     own letter shapes (proofs/stone101-boot1.py,
#     through tools/pixels.py): verse 1's first
#     line begins with its number and then "Now
#     the word of Yahweh came to Jonah"; verse 1's
#     continuation line begins with a word, not a
#     number; verse 2's first line begins with its
#     number and then "Arise, go to Nineveh".
#   Boot 2: the contents page reads Jonah 2, whose
#     first verse stands numbered 1 with "Then
#     Jonah prayed to Yahweh"; then the contents
#     page again and Jonah 4, whose first verse
#     stands numbered 1 with "But it displeased
#     Jonah exceedingly", its second verse numbered
#     2 on the same page, and — five turns on —
#     verses 9 and 10 standing with their true
#     numbers, the two-figure 10 among them
#     (proofs/stone101-boot2.py).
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
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 -nic none \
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

echo "--- boot 1 (Jonah 1: verse 1 numbered, its continuation bare, verse 2 numbered) ---"
boot proofs/stone101-boot1.py 1 || exit 1

echo "--- boot 2 (Jonah 2 verse 1; Jonah 4 verses 1, 2, 9 and 10 with their numbers) ---"
boot proofs/stone101-boot2.py 2 || exit 1

echo "PASS"
