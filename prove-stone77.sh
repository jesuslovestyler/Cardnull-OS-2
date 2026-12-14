#!/bin/sh
# Stone 77 proof: the neighbour's greeting. The
# shipped disc is booted at the BIOS door (the face
# of light), three times:
#
#   Boot 1 (the exchange): TWO instances rise,
#     joined by the emulator's socket road in its
#     stream shape — instance B listening on the
#     bench port with the e1000 address
#     52:54:00:12:34:58, instance A connecting with
#     52:54:00:12:34:57, each with its OWN monitor
#     socket. 'attend' is typed on B, then 'greet'
#     on A (proofs/stone77-boot1.py, driven by the
#     two-machine harness proofs/stone77bench.py):
#     A's screen tells the greeting answered with
#     the answer's words, and B's tells the
#     greeting heard with its words and this
#     machine's answer — all DECODED letter by
#     letter.
#   Boot 2 (no neighbour attends): the same pair,
#     but B's keeper never types 'attend' — B's
#     rings are never laid and no ear opens there.
#     'greet' on A tells its honest negative after
#     its bound (proofs/stone77-boot2.py). This
#     shape was chosen over A alone with an
#     unconnected peer: it proves the answer comes
#     from the attending, not the wire's mere
#     population.
#   Boot 3 (no card): the house's usual '-nic
#     none', one instance. 'greet' and 'attend'
#     each answer that no network card stands in
#     this machine (proofs/stone77-boot3.py,
#     through tools/pixels.py).
#
# The bench's SeaBIOS wedges roughly half of boots
# (its screen left in the 720x400 text mode): a
# wedged boot is no verdict, so a scenario that
# meets one leaves by exit 2 and the boot — for
# boots 1 and 2, the PAIR — is relaunched, up to
# five tries. Any other failure stands as a
# failure at once.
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

PORT=10177

launch() {
    # $1 = monitor socket, $2 = network words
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

pair() {
    # $1 = scenario for the pair
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        launch "$WORK/monitor-b.sock" "-device e1000,netdev=n0,mac=52:54:00:12:34:58 -netdev socket,id=n0,listen=127.0.0.1:$PORT"
        sleep 1
        launch "$WORK/monitor-a.sock" "-device e1000,netdev=n0,mac=52:54:00:12:34:57 -netdev socket,id=n0,connect=127.0.0.1:$PORT"
        python3 "$1" "$WORK/monitor-a.sock" "$WORK/monitor-b.sock" \
            "$WORK/dump-a.ppm" "$WORK/dump-b.ppm"
        RC=$?
        stop_all
        if [ "$RC" -ne 2 ]; then
            return $RC
        fi
        echo "--- wedged boot (SeaBIOS); relaunching the pair (try $try of 5) ---"
    done
    echo "FAIL: every boot wedged"
    return 1
}

single() {
    # $1 = scenario, $2 = network words
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        launch "$WORK/monitor-3.sock" "$2"
        python3 tools/pixels.py "$1" "$WORK/monitor-3.sock" "$WORK/dump-3.ppm"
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

echo "--- boot 1 (two machines on one wire: attend, then greet) ---"
pair proofs/stone77-boot1.py || exit 1

echo "--- boot 2 (the neighbour present but never attending) ---"
pair proofs/stone77-boot2.py || exit 1

echo "--- boot 3 (no card fitted) ---"
single proofs/stone77-boot3.py "-nic none" || exit 1

echo "PASS"
