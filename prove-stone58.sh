#!/bin/sh
# prove-stone58.sh — the proof of Stone 58: the
# USB Keyboard Stands.
#
# Stone 51's proof booted the disc from CD with a
# USB keyboard on the xHCI controller, and the
# boots never arrived — read for a long while as
# an ailment of the system or its USB road. This
# stone isolated it, and the fault is not
# Cardnull's: the bench's SeaBIOS, set to boot
# from CD with any USB device on an xHCI
# controller, stills itself after printing its
# 'Booting from DVD/CD...' line, in a polling
# loop in its timer handler, before any boot
# sector runs. The isolation, each step on this
# bench: the controller alone boots; the keyboard
# on the old UHCI controller boots; a USB mouse
# on the xHCI controller wedges the same; the
# competing xHCI driver wedges the same; with no
# disc to boot, the firmware finishes its
# standing and halts in peace; and a hand-built
# disc whose whole program is to print one line
# and halt — no Cardnull code anywhere in it —
# wedges identically. The trigger is exactly the
# firmware, the CD, and the controller together.
#
# The mend is a road, not a code change: the
# same disc's bytes behind a master boot record
# — the stick image, Stone 17's road — boot as a
# USB hard disc with the keyboard still on the
# xHCI controller, and SeaBIOS survives it.
# Cardnull's doorman never ran in the wedged
# boots, so no change to it could have mended
# them; the system's own USB keyboard input was
# proven at Stone 32 by the direct road and is
# not what failed here.
#
# Two boots:
#   boot 1  the CD road, witnessed wedged: the
#           desktop never rises, the frame frozen
#           at the firmware's text measure.
#   boot 2  the stick road: the desktop rises
#           with the USB keyboard attached, the
#           machine answers its word, and the
#           bar's clock advances.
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
./build-stick.sh >/dev/null || { echo "FAIL: build-stick.sh failed"; exit 1; }
IMG="$PWD/dist/cardnull-stick.img"

run_qemu() {
    # $1 = monitor tag; the rest = the road's own args.
    TAG="$1"; shift
    SOCK="$WORK/monitor-$TAG.sock"
    DUMP="$WORK/dump-$TAG.ppm"
    if [ -n "${QEMU:-}" ]; then
        # shellcheck disable=SC2086
        $QEMU "$@" \
            -display none -m 4096 -nic none \
            -rtc base=2026-11-15T00:00:00 \
            -monitor "unix:$SOCK,server,nowait" &
        QEMU_PID=$!
    elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
        "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
            --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
            "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
            "$@" \
            -display none -m 4096 -nic none \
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
}

boot() {
    # $1 = scenario, $2 = tag; the road's args are
    # already running under run_qemu.
    python3 tools/pixels.py "$1" "$SOCK" "$DUMP"
    RC=$?
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    QEMU_PID=""
    sleep 1
    return $RC
}

echo "--- boot 1 (the CD road with the USB keyboard: wedged) ---"
# Stone 83: the wedge is witnessed, not assumed — it
# strikes about half of these boots, so a boot that
# rises is this witness's no-verdict (the scenario
# names it and leaves by exit 2) and the boot is
# relaunched, up to eight tries, the mirror of Stone
# 49's relaunch reckoning. Eight rises in a row
# witness nothing, and the proof says so plainly.
try=0
rc1=2
while [ "$try" -lt 8 ] && [ "$rc1" -eq 2 ]; do
    try=$((try + 1))
    run_qemu 1 \
        -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
        -device qemu-xhci -device usb-kbd \
        -boot order=d
    boot proofs/stone58-boot1.py 1
    rc1=$?
    if [ "$rc1" -eq 2 ] && [ "$try" -lt 8 ]; then
        echo "note: boot 1 rose without the wedge (try $try) — relaunched to witness it"
    fi
done
if [ "$rc1" -eq 2 ]; then
    echo "FAIL: the wedge did not occur in eight tries — nothing witnessed"
    exit 1
fi
[ "$rc1" -eq 0 ] || exit 1

echo "--- boot 2 (the stick road with the USB keyboard: it stands) ---"
run_qemu 2 \
    -drive "file=$IMG,format=raw,if=none,id=usbstick" \
    -device qemu-xhci -device usb-storage,drive=usbstick \
    -device usb-kbd \
    -boot order=c
boot proofs/stone58-boot2.py 2 || exit 1

echo "PASS"
