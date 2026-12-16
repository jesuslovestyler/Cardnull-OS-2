# Stone 102 proof, boot 2: Clear stands unharmed, and
# the keeping holds an erasure. A fitted keeping disk
# stands ready (its settings card and one known note
# laid by prove-stone102.sh, as Stone 26's harness
# lays them). On the real pointer road:
#
#   - two canvas cells are painted Red;
#   - a press on the feather's Clear word empties the
#     whole canvas again — both cells ground (Clear
#     unharmed by Erase's coming);
#   - one cell is repainted Red, and a second cell is
#     painted Red beside it;
#   - Erase is chosen and the first cell is erased;
#   - the word 'files' lists the kept picture, and a
#     press on its row closes Paint and opens the
#     picture again within the same sitting, as Stone
#     26's road opens it: the erased cell stands
#     ground and the still-painted cell stands Red —
#     the host's keeping (Stone 26) carried the
#     erasure, because an erased cell is a ground cell
#     in the very cells the host keeps — and the words
#     still read "Color: Erase", the kept chosen
#     figure standing at '6'.
#
# prove-stone102.sh then reads the disk's own bytes:
# the picture store's region carries the erased cell
# on the canvas ground and the painted cell in Red,
# and its header carries the figure '6'.
#
# A wedged SeaBIOS boot is no verdict: exit 2, and
# the shell relaunches, up to five tries.

import re
import sys

BLUE = (0, 0, 170)
RED = (170, 0, 0)
GRAY = (170, 170, 170)
WHITE = (255, 255, 255)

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


def park():
    move_to(60, 60)


def cell_center(row, col):
    return ((col - 8) * 16 + 8, (row + 24) * 16 + 8)


def cell_pixel(d, row, col):
    x, y = cell_center(row, col)
    return pixel(d, x, y)


# The files window's place (Stone 19, as Stone 26
# reckons it): the kept picture's entry stands on
# GY + 13.
GX, GY = 5, 29

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn")
if d is None:
    done()

# The word 'paint' asks for the paint feather; Red
# stands chosen at the opening.
typewrite("paint")
enter()
RX, RY = cell_center(11, 16)
d = waitdump(lambda d: d is not None and pixel(d, RX, RY) == RED, 25)
expect(d is not None, "the paint window stands with the feather's swatches painted")

# Paint two cells Red: (16, 30) and (18, 40).
click(*cell_center(16, 30))
click(*cell_center(18, 40))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == RED
             and cell_pixel(d, 18, 40) == RED, 15)
expect(d is not None, "two canvas cells stand painted Red")

# Clear empties the whole canvas, as it always has.
click(*cell_center(12, 59))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == GRAY
             and cell_pixel(d, 18, 40) == GRAY, 15)
expect(d is not None, "the Clear word still empties the whole canvas")

# Repaint the first cell, and paint a second cell
# beside it: (16, 30) and (15, 20), both Red.
click(*cell_center(16, 30))
click(*cell_center(15, 20))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == RED
             and cell_pixel(d, 15, 20) == RED, 15)
expect(d is not None, "the cleared cells paint again: two cells stand Red")

# Choose Erase and erase the first cell.
click(*cell_center(11, 63))
park()
d = waitdump(lambda d: d is not None
             and decode(d, 36, 8, "Color: Erase", WHITE) == "Color: Erase", 15)
expect(d is not None, "Erase stands chosen: the words read 'Color: Erase'")
click(*cell_center(16, 30))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == GRAY
             and cell_pixel(d, 15, 20) == RED, 15)
expect(d is not None, "the first cell is erased and the second still stands Red")

# The files window lists the kept picture; a press on
# its row closes Paint and opens the picture again in
# it, within this same sitting (Stone 26's road).
typewrite("files")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 13, GX + 4, "A picture you painted", GRAY)
             == "A picture you painted", 25)
expect(d is not None, "the files window lists the kept picture")
click(200, (GY + 13) * 16 + 8)
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 15, 20) == RED
             and decode(d, 36, 8, "Color: Erase", WHITE) == "Color: Erase", 25)
expect(d is not None, "the picture opened again in Paint, its keeping whole")
if d:
    expect(cell_pixel(d, 16, 30) == GRAY,
           "the reopened picture's erased cell stands ground: the keeping held the erasure")
    expect(cell_pixel(d, 15, 20) == RED,
           "the reopened picture's still-painted cell stands Red")

done()
