# Stone 41 proof, boot 1: the Bible reading window,
# opened by its word, with no disk fitted. The word
# 'bible' opens the window on its contents page —
# decoded line by line against the system's own letter
# shapes: the page names the book (Jonah, whole) and
# its translation (the World English Bible, the verse
# window's own), lists its four chapters as the
# plain-words choice of a passage, and stands the
# picked chapter's line white on blue. The pick moves
# with the arrow keys; Enter reads the picked chapter.
# Every reading page checked here is decoded line by
# line and compared against the bundled text's own
# words — the book of Jonah in src/bibletext.nifla,
# wrapped as the window wraps it (thirty-six letters,
# a blank line between verses, nine lines to a page,
# each chapter on a fresh page) — the pages turned
# forward by the down arrow and by a press on the
# foot's More word, and back by the up arrow and by a
# press on the foot's Back word, the earlier words
# standing again exactly. Jonah 4 is read the same
# way, turned to the book's last page, whose foot
# offers First page; a press on it returns to the
# contents page, and Escape closes the window.
#
# Mended at Stone 101, the house way: Stone 101
# paints each verse's number at its first line's
# head, and the number's room reflows the verses,
# so the reading pages no longer stand where this
# scenario's written-down table laid them. The
# pages are now reckoned from the bundled text
# itself, below — wrapped as the window wraps
# them, numbers and all — and every foot reckons
# its count from that reckoning. No check was
# weakened: every page this scenario visits is
# still decoded whole, line by line, exactly.
#
# The window's place on this face (1024x768, sixty-four
# cells across): left cell 5, top row 30 — centered, at
# the layout's row 17, like the help window's —
# fifty-four wide, sixteen high, its passage named at
# its top + 1, its page's lines at its left + 2 from
# its top + 3, its foot at its top + 14: the Back word
# at its left + 2, the page's standing at its left + 8,
# and its turning word at its right (More and Read at
# its left + 48, First page at its left + 42).

import re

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
    if d[0] < (pcol + len(text)) * 16 or d[1] < (prow + 1) * 16:
        return ""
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


# The bundled book, page by page, exactly as
# src/bibletext.nifla keeps it, wrapped as the
# window wraps it: the contents page first, then
# Jonah 1 (pages 2 to 12 in the foot's reckoning),
# Jonah 2 (13 to 17), Jonah 3 (18 to 23), and
# Jonah 4 (24 to 30).
CONTENTS = (
     'One whole book stands here:',
     'Jonah, in the World English',
     "Bible's own words.",
     'Pick a chapter:',
     'Jonah 1',
     'Jonah 2',
     'Jonah 3',
     'Jonah 4',
     '',)
# The book's pages, reckoned from the bundled
# text itself (mended at Stone 101, the house
# way Stones 98 and 100 mended theirs): the
# chapters' kept texts read out of
# src/bibletext.nifla, their verses parted by
# the upright bar, wrapped as the window wraps
# them — thirty-six letters, a verse's first
# line narrower by its number's room, for the
# number and a space stand at that line's head
# since Stone 101 — a blank line between
# verses, nine lines to a page, each chapter
# on a fresh page, the contents page first.
# (Before this mend the pages stood written
# down here line by line, as Stone 41 laid
# them; the reckoning below, run without the
# numbers, gives that table back exactly.)
_CH = {}
for _m in re.finditer(r'if chapter == (\d) \{ give "((?:[^"\\]|\\.)*)" \}',
                      open("src/bibletext.nifla").read()):
    _CH[int(_m.group(1))] = _m.group(2).encode().decode("unicode_escape")


def _spanend(text, start, limit, w):
    end = start + w
    if end >= limit:
        return limit
    j = end
    while j > start and text[j] != " ":
        j -= 1
    return j if j > start else end


def _chapter_lines(ch):
    lines = []
    verses = _CH[ch].split("|")
    for vi, v in enumerate(verses):
        num = f"{vi + 1} "
        start, limit, first = 0, len(v), True
        while True:
            w = 36 - (len(num) if first else 0)
            end = _spanend(v, start, limit, w)
            lines.append((num + v[start:end]) if first
                         else v[start:end])
            start = end
            if start < limit and v[start] == " ":
                start += 1
            first = False
            if start >= limit:
                break
        if vi < len(verses) - 1:
            lines.append("")
    return lines


