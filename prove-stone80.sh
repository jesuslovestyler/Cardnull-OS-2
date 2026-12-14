#!/bin/sh
# Stone 80 proof: the feather's errand. The
# shipped disc is booted at the BIOS door (the
# face of light), three times:
#
#   Boot 1 (the errand answered): TWO instances
#     rise, joined by the emulator's socket road
#     in its stream shape — instance B listening
#     on the bench port with the e1000 address
#     52:54:00:12:34:58, instance A connecting
#     with 52:54:00:12:34:57, each with its OWN
#     monitor socket. 'attend' is typed on B; on
#     A, 'face' opens the face feather and Enter
#     — the errand key, the feather's own key
#     while its face stands forward — asks the
#     asking visit (proofs/stone80-boot1.py,
#     driven by the two-machine harness
#     proofs/stone77bench.py): A's feather window
#     must show the question pair and the
#     neighbour's answer, B's terminal must tell
#     the question kind's two attend tellings,
#     and a letter pressed afterwards is answered
#     with the count at 1 — the errand visits
#     never touched the count.
#   Boot 2 (no neighbour answers): the same pair,
#     but B's keeper never types 'attend' — B's
#     rings are never laid and no ear opens there.
#     A's errand watch ends empty and its window
#     tells "No neighbour answered."
#     (proofs/stone80-boot2.py). This shape was
#     chosen over A alone with an unconnected
#     peer, as Stone 77's boot 2 was: it proves
#     the answer comes from the attending, not
#     the wire's mere population.
#   Boot 3 (no card): one instance with '-nic
#     none'. The errand key is pressed in the face
#     feather and the window tells, in the
#     system's own no-card words, that no network
#     card stands in this machine and the
#     question could not be asked
#     (proofs/stone80-boot3.py, through the same
#     harness, one machine of it).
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

PORT=10180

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
        python3 "$1" "$WORK/monitor-3.sock" "$WORK/dump-3.ppm"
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

echo "--- boot 1 (two machines on one wire: attend, then the errand) ---"
pair proofs/stone80-boot1.py || exit 1

echo "--- boot 2 (the neighbour present but never attending) ---"
pair proofs/stone80-boot2.py || exit 1

echo "--- boot 3 (no card fitted) ---"
single proofs/stone80-boot3.py "-nic none" || exit 1

echo "PASS"
