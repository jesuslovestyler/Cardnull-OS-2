#!/bin/sh
# Stone 74 proof: the maker's true signature. Every
# feather's card now carries a signature: line — an
# Ed25519 signature (RFC 8032) by the maker's private
# key over the maker line's value and the program
# bytes, made at build time by tools/sign-feather.py.
# The private key never stands in this repository;
# the public key stands in tools/maker-public-key.txt
# and in the feather door's source.
#
#   GATE (before any disc boot): the Ed25519 reckoning
#     itself is proved against RFC 8032's first test
#     vector (tools/makerkey.py, run as a program) —
#     the vectors are the ground truth, as the FIPS
#     vectors are for the hash. Then, after the
#     shipped disc is built, every built feather's
#     signature is reckoned on the ground against the
#     public key: all four must reckon TRUE over
#     their own bytes, and the paint feather's
#     signature must reckon FALSE over the welcome
#     feather's bytes — the exact reckoning boot 3's
#     swapped feather turns on.
#   Boot 1: the shipped disc; all four feathers are
#     visited and each visit stands; the Shield's
#     reckoning shows four let in, none turned away
#     (proofs/stone74-boot1.py).
#   Boot 2: THE DAMAGED SIGNATURE — a welcome feather
#     whose signature line has one hex letter replaced
#     by a letter no hex can hold, its checksum, seal
#     and program untouched. The door counts the
#     signature line a needed line of the card, of
#     exactly its shape; the card is damaged, and the
#     feather is turned away as not whole
#     (proofs/stone74-boot2.py).
#   Boot 3: THE SWAPPED SIGNATURE — the stone's limit
#     in its own day, proved as plainly as its
#     strength: a welcome feather carrying the paint
#     feather's signature. As this proof first stood,
#     the door did not reckon signatures yet, so the
#     visit stood on the seal and the Shield showed
#     one let in. SUPERSEDED BY STONE 75: the door
#     now reckons the signature itself, and
#     proofs/stone74-boot3.py is re-aimed to expect
#     the refusal — no visit stands, the signature's
#     own plain words are spoken, and the Shield
#     shows one turned away. The record of the limit
#     stands in Stone 74's README section; this boot
#     now proves the limit closed.
#
# The bench's SeaBIOS wedges roughly half of disc
# boots (720x400 = wedged): a wedged boot is no
# verdict, the scenario leaves by exit 2, and the
# boot is relaunched, up to five tries.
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

echo "--- gate: Ed25519 against RFC 8032's first test vector ---"
python3 tools/makerkey.py || { echo "FAIL: Ed25519 does not agree with the RFC vector — the stone does not ship in this shape"; exit 1; }

echo "--- building the shipped disc ---"
./build-iso.sh >/dev/null || { echo "FAIL: build-iso.sh failed"; exit 1; }

echo "--- gate: the built feathers' signatures reckoned against the public key ---"
python3 - <<'PYEOF' || { echo "FAIL: a built feather's signature does not reckon as the gate requires"; exit 1; }
import sys
sys.path.insert(0, "tools")
import makerkey

pub = bytes.fromhex(open("tools/maker-public-key.txt").read().strip())

def card(path):
    data = open(path, "rb").read()
    blank = data.index(b"\n\n")
    lines = data[:blank].split(b"\n")
    vals = {}
    for ln in lines:
        if b": " in ln:
            k, v = ln.split(b": ", 1)
            vals[k] = v
    return vals[b"maker"], data[blank + 2:], vals[b"signature"]

sigs = {}
for name in ("welcome", "paint", "calculator", "face"):
    maker, program, sighex = card(f"build/{name}.feather")
    sig = bytes.fromhex(sighex.decode())
    assert makerkey.verify(pub, maker + program, sig), \
        f"{name}: its signature does not reckon true over its own bytes"
    sigs[name] = (maker, program, sig)
    print(f"ok: the {name} feather's signature reckons true over its own bytes")

maker, program, _ = sigs["welcome"]
_, _, paintsig = sigs["paint"]
assert not makerkey.verify(pub, maker + program, paintsig), \
    "the paint feather's signature reckoned true over the welcome feather's bytes"
print("ok: the paint feather's signature reckons false over the welcome feather's bytes")
PYEOF

boot() {
    # $1 = scenario, $2 = socket tag, $3 = the disc image
    SOCK="$WORK/monitor-$2.sock"
    DUMP="$WORK/dump-$2.ppm"
    try=0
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

echo "--- boot 1 (sound signatures: all four feathers visit) ---"
boot proofs/stone74-boot1.py 1 dist/cardnull-os-2.iso || exit 1

echo "--- building the damaged-signature disc (one signature letter no hex can hold) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: damaged-signature build failed"; exit 1; }
import sys
work = sys.argv[1]
feather = bytearray(open("build/welcome.feather", "rb").read())
at = feather.index(b"signature: ") + len(b"signature: ")
feather[at] = ord("x")
open(work + "/feather-brokensig.feather", "wb").write(feather)
print("Damaged signature: one hex letter of the signature line replaced by 'x'.")
PYEOF
ISO_OUT="$WORK/cardnull-brokensig.iso" FEATHER_FILE="$WORK/feather-brokensig.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 2 (the damaged signature, turned away as not whole) ---"
boot proofs/stone74-boot2.py 2 "$WORK/cardnull-brokensig.iso" || exit 1

echo "--- building the swapped-signature disc (the paint feather's signature on the welcome feather) ---"
python3 - "$WORK" <<'PYEOF' || { echo "FAIL: swapped-signature build failed"; exit 1; }
import sys
work = sys.argv[1]
welcome = bytearray(open("build/welcome.feather", "rb").read())
paint = open("build/paint.feather", "rb").read()
def sigof(data):
    at = data.index(b"signature: ") + len(b"signature: ")
    return bytes(data[at:at + 128])
at = welcome.index(b"signature: ") + len(b"signature: ")
welcome[at:at + 128] = sigof(paint)
open(work + "/feather-swappedsig.feather", "wb").write(welcome)
print("Swapped signature: the welcome feather now carries the paint feather's signature.")
PYEOF
ISO_OUT="$WORK/cardnull-swappedsig.iso" FEATHER_FILE="$WORK/feather-swappedsig.feather" ./build-iso.sh >/dev/null || { echo "FAIL: variant build failed"; exit 1; }

echo "--- boot 3 (the swapped signature: refused since Stone 75 — the stone's named limit, closed) ---"
boot proofs/stone74-boot3.py 3 "$WORK/cardnull-swappedsig.iso" || exit 1

echo "PASS"
