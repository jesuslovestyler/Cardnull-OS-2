# Stone 98 proof, boot 1: the editor asks before
# letting go — STAY, then KEEP IT. No disk is fitted:
# the sitting's keeping is enough.
#
# The word 'editor' opens the window; Enter on the
# new-note entry opens the writing way, and "abc" is
# typed with the desktop's own typing. Escape does
# NOT close the window: the close asking stands in
# it — "These words are not kept yet.", the draft's
# own words, and the three choices "Keep it", "Let
# it go", "Stay" with "Stay" standing picked — every
# word DECODED letter by letter against the system's
# own letter shapes (parsed from src/font.nifla, the
# way the other window proofs decode). A press on
# "Stay" lifts the asking and the draft "abc" stands
# whole in the writing line; Escape raises the
# asking again; a press on "Keep it" closes the
# window, and the editor opened afresh lists the
# kept "abc" in its picking way.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict: exit
# 2, and prove-stone98.sh relaunches the boot, up
# to five tries. Any other failure is a failure.

import re
import sys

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


# The editor window's place on this face (1024x768,
# sixty-four cells across): fifty-four wide, left at
# cell 5, top at cell row 32, as Stone 21's proof
# reads it. The writing way's heading at GY+2, the
# draft at GY+3 (its words at GX+2); the close asking
# stands in the same rows — its heading at GY+2, the
# draft's words at GY+3, and its choices at GX+4 on
# GY+5 ("Keep it"), GY+6 ("Let it go"), GY+7
# ("Stay"). The picking way: the new-note entry at
# GY+3, the kept notes at GY+4 onward (words at
# GX+4).
GX, GY = 5, 32
ASK = "These words are not kept yet."
KEEP = "Keep it"
GO = "Let it go"
STAY = "Stay"
DRAFT = "abc"

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn")

typewrite("editor")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2,
                        "Pick a note, then press Enter to write it:", GRAY)
             == "Pick a note, then press Enter to write it:", 25)
expect(d is not None, "the word 'editor' opened the editor window in its picking way")

enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, "Write your note:", GRAY)
             == "Write your note:", 15)
expect(d is not None, "Enter on the new-note entry opened the writing way")

typewrite(DRAFT)
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 2, DRAFT, WHITE) == DRAFT, 15)
expect(d is not None, "the typed words stand as the draft in the window")

# --- Escape asks instead of closing ---
sendkey("esc")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, ASK, GRAY) == ASK, 15)
expect(d is not None, "Escape did not close the window: the close asking stands")
if d:
    said = decode(d, GY + 3, GX + 2, DRAFT, WHITE)
    expect(said == DRAFT,
           f"the asking shows the draft's own words (read: {said!r})")
    said = decode(d, GY + 5, GX + 4, KEEP, GRAY)
    expect(said == KEEP,
           f"'Keep it' stands plainly, not picked (read: {said!r})")
    said = decode(d, GY + 6, GX + 4, GO, GRAY)
    expect(said == GO,
           f"'Let it go' stands plainly, not picked (read: {said!r})")
    said = decode(d, GY + 7, GX + 4, STAY, WHITE)
    expect(said == STAY,
           f"'Stay' stands picked — Enter alone loses nothing (read: {said!r})")

# --- STAY by press: the asking lifts, the draft whole ---
click(200, (GY + 7) * 16 + 8)
park()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, "Write your note:", GRAY)
             == "Write your note:", 15)
expect(d is not None, "a press on 'Stay' lifted the asking, back to the writing way")
if d:
    said = decode(d, GY + 3, GX + 2, DRAFT, WHITE)
    expect(said == DRAFT,
           f"the draft stands whole after Stay (read: {said!r})")

# --- Escape asks again; KEEP IT by press keeps and closes ---
sendkey("esc")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, ASK, GRAY) == ASK, 15)
expect(d is not None, "Escape raised the asking again over the whole draft")

click(200, (GY + 5) * 16 + 8)
park()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, ASK, GRAY) != ASK
             and pixel(d, 600, 600) == BLACK, 15)
expect(d is not None, "a press on 'Keep it' closed the window")

# --- the kept note stands in the picking list ---
typewrite("editor")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 4, GX + 4, DRAFT, GRAY) == DRAFT, 15)
expect(d is not None, "the editor's picking list holds the kept note")
if d:
    said = decode(d, GY + 3, GX + 4, "Write a new note", WHITE)
    expect(said == "Write a new note",
           f"the new-note entry stands above it, picked (read: {said!r})")

done()
