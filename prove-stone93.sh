#!/bin/sh
# Stone 93 proof: the door stands in the house.
# A deep feather (proofs/stone93-deep-feather.nifla
# — the welcome feather's shape, whose visit dives
# 450 calls deep on fat frames before it paints)
# is built with the repo's own niflac, sealed and
# signed exactly as build.sh seals and signs the
# shipped feathers, and laid on a variant disc in
# the welcome module's place (the prove-stone74.sh
# precedent: FEATHER_FILE and ISO_OUT name the
# variant).
#
#   Boot 1: the variant disc at the BIOS door.
#     The word 'feather' is typed in the terminal;
#     the deep feather dives and comes back, paints
#     its lines — one carrying the dive's reckoning,
#     450, as composed text — and the terminal's
#     answer stands whole. Then the same visit is
#     run a second time and checked again: the door
#     and its stack reset cleanly between visits,
#     and the house stands after the deep dive
#     (proofs/stone93-boot1.py, through
#     tools/pixels.py).
#
# On a house with no door — the Stone 91 tree
# built with the Stone 72 compiler, whose runtime
# calls a guest on the host's own stack — the same
# disc boots, but the dive eats the host's whole
# 16KB stack and marches through the keepings
# below it, and the machine does not give the
# visit back: this proof FAILS, no painted
# reckoning, no answer — the stone's fail-before,
# recorded in the README.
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

echo "--- building the deep feather (sealed and signed as the shipped feathers are) ---"
"$NIFLA_REPO/niflac" --bare --guest --feather proofs/stone93-deep-feather.nifla -o "$WORK/deep.feather" >/dev/null || { echo "FAIL: the deep feather did not build"; exit 1; }
python3 tools/seal-feather.py "$WORK/deep.feather" >/dev/null || { echo "FAIL: the deep feather could not be sealed"; exit 1; }
python3 tools/sign-feather.py "$WORK/deep.feather" >/dev/null || { echo "FAIL: the deep feather could not be signed"; exit 1; }

echo "--- building the variant disc (the deep feather in the welcome module's place) ---"
ISO_OUT="$WORK/cardnull-stone93.iso" FEATHER_FILE="$WORK/deep.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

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

echo "--- boot 1 (the deep feather dives, twice; the house stands) ---"
boot proofs/stone93-boot1.py "$WORK/cardnull-stone93.iso" || exit 1

echo "PASS"
