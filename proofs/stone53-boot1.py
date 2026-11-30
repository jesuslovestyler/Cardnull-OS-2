# Stone 53 proof, boot 1: the First Day. The word
# 'help' opens the help window with its first page
# standing in it — "Your first day" — and every one
# of the eight pages' eleven lines is DECODED letter
# by letter against the system's own letter shapes
# and compared against the kept help words read out
# of src/helpwords.nifla itself, page by page. The
# pages are turned by the down arrow; the foot names
# each standing page ("Page 1 of 8" to "Page 8 of
# 8"); the first page's foot offers More, the last
# page's offers First page, and a press on First
# page returns to the first page. The up arrow on
# the first page turns nothing, and Escape closes
# the window back to the desktop.
#
# The window's place on this face (1024x768,
# sixty-four cells across): left cell 5, top row 30,
# fifty-four wide, sixteen high, its page's lines at
# its left + 2, its foot at its top + 14: the page's
# standing at its left + 2 and its turning word at
# its right (More at its left + 48, First page at
# its left + 42).

import re
import time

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


# The kept help words, read out of the library
# itself, in their kept order — the pages are the
# lines in runs of eleven.
_src = open("src/helpwords.nifla").read()
LINES = [t for _i, t in sorted(
    (int(i), t) for i, t in re.findall(
        r"idx == (\d+) \{ give \"([^\"]*)\" \}", _src))]
NPAGES = len(LINES) // 11
PAGES = [LINES[p * 11:(p + 1) * 11] for p in range(NPAGES)]

HX, HY = 5, 30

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


def check_page(d, page):
    """Every line of the standing page decodes
    exactly, and its foot names the page."""
    for i, line in enumerate(PAGES[page]):
        said = decode(d, HY + 2 + i, HX + 2, line, BLACK)
        expect(said == line,
               f"page {page + 1}'s line {i + 1} reads exactly (read: {said!r})")
    foot = f"Page {page + 1} of {NPAGES}"
    said = decode(d, HY + 14, HX + 2, foot, BLACK)
    expect(said == foot,
           f"the foot names the standing page {foot!r} (read: {said!r})")


expect(NPAGES == 8,
       f"the library keeps eight pages of help words (read: {NPAGES})")

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    # A wedged boot (the bench's SeaBIOS trouble)
    # means nothing else in this scenario can speak.
    done()

# The word 'help' opens the window, its first page
# in it. Type, wait, and if the window has not
# stood up, type once more (the word only ever
# brings the window forward).
time.sleep(3)
d = None
for _try in range(2):
    typewrite("help")
    enter()
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, HY, HX + 1, "Help", WHITE) == "Help", 20)
    if d is not None:
        break
expect(d is not None, "the word 'help' opened the help window")
if d:
    expect(pixel(d, 200, HY * 16 + 8) == BLUE,
           "the help window stands forward, its title bar blue")
    check_page(d, 0)
    park()
    d = dump()
    said = decode(d, HY + 14, HX + 48, "More", WHITE)
    expect(said == "More",
           f"the first page's foot offers 'More' (read: {said!r})")

# The down arrow walks the remaining pages, each
# decoded whole.
for p in range(1, NPAGES):
    foot = f"Page {p + 1} of {NPAGES}"
    sendkey("down")
    d = waitdump(lambda d, foot=foot: d is not None and d[0] == 1024
                 and decode(d, HY + 14, HX + 2, foot, BLACK) == foot, 15)
    expect(d is not None, f"the down arrow turned to page {p + 1}")
    if d:
        check_page(d, p)

# The last page's foot offers the way back.
park()
d = dump()
said = decode(d, HY + 14, HX + 42, "First page", WHITE)
expect(said == "First page",
       f"the last page's foot offers 'First page' (read: {said!r})")

# A press on First page returns to the first page.
click(760, 712)
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, HY + 14, HX + 2, "Page 1 of 8", BLACK)
             == "Page 1 of 8", 15)
expect(d is not None, "a press on First page returned to the first page")
if d:
    said = decode(d, HY + 2, HX + 2, PAGES[0][0], BLACK)
    expect(said == PAGES[0][0],
           f"the first page stands again (read: {said!r})")

# The up arrow on the first page turns nothing.
park()
sendkey("up")
time.sleep(0.6)
d = dump()
if d:
    said = decode(d, HY + 14, HX + 2, "Page 1 of 8", BLACK)
    expect(said == "Page 1 of 8",
           f"the up arrow on the first page turned nothing (read: {said!r})")

# Escape closes the window back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 200, HY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the help window")

done()
