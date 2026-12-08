# Boot 2 of Stone 74's proof: THE DAMAGED SIGNATURE.
# A variant of the shipped welcome feather whose
# signature line has one hex letter replaced by a
# letter no hex can hold (the making is in
# prove-stone74.sh) — its checksum, its seal, and
# its program bytes all untouched and all reckoning
# true. The door counts the signature line a needed
# line of the card, of exactly one hundred
# twenty-eight hex letters; a card whose signature
# is not of that shape is a damaged card, and the
# feather is turned away as not whole, before the
# seal is ever reckoned. No feather panel stands in
# the pixels, and the Shield's reckoning moves to
# one turned away, none let in. (The refusal's own
# plain words are the damaged card's standing words
# — "not whole" — proved at the door since long
# before this stone; what this boot proves is that
# a broken signature line now draws them.)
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


SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn")

typewrite("feather")
enter()
# The feather window comes forward, but no visit
# stands in it: the door found the card damaged —
# its signature line not of the signature's shape —
# and turned the feather away as not whole.
d = waitdump(lambda d: d is not None
             and decode(d, 26, 6, "Feather", WHITE) == "Feather"
             and decode(d, 28, 7, "No feather has visited yet.", GRAY)
             == "No feather has visited yet.", 25)
expect(d is not None, "the broken-signature feather never visited: the window still says so")
if d:
    expect(count(d, GREEN) < 1000,
           "no feather panel stands in the pixels")

typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield"
             and decode(d, SY + 12, SX + 2, "Feathers turned away: 1", BLACK)
             == "Feathers turned away: 1", 25)
expect(d is not None, "the Shield window's reckoning shows the broken-signature feather turned away")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 0", BLACK)
    expect(said == "Feathers let in since this rising: 0",
           f"and none let in (read: {said!r})")

done()
