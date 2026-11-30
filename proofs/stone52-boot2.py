# Stone 52 proof, boot 2: a second adapter fitted
# and a keeping disk whose card an older shape laid
# (its companion byte standing 0, so the verse
# stands). The companion rises on the verse page.
# The bench's mouse draws Stone 48's Red and Blue
# cells in Paint, so a picture stands kept on the
# disk, and the files window lists it. In the
# settings window a press on "The kept picture"
# turns the pick — and the companion turns to the
# picture page at once: the Red cell and the Blue
# cell standing at the companion's own measure
# (each cell twenty-one pixels wide and forty-two
# tall, the canvas from the page's 280 row, eight
# pixels in), an untouched cell on the canvas
# ground, the clock's face still standing in the
# head, and the Psalm at the foot.

import re
import time

BLUE = (0, 0, 170)
RED = (170, 0, 0)
DBLUE = (0, 0, 170)
GRAY = (170, 170, 170)
WHITE = (255, 255, 255)
GLASS = (31, 94, 110)
PALE = (200, 216, 220)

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
    try:
        return _decode(d, prow, pcol, text, ink)
    except IndexError:
        return ""


def _decode(d, prow, pcol, text, ink):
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


def dec2(d, y, sc, text):
    n = len(text)
    x0 = (1024 - n * 8 * sc) // 2
    out = []
    for i in range(n):
        rows = []
        for r in range(8):
            v = 0
            for c in range(8):
                if pixel(d, x0 + (i * 8 + c) * sc + sc // 2,
                         y + r * sc + sc // 2) == PALE:
                    v |= 1 << (7 - c)
            rows.append(v)
        bm = tuple(rows)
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


CUR = [506, 378]


def move_to(x, y):
    while CUR[0] != x or CUR[1] != y:
        dx = max(-61, min(61, x - CUR[0]))
        dy = max(-61, min(61, y - CUR[1]))
        mousemove(dx, dy)
        CUR[0] += dx
        CUR[1] += dy


def click(x, y):
    move_to(x, y)
    mousebutton(1)
    time.sleep(0.4)
    mousebutton(0)
    time.sleep(0.4)


def park():
    move_to(60, 60)


def cell_center(row, col):
    """The paint feather cell (row, col)'s center, as
    Stone 48's proof reckons it."""
    return ((col - 8) * 16 + 8, (row + 24) * 16 + 8)


def cell_pixel(d, row, col):
    x, y = cell_center(row, col)
    return pixel(d, x, y)


# The files window's place (Stone 48's reckoning).
FGX, FGY = 5, 29
# The settings window's place (this stone's).
GX, GY = 5, 27

# The companion picture's cells: canvas cell (block
# row, block col) stands at x = 8 + (col - 2) * 21,
# y = 280 + (row - 4) * 42, twenty-one by forty-two.
# The Red cell was drawn at the feather's (16, 30) —
# block row 6, block col 16; the Blue at (15, 20) —
# block row 5, block col 6; an untouched cell at
# block row 4, block col 2.
REDC = (8 + 14 * 21 + 10, 280 + 2 * 42 + 21)
BLUEC = (8 + 4 * 21 + 10, 280 + 1 * 42 + 21)
PLAINC = (8 + 0 * 21 + 10, 280 + 0 * 42 + 21)


def head2():
    for _ in range(40):
        d2 = dump2("vga2")
        if d2 is not None and d2[0] == 1024 and d2[1] == 768:
            return d2
        time.sleep(0.5)
    return None


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 3000, 90)
expect(d is not None, "the main desktop stands with a second adapter fitted")
if d is None:
    done()

d2 = head2()
expect(d2 is not None, "the second head stands at 1024 by 768")
if d2:
    expect(pixel(d2, *REDC) != RED,
           "the companion rises on the verse: no picture stands at the Red cell's place yet")

# Draw the picture, Stone 48's way.
time.sleep(2)
typewrite("paint")
enter()
RX, RY = cell_center(11, 16)
d = waitdump(lambda d: d is not None and pixel(d, RX, RY) == RED, 25)
expect(d is not None, "the paint window stands with the feather's swatches painted")
click(*cell_center(16, 30))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == RED, 15)
expect(d is not None, "a press on the canvas paints its cell Red")
click(*cell_center(11, 34))
park()
time.sleep(0.6)
click(*cell_center(15, 20))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 15, 20) == DBLUE, 15)
expect(d is not None, "a press on the canvas now paints Blue")

# The files window lists the kept picture, so the
# keeping stands whole before the choice is tried.
# The disk keeps no notes, so the picture stands
# picked — white, as a picked entry stands.
typewrite("files")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, FGY + 13, FGX + 4, "A picture you painted", WHITE)
             == "A picture you painted", 25)
expect(d is not None, "the kept picture stands listed in the files window")

# The settings window: the verse stands picked; a
# press on the picture's row turns the pick and the
# companion at once.
typewrite("settings")
enter()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, GY + 15, GX + 4, "The day's verse", WHITE)
             == "The day's verse", 20)
expect(d is not None, "the settings window shows the day's verse standing picked")
click((GX + 4) * 16 + 8, (GY + 16) * 16 + 8)
park()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, GY + 16, GX + 4, "The kept picture", WHITE)
             == "The kept picture", 15)
expect(d is not None, "a press on 'The kept picture' turned the settings pick")

d2 = None
for _ in range(40):
    d2 = dump2("vga2")
    if d2 is not None and d2[0] == 1024 and pixel(d2, *REDC) == RED:
        break
    time.sleep(0.5)
expect(d2 is not None and d2[0] == 1024 and pixel(d2, *REDC) == RED,
       "the companion shows the picture: the Red cell stands at its companion place")
if d2 and d2[0] == 1024:
    expect(pixel(d2, REDC[0] - 9, REDC[1] - 20) == RED,
           "the Red cell's block stands whole, to its corner")
    expect(pixel(d2, *BLUEC) == DBLUE,
           "the Blue cell stands at its companion place")
    expect(pixel(d2, *PLAINC) == GRAY,
           "an untouched cell stands on the canvas ground on the companion")
    clk = dec2(d2, 215, 2, "00:00:00")
    shape = (len(clk) == 8 and clk[2] == ":" and clk[5] == ":"
             and clk[0:2].isdigit() and clk[3:5].isdigit()
             and clk[6:8].isdigit())
    expect(shape, f"the clock's face still stands in the picture page's head (read: {clk!r})")
    said = dec2(d2, 620, 2, "Unless Yahweh builds the house,")
    expect(said == "Unless Yahweh builds the house,",
           f"the Psalm still stands at the picture page's foot (read: {said!r})")

done()
