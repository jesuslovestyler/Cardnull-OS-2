#!/bin/sh
# Stone 100 proof: the Help words catch up. The
# shipped disc is booted at the BIOS door (the
# face of light), twice, with no disk fitted:
#
#   Boot 1: the word 'help' opens the window; the
#     pages are turned page by page — the down
#     arrow and presses on the foot's More word —
#     and every NEW page is DECODED letter by
#     letter against the system's own letter
#     shapes (proofs/stone100-boot1.py, through
#     tools/pixels.py) and compared against the
#     kept help words in src/helpwords.nifla, the
#     foot's standing decoded on every page with
#     the true new count, "Page N of 14". On the
#     Chirpy pages the lines that teach Enter to
#     fetch, Space to read on, and B to step back
#     are named and decoded on their own.
#   Boot 2: the word opens the window and the
#     first page is decoded against its words as
#     they stood before this stone, written down
#     in the scenario itself — word for word as
#     before — under the new count at its foot;
#     the down arrow turns to the very last page,
#     whose foot is decoded standing at the book's
#     end: "Page 14 of 14", the turning word there
#     offering First page (proofs/stone100-boot2.py).
#     (Mended at Stone 106: the book stands at
#     sixteen pages now; the scenarios reckon the
#     count from the library, as this stone's own
#     mend of Stones 31 and 53 taught.)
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

echo "--- boot 1 (no disk: the new pages, decoded whole, the foot at the new count) ---"
boot proofs/stone100-boot1.py 1 || exit 1

echo "--- boot 2 (no disk: the first page as it stood before, and the book's new end) ---"
boot proofs/stone100-boot2.py 2 || exit 1

echo "PASS"
