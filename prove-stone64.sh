#!/bin/sh
# Stone 64 proof: a feather with a face. The shipped
# disc is booted at the BIOS door (the face of light),
# the word 'face' is typed, and the face feather must be
# received through the feather door — its card checked
# first, as every feather's is — and must paint its OWN
# face in the feather window it shares with the welcome
# feather: its name and its invitation, decoded letter
# by letter off the painted pixels (proofs/stone64-boot1.py,
# through tools/pixels.py, the featherpaint way).
#
# Then the keys: the host carries each typed letter
# across the desk as another checked visit (gift 2000
# plus the letter's byte), and the feather answers in
# its own painting — the answer line naming the letter,
# the count line growing: 'a' answered with the count
# at 1, then 'b' with the count at 2, which can only
# stand if the feather's keeping in the painted cells
# survived across two separately checked visits. Last,
# Escape closes the window and 'hello' is answered in
# the terminal exactly as always: the diversion is
# fully gated on the face standing forward, and leaves
# no trace when it does not.
#
# The door's honesty (Stone 64's record): there is no
# interrupt service door in this system and this proof
# uses none — every visit travels the feather door as
# it has stood since Stone 5. A feather owns no
# machine — the compiler refuses it the keyboard — so
# the letters travel the contract the door honestly
# carries, and the feather itself reckons what each
# letter means and keeps the count in its cells between
# visits. No static glance stands in for any of it.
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
./build-iso.sh || { echo "FAIL: build-iso.sh failed"; exit 1; }

SOCK="$WORK/monitor.sock"
DUMP="$WORK/dump.ppm"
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
python3 tools/pixels.py proofs/stone64-boot1.py "$SOCK" "$DUMP" || exit 1

echo "PASS"
