# Stone 101 proof, boot 2: the numbers stand at
# every chapter's head, with no disk fitted.
# The word 'bible' opens the window; the pick
# walks to Jonah 2 and Enter reads it: its
# first verse stands numbered 1 with "Then
# Jonah prayed to Yahweh". The up arrow turns
# back a page at a time — twelve turns from
# Jonah 2's first page return to the contents
# page; the pick walks to Jonah 4 and Enter
# reads it: its first verse numbered 1 with
# "But it displeased Jonah exceedingly", its
# second verse numbered 2 on the same page —
# and five turns of the down arrow reach the
# chapter's sixth page, where verses 9 and 10
# stand with their true numbers, the
# two-figure 10 among them. Every line is
# DECODED letter by letter against the
# system's own letter shapes.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict:
# exit 2, and prove-stone101.sh relaunches the
# boot, up to five tries. Any other failure is
# a failure.
#
# The window's place is boot 1's: left cell 5,
# top row 30, its passage named at its top + 1,
# its page's lines at its left + 2 from its
# top + 3, its foot at its top + 14.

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
# contents page.
typewrite("bible")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY, BX + 1, "Bible", WHITE) == "Bible"
             and decode(d, BY + 14, BX + 8, "Page 1 of 30", BLACK) == "Page 1 of 30", 25)
expect(d is not None, "the word 'bible' opened the Bible window")

# The pick walks down to Jonah 2.
sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 3 + 5, BX + 2, "Jonah 2", WHITE) == "Jonah 2", 15)
expect(d is not None, "the down arrow moved the pick to Jonah 2")

# Enter reads Jonah 2: its first verse numbered
# 1, its own count within its chapter.
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY + 1, BX + 2, "Jonah 2", BLACK) == "Jonah 2"
             and decode(d, BY + 14, BX + 8, "Page 13 of 30", BLACK) == "Page 13 of 30", 15)
expect(d is not None, "Enter read Jonah 2")
if d:
    line = '1 Then Jonah prayed to Yahweh, his'
    said = decode(d, BY + 3, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 2:1's first line begins with its number, then its words (read: {said!r})")
    line = "God, out of the fish's belly."
    said = decode(d, BY + 3 + 1, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 2:1's continuation line begins with a word, not a number (read: {said!r})")

# The up arrow turns back a page at a time:
# twelve turns from Jonah 2's first page return
# to the contents page.
for _ in range(12):
    sendkey("up")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, "Page 1 of 30", BLACK) == "Page 1 of 30", 15)
expect(d is not None, "the up arrow's twelve turns returned to the contents page")

# The pick walks down to Jonah 4, wherever it
# stands after the Jonah 2 reading.
for _ in range(3):
    if d is not None and decode(d, BY + 3 + 7, BX + 2, "Jonah 4", WHITE) == "Jonah 4":
        break
    sendkey("down")
    d = waitdump(lambda d: d is not None
                 and decode(d, BY + 14, BX + 8, "Page 1 of 30", BLACK) == "Page 1 of 30", 15)
expect(d is not None
       and decode(d, BY + 3 + 7, BX + 2, "Jonah 4", WHITE) == "Jonah 4",
       "the pick walked down to Jonah 4")

# Enter reads Jonah 4: its first verse numbered
# 1, and its second verse numbered 2 beneath it.
enter()
d = waitdump(lambda d: d is not None
             and decode(d, BY + 1, BX + 2, "Jonah 4", BLACK) == "Jonah 4"
             and decode(d, BY + 14, BX + 8, "Page 24 of 30", BLACK) == "Page 24 of 30", 15)
expect(d is not None, "Enter read Jonah 4")
if d:
    line = '1 But it displeased Jonah'
    said = decode(d, BY + 3, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 4:1's first line begins with its number, then its words (read: {said!r})")
    line = 'exceedingly, and he was angry.'
    said = decode(d, BY + 3 + 1, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 4:1's continuation line begins with a word, not a number (read: {said!r})")
    line = '2 He prayed to Yahweh, and said,'
    said = decode(d, BY + 3 + 3, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 4:2's first line begins with its number, then its words (read: {said!r})")

# Five turns of the down arrow reach Jonah 4's
# sixth page: verses 9 and 10 stand there with
# their true numbers.
for _ in range(5):
    sendkey("down")
d = waitdump(lambda d: d is not None
             and decode(d, BY + 14, BX + 8, "Page 29 of 30", BLACK) == "Page 29 of 30", 15)
expect(d is not None, "the down arrow turned to Jonah 4's sixth page")
if d:
    line = '9 God said to Jonah, "Is it right'
    said = decode(d, BY + 3 + 1, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 4:9's first line begins with its number, then its words (read: {said!r})")
    line = '10 Yahweh said, "You have been'
    said = decode(d, BY + 3 + 6, BX + 2, line, BLACK)
    expect(said == line,
           f"Jonah 4:10's first line begins with its two-figure number, then its words (read: {said!r})")

# Escape closes the window back to the desktop.
sendkey("esc")
d = waitdump(lambda d: d is not None
             and pixel(d, 200, BY * 16 + 8) == BLACK, 15)
expect(d is not None, "Escape closed the Bible window")

done()
