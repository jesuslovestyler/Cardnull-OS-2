# Stone 99 proof, boot 2: stepping back from today's
# verse, and the sitting-only standing. The bench
# clock and the day's reckoning are boot 1's: today's
# verse is the twelfth, 1 John 5:13 (place 11).
#
# The word 'verse' opens the window on today's verse;
# the left arrow steps to the verse before it —
# Hebrews 11:1, "Verse 11 of 12", reference and foot
# DECODED letter by letter. Escape then closes the
# window, and the word opens it again: today's verse
# stands again, 1 John 5:13, "Verse 12 of 12" —
# the stepping was a sitting-only standing and
# nothing of it was kept, exactly as Stone 29's
# honesty stands.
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


# The verse window's place: boot 1's telling.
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

typewrite("verse")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, VY, VX + 1, "Verse", WHITE) == "Verse"
             and standing("1 John 5:13", "Verse 12 of 12")(d), 25)
check(d, "1 John 5:13", "Verse 12 of 12",
      "the word 'verse' opened the window on today's verse, 1 John 5:13")

# Left: the verse before today's stands.
sendkey("left")
d = waitdump(lambda d: d is not None
             and standing("Hebrews 11:1", "Verse 11 of 12")(d), 15)
check(d, "Hebrews 11:1", "Verse 11 of 12",
      "the left arrow stepped to the verse before today's, Hebrews 11:1")

# Escape closes the window; the word opens it again,
# and today's verse stands again — nothing was kept
# of the stepping. (The terminal window shares the
# verse window's place and stands there when the
# verse closes, as Stone 29's proof tells: the
# closing is read by the verse's own reference going.)
sendkey("esc")
d = waitdump(lambda d: d is not None
             and decode(d, VY + 10, VX + 2, "Hebrews 11:1", BLACK)
             != "Hebrews 11:1", 15)
expect(d is not None, "Escape closed the verse window")

typewrite("verse")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, VY, VX + 1, "Verse", WHITE) == "Verse"
             and standing("1 John 5:13", "Verse 12 of 12")(d), 25)
check(d, "1 John 5:13", "Verse 12 of 12",
      "reopened, the window lands on today's verse again — the stepping kept nothing")

done()
