# Boot 3 of Stone 74's proof: THE SWAPPED SIGNATURE —
# the stone's limit, proved as plainly as its
# strength. A variant of the shipped welcome feather
# whose signature line carries the PAINT feather's
# signature (the making is in prove-stone74.sh): a
# true signature by the maker's own hand, of exactly
# the signature's shape — but made over the paint
# feather's bytes, not this one's. The signature
# does not belong to this feather, and anyone
# reckoning it against the public key finds it
# false for these bytes (the proof's gate reckons
# exactly that, on the ground).
#
# The door does not reckon signatures yet — that
# reckoning is the next stone on this road — so
# this feather is let in on its seal, which reckons
# true, and its visit stands. This boot asserts
# exactly that, so the limit stands proved and
# named, not hidden: until the verification stone
# lands, a signature in a card is the maker's true
# signature for a reader to reckon, and the seal
# remains the door's guard.
#
# A wedged SeaBIOS boot leaves by exit 2, as in
# boot 1.

import re
import sys

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 170, 0)
GRAY = (170, 170, 170)

_vals = {}
for _m in re.finditer(r"block\[(\d+)\] = (\d+)",
                      open("src/font.nifla").read()):
    _vals[int(_m.group(1))] = int(_m.group(2))
GLYPHS = {}
for _code in range(32, 127):
    GLYPHS[_code] = tuple(_vals.get((_code - 32) * 8 + _r, 0)
                          for _r in range(8))


def cell_bitmap(d, cx, cy, ink):
    rows = []
    for r in range(8):
        v = 0
        for c in range(8):
            if pixel(d, cx + 2 * c + 1, cy + 2 * r + 1) == ink:
                v |= 1 << (7 - c)
        rows.append(v)
    return tuple(rows)


def decode(d, prow, pcol, text, ink):
    if d[0] < (pcol + len(text)) * 16 or d[1] < (prow + 1) * 16:
        return ""
    out = []
    for i in range(len(text)):
        bm = cell_bitmap(d, (pcol + i) * 16, prow * 16, ink)
        if all(v == 0 for v in bm):
            out.append(" ")
            continue
        best, bestd = None, 999
        for code, g in GLYPHS.items():
            dist = sum(bin(a ^ b).count("1") for a, b in zip(bm, g))
            if dist < bestd:
                bestd, best = dist, code
        out.append(chr(best) if bestd <= 2 else "?")
    return "".join(out)


def desktop():
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and count(d, BLUE) > 5000, 40)
    if d is None:
        d = dump()
        if d is not None and d[0] == 720:
            print("WEDGED: SeaBIOS left the boot in its text mode")
            sys.exit(2)
    return d


GX, GY = 5, 26
SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn")

typewrite("feather")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000, 25)
expect(d is not None, "the swapped-signature feather visited: the door does not reckon signatures yet")
if d:
    said = decode(d, GY + 4, GX + 3,
                  "Hello. I am a small program, here as a feather.", WHITE)
    expect(said == "Hello. I am a small program, here as a feather.",
           f"the welcome feather's own line reads whole (read: {said!r})")
sendkey("esc")
time.sleep(0.8)

typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield"
             and decode(d, SY + 11, SX + 2,
                        "Feathers let in since this rising: 1", BLACK)
             == "Feathers let in since this rising: 1", 25)
expect(d is not None, "the Shield window's reckoning shows the visit let in on its seal")
if d:
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
