#!/bin/sh
# Stone 53 proof: the First Day. The shipped disc
# is booted at the BIOS door (the face of light)
# twice, the bench's clock pinned to a known
# morning (Tuesday, November 24, 2026):
#
#   Boot 1 (no disk): the word 'help' opens the
#     help window on its first page — "Your first
#     day" — and all fourteen pages of the grown help
#     words are decoded line by line against the
#     words read out of src/helpwords.nifla itself:
#     the whole desktop taught in plain words, the
#     fourteen windows, every typed word, moving
#     and resting, and the second screen. The down
#     arrow turns the pages, the foot names each
#     one, a press on First page on the last page
#     returns to the first, the up arrow there
#     turns nothing, and Escape closes the window
#     (proofs/stone53-boot1.py).
#   Boot 2 (no disk): the completeness walk — the
#     bar's menu opens and all fifteen choices are
#     decoded in their order, and then every window
#     the First Day pages name is opened by its
#     typed word, one at a time, and found standing
#     — by its title at its own place, by its chip
#     on the bar, or by the visiting feather's own
#     invitation inside it — and put away with
#     Escape before the next word
#     (proofs/stone53-boot2.py).
#
# Prints PASS or FAIL.

set -u
cd "$(dirname "$0")"

WORK="$HOME/workspace/os2-scratch/stone53-work"
rm -rf "$WORK"
mkdir -p "$WORK"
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
    SCEN="$1"
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    if [ -n "${QEMU:-}" ]; then
        # shellcheck disable=SC2086
        $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            -boot order=d -display none -m 4096 -nic none \
            -rtc base=2026-11-24T12:00:00 \
            -monitor "unix:$SOCK,server,nowait" &
        QEMU_PID=$!
    elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
        "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
            --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
            "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
            -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            -boot order=d -display none -m 4096 -nic none \
            -rtc base=2026-11-24T12:00:00 \
            -monitor "unix:$SOCK,server,nowait" \
            -L "$HOME/qemu10-root/usr/share/qemu" \
            -L "$HOME/qemu10-root/usr/share/seabios" \
            >/dev/null 2>&1 &
        QEMU_PID=$!
    else
        echo "FAIL: no QEMU found (looked for ~/qemu10-root; set QEMU to a qemu-system-x86_64 command)" >&2
        exit 1
    fi
    python3 tools/pixels.py "$SCEN" "$SOCK" "$DUMP"
    RC=$?
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    QEMU_PID=""
    sleep 1
    return $RC
}

echo "--- boot 1 (the First Day: all fourteen pages of the grown help words, decoded whole) ---"
boot proofs/stone53-boot1.py one || exit 1

echo "--- boot 2 (the completeness walk: the menu's fifteen choices, every window by its word) ---"
boot proofs/stone53-boot2.py two || exit 1

echo "PASS"
