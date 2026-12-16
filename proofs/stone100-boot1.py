# Stone 100 proof, boot 1: the Help words catch up.
# The word 'help' opens the window; the pages are
# turned page by page — by the down arrow and by a
# press on the foot's More word — and every NEW page
# Stone 100 adds is DECODED letter by letter against
# the system's own letter shapes and compared
# against the kept help words read out of
# src/helpwords.nifla itself, with the foot's
# standing decoded on every page: "Page N of 16",
# the true new count, reckoned here from the library
# itself. The new pages, in the book's order: page
# 5, "Small kindnesses"; page 6, "The face feather";
# page 7, "Chirpy the browser"; page 8, "Chirpy
# wanders on"; page 9, "The door's guard"; page 13,
# "Words for the wire". On the Chirpy pages the
# lines that teach the fetching (Enter), the
# reading on (Space), and the stepping back (B)
# are named and decoded on their own as well.
#
# (Mended at Stone 106, as Stone 100 mended the
# proofs before it: the book grew by two appended
# pages, so the count check below now names
# sixteen, and the walk — which always reckoned
# its feet from the library itself — turns on to
# the true last page. No check was weakened:
# every page this proof ever decoded is decoded
# exactly as before.)
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict:
# exit 2, and prove-stone100.sh relaunches the
# boot, up to five tries. Any other failure is a
# failure.
#
# The window's place on this face (1024x768,
# sixty-four cells across): left cell 5, top row
# 30 — fifty-four wide, sixteen high, its page's
# lines at its left + 2, its foot at its top + 14.

import re
import sys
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

# The pages Stone 100 adds, by their place in the
# book (0-based): the small kindnesses, the face
# feather, Chirpy's two pages, the door's guard,
# and the wire words.
NEW = (4, 5, 6, 7, 8, 12)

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


def check_page(d, page):
    """Every line of the standing page decodes
    exactly, and its foot names the page with the
    true new count."""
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
    if d and page in NEW:
        check_page(d, page)
    return d


expect(NPAGES == 16,
       f"the library keeps sixteen pages of help words (read: {NPAGES})")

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

# The word 'help' opens the window, its first page
# in it, the foot already naming the new count.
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
    check_page(d, 0)

# The pages turn, page by page, to the last: the
# down arrow and the foot's More word taking turns
# at first, the down arrow the rest of the way.
# Every new page is decoded whole as it stands.
sendkey("down")
turn_expect(1, "the down arrow")
click(856, 712)
turn_expect(2, "a press on the foot's More word")
sendkey("down")
turn_expect(3, "the down arrow")
click(856, 712)
turn_expect(4, "a press on the foot's More word")
for p in range(5, NPAGES):
    sendkey("down")
    d = turn_expect(p, "the down arrow")
    if p == 6:
        # The first Chirpy page: the lines that
        # teach the fetching and the reading on,
        # named and decoded on their own.
        if d:
            said = decode(d, HY + 2 + 6, HX + 2,
                          "Enter, and Chirpy fetches it:", BLACK)
            expect(said == "Enter, and Chirpy fetches it:",
                   f"the Chirpy page teaches Enter to fetch (read: {said!r})")
            said = decode(d, HY + 2 + 10, HX + 2,
                          "Press Space to read on.", BLACK)
            expect(said == "Press Space to read on.",
                   f"the Chirpy page teaches Space to read on (read: {said!r})")
    if p == 7:
        # The second Chirpy page: the line that
        # teaches the stepping back.
        if d:
            said = decode(d, HY + 2 + 6, HX + 2,
                          "Press B to step back to the", BLACK)
            expect(said == "Press B to step back to the",
                   f"the Chirpy page teaches B to step back (read: {said!r})")

# Escape closes the window back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 200, HY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the help window")

done()
