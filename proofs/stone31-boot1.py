# Stone 31 proof, boot 1: the help window, opened by
# its word, with no disk fitted. The word 'help' opens
# the window with its first page standing in it; every
# page's eleven lines are DECODED letter by letter
# against the system's own letter shapes and compared
# against the kept help words read out of
# src/helpwords.nifla itself, page by page — the
# pages turned by the down arrow key and by presses
# on the window's foot (its More word, and First page
# on the last page, which returns to the first page)
# — with the foot's own standing ("Page 1 of M"
# and its turning word) decoded on the pages where it
# changes. The up arrow on the first page turns
# nothing. Tab then brings the terminal window
# forward and the welcome window after it, the word
# 'help' brings the help window forward again,
# Escape closes it; the bar's menu — its fifteen
# choices decoded, Help the eighth window choice and
# Rest last — opens it by a press on the Help choice,
# and a press on its close mark closes it.
#
# (The words stood at five pages when this proof was
# first written; Stone 53 grew them to eight, and
# the desktop grew around the window too — the menu
# to fifteen choices. (The Tab cycle still runs
# through thirteen windows, as its own code lists
# them; the tunes window, Stone 51, never joined
# it.) This proof was mended at Stone 53 to the
# grown words and the desktop's present places, no
# check weakened. Stone 100 grew the words to
# fourteen pages; the foot's reckoning here now
# reads the count from the library itself, as the
# page checks always did, so the count cannot rot
# in this proof again.)
#
# The window's place on this face (1024x768, sixty-four
# cells across): left cell 5, top row 30 — fifty-four
# wide, sixteen high, its page's lines at its left
# + 2, its foot at its top + 14: the page's standing
# at its left + 2 and its turning word at its right
# (More at its left + 48, First page at its left + 42).
# The menu's top stands at row 31: the grid's 48 rows
# less its fifteen and the bar's two.

import re
import time

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
GRAY = (170, 170, 170)
DARK = (85, 85, 85)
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
PAGE1 = f"Page 1 of {NPAGES}"
PAGES = [LINES[p * 11:(p + 1) * 11] for p in range(NPAGES)]

HX, HY = 5, 30
MT = 31  # the menu's top row

# The pointer's point, tracked as the bench moves it:
# it starts at the screen's middle (506, 378).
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


def check_page(d, page):
    """Every line of the standing page decodes exactly,
    and its foot names the page."""
    for i, line in enumerate(PAGES[page]):
        said = decode(d, HY + 2 + i, HX + 2, line, BLACK)
        expect(said == line,
               f"page {page + 1}'s line {i + 1} reads exactly (read: {said!r})")
    foot = f"Page {page + 1} of {NPAGES}"
    said = decode(d, HY + 14, HX + 2, foot, BLACK)
    expect(said == foot,
           f"the foot names the standing page {foot!r} (read: {said!r})")


def turn_expect(page, how):
    foot = f"Page {page + 1} of {NPAGES}"
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, HY + 14, HX + 2, foot, BLACK) == foot, 15)
    expect(d is not None, f"{how} turned to page {page + 1}")
    if d:
        check_page(d, page)
    return d


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    done()

# The word 'help' opens the window, its first page in it.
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
    said = decode(d, HY + 14, HX + 48, "More", WHITE)
    expect(said == "More",
           f"the foot's turning word reads 'More' (read: {said!r})")

# The pages turn, the down arrow and the foot's More
# word taking turns, to the last page.
sendkey("down")
turn_expect(1, "the down arrow")
click(856, 712)
turn_expect(2, "a press on the foot's More word")
sendkey("down")
turn_expect(3, "the down arrow")
click(856, 712)
turn_expect(4, "a press on the foot's More word")
sendkey("down")
turn_expect(5, "the down arrow")
click(856, 712)
turn_expect(6, "a press on the foot's More word")
sendkey("down")
turn_expect(7, "the down arrow")
# (Stone 100: the book stands at fourteen pages
# now; the down arrow walks the six pages the
# grown book added beyond the old last page, to
# the true last page, where the foot's word is
# read as it always was.)
for _p in range(8, NPAGES):
    sendkey("down")
    d = turn_expect(_p, "the down arrow")
