# Stone 31 proof, boot 2: the help window at the
# LARGE size, with no disk fitted. The settings
# window's Large row is pressed first (its point at
# (168, 680), as in Stone 28's boots), Escape closes
# the settings window, and the word 'help' opens the
# help window on the narrow large face (forty-two
# cells across): left cell 1, top row 14 — the
# layout's row held up so the sixteen-high window
# stands whole — forty wide, sixteen high. The first
# page's lines must stand in it whole, DECODED letter
# by letter at the large scale — every line at most
# thirty-six letters, the window's inner width at
# this size, so none is cut at the window's edge —
# its foot decoded too; the down arrow turns to the
# second page, decoded the same way, and Escape
# closes the window.

import re

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
GRAY = (170, 170, 170)
BLACK = (0, 0, 0)

_vals = {}
for _m in re.finditer(r"block\[(\d+)\] = (\d+)",
                      open("src/font.nifla").read()):
    _vals[int(_m.group(1))] = int(_m.group(2))
GLYPHS = {}
for _code in range(32, 127):
    GLYPHS[_code] = tuple(_vals.get((_code - 32) * 8 + _r, 0)
                          for _r in range(8))


def cell_bitmap(d, cx, cy, ink, sc):
    rows = []
    for r in range(8):
        v = 0
        for c in range(8):
            if pixel(d, cx + sc * c + 1, cy + sc * r + 1) == ink:
                v |= 1 << (7 - c)
        rows.append(v)
    return tuple(rows)


def decode(d, prow, pcol, text, ink, sc):
    out = []
    for i in range(len(text)):
        bm = cell_bitmap(d, (pcol + i) * sc * 8, prow * sc * 8, ink, sc)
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


# The kept help words' first two pages, read out of
# src/helpwords.nifla itself (boot 1 decodes all
# the pages at the usual size — fourteen since
# Stone 100; the count is reckoned from the
# library here, not written down, so it cannot rot).
_src = open("src/helpwords.nifla").read()
_LINES = [t for _i, t in sorted(
    (int(i), t) for i, t in re.findall(
        r"idx == (\d+) \{ give \"([^\"]*)\" \}", _src))]
PAGES = (_LINES[0:11], _LINES[11:22])
NPAGES = len(_LINES) // 11
PAGE2 = f"Page 2 of {NPAGES}"

PX, PY = 506, 378


def click(x, y):
    global PX, PY
    mousemove(x - PX, y - PY)
    PX, PY = x, y
    mousebutton(1)
    mousebutton(0)


# The settings window's place at the usual size, and
# at the large size after the press, as in Stone 28.
UX, UY = 5, 27
LX, LY = 1, 11
# The help window's place at the large size: left
# cell 1, top row 14, forty wide, sixteen high, its
# page's lines at its left + 2, its foot at its
# top + 14 — its turning word at its left + 34.
HX, HY = 1, 14


def check_page(d, page):
    for i, line in enumerate(PAGES[page]):
        said = decode(d, HY + 2 + i, HX + 2, line, BLACK, 3)
        expect(said == line,
               f"page {page + 1}'s large line {i + 1} reads exactly (read: {said!r})")
    foot = f"Page {page + 1} of {NPAGES}"
    said = decode(d, HY + 14, HX + 2, foot, BLACK, 3)
    expect(said == foot,
           f"the foot names the standing page {foot!r}, large (read: {said!r})")


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
expect(d is not None, "the desktop is drawn")

typewrite("settings")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, UY, UX + 1, "Settings", WHITE, 2) == "Settings", 25)
expect(d is not None, "the settings window opened at the usual size")

click(168, 632)
d = waitdump(lambda d: d is not None
             and decode(d, LY + 12, LX + 4, "Large", WHITE, 3) == "Large", 25)
expect(d is not None, "a press on the Large row stood the words large")

sendkey("esc")
# (Stone 53: the closing is read by the window's
# title leaving its place. The older reading — one
# pixel at x=700 turning BLACK, Stone 38's sample —
# no longer holds: that ground reads GRAY in the
# grown desktop now, though the window truly
# closes, as a diagnostic boot at Stone 53 watched
# by the title's going.)
d = waitdump(lambda d: d is not None
             and decode(d, LY, LX + 1, "Settings", WHITE, 3) != "Settings", 15)
expect(d is not None, "Escape closed the settings window")

# The word 'help', on the large face: the window stands
# at its large place, its first page whole in it. The
# pointer is first moved up to the face's top left, off
# the window's words — left where the Large press put
# it, it would rest on the page's own letters and spoil
# their decoding.
mousemove(-54, -286)
mousemove(-54, -286)
typewrite("help")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, HY, HX + 1, "Help", WHITE, 3) == "Help", 25)
expect(d is not None, "the word 'help' opened the help window at the large size")
if d:
    expect(pixel(d, 600, HY * 24 + 12) == BLUE,
           "the help window stands forward at the large size, its title bar blue")
    check_page(d, 0)
    said = decode(d, HY + 14, HX + 34, "More", WHITE, 3)
    expect(said == "More",
           f"the foot's turning word reads 'More', large (read: {said!r})")

# The down arrow turns to the second page, whole too.
sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, HY + 14, HX + 2, PAGE2, BLACK, 3) == PAGE2, 15)
expect(d is not None, "the down arrow turned to the second page at the large size")
if d:
    check_page(d, 1)

sendkey("esc")
# (Stone 53: read by the title's going, as the
# settings closing above.)
d = waitdump(lambda d: d is not None
             and decode(d, HY, HX + 1, "Help", WHITE, 3) != "Help", 15)
expect(d is not None, "Escape closed the help window at the large size")

done()
