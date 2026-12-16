#!/bin/sh
# Stone 105 proof: the tunes feather. The shipped
# disc is booted at the BIOS door (the face of
# light), twice:
#
#   Boot 1: the word 'hymns' opens the feather
#     window with the tunes feather's own painting
#     — its name and the three hymns' names
#     DECODED, the pick's mark on the first hymn.
#     The figure '2' moves the pick, DECODED.
#     Enter asks the singing visit (gift 6000);
#     the feather paints "Singing: Jesus Loves
#     Me", the host sings its own playtune, and
#     the sang visit (gift 6001) paints "Sang:
#     Jesus Loves Me" — the bracket's two visits
#     in their order, DECODED, and the span
#     between them measured by the clock against
#     the tune's reckoned length, for the bench
#     cannot hear (Stone 55's standing truth: a
#     proof of singing measures duration, never
#     hearing). The Shield then reckons the
#     conversation: 4 let in, 0 turned away
#     (proofs/stone105-boot1.py).
#   Boot 2: 'hymns' and 'tunes' open their
#     different standings in turn — the feather
#     in the feather window, the host's own tunes
#     window at its own place — each whole, and
#     the host window still sings by press,
#     measured by the clock (proofs/
#     stone105-boot2.py).
#
# On the Stone 104 tree this proof fails at its
# first boot: the word 'hymns' is not known there,
# no feather visits, and the Shield reads 0.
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

echo "--- boot 1 (the feather visits, the pick moves, the host sings inside the bracket) ---"
boot proofs/stone105-boot1.py 1 || exit 1

echo "--- boot 2 (the feather and the host's window side by side, each whole) ---"
boot proofs/stone105-boot2.py 2 || exit 1

echo "PASS"
