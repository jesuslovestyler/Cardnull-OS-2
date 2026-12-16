#!/bin/sh
# Stone 98 proof: the editor asks before letting go.
# The shipped disc is booted at the BIOS door (the
# face of light), three times, with no disk fitted —
# a sitting's notes are enough for every road here:
#
#   Boot 1 (STAY, then KEEP IT): the editor is opened,
#     a new note "abc" is written, and Escape does NOT
#     close the window — the close asking stands in
#     it, DECODED letter by letter against the system's
#     own letter shapes (proofs/stone98-boot1.py,
#     through tools/pixels.py): "These words are not
#     kept yet.", the draft's own words, and the three
#     choices "Keep it", "Let it go", "Stay", with
#     "Stay" standing picked. A press on "Stay" lifts
#     the asking and the draft "abc" stands whole in
#     the writing line; Escape raises the asking again;
#     a press on "Keep it" closes the window, and the
#     editor's picking list then holds the kept "abc".
#   Boot 2 (LET IT GO): a new note "xyz" is written,
#     Escape raises the asking, and a press on "Let it
#     go" closes the window; the editor's picking then
#     holds no "xyz" — no notes are kept yet.
#   Boot 3 (no unkept words, no asking — and an opened
#     note's changed draft): a fresh note with nothing
#     typed closes at once on Escape, no asking. Then
#     a note kept by the word 'note' is opened in the
#     editor, one letter is appended, and Escape
#     raises the asking; "Let it go" chosen by key
#     (the up arrow, then Enter) closes the window,
#     and the note reopened reads exactly as it was
#     kept. One more letter typed and backspaced away
#     leaves the draft identical to the kept words,
#     and Escape closes the window at once, no asking.
#
# The bench's SeaBIOS wedges roughly half of boots:
# a wedged boot is no verdict, so a scenario that
# meets one leaves by exit 2 and the boot is
# relaunched, up to five tries. Any other failure
# stands as a failure at once.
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
    # $1 = scenario, $2 = socket tag.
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

echo "--- boot 1 (Escape asks; Stay keeps writing; Keep it keeps and closes) ---"
boot proofs/stone98-boot1.py 1 || exit 1

echo "--- boot 2 (Escape asks; Let it go throws the draft away) ---"
boot proofs/stone98-boot2.py 2 || exit 1

echo "--- boot 3 (no unkept words, no asking; an opened note's changed draft asks) ---"
boot proofs/stone98-boot3.py 3 || exit 1

echo "PASS"
