#!/bin/sh
# Stone 54 proof: the Drag Healed. The shipped
# disc is booted at the BIOS door (the face of
# light) once, the bench's clock pinned to a
# known morning (Sunday, November 15, 2026):
#
#   Boot 1 (no disk): the files window is opened
#     by its typed word and dragged by its title
#     bar with the harness's own hand — the press
#     itself witnessed standing (where the
#     unmended tree wedged inside the press and
#     never painted again), the title decoded
#     mid-drag and at the drop's exact reckoned
#     place; the help window is then dragged by a
#     fast burst of the harness's unsettled words
#     and found standing, the machine answering
#     after; the files window is brought forward
#     at its dragged place and closed by its
#     close mark — the close that hung on the
#     press road since Stone 51 — and reopened by
#     its word at the place the drag left it
#     (proofs/stone54-boot1.py).
#
# Prints PASS or FAIL.

set -u
cd "$(dirname "$0")"

WORK="$HOME/workspace/os2-scratch/stone54-work"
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
    python3 tools/pixels.py "$SCEN" "$SOCK" "$DUMP"
    RC=$?
    [ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
    QEMU_PID=""
    sleep 1
    return $RC
}

echo "--- boot 1 (the drag healed: slow drag, fast burst, the close at the dragged place) ---"
boot proofs/stone54-boot1.py one || exit 1

echo "PASS"
