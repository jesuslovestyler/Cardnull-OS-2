#!/bin/sh
# Stone 97 proof: the calculator feather's Back
# key. The shipped disc is booted at the BIOS door
# (the face of light), two times, the word
# 'calculator' typed each time, and the calculator
# feather must be received through the feather
# door and then UNTYPE, on the real pointer road:
#
#   Boot 1 (the last figure falls, and the edited
#     entry reckons truly): the panel's new key
#     stands decoded — Back, purple, on row 17
#     beside Clear in the workings' keys' columns,
#     every Stone 30 key where it stood; presses
#     1, 2, 3 build "123"; Back drops the last
#     figure — "12"; Back again — "1"; 5 makes
#     "15"; Add, 5, Equals speaks "15 add 5 is 20"
#     (proofs/stone97-boot1.py).
#   Boot 2 (the entry's edge, and beyond it): 7 is
#     typed, Back drops its only figure and the
#     line stands as it stood before the 7 — "0";
#     Back again, with no entry being typed,
#     changes nothing at all, the line read again
#     after the press has had its full chance;
#     then 4, Times, 6, Equals speaks
#     "4 times 6 is 24" (proofs/stone97-boot2.py).
#
# A feather owns no machine — the compiler refuses
# it the pointer — so the presses travel the
# contract the door honestly carries: the host
# carries each press across the desk as another
# checked visit (gift 1000 plus the press's row
# times 100 plus its column), and the feather
# itself reckons what each press means and keeps
# the sum's standing in its cells between visits.
# The sums only come out right if the feather
# truly reckons across visits. This proof drives
# the bench's PS/2 mouse and reads the painted
# pixels back, through tools/pixels.py, decoding
# letters the featherpaint way; no static glance
# stands in for any of it.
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

echo "--- boot 1 (the last figure falls, and the edited entry reckons truly) ---"
boot proofs/stone97-boot1.py 1 || exit 1

echo "--- boot 2 (the entry's edge, and beyond it) ---"
boot proofs/stone97-boot2.py 2 || exit 1

echo "PASS"
