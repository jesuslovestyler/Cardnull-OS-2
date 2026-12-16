# Stone 100 proof, boot 2: the old words stand,
# and the book's end is the new end. The word
# 'help' opens the window and its FIRST page is
# decoded line by line against the page's words
# as they stood before this stone — written down
# here, not read out of the library, so the check
# pins them word for word: Stone 100 added pages
# and changed no standing page's words. The foot
# names the new count even here: "Page 1 of 14".
# The down arrow then turns page by page to the
# very last page, whose foot is decoded standing
# at the book's end: "Page 14 of 14", with the
# turning word there offering First page.
#
# (Mended at Stone 106, as Stone 100 mended the
# proofs before it: the book grew by two pages
# appended at its end, so the count is now
# reckoned from the library itself, the walk
# turns on to the true last page, and the old
# last page — "Moving and resting" — is decoded
# standing at its own place, page 14, as the walk
# passes it. No check was weakened: the first
# page is still pinned word for word below, and
# the foot at the book's end is still read.)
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
# lines at its left + 2, its foot at its top + 14:
# the page's standing at its left + 2 and its
# turning word at its right (First page at its
# left + 42).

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


# The first page's words as they stood before
# Stone 100, written down in this proof — the
# stone's promise is that they stand unchanged.
FIRST = (
    "Your first day",
    "Welcome to Cardnull. This window",
    "teaches the whole desktop, page",
    "by page, in plain words.",
    "Nothing here can be broken by",
    "looking, so wander and try.",
    "Press More at the foot, or the",
    "arrow keys, to turn the page.",
    "The round button on the bar",
    "opens the menu of windows.",
    "Press a name to open that window.",
)

HX, HY = 5, 30

# The book's count, reckoned from the library
# itself (Stone 106's mend), so it cannot rot in
# this proof as the book grows.
_src = open("src/helpwords.nifla").read()
NPAGES = len(re.findall(r"idx == \d+ \{ give ", _src)) // 11

CUR = [506, 378]


def move_to(x, y):
    while CUR[0] != x or CUR[1] != y:
        dx = max(-61, min(61, x - CUR[0]))
        dy = max(-61, min(61, y - CUR[1]))
        mousemove(dx, dy)
        CUR[0] += dx
        CUR[1] += dy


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

# The word 'help' opens the window; the first page
# stands word for word as it stood before the
# stone, under the new count at its foot.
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
    for i, line in enumerate(FIRST):
        said = decode(d, HY + 2 + i, HX + 2, line, BLACK)
        expect(said == line,
               f"the first page's line {i + 1} stands as it stood before the stone (read: {said!r})")
    foot1 = f"Page 1 of {NPAGES}"
    said = decode(d, HY + 14, HX + 2, foot1, BLACK)
    expect(said == foot1,
           f"the first page's foot names the new count (read: {said!r})")

# The down arrow turns page by page to the very
# last page; the foot is watched at every turn.
# As the walk passes page 14 — the book's end
# when this proof was written — its title is
# decoded standing at its own place.
for p in range(1, NPAGES):
    foot = f"Page {p + 1} of {NPAGES}"
    sendkey("down")
    d = waitdump(lambda d, foot=foot: d is not None and d[0] == 1024
                 and decode(d, HY + 14, HX + 2, foot, BLACK) == foot, 15)
    expect(d is not None, f"the down arrow turned to page {p + 1}")
    if d and p + 1 == 14:
        said = decode(d, HY + 2, HX + 2, "Moving and resting", BLACK)
        expect(said == "Moving and resting",
               f"the old resting page stands at its own place (read: {said!r})")

# At the book's end: the foot reads "Page N of
# N" with the true count, and the turning word
# offers First page. The point is parked at the
# desktop's corner first, off the foot's own
# letters, before the word is read.
move_to(60, 60)
d = dump()
if d:
    lastfoot = f"Page {NPAGES} of {NPAGES}"
    said = decode(d, HY + 14, HX + 2, lastfoot, BLACK)
    expect(said == lastfoot,
           f"the last page's foot reads {lastfoot!r} (read: {said!r})")
    said = decode(d, HY + 14, HX + 42, "First page", WHITE)
    expect(said == "First page",
           f"the last page's foot offers 'First page' (read: {said!r})")

# Escape closes the window back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 200, HY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the help window")

done()
