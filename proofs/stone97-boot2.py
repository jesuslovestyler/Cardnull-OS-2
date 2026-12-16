# Stone 97 proof, boot 2: the calculator feather's
# Back key at the entry's edge — and beyond it. The
# shipped disc is booted at the BIOS door (the face
# of light), the word 'calculator' is typed, and the
# calculator feather must come through the door and
# then show Back's honest limits, on the real
# pointer road:
#
#   - a press on 7 types the entry "7"; a press on
#     Back drops its only figure — the entry is
#     empty and the sum's line stands exactly as it
#     stood before the 7 was pressed: "0", the
#     standing reckoning untouched;
#   - a press on Back again, with no entry being
#     typed, changes nothing at all: the line is
#     read again after the press has had its full
#     chance to speak, and it still reads "0";
#   - the reckoning then works as it always has:
#     4, Times, 6, Equals speaks "4 times 6 is 24" —
#     the sum's line decoded off the feather's own
#     painted cells after each stage, as Stone 30's
#     proof decodes it.
#
# Every press is a fresh visit through the door: the
# host carries the press across the desk (gift 1000
# plus the row times 100 plus the column), the
# feather reckons, and its standing lives in its
# cells between visits. The presses are the bench's
# PS/2 mouse (the monitor's mouse_move and
# mouse_button, as the pointer proofs drive it). The
# arrow is parked at the desktop's corner before each
# reading, so no reading ever reads the arrow.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict: exit
# 2, and prove-stone97.sh relaunches the boot, up
# to five tries. Any other failure is a failure.
#
# The window's place on this face (1024x768,
# sixty-four cells across): the feather's cells
# stand 1:1 in it — the cell (row, col) of the
# feather's region stands at window cell
# (row + 24, col - 8). The sum's line stands on the
# feather's row 11 — screen row 35 — its words from
# screen column 9, black on the line's light gray.

import re
import sys

BLUE = (0, 0, 170)
PURPLE = (170, 0, 170)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# The system's letter shapes, from its own font file
# (the featherpaint proof's decoding, carried here).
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


# The arrow's point, tracked as the bench moves it: it
# starts at the screen's middle, its point two pixels
# in from its corner (504 + 2, 376 + 2).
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
    """The screen pixel at the center of the feather
    cell (row, col), as the window carries it 1:1."""
    return ((col - 8) * 16 + 8, (row + 24) * 16 + 8)


def cell_pixel(d, row, col):
    x, y = cell_center(row, col)
    return pixel(d, x, y)


def sumline(d):
    """The sum's line as it stands: decoded across its
    whole span — forty-eight cells from its first
    letter — with an empty cell read as the space it
    is, and the trailing emptiness trimmed away."""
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


def press(row, col, want):
    """Press the feather's key at cell (row, col) and
    wait for the sum's line to read `want`."""
    click(*cell_center(row, col))
    park()
    d = waitdump(lambda d: d is not None and sumline(d) == want, 15)
    expect(d is not None,
           f"after the press at ({row}, {col}) the sum's line reads {want!r}")


# The keys' cells in the feather's own reckoning —
# Stone 30's places, unchanged, and Back beside
# Clear on row 17.
K7 = (13, 18)
K4, K6 = (14, 18), (14, 30)
TIMES = (15, 40)
EQUALS = (16, 27)
BACK = (17, 40)

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn")

# The word 'calculator' asks for the calculator feather.
typewrite("calculator")
enter()

KX, KY = cell_center(13, 35)
d = waitdump(lambda d: d is not None and pixel(d, KX, KY) == PURPLE, 25)
expect(d is not None, "the calculator window stands with the feather's keys painted")
if d:
    park()
    d = waitdump(lambda d: d is not None and sumline(d) == "0", 15)
    expect(d is not None, "the calculator window stands painted whole")
if d:
    expect(sumline(d) == "0",
           f"the sum's line stands at 0 at the opening (read: {sumline(d)!r})")
    expect(cell_pixel(d, 17, 35) == PURPLE, "the Back key stands purple beside Clear")
    said = decode(d, 41, 31, "Back", WHITE)
    expect(said == "Back", f"the Back key names itself (read: {said!r})")

# The standing before any figure: the line reads "0".
# A press on 7 types the entry; Back drops its only
# figure, and the line stands as it stood before
# the 7 — the entry empty, the reckoning untouched.
press(*K7, "7")
press(*BACK, "0")

# Back again, with no entry being typed, does
# nothing at all: the press is given its full
# chance to speak, and the line is read again —
# it stands exactly as it stood.
click(*cell_center(*BACK))
park()
time.sleep(2)
d = dump()
expect(d is not None and sumline(d) == "0",
       f"Back with no entry being typed changed nothing (read: {sumline(d) if d else None!r})")
expect(d is not None and cell_pixel(d, 17, 35) == PURPLE,
       "the calculator window still stands after the idle Back")

# The reckoning works as it always has: 4 times 6
# is 24.
press(*K4, "4")
press(*TIMES, "4 times")
press(*K6, "4 times 6")
press(*EQUALS, "4 times 6 is 24")

done()
