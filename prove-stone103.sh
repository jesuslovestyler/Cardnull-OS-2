#!/bin/sh
# Stone 103 proof: berths for two more feathers.
#
# The BIOS doorman's low stages are full — they run
# contiguously from 0x10000 to the stack's top at
# 0x1F000 — so the two feathers still to come (a
# pictures feather, a tunes feather) are given berths
# on Stone 84's windowed road instead: staged in
# windows of 32 KiB through the system stage at
# 0x20000 and carried by the firmware's block move
# straight into the modules' row, named in the module
# table's eighth and ninth entries at BOTH doors. And
# the EFI doorman's table is laid honest at last: it
# stopped at six entries and never pointed at Chirpy,
# whose bytes it had copied into the row since
# Stone 85 — Chirpy was BIOS-only and no proof had
# caught it, because every Chirpy proof boots the
# BIOS door. Her entry (the seventh) stands now at
# both doors, and the kernel reads the eighth and
# ninth in its first breath. No new feather behavior
# stands in this stone: the berths may stand empty,
# and the shipped disc carries neither file yet.
#
#   The berth law (on the ground, no boot): a variant
#     disc whose pictures berth is filled with a
#     300,000-byte dummy — a row that would run into
#     the desktop picture's home at 0x340000 — must be
#     REFUSED by build-iso.sh's stage law. (On the
#     Stone 102 tree there is no berth law: the same
#     laying builds without a word, and this proof
#     fails here, before any boot.)
#   Boot 1 (BIOS door, the shipped disc): all five
#     feathers visit by their words, exactly as
#     before, and the Shield reckons 5 let in / 0
#     turned away (proofs/stone103-boot1.py) — the
#     laying moved nothing.
#   Boot 2 (BIOS door, a variant disc carrying two
#     inert dummies in the berths — 40,000 bytes in
#     the pictures berth, riding two windows, and
#     9,000 in the tunes berth): the desktop rises
#     whole and the row's first and last sisters
#     visit as on the shipped disc (proofs/
#     stone103-boot2.py) — the berths are real, and
#     their carrying broke nothing before them.
#   Boot 3 (EFI door, the shipped disc): the word
#     'chirpy' brings Chirpy through the EFI door and
#     the Shield reckons her let in (proofs/
#     stone103-boot3.py). On the Stone 102 tree this
#     boot FAILS — the table there never named her —
#     and that failure is this stone's fail-before for
#     the bug it mends.
#
# The bench's SeaBIOS wedges roughly half of BIOS
# boots: a wedged boot is no verdict, so a scenario
# that meets one leaves by exit 2 and the boot is
# relaunched, up to five tries. The EFI boot rides
# the bench's OVMF pair, as prove-efi.sh does.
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

echo "--- laying the berth dummies ---"
python3 - "$WORK" <<'PYEOF'
import sys
work = sys.argv[1]
# Inert bytes: no card at their heads, a plain
# repeating pattern the kernel must step over.
picf = bytes((i * 7 + 66) % 256 for i in range(40000))
tunf = bytes((i * 5 + 66) % 256 for i in range(9000))
big = bytes((i * 3 + 66) % 256 for i in range(300000))
with open(work + "/pictures-dummy.fea", "wb") as f:
    f.write(picf)
with open(work + "/tunes-dummy.fea", "wb") as f:
    f.write(tunf)
with open(work + "/big-dummy.fea", "wb") as f:
    f.write(big)
print("ok: the dummies stand laid (40,000 / 9,000 / 300,000 bytes)")
PYEOF

echo "--- the berth law: a berth filled past the picture's home is refused ---"
if PICTURES_FILE="$WORK/big-dummy.fea" ISO_OUT="$WORK/big.iso" ./build-iso.sh >/dev/null 2>&1; then
    echo "FAIL: a 300,000-byte pictures berth was laid without refusal — the modules' row would meet the desktop picture's home"
    exit 1
fi
echo "ok: the oversized berth was refused by the stage law"

echo "--- laying the variant disc: two inert dummies in the berths ---"
PICTURES_FILE="$WORK/pictures-dummy.fea" TUNES_FILE="$WORK/tunes-dummy.fea" \
    ISO_OUT="$WORK/variant.iso" ./build-iso.sh >/dev/null \
    || { echo "FAIL: the variant disc would not build"; exit 1; }

boot() {
    # $1 = scenario, $2 = socket tag, $3 = the disc image
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    try=0
    RC=1
    while [ "$try" -lt 5 ]; do
        try=$((try + 1))
        if [ -n "${QEMU:-}" ]; then
            # shellcheck disable=SC2086
            $QEMU -drive "file=$3,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
                -boot order=d -display none -m 4096 -nic none \
                -rtc base=2026-11-15T00:00:00 \
                -monitor "unix:$SOCK,server,nowait" &
            QEMU_PID=$!
        elif [ -x "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" ]; then
            "$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2" \
                --library-path "$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu" \
                "$HOME/qemu10-root/usr/bin/qemu-system-x86_64" \
                -drive "file=$3,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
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

echo "--- boot 1 (BIOS door, shipped disc: all five feathers visit, Shield 5 / 0) ---"
boot proofs/stone103-boot1.py 1 dist/cardnull-os-2.iso || exit 1

echo "--- boot 2 (BIOS door, berth-carrying disc: the desktop whole, the row's ends visit) ---"
boot proofs/stone103-boot2.py 2 "$WORK/variant.iso" || exit 1

echo "--- boot 3 (EFI door, shipped disc: Chirpy stands at this door at last) ---"
OVMF_CODE="$HOME/qemu-root/usr/share/OVMF/OVMF_CODE_4M.fd"
OVMF_VARS="$HOME/qemu-root/usr/share/OVMF/OVMF_VARS_4M.fd"
if [ ! -f "$OVMF_CODE" ] || [ ! -f "$OVMF_VARS" ]; then
    echo "FAIL: the bench's OVMF firmware pair is not at $HOME/qemu-root/usr/share/OVMF" >&2
    exit 1
fi
QEMU_BIN="$HOME/qemu10-root/usr/bin/qemu-system-x86_64"
QEMU_LOADER="$HOME/qemu10-root/usr/lib64/ld-linux-x86-64.so.2"
QEMU_LIBPATH="$HOME/qemu10-root/usr/lib/x86_64-linux-gnu:$HOME/qemu10-root/lib/x86_64-linux-gnu"
cp "$OVMF_VARS" "$WORK/vars.fd"
"$QEMU_LOADER" --library-path "$QEMU_LIBPATH" "$QEMU_BIN" \
    -drive "if=pflash,format=raw,readonly=on,file=$OVMF_CODE" \
    -drive "if=pflash,format=raw,file=$WORK/vars.fd" \
    -drive "file=dist/cardnull-os-2.iso,format=raw,if=ide,index=2,media=cdrom,readonly=on" \
    -boot order=d -display none -m 4096 -nic none \
    -monitor "unix:$WORK/mon-efi.sock,server,nowait" \
    -L "$HOME/qemu10-root/usr/share/qemu" -L "$HOME/qemu10-root/usr/share/seabios" \
    >/dev/null 2>&1 &
QEMU_PID=$!
sleep 2
RC=0
python3 tools/pixels.py proofs/stone103-boot3.py "$WORK/mon-efi.sock" "$WORK/dump-efi.ppm" || RC=$?
[ -n "$QEMU_PID" ] && kill "$QEMU_PID" 2>/dev/null
QEMU_PID=""
if [ "$RC" -ne 0 ]; then
    echo "FAIL: boot 3 (the EFI door) failed"
    exit 1
fi

echo "PASS"
