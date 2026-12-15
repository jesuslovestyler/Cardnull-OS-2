#!/bin/sh
# Stone 85 proof: the first browser. The shipped
# disc is booted at the BIOS door (the face of
# light), four times:
#
#   Boot 1 (the page fetched): TWO instances rise,
#     joined by the emulator's socket road in its
#     stream shape — instance B listening on the
#     bench port with the e1000 address
#     52:54:00:12:34:58, instance A connecting with
#     52:54:00:12:34:57, each with its OWN monitor
#     socket. 'attend' is typed on B; on A, 'chirpy'
#     opens the Chirpy feather, the keeper types
#     the page's name 'welcome' letter by letter
#     into the feather, and Enter — the fetch key,
#     the feather's own key while its face stands
#     forward — asks the fetch visit
#     (proofs/stone85-boot1.py, driven by the
#     two-machine harness proofs/stone77bench.py):
#     A's feather window must show the fetched
#     page — its name on the heading row and its
#     three lines beneath — and B's terminal must
#     tell the page kind's two attend tellings.
#   Boot 2 (no neighbour answers): the same pair,
#     but B's keeper never types 'attend' — B's
#     rings are never laid and no ear opens there.
#     A's fetch watch ends empty and its window
#     tells "No neighbour answered."
#     (proofs/stone85-boot2.py). This shape was
#     chosen over A alone with an unconnected
#     peer, as Stone 77's boot 2 was: it proves
#     the page comes from the attending, not the
#     wire's mere population.
#   Boot 3 (no card): one instance with '-nic
#     none'. The fetch key is pressed in the
#     Chirpy feather and the window tells, in the
#     system's own no-card words, that no network
#     card stands in this machine
#     (proofs/stone85-boot3.py, through the same
#     harness, one machine of it).
#   Boot 4 (a name the shelf does not hold): the
#     pair again, B attending; A asks for 'zzz'.
#     B answers with the not-held page, and A's
#     window must show it under the asked name
#     (proofs/stone85-boot4.py).
#
# The bench's SeaBIOS wedges roughly half of boots
# (its screen left in the 720x400 text mode): a
# wedged boot is no verdict, so a scenario that
# meets one leaves by exit 2 and the boot — for
# the pair boots, the PAIR — is relaunched, up to
# five tries. Any other failure stands as a
# failure at once.
#
# A second bench truth this stone's first run
# bought: the risen machine does not hear keys
# struck in its first seconds — the first breath
# (the modules lifted, the desktop's picture
# unpacked) outlasts the desktop's first painting,
# and keys struck then are lost whole, proven at
# dump level (a word typed at five seconds never
# landed in fifty; the same word typed later
# answered at once). So every scenario knocks
# first with a benign word — 'time' — until the
# machine answers it, and only then begins: the
# stone43 way, waiting on the thing itself.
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

PORT=10185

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

echo "--- boot 1 (two machines on one wire: attend, then the fetch) ---"
pair proofs/stone85-boot1.py || exit 1

echo "--- boot 2 (the neighbour present but never attending) ---"
pair proofs/stone85-boot2.py || exit 1

echo "--- boot 3 (no card fitted) ---"
single proofs/stone85-boot3.py "-nic none" || exit 1

echo "--- boot 4 (a name the shelf does not hold) ---"
pair proofs/stone85-boot4.py || exit 1

echo "PASS"
