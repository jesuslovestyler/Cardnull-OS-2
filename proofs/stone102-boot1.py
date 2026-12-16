# Stone 102 proof, boot 1: Paint learns to erase. The
# shipped disc is booted at the BIOS door (the face of
# light) with no disk fitted, the word 'paint' opens
# the paint feather, and Erase is exercised on the real
# pointer road:
#
#   - the swatch row stands as it always has, and
#     beside the six colors stands Erase: a block on
#     the canvas's ground color carrying the letter E,
#     DECODED against the system's own letter shapes;
#   - Red is chosen and a canvas cell is pressed: it
#     stands Red;
#   - a press on Erase chooses it exactly as a swatch
#     press chooses a color: the feather's own words
#     read "Color: Erase" (DECODED) and the chosen
#     star stands on Erase's block, DECODED as the
#     star's own shape where the E stood;
#   - a press on the Red cell sets it back to the
#     canvas ground; a press on a never-painted cell
#     leaves it ground, unharmed;
#   - Blue is chosen (the E stands on Erase's block
#     again) and the first cell pressed again: it
#     stands Blue — painting itself unharmed by the
#     erasing that came before.
#
# A boot the bench's SeaBIOS wedged (its screen still
# the 720x400 text mode) is no verdict: exit 2, and
# prove-stone102.sh relaunches the boot, up to five
# tries. Any other failure is a failure.
#
# The window's place and the feather cells' reckoning
# are Stone 24's: the cell (row, col) of the feather's
# region stands at window cell (row + 24, col - 8).

import re
import sys

BLUE = (0, 0, 170)
RED = (170, 0, 0)
DBLUE = (0, 0, 170)
GRAY = (170, 170, 170)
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

# The word 'paint' asks for the paint feather.
typewrite("paint")
enter()
RX, RY = cell_center(11, 16)
d = waitdump(lambda d: d is not None and pixel(d, RX, RY) == RED, 25)
expect(d is not None, "the paint window stands with the feather's swatches painted")
if d:
    park()
    time.sleep(0.6)
    d = dump()
    said = decode(d, 36, 8, "Color: Red", WHITE)
    expect(said == "Color: Red",
           f"the feather names its first chosen color (read: {said!r})")
    # Erase stands beside the colors: its block on the
    # canvas's ground color, its letter E upon it.
    expect(cell_pixel(d, 11, 62) == GRAY,
           "Erase's block stands on the canvas's ground color beside the colors")
    expect(cell_pixel(d, 11, 65) == GRAY,
           "Erase's block stands whole to the row's end")
    said = decode(d, 35, 55, "E", BLACK)
    expect(said == "E",
           f"Erase carries its letter E (read: {said!r})")

# Choose Red (a press on its swatch), then paint a
# canvas cell: (16, 30) stands Red.
click(*cell_center(11, 18))
click(*cell_center(16, 30))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == RED, 15)
expect(d is not None, "a press on the canvas paints its cell in the chosen color (Red)")

# Choose Erase: a press on its block. The words name
# it and the star stands on its block.
click(*cell_center(11, 63))
park()
d = waitdump(lambda d: d is not None
             and decode(d, 36, 8, "Color: Erase", WHITE) == "Color: Erase", 15)
expect(d is not None, "a press on Erase chooses it: the words read 'Color: Erase'")
if d:
    said = decode(d, 35, 55, "*", BLACK)
    expect(said == "*",
           f"the chosen star stands on Erase's block (read: {said!r})")

# A press on the Red cell erases it: ground again.
click(*cell_center(16, 30))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == GRAY, 15)
expect(d is not None, "a press with Erase chosen sets the Red cell back to the ground")

# A press on a never-painted cell leaves it ground.
click(*cell_center(18, 40))
park()
time.sleep(0.6)
d = dump()
if d:
    expect(cell_pixel(d, 18, 40) == GRAY,
           "a press with Erase chosen on a never-painted cell leaves it ground")

# Choose Blue: the E stands on Erase's block again,
# and the next press paints Blue on the erased cell.
click(*cell_center(11, 34))
park()
d = waitdump(lambda d: d is not None
             and decode(d, 36, 8, "Color: Blue", WHITE) == "Color: Blue", 15)
expect(d is not None, "a press on the Blue swatch chooses Blue again")
if d:
    said = decode(d, 35, 55, "E", BLACK)
    expect(said == "E",
           f"Erase's letter E stands again once a color is chosen (read: {said!r})")
click(*cell_center(16, 30))
park()
d = waitdump(lambda d: d is not None
             and cell_pixel(d, 16, 30) == DBLUE, 15)
expect(d is not None, "a press on the erased cell now paints Blue: painting stands unharmed")

done()
