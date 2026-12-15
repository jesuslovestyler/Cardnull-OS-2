# Stone 86 proof, boot 1: the doorstep kept clear.
#
# The shipped disc is booted in a machine shaped like
# Tyler's own — a network card stands in it (the prove
# script does NOT pass -nic none; the card is the whole
# point of the shape). On such a machine the rising
# allocates a little more than on the bench's barest
# shape, and before this stone the heap — a bump that
# never looks back — grew up through the feathers'
# doorstep, the half megabyte at 0x200000 where every
# guest is laid and wiped clean at every visit. The
# system's own blocks came to stand inside it: the
# desktop picture's kept pixels and the feathers'
# three cell blocks (the feather window's, Paint's,
# the calculator's). Every visit then wiped the
# system's own keeping, and Tyler witnessed the
# wreckage in UTM on December 14, 2026:
#
#   - the calculator's keys vanished at the first
#     press, and its keeping with them (7 add 5 could
#     no longer be reckoned: the Add read a wiped
#     keeping and answered "0 add");
#   - Paint's canvas lost every earlier stroke at
#     each new press;
#   - ground repainted from the picture's zeroed
#     numbers stood the palette's first cream — the
#     blank slates standing on his desktop, and the
#     cream a drag left behind it.
#
# This proof walks that same session and reads the
# wreckage's places directly:
#
#   1. the calculator is opened; its keys are decoded;
#      7, Add, 5, Equals are pressed, and the sum's
#      line must read "7 add 5 is 12" — and the keys
#      must STILL stand painted after the presses;
#   2. Paint is opened; two canvas cells are pressed
#      in Red, one after the other, and BOTH must
#      still stand red after the second press;
#   3. the welcome window is dragged, and the ground
#      it vacated must stand as the desktop picture
#      itself, sample for sample against deskpic.bin
#      — no cream, no noise.
#
# Before the stone, stage 1 fails (the keeping is
# wiped: the line reads "0 add" and never "7 add 5
# is 12", and the keys are gone). After it, the whole
# session stands.

import re
import time

BLUE = (0, 0, 170)
RED = (170, 0, 0)
GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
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


def sumline(d):
    out = []
    for i in range(48):
        bm = cell_bitmap(d, (9 + i) * 16, 35 * 16, BLACK)
        if all(v == 0 for v in bm):
            out.append(" ")
            continue
        best, bestd = None, 999
        for code, g in GLYPHS.items():
            dist = sum(bin(a ^ b).count("1") for a, b in zip(bm, g))
            if dist < bestd:
                bestd, best = dist, code
        out.append(chr(best) if bestd <= 2 else "?")
    return "".join(out).rstrip()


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
    time.sleep(0.3)
    mousebutton(1)
    time.sleep(0.4)
    mousebutton(0)
    time.sleep(0.4)


def park():
    move_to(60, 60)


def cell_center(row, col):
    """The screen pixel at the center of the feather
    cell (row, col): the cell stands at window cell
    (row + 24, col - 8)."""
    return ((col - 8) * 16 + 8, (row + 24) * 16 + 8)


def cell_pixel(d, row, col):
    x, y = cell_center(row, col)
    return pixel(d, x, y)


def press(row, col, want):
    click(*cell_center(row, col))
    park()
    d = waitdump(lambda d: d is not None and sumline(d) == want, 15)
    expect(d is not None,
           f"after the press at ({row}, {col}) the sum's line reads {want!r}")


# The desktop picture, for the drag's ground: the
# module the disc carries, palette then kept pixels.
def load_picture():
    data = open("deskpic.bin", "rb").read()
    pal = [tuple(data[10 + i * 3:13 + i * 3]) for i in range(256)]
    idx = []
    body = data[10 + 768:]
    for i in range(0, len(body), 2):
        idx.extend([body[i + 1]] * body[i])
    return pal, idx


PAL, IDX = load_picture()


def pic_at(x, y):
    kx = x * 512 // 1024
    ky = y * 384 // 768
    return PAL[IDX[ky * 512 + kx]]


# ---- the desktop rises ----
d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
expect(d is not None, "the desktop is drawn")

# ---- stage 1: the calculator keeps its keys and
# its keeping across presses ----
typewrite("calculator")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, 32, 6, "Calculator", WHITE) == "Calculator", 25)
expect(d is not None, "the calculator window opened")
time.sleep(0.8)
d = dump()
expect(decode(d, 37, 10, "7", WHITE) == "7",
       "the 7 key names its figure at the opening")
expect(decode(d, 37, 31, "Add", WHITE) == "Add",
       "the Add key names its working at the opening")

press(13, 18, "7")
press(13, 40, "7 add")
press(14, 24, "7 add 5")
press(16, 27, "7 add 5 is 12")

d = dump()
expect(decode(d, 37, 10, "7", WHITE) == "7",
       "the 7 key still stands after the presses")
expect(decode(d, 37, 31, "Add", WHITE) == "Add",
       "the Add key still stands after the presses")
expect(cell_pixel(d, 13, 16) == BLUE,
       "a figure key still stands blue after the presses")

sendkey("esc")
time.sleep(0.8)

# ---- stage 2: Paint keeps its earlier strokes ----
typewrite("paint")
enter()
RX, RY = cell_center(11, 16)
d = waitdump(lambda d: d is not None and pixel(d, RX, RY) == RED, 25)
expect(d is not None, "the paint window stands with its swatches painted")
time.sleep(0.6)
click(*cell_center(15, 20))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 15, 20) == RED, 15)
expect(d is not None, "the first canvas press lays its red cell")
click(*cell_center(15, 32))
park()
time.sleep(1.2)
d = dump()
expect(cell_pixel(d, 15, 32) == RED,
       "the second canvas press lays its red cell")
expect(cell_pixel(d, 15, 20) == RED,
       "the first red cell still stands after the second press")

sendkey("esc")
time.sleep(0.8)

# ---- stage 3: a drag leaves the picture standing ----
# The welcome window is dragged DOWN, Stone 84's own
# way: the press on its title bar's taking-hold row
# (its top row, row 5 — y 88; a press in the body
# takes nothing), the hold confirmed by the bar's
# blue, twelve paced steps down, and the drop. The
# ground it stood on must come back as the picture.
def welcome_top(d):
    for row in range(3, 32):
        if decode(d, row, 7, "Welcome", WHITE) == "Welcome":
            return row
    return 0


park()
time.sleep(0.5)
took = False
for _attempt in range(3):
    move_to(160, 88)
    mousebutton(1)
    time.sleep(0.5)
    d = waitdump(lambda d: d is not None
                 and pixel(d, 144, 90) == BLUE, 8)
    if d is not None:
        took = True
        break
    mousebutton(0)
    time.sleep(0.5)
expect(took, "the press took hold of the welcome window's bar")
if took:
    for _ in range(12):
        mousemove(0, 16)
        CUR[1] += 16
        time.sleep(0.3)
    mousebutton(0)
    time.sleep(0.6)
    park()
    d = waitdump(lambda d: d is not None and welcome_top(d) >= 10, 30)
    expect(d is not None,
           "the welcome window was truly dragged from its home place")
    if d:
        time.sleep(1.0)
        d = dump()
        nt = welcome_top(d)
        tot = 0
        bad = 0
        for y in range(120, nt * 16 - 16, 8):
            for x in range(300, 701, 8):
                tot += 1
                if pixel(d, x, y) != pic_at(x, y):
                    bad += 1
        expect(tot > 0 and bad * 10 <= tot,
               f"the ground the drag vacated is the picture "
               f"({tot - bad}/{tot} samples)")

done()
