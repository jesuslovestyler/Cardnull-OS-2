# Stone 99 proof, boot 1: stepping through the verses,
# forward. The bench clock stands pinned at
# 2026-11-15T00:00:00 on the world's standard time
# (prove-stone99.sh), and the disc's choice is Eastern,
# so the date the desktop shows is November 14, 2026 —
# a count of 20,771 days since New Year's Day 1970,
# and 20,771 taken around the kept set of twelve
# verses (verseday in src/verses.nifla) stands at the
# twelfth verse: 1 John 5:13 (place 11 in the set).
#
# The word 'verse' opens the window on that verse —
# its reference and its foot, "Verse 12 of 12",
# DECODED letter by letter against the system's own
# letter shapes. The right arrow steps to the verse
# after it, wrapping at the set's end: Genesis 1:1,
# "Verse 1 of 12". The right arrow again: Psalm 23:1,
# "Verse 2 of 12". The left arrow steps back: Genesis
# 1:1 stands again, reference and foot decoded.
#
# A boot the bench's SeaBIOS wedged (its screen still
# the 720x400 text mode) is no verdict: exit 2, and
# prove-stone99.sh relaunches the boot, up to five
# tries. Any other failure is a failure.

import re
import sys

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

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


# The verse window's place on this face (1024x768,
# sixty-four cells across): left cell 5, top row 32,
# fifty-four wide, twelve high; its reference at its
# top + 10 and its foot — "Verse N of 12" — at its
# top + 11, both two cells in from its left.
VX, VY = 5, 32


def standing(ref, foot):
    def fn(d):
        return (decode(d, VY + 10, VX + 2, ref, BLACK) == ref
                and decode(d, VY + 11, VX + 2, foot, BLACK) == foot)
    return fn


def check(d, ref, foot, why):
    expect(d is not None, why)
    if d:
        said = decode(d, VY + 10, VX + 2, ref, BLACK)
        expect(said == ref,
               f"the standing verse's reference reads {ref!r} (read: {said!r})")
        said = decode(d, VY + 11, VX + 2, foot, BLACK)
        expect(said == foot,
               f"the window's foot reads {foot!r} (read: {said!r})")


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn")

# Opening lands on today's verse, exactly as Stone 29
# left it: the twelfth verse for the bench's date.
typewrite("verse")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, VY, VX + 1, "Verse", WHITE) == "Verse"
             and standing("1 John 5:13", "Verse 12 of 12")(d), 25)
check(d, "1 John 5:13", "Verse 12 of 12",
      "the word 'verse' opened the window on today's verse, 1 John 5:13")

# Right: the verse after the twelfth is the first.
sendkey("right")
d = waitdump(lambda d: d is not None
             and standing("Genesis 1:1", "Verse 1 of 12")(d), 15)
check(d, "Genesis 1:1", "Verse 1 of 12",
      "the right arrow stepped past the set's end to the first verse, Genesis 1:1")

# Right again: the second verse.
sendkey("right")
d = waitdump(lambda d: d is not None
             and standing("Psalm 23:1", "Verse 2 of 12")(d), 15)
check(d, "Psalm 23:1", "Verse 2 of 12",
      "the right arrow stepped to the next verse, Psalm 23:1")

# Left: the verse before stands again.
sendkey("left")
d = waitdump(lambda d: d is not None
             and standing("Genesis 1:1", "Verse 1 of 12")(d), 15)
check(d, "Genesis 1:1", "Verse 1 of 12",
      "the left arrow stepped back to the previous verse, Genesis 1:1")

done()
