# Stone 97 proof, boot 1: the calculator feather's
# Back key, exercised on the REAL path. The shipped
# disc is booted at the BIOS door (the face of
# light), the word 'calculator' is typed, and the
# calculator feather must come through the door and
# then UNTYPE, on the real pointer road:
#
#   - the panel carries one new key: Back, standing
#     on row 17 beside Clear, in the workings' keys'
#     own columns (34 to 47) — its purple ground and
#     its plain name decoded off the painted cells,
#     and every Stone 30 key standing where it stood;
#   - presses 1, 2, 3 build the entry "123"; a press
#     on Back drops the last figure — "12"; Back
#     again — "1"; a press on 5 makes "15" again, as
#     if the dropped figures had never been pressed;
#   - Add, 5, Equals then speaks the sum the edited
#     entry truly makes: "15 add 5 is 20" — the sum's
#     line decoded off the feather's own painted
#     cells after each stage, as Stone 30's proof
#     decodes it.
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
RED = (170, 0, 0)
GREEN = (0, 170, 0)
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
K1, K2, K3 = (15, 18), (15, 24), (15, 30)
K5 = (14, 24)
K7 = (13, 18)
ADD = (13, 40)
EQUALS, CLEAR = (16, 27), (17, 24)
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
    d = waitdump(lambda d: d is not None
                 and decode(d, 34, 8, "Press the keys to reckon a sum.", WHITE)
                 == "Press the keys to reckon a sum.", 15)
    expect(d is not None, "the calculator window stands painted whole")
if d:
    expect(sumline(d) == "0",
           f"the sum's line stands at 0 at the opening (read: {sumline(d)!r})")
    # Stone 30's keys stand where they stood.
    expect(cell_pixel(d, 13, 16) == BLUE, "a figure key stands blue")
    expect(cell_pixel(d, 13, 44) == PURPLE, "a working key stands purple")
    expect(cell_pixel(d, 16, 23) == GREEN, "the Equals key stands green")
    expect(cell_pixel(d, 17, 18) == RED, "the Clear key stands red")
    said = decode(d, 41, 14, "Clear", WHITE)
    expect(said == "Clear", f"the Clear key names itself (read: {said!r})")
    # The new key: Back, purple, beside Clear on
    # row 17, its name decoded off its own cells.
    expect(cell_pixel(d, 17, 35) == PURPLE, "the Back key stands purple beside Clear")
    said = decode(d, 41, 31, "Back", WHITE)
    expect(said == "Back", f"the Back key names itself (read: {said!r})")

# The entry is built figure by figure: 1, 2, 3.
press(*K1, "1")
press(*K2, "12")
press(*K3, "123")

# Back drops the last figure, and again — the entry
# stands exactly as if those figures had never been
# pressed.
press(*BACK, "12")
press(*BACK, "1")

# A fresh figure builds on the shortened entry.
press(*K5, "15")

# And the edited entry reckons truly: 15 add 5 is 20.
press(*ADD, "15 add")
press(*K5, "15 add 5")
press(*EQUALS, "15 add 5 is 20")

done()
