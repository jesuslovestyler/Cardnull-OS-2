#!/bin/sh
# Stone 89 proof: the far shelf asked by number.
# The shipped disc is booted at the BIOS door
# (the face of light), twice:
#
#   Boot 1 (the far shelf answers): ONE instance
#     rises, joined by the emulator's socket road
#     in its stream shape to a bench program that
#     is not this system (proofs/stone89-server.py,
#     in its serving way): a page server standing
#     at the road's near-end number, 10.0.2.2. The
#     keeper opens Chirpy, types 'river' — a page
#     on no neighbour's shelf — and presses the
#     fetch key. The neighbour's watch ends empty;
#     the far shelf is then asked by number, and
#     its page stands in the feather window
#     (proofs/stone89-boot1.py). The server's own
#     log is reckoned at the end: it must tell the
#     broadcast ask heard and NOT answered, the
#     address-asking answered, the addressed ask
#     answered with the page — so the page is
#     proven to have come by the addressed road,
#     and no other.
#   Boot 2 (the far shelf silent): the same pair,
#     but the bench program hears everything and
#     answers nothing. Both watches end empty and
#     the window tells the empty watch in the
#     system's own words (proofs/stone89-boot2.py).
#
# The bench's SeaBIOS wedges roughly half of
# boots (its screen left in the 720x400 text
# mode): a wedged boot is no verdict, so a
# scenario that meets one leaves by exit 2 and
# the boot is relaunched, up to five tries. Any
# other failure stands as a failure at once.
#
# As Stone 85's proof learned: the risen machine
# does not hear keys struck in its first
# seconds, so every scenario knocks first with
# the benign word 'time' until the machine
# answers it.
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

PORT=10189

launch() {
    # $1 = monitor socket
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
    # $1 = scenario, $2 = server way (serve|silent), $3 = server log
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        launch "$WORK/monitor.sock"
        python3 proofs/stone89-server.py "$PORT" "$2" "$3" &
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

echo "--- boot 1 (the far shelf answers by number) ---"
boot proofs/stone89-boot1.py serve "$WORK/server1.log" || exit 1

echo "--- reckoning the far server's log ---"
grep -q "broadcast-ask-heard name=river (not answered)" "$WORK/server1.log" \
    || { echo "FAIL: the server never heard the broadcast ask"; exit 1; }
grep -q "arp-answered" "$WORK/server1.log" \
    || { echo "FAIL: the server never answered the address-asking"; exit 1; }
grep -q "far-ask name=river" "$WORK/server1.log" \
    || { echo "FAIL: the server never received the addressed ask"; exit 1; }
grep -q "page-sent name=river" "$WORK/server1.log" \
    || { echo "FAIL: the server never sent the page"; exit 1; }
echo "ok: the page rode the addressed road, and no other"

echo "--- boot 2 (the far shelf silent) ---"
boot proofs/stone89-boot2.py silent "$WORK/server2.log" || exit 1

echo "PASS"
