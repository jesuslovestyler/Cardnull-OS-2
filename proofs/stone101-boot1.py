# Stone 101 proof, boot 1: the Bible names its
# verses, with no disk fitted. The word 'bible'
# opens the window on its contents page; Enter
# reads Jonah 1, and its first page is DECODED
# letter by letter against the system's own
# letter shapes: verse 1's first line begins
# with its number — "1 " — and then the verse's
# own words, "Now the word of Yahweh came to
# Jonah" wrapped at the narrower measure the
# number leaves; verse 1's continuation line
# begins with a word ("Jonah"), not a number;
# and verse 2's first line begins with its
# number — "2 " — and then "Arise, go to
# Nineveh". The page stands under its passage's
# name and its foot reckons the page as it
# always has.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict:
# exit 2, and prove-stone101.sh relaunches the
# boot, up to five tries. Any other failure is
# a failure.
#
# The window's place on this face (1024x768,
# sixty-four cells across): left cell 5, top
# row 30 — fifty-four wide, sixteen high, its
# passage named at its top + 1, its page's
# lines at its left + 2 from its top + 3, its
# foot at its top + 14.

import re
import sys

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


BX, BY = 5, 30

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

# The word 'bible' opens the window on its
# contents page, the pick standing on Jonah 1.
typewrite("bible")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY, BX + 1, "Bible", WHITE) == "Bible"
             and decode(d, BY + 3 + 4, BX + 2, "Jonah 1", WHITE) == "Jonah 1", 25)
expect(d is not None, "the word 'bible' opened the Bible window, the pick on Jonah 1")

# Enter reads Jonah 1: its first page.
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY + 1, BX + 2, "Jonah 1", BLACK) == "Jonah 1"
             and decode(d, BY + 14, BX + 8, "Page 2 of 30", BLACK) == "Page 2 of 30", 15)
expect(d is not None, "Enter read Jonah 1")
if d:
    # Verse 1's first line: its number at its
    # head, then the verse's words.
    line = '1 Now the word of Yahweh came to'
    said = decode(d, BY + 3, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 1:1's first line begins with its number, then its words (read: {said!r})")
    # Verse 1's continuation line: a word at its
    # head, no number.
    line = 'Jonah the son of Amittai, saying,'
    said = decode(d, BY + 3 + 1, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 1:1's continuation line begins with a word, not a number (read: {said!r})")
    # Verse 2's first line: its number at its
    # head, then its words.
    line = '2 "Arise, go to Nineveh, that great'
    said = decode(d, BY + 3 + 3, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 1:2's first line begins with its number, then its words (read: {said!r})")

# Escape closes the window back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None
             and pixel(d, 200, BY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the Bible window")

done()