if d:
    # The arrow stands where the More press left it —
    # on the foot's own right end, over the turning
    # word's letters — so it is parked at the desktop's
    # corner before the word is read, as the other
    # proofs park it before a reading.
    move_to(60, 60)
    d = dump()
    said = decode(d, HY + 14, HX + 42, "First page", WHITE)
    expect(said == "First page",
           f"the last page's foot offers 'First page' (read: {said!r})")

# A press on First page returns to the first page.
click(760, 712)
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, HY + 14, HX + 2, PAGE1, BLACK)
             == PAGE1, 15)
expect(d is not None, "a press on First page returned to the first page")
if d:
    said = decode(d, HY + 2, HX + 2, PAGES[0][0], BLACK)
    expect(said == PAGES[0][0],
           f"the first page stands again (read: {said!r})")

# The up arrow on the first page turns nothing.
sendkey("up")
time.sleep(0.6)
d = dump()
if d:
    said = decode(d, HY + 14, HX + 2, PAGE1, BLACK)
    expect(said == PAGE1,
           f"the up arrow on the first page turned nothing (read: {said!r})")

# Tab brings the next open window in the cycle
# forward — the terminal, which stands open from
# the rising — and Tab again brings the welcome
# window forward: the cycle passes the closed
# windows by (the bible, shield, and picture
# windows are not open), so the round comes back
# to welcome, which stands open from the rising,
# and the help window's bar goes quiet behind it.
sendkey("tab")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, 32, 6, "Terminal", WHITE) == "Terminal"
             and pixel(d, 300, 32 * 16 + 8) == BLUE, 15)
expect(d is not None, "Tab brought the terminal window forward, the help window behind")
sendkey("tab")
d = waitdump(lambda d: d is not None
             and pixel(d, 700, 5 * 16 + 8) == BLUE
             and pixel(d, 200, HY * 16 + 8) == DARK, 15)
expect(d is not None, "Tab brought the welcome window forward, the help window behind")

# The word again, and the window stands forward again.
typewrite("help")
enter()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 200, HY * 16 + 8) == BLUE
             and decode(d, HY + 14, HX + 2, PAGE1, BLACK)
             == PAGE1, 25)
expect(d is not None, "the word 'help' brought the window forward again, its first page standing")

# Escape closes it back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 200, HY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the help window")

# The menu: a press on the start button opens it,
# risen from the bar at the screen's foot, its
# fifteen choices decoded — the fourteen windows'
# names in their order, Help the eighth, and Rest
# last. The point stands at (760, 712); the stepped
# walk lays it at (16, 752), the button's center.
click(16, 752)
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, MT + 7, 1, "Help", WHITE) == "Help", 25)
expect(d is not None, "a press on the start button opened the menu, with Help standing in it")
if d:
    for i, word in enumerate(("Welcome", "Feather", "Files", "Editor",
                              "Paint", "Calculator", "Verse", "Help",
                              "Settings", "Terminal", "Bible", "Shield",
                              "Picture", "Tunes", "Rest")):
        said = decode(d, MT + i, 1, word, WHITE)
        expect(said == word,
               f"the menu's choice {i + 1} reads {word!r} (read: {said!r})")

# A press on the Help choice opens the window again,
# exactly as the typed word does. The point stands at
# (16, 752); the walk lays it at (40, 616), on the
# menu's eighth row.
click(40, 616)
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, HY, HX + 1, "Help", WHITE) == "Help"
             and decode(d, HY + 2, HX + 2, PAGES[0][0], BLACK)
             == PAGES[0][0], 25)
expect(d is not None, "a press on the menu's Help choice opened the help window")

# A press on its close mark closes it. The point
# stands at (40, 616); the walk lays it at (920, 488),
# on the close mark's cell.
click(920, 488)
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 200, HY * 16 + 8) == BLACK, 15)
expect(d is not None, "a press on the help window's close mark closed it")

done()