PAGES = [CONTENTS]
for _ch in (1, 2, 3, 4):
    _lines = _chapter_lines(_ch)
    for _i in range(0, len(_lines), 9):
        _page = _lines[_i:_i + 9]
        _page += [""] * (9 - len(_page))
        PAGES.append(tuple(_page))
PAGES = tuple(PAGES)
NPAGES = len(PAGES)
CH4_FIRST = 1 + sum((len(_chapter_lines(_c)) + 8) // 9
                    for _c in (1, 2, 3))

BX, BY = 5, 30

# The pointer's point, tracked as the bench moves it:
# it starts at the screen's middle (506, 378).
CUR = [506, 378]


def move_to(x, y):
    # The point is walked in short steps: one great
    # move saturates the pointer's reckoning on the
    # bench, and its steps are lost.
    while CUR[0] != x or CUR[1] != y:
        dx = max(-61, min(61, x - CUR[0]))
        dy = max(-61, min(61, y - CUR[1]))
        mousemove(dx, dy)
        CUR[0] += dx
        CUR[1] += dy


def check_page(d, page, name):
    """The standing page's passage name and every one
    of its nine lines decode exactly, and its foot
    names the page."""
    said = decode(d, BY + 1, BX + 2, name, BLACK)
    expect(said == name,
           f"the page stands under its passage's name {name!r} (read: {said!r})")
    for i, line in enumerate(PAGES[page]):
        if line == "":
            continue
        said = decode(d, BY + 3 + i, BX + 2, line, BLACK)
        expect(said == line,
               f"page {page + 1}'s line {i + 1} reads exactly (read: {said!r})")
    foot = f"Page {page + 1} of {NPAGES}"
    said = decode(d, BY + 14, BX + 8, foot, BLACK)
    expect(said == foot,
           f"the foot names the standing page {foot!r} (read: {said!r})")


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
expect(d is not None, "the desktop is drawn")

# The word 'bible' opens the window on its contents page.
typewrite("bible")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY, BX + 1, "Bible", WHITE) == "Bible", 25)
expect(d is not None, "the word 'bible' opened the Bible window")
if d:
    expect(pixel(d, 200, BY * 16 + 8) == BLUE,
           "the Bible window stands forward, its title bar blue")
    said = decode(d, BY + 1, BX + 2, "Jonah", BLACK)
    expect(said == "Jonah",
           f"the contents page names the book (read: {said!r})")
    for i, line in enumerate(CONTENTS):
        if line == "":
            continue
        ink = WHITE if i == 4 else BLACK
        said = decode(d, BY + 3 + i, BX + 2, line, ink)
        expect(said == line,
               f"the contents page's line {i + 1} reads exactly (read: {said!r})")
    foot = f"Page 1 of {NPAGES}"
    said = decode(d, BY + 14, BX + 8, foot, BLACK)
    expect(said == foot,
           f"the foot names the contents page {foot!r} (read: {said!r})")
    said = decode(d, BY + 14, BX + 48, "Read", WHITE)
    expect(said == "Read",
           f"the contents page's foot offers 'Read' (read: {said!r})")

# The down arrow moves the pick to Jonah 2.
sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 3 + 5, BX + 2, "Jonah 2", WHITE) == "Jonah 2", 15)
expect(d is not None, "the down arrow moved the pick to Jonah 2")
if d:
    said = decode(d, BY + 3 + 4, BX + 2, "Jonah 1", BLACK)
    expect(said == "Jonah 1",
           f"Jonah 1's line stands plain again (read: {said!r})")

# The up arrow moves the pick back to Jonah 1.
sendkey("up")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 3 + 4, BX + 2, "Jonah 1", WHITE) == "Jonah 1", 15)
expect(d is not None, "the up arrow moved the pick back to Jonah 1")

# Enter reads the picked chapter: Jonah 1's first page.
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY + 1, BX + 2, "Jonah 1", BLACK) == "Jonah 1"
             and decode(d, BY + 14, BX + 8, f"Page 2 of {NPAGES}", BLACK) == f"Page 2 of {NPAGES}", 15)
