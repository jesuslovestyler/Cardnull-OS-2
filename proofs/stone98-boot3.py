# Stone 98 proof, boot 3: no unkept words, no
# asking — and an opened note's changed draft. No
# disk is fitted.
#
# First: the editor is opened on a new note, nothing
# is typed, and Escape closes the window at once —
# the window is simply gone, no asking ever stood
# (the closing is read as Stone 21's proof reads it:
# the writing heading gone and the deep ground at
# (600, 600) black, where the window's light body
# stood).
#
# Then the opened-note road: a note "stone" is kept
# by the word 'note' for the sitting; the editor
# opens it, one letter is appended ("stonex"), and
# Escape raises the close asking over the changed
# draft. "Let it go" is chosen by key — the up arrow
# moves the pick from "Stay" to "Let it go", Enter
# does it — and the window closes. The note reopened
# reads "stone" exactly: the change never reached
# the kept words. One more letter typed and then
# backspaced away leaves the draft identical to the
# kept words, and Escape closes the window at once,
# no asking — typed-and-backspaced back to the same
# words is no difference.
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


# The editor's place, as in boot 1: left cell 5, top
# row 32; the writing heading at GY+2, the draft at
# GY+3; the close asking's heading at GY+2, its
# choices at GX+4 on GY+5 ("Keep it"), GY+6 ("Let it
# go"), GY+7 ("Stay"); the picking way's new-note
# entry at GY+3 and its notes at GY+4 onward.
GX, GY = 5, 32
ASK = "These words are not kept yet."
GO = "Let it go"
KEPT = "stone"
CHANGED = "stonex"


def window_gone(d):
    return (d is not None
            and decode(d, GY + 2, GX + 2, "Write your note:", GRAY)
            != "Write your note:"
            and decode(d, GY + 2, GX + 2, ASK, GRAY) != ASK
            and pixel(d, 600, 600) == BLACK)


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn")

# --- an empty new draft closes at once, no asking ---
typewrite("editor")
enter()
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, "Write your note:", GRAY)
             == "Write your note:", 15)
expect(d is not None, "the editor stands in its writing way over an empty new note")

sendkey("esc")
d = waitdump(window_gone, 15)
expect(d is not None,
       "Escape closed the window at once over the empty draft — no asking stood")

# --- an opened note, changed: the asking stands ---
typewrite("note stone")
enter()
typewrite("editor")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 4, GX + 4, KEPT, GRAY) == KEPT, 15)
expect(d is not None, "the editor's picking lists the note the word 'note' kept")

sendkey("down")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, "Change your note:", GRAY)
             == "Change your note:", 15)
expect(d is not None, "Enter opened the writing way over the kept note")
if d:
    said = decode(d, GY + 3, GX + 2, KEPT, WHITE)
    expect(said == KEPT,
           f"the kept words stand as the draft (read: {said!r})")

typewrite("x")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 2, CHANGED, WHITE) == CHANGED, 15)
expect(d is not None, "the appended letter stands in the draft")

sendkey("esc")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, ASK, GRAY) == ASK, 15)
expect(d is not None, "Escape raised the close asking over the changed draft")
if d:
    said = decode(d, GY + 3, GX + 2, CHANGED, WHITE)
    expect(said == CHANGED,
           f"the asking shows the changed draft's words (read: {said!r})")

# --- LET IT GO by key: up from Stay, then Enter ---
sendkey("up")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 6, GX + 4, GO, WHITE) == GO, 15)
expect(d is not None, "the up arrow picked 'Let it go'")
enter()
d = waitdump(window_gone, 15)
expect(d is not None, "Enter on 'Let it go' closed the window")

# --- the kept words stand unchanged ---
typewrite("editor")
enter()
sendkey("down")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 2, KEPT, WHITE) == KEPT, 15)
expect(d is not None, "the reopened note's words are unchanged")
if d:
    said = decode(d, GY + 3, GX + 2, CHANGED, WHITE)
    expect(said == KEPT + " ",
           "the appended letter never reached the kept words")

# --- typed and backspaced back to identical: no asking ---
typewrite("y")
sendkey("backspace")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 2, KEPT, WHITE) == KEPT, 15)
expect(d is not None, "the draft stands back at the kept words exactly")
sendkey("esc")
d = waitdump(window_gone, 15)
expect(d is not None,
       "Escape closed the window at once — a draft identical to the kept words asks nothing")

done()
