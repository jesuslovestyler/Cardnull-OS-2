# Boot 1 of Stone 104's proof: no disk stands in
# the machine, so no picture stands kept anywhere.
# The word 'pictures' opens the pictures feather's
# own window — the fifteenth window, standing
# where the calculator window stands — and asks
# for the feather's opening visit; the host
# answers with the no-picture visit, and the
# feather paints the plain telling in its own
# cells. The window's close mark closes it, and
# the Shield reckons the opening's whole
# conversation: two visits let in, none turned
# away.
#
# A boot the bench's SeaBIOS wedged (720x400) is
# no verdict: this scenario leaves by exit 2 and
# the proof relaunches it.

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


CUR = [506, 378]


def move_to(x, y):
    mousemove(x - CUR[0], y - CUR[1])
    CUR[0], CUR[1] = x, y


def click(x, y):
    move_to(x, y)
    mousebutton(1)
    time.sleep(0.4)
    mousebutton(0)
    time.sleep(0.4)


# The pictures window's place: centered like its
# sisters at the layout's row 17, clamped whole —
# left 5, top 32 on this grid; its title at
# (32, 6), the feather's name line two rows into
# the window at (34, 8), the telling under it.
GX, GY = 5, 32
# The Shield window's place, as Stone 42 keeps it.
SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn")

# The pictures feather, by its word.
typewrite("pictures")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY, GX + 1, "Pictures", WHITE) == "Pictures", 25)
expect(d is not None, "the word 'pictures' opened the pictures window")
if d:
    said = decode(d, GY + 2, GX + 3, "I am the pictures feather.", WHITE)
    expect(said == "I am the pictures feather.",
           f"the feather's own name stands in its window (read: {said!r})")
    said = decode(d, GY + 3, GX + 3, "No picture stands kept yet.", WHITE)
    expect(said == "No picture stands kept yet.",
           f"the plain telling stands where the picture would (read: {said!r})")
    said = decode(d, GY + 4, GX + 3,
                  "Paint one in the paint window and keep it,", WHITE)
    expect(said == "Paint one in the paint window and keep it,",
           f"the telling's second line stands whole (read: {said!r})")

# The window's close mark closes it: the mark
# stands at the title bar's right end, two cells
# in from the window's right edge (left 5, wide
# 54: the mark's cell is column 57, row 32).
click(57 * 16 + 8, 32 * 16 + 8)
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 3,
                        "I am the pictures feather.", WHITE)
             != "I am the pictures feather.", 25)
expect(d is not None, "the close mark closed the pictures window")

# The Shield's reckoning: the opening's two
# visits let in, none turned away.
typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield", 25)
expect(d is not None, "the word 'shield' opened the Shield window")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 2", BLACK)
    expect(said == "Feathers let in since this rising: 2",
           f"the reckoning shows the opening's two visits let in (read: {said!r})")
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