expect(d is not None, "Enter read the picked chapter, Jonah 1")
if d:
    check_page(d, 1, "Jonah 1")
    said = decode(d, BY + 14, BX + 2, "Back", WHITE)
    expect(said == "Back",
           f"the foot offers 'Back' (read: {said!r})")
    said = decode(d, BY + 14, BX + 48, "More", WHITE)
    expect(said == "More",
           f"the foot offers 'More' (read: {said!r})")

# The down arrow turns to Jonah 1's second page: the
# passage's later words.
sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page 3 of {NPAGES}", BLACK) == f"Page 3 of {NPAGES}", 15)
expect(d is not None, "the down arrow turned to Jonah 1's second page")
if d:
    check_page(d, 2, "Jonah 1")

# A press on the foot's More word turns to the third
# page. The point walks from the screen's middle to
# the More word's center (872, 712).
move_to(872, 712)
mousebutton(1)
mousebutton(0)
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page 4 of {NPAGES}", BLACK) == f"Page 4 of {NPAGES}", 15)
expect(d is not None, "a press on the foot's More word turned to Jonah 1's third page")
if d:
    check_page(d, 3, "Jonah 1")

# The up arrow turns back: the second page's words
# stand again, exactly.
sendkey("up")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page 3 of {NPAGES}", BLACK) == f"Page 3 of {NPAGES}", 15)
expect(d is not None, "the up arrow turned back to Jonah 1's second page")
if d:
    check_page(d, 2, "Jonah 1")

# A press on the foot's Back word turns back to the
# first page. The point walks from (872, 712) to the
# Back word's center (120, 712).
move_to(120, 712)
mousebutton(1)
mousebutton(0)
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page 2 of {NPAGES}", BLACK) == f"Page 2 of {NPAGES}", 15)
expect(d is not None, "a press on the foot's Back word turned back to Jonah 1's first page")
if d:
    said = decode(d, BY + 3, BX + 2, PAGES[1][0], BLACK)
    expect(said == PAGES[1][0],
           f"the first page's first line stands again (read: {said!r})")

# The up arrow on the chapter's first page returns to
# the contents page.
sendkey("up")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page 1 of {NPAGES}", BLACK) == f"Page 1 of {NPAGES}", 15)
expect(d is not None, "the up arrow returned to the contents page")

# The pick walks down to Jonah 4, and Enter reads it.
sendkey("down")
sendkey("down")
sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 3 + 7, BX + 2, "Jonah 4", WHITE) == "Jonah 4", 15)
expect(d is not None, "the pick walked down to Jonah 4")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY + 1, BX + 2, "Jonah 4", BLACK) == "Jonah 4"
             and decode(d, BY + 14, BX + 8, f"Page {CH4_FIRST + 1} of {NPAGES}", BLACK) == f"Page {CH4_FIRST + 1} of {NPAGES}", 15)
expect(d is not None, "Enter read Jonah 4")
if d:
    check_page(d, CH4_FIRST, "Jonah 4")

# Six turns of the down arrow reach the book's last
# page: Jonah 4's own last words, and First page at
# the foot.
for _ in range(6):
    sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page {NPAGES} of {NPAGES}", BLACK) == f"Page {NPAGES} of {NPAGES}", 15)
expect(d is not None, "the down arrow turned to the book's last page")
if d:
    check_page(d, NPAGES - 1, "Jonah 4")
    # The arrow stands where the Back press left it —
    # clear of the foot's right end — so the turning
    # word is read as it stands.
    said = decode(d, BY + 14, BX + 42, "First page", WHITE)
    expect(said == "First page",
           f"the last page's foot offers 'First page' (read: {said!r})")

# A press on First page returns to the contents page.
# The point walks from (120, 712) to that word's center
# (872, 712).
move_to(872, 712)
mousebutton(1)
mousebutton(0)
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, f"Page 1 of {NPAGES}", BLACK) == f"Page 1 of {NPAGES}", 15)
expect(d is not None, "a press on First page returned to the contents page")

# Escape closes the window back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None
             and pixel(d, 200, BY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the Bible window")

done()
