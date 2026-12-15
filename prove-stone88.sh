#!/bin/sh
# Stone 88 proof: the USB road walks every UHCI.
#
# Tyler's sixth word from his UTM witness: with
# UTM's USB keyboard enabled, the word 'usb'
# answered "No USB keyboard is plugged in." The
# bench found two truths under it. First, a fault
# that was Cardnull's: the UHCI road (usbkey.nifla)
# raised only the FIRST UHCI controller on the bus
# and scanned only its two root ports — a keyboard
# standing on a second or third controller (the
# three companions of an EHCI stack among them)
# was never seen. The road now walks every UHCI
# until a keyboard stands ready. Second, a
# presentation Cardnull cannot honestly see: in
# the UTM USB 2.0 wiring the emulator's keyboard
# stands on the EHCI itself at high speed
# (480 Mb/s), and Cardnull speaks no EHCI — the
# 'usb' answer is the plain truth for that wiring,
# and boot 3 below keeps the emulator's own ledger
# as the evidence. (UTM's USB 3.0 wiring, the
# qemu-xhci road, was already seen whole: Stone
# 32's road finds it, on the bench's q35 shape as
# on the standard one.)
#
# Four boots of the shipped disc:
#   1. two PIIX3 UHCI controllers, the keyboard on
#      the second — the word typed over the USB
#      road itself must be answered ready. (Before
#      the stone, the keys never landed at all.)
#   2. two standalone ICH9 UHCI controllers, the
#      keyboard on the second — the same.
#   3. the EHCI companion stack (q35): the
#      emulator's ledger shows the keyboard at
#      480 Mb/s on the EHCI. Passes before and
#      after; it is evidence, not a discriminator.
#   4. no USB at all (-nic none): 'usb' over PS/2
#      keeps its old answer.
#
# A wedged boot (SeaBIOS) is no verdict: the
# scenario leaves by exit 2 and the boot is
# relaunched, up to five tries.
#
# Prints PASS or FAIL.

set -u
cd "$(dirname "$0")"

WORK=$(mktemp -d)
PIDS=""
cleanup() {
    # shellcheck disable=SC2086
    [ -n "$PIDS" ] && kill $PIDS 2>/dev/null
    rm -rf "$WORK"
}
trap cleanup EXIT

echo "--- building the shipped disc ---"
./build-iso.sh >/dev/null || { echo "FAIL: build-iso.sh failed"; exit 1; }

launch() {
    # $1 = monitor socket, $2 = extra words
    if [ -n "${QEMU:-}" ]; then
        # shellcheck disable=SC2086
        $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            -boot order=d -display none -m 4096 $2 \
            -rtc base=2026-11-15T00:00:00 \
            -monitor "unix:$1,server,nowait" &
    elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
        # shellcheck disable=SC2086
        "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
            --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
            "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
            -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            -boot order=d -display none -m 4096 $2 \
            -rtc base=2026-11-15T00:00:00 \
            -monitor "unix:$1,server,nowait" \
            -L "$HOME/qemu10-root/usr/share/qemu" \
            -L "$HOME/qemu10-root/usr/share/seabios" \
            >/dev/null 2>&1 &
    else
        echo "FAIL: no QEMU found (looked for ~/qemu10-root; set QEMU to a qemu-system-x86_64 command)" >&2
        exit 1
    fi
    PIDS="$PIDS $!"
}

stop_all() {
    # shellcheck disable=SC2086
    [ -n "$PIDS" ] && kill $PIDS 2>/dev/null
    PIDS=""
    sleep 1
}

boot() {
    # $1 = mode, $2 = extra words
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        launch "$WORK/monitor.sock" "$2"
        python3 proofs/stone88-boot1.py "$WORK/monitor.sock" \
            "$WORK/dump.ppm" "$1"
        RC=$?
        stop_all
        if [ "$RC" -ne 2 ]; then
            return $RC
        fi
        echo "--- wedged boot (SeaBIOS); relaunching (try $try of 5) ---"
    done
    echo "FAIL: every boot wedged"
    return 1
}

FAILED=0
echo "--- boot 1: the keyboard on the second PIIX3 UHCI ---"
boot second "-nic none -device piix3-usb-uhci,id=usb1 -device piix3-usb-uhci,id=usb2 -device usb-kbd,bus=usb2.0" || FAILED=1
echo "--- boot 2: the keyboard on the second ICH9 UHCI ---"
boot second9 "-nic none -machine q35 -device ich9-usb-uhci1,id=u1 -device ich9-usb-uhci2,id=u2 -device usb-kbd,bus=u2.0" || FAILED=1
echo "--- boot 3: the EHCI companion stack (evidence) ---"
boot ehci "-nic none -machine q35 -device ich9-usb-ehci1,id=ehci -device ich9-usb-uhci1,masterbus=ehci.0,firstport=0,multifunction=on -device ich9-usb-uhci2,masterbus=ehci.0,firstport=2,multifunction=on -device ich9-usb-uhci3,masterbus=ehci.0,firstport=4 -device usb-kbd,bus=ehci.0" || FAILED=1
echo "--- boot 4: no USB at all ---"
boot none "-nic none" || FAILED=1

if [ "$FAILED" -eq 0 ]; then
    echo "PASS"
else
    echo "FAIL"
    exit 1
fi
