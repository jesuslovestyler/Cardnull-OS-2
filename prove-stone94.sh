#!/bin/sh
# Stone 94 proof: the house takes back a spinning
# feather. A spinner (proofs/stone94-spinner-feather.nifla
# — the welcome feather's shape, which paints its
# lines and then spins forever in a floor block,
# never giving) is built with the repo's own
# niflac, sealed and signed exactly as build.sh
# seals and signs the shipped feathers, and laid
# on a variant disc in the welcome module's place
# (the prove-stone74.sh precedent: FEATHER_FILE
# and ISO_OUT name the variant).
#
#   Boot 1: the variant disc at the BIOS door.
#     The word 'feather' is typed in the terminal;
#     the spinner paints and spins; the house's
#     watch reckons the visit over its budget of
#     500 knocks and asks, the timer takes the
#     feather back, and the terminal's answer
#     stands whole: "The feather stopped
#     answering, so the house took it back." The
#     spinner's painted lines stand decoded in the
#     feather window, the went-home answer does
#     not stand, and the house stands after — the
#     word 'time' answered, the desktop's face
#     standing (proofs/stone94-boot1.py, through
#     tools/pixels.py).
#
# On a house whose watch never asks — the Stone
# 93 tree, where the watch reckons the span but
# holds no budget — the same disc boots and the
# spinner's visit begins, and nothing ever comes
# back: the answer never stands and this proof
# FAILS on the answer check, its bounded wait
# expiring — the stone's fail-before, recorded
# in the README.
#
# The bench's SeaBIOS wedges roughly half of disc
# boots (720x400 = wedged): a wedged boot is no
# verdict, the scenario leaves by exit 2, and the
# boot is relaunched, up to five tries.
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

NIFLA_REPO="${NIFLA_REPO:-$HOME/workspace/nifla-repo}"
if [ ! -x "$NIFLA_REPO/niflac" ]; then
    (cd "$NIFLA_REPO" && ./build.sh >/dev/null) || { echo "FAIL: the compiler could not be built"; exit 1; }
fi

echo "--- building the spinner feather (sealed and signed as the shipped feathers are) ---"
"$NIFLA_REPO/niflac" --bare --guest --feather proofs/stone94-spinner-feather.nifla -o "$WORK/spinner.feather" >/dev/null || { echo "FAIL: the spinner feather did not build"; exit 1; }
python3 tools/seal-feather.py "$WORK/spinner.feather" >/dev/null || { echo "FAIL: the spinner feather could not be sealed"; exit 1; }
python3 tools/sign-feather.py "$WORK/spinner.feather" >/dev/null || { echo "FAIL: the spinner feather could not be signed"; exit 1; }

echo "--- building the variant disc (the spinner feather in the welcome module's place) ---"
ISO_OUT="$WORK/cardnull-stone94.iso" FEATHER_FILE="$WORK/spinner.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

boot() {
    # $1 = scenario, $2 = the disc image
    SOCK="$WORK/monitor.sock"
    DUMP="$WORK/dump.ppm"
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        if [ -n "${QEMU:-}" ]; then
            # shellcheck disable=SC2086
            $QEMU -drive "file=$2,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 -nic none \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -drive "file=$2,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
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

echo "--- boot 1 (the spinner is taken back; the house stands) ---"
boot proofs/stone94-boot1.py "$WORK/cardnull-stone94.iso" || exit 1

echo "PASS"
