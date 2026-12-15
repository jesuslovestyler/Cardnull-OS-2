#!/bin/sh
# Stone 91 proof: links followed. The shipped
# disc is booted at the BIOS door (the face of
# light), three times, each time joined by the
# stream wire to the far page server (the bench
# program at 10.0.2.2, proofs/stone91-server.py)
# keeping three linked pages — 'river' linking
# to 'mill' and 'ford', 'mill' linking back to
# 'river':
#
#   Boot 1 (a link followed): 'river' stands
#     with its first link painted as a link —
#     "mill[1]" in the link color, in the line's
#     flow — and the digit 1 fetches the mill
#     page into the window (proofs/
#     stone91-boot1.py).
#   Boot 2 (the second link, below the fold):
#     the digit 2, pressed from the page's first
#     window though the [ford] link stands below
#     it, fetches the ford page — the links are
#     numbered by the whole page (proofs/
#     stone91-boot2.py).
#   Boot 3 (the wandering goes both ways): from
#     'mill', its own first link is followed
#     back to 'river' (proofs/stone91-boot3.py).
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
PIDS=""
cleanup() {
    # shellcheck disable=SC2086
    [ -n "$PIDS" ] && kill $PIDS 2>/dev/null
    rm -rf "$WORK"
}
trap cleanup EXIT

echo "--- building the shipped disc ---"
./build-iso.sh >/dev/null || { echo "FAIL: build-iso.sh failed"; exit 1; }

PORT=10191

launch() {
    if [ -n "${QEMU:-}" ]; then
        # shellcheck disable=SC2086
        $QEMU -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            -boot order=d -display none -m 4096 \
            -device e1000,netdev=n0,mac=52:54:00:12:34:57 \
            -netdev "socket,id=n0,listen=127.0.0.1:$PORT" \
            -rtc base=2026-11-15T00:00:00 \
            -monitor "unix:$1,server,nowait" &
    elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
        "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
            --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
            "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
            -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
            -boot order=d -display none -m 4096 \
            -device e1000,netdev=n0,mac=52:54:00:12:34:57 \
            -netdev "socket,id=n0,listen=127.0.0.1:$PORT" \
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
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        launch "$WORK/monitor.sock"
        python3 proofs/stone91-server.py "$PORT" serve "$WORK/server.log" &
        PIDS="$PIDS $!"
        python3 "$1" "$WORK/monitor.sock" "$WORK/dump.ppm"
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

echo "--- boot 1 (a link followed) ---"
boot proofs/stone91-boot1.py || exit 1

echo "--- boot 2 (the second link, below the fold) ---"
boot proofs/stone91-boot2.py || exit 1

echo "--- boot 3 (the wandering goes both ways) ---"
boot proofs/stone91-boot3.py || exit 1

echo "PASS"
