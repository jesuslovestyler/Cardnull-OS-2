#!/bin/sh
# Stone 81 proof: the stage stops at the wall.
# The shipped disc is booted at the BIOS door
# (the face of light) with NO input at all, on
# the two machine shapes the bench has:
#
#   Boot 1 (q35): the shape that died. Before
#     this stone the doorman staged the system
#     file entire — 699,112 bytes from 0x20000,
#     a span running to 0xCAAA8, through the
#     firmware's picture ground at 0xA0000 and
#     over its shadowed picture code at 0xC0000
#     on this shape's laying. The picture asking
#     walked into the overwritten code and never
#     returned; the screen stood at 720x400
#     filled with the file's own string table.
#     The doorman now stages only the loadable
#     span its copy loop carries home, reckoned
#     from the file's own program headers, and
#     the desktop must rise with empty hands
#     (proofs/stone81-boot1.py).
#   Boot 2 (the ordinary shape): the same boot
#     on the bench's ordinary machine, which
#     rose even under the fault — the ordinary
#     road must stand unharmed.
#
# The build itself carries the stone's other
# half: build-iso.sh now holds the staged span,
# sector-rounded as the staging rounds it, below
# 0xA0000, and refuses a build whose segment
# outgrows the room — so this proof's build step
# is itself a check.
#
# The bench's SeaBIOS wedges roughly half of
# boots (its screen left in the 720x400 text
# mode): a wedged boot is no verdict, so a
# scenario that meets one leaves by exit 2 and
# the boot is relaunched, up to five tries. The
# spray screen also stands at 720x400 but dense
# with colored letters; the scenario tells the
# two apart and FAILS on the spray, as it should.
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
    # $1 = machine shape, $2 = boot tag
    try=0
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        SOCK="$WORK/monitor-$2.sock"
        DUMP="$WORK/dump-$2.ppm"
        if [ -n "${QEMU:-}" ]; then
            # shellcheck disable=SC2086
            $QEMU -machine "$1" \
                -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 -nic none \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -machine "$1" \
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
        python3 tools/pixels.py proofs/stone81-boot1.py "$SOCK" "$DUMP"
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

echo "--- boot 1 (the disc at the BIOS door on q35, no input) ---"
boot q35 1 || exit 1

echo "--- boot 2 (the disc at the BIOS door, ordinary shape, no input) ---"
boot pc 2 || exit 1

echo "PASS"
