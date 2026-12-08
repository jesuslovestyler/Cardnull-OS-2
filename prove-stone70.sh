#!/bin/sh
# Stone 70 proof: the first packet. The shipped disc
# is booted at the BIOS door (the face of light),
# two times:
#
#   Boot 1 (a card fitted): QEMU carries an e1000 —
#     the emulator's Intel 82540 — on its user
#     network, with the address 52:54:00:12:34:57
#     set by the bench. The word 'net' is typed, and
#     the terminal's answer is DECODED letter by
#     letter (proofs/stone70-boot1.py, through
#     tools/pixels.py): the card named, the address
#     groups reading 52 54 00 12 34 57 as the bench
#     set them, the link told as standing up — and
#     the stone's own lines: the asking made on the
#     wire and answered, and the answerer's address
#     reading 52 54 00 12 35 02, the bench peer that
#     answers for the number asked for.
#   Boot 2 (no card): the house's usual '-nic none'.
#     The desktop rises whole and unbothered, and
#     'net' answers that no network card stands in
#     this machine (proofs/stone70-boot2.py).
#
# The bench's SeaBIOS wedges roughly half of boots
# (its screen left in the 720x400 text mode): a
# wedged boot is no verdict, so a scenario that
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
    # $1 = scenario, $2 = socket tag, $3 = network words
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    NETWORDS="$3"
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        if [ -n "${QEMU:-}" ]; then
            # shellcheck disable=SC2086
            $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 $NETWORDS \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            # shellcheck disable=SC2086
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 $NETWORDS \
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

echo "--- boot 1 (an e1000 fitted, the bench peer answering) ---"
boot proofs/stone70-boot1.py 1 "-device e1000,netdev=n0,mac=52:54:00:12:34:57 -netdev socket,id=n0,listen=127.0.0.1:10099" || exit 1

echo "--- boot 2 (no card fitted) ---"
boot proofs/stone70-boot2.py 2 "-nic none" || exit 1

echo "PASS"
