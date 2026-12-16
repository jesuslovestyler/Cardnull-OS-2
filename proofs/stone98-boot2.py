# Stone 98 proof, boot 2: the editor asks before
# letting go — LET IT GO. No disk is fitted.
#
# A new note "xyz" is written in the editor; Escape
# raises the close asking (its words DECODED, as in
# boot 1); a press on "Let it go" closes the window,
# and the editor opened afresh holds no "xyz": its
# picking way says no notes are kept yet — the draft
# was thrown away, and nothing reached the page.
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


# The editor's place, as in boot 1: left cell 5, top
# row 32; the writing heading at GY+2, the draft at
# GY+3; the close asking's heading at GY+2, its
# choices at GX+4 on GY+5, GY+6, GY+7; the picking
# way's new-note entry at GY+3, its notes at GY+4
# onward, and "No notes are kept yet." at GY+5 when
# the page stands empty.
GX, GY = 5, 32
ASK = "These words are not kept yet."
DRAFT = "xyz"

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
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, "Write your note:", GRAY)
             == "Write your note:", 15)
expect(d is not None, "the editor stands in its writing way over a new note")

typewrite(DRAFT)
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 2, DRAFT, WHITE) == DRAFT, 15)
expect(d is not None, "the typed words stand as the draft in the window")

sendkey("esc")
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, ASK, GRAY) == ASK, 15)
expect(d is not None, "Escape raised the close asking over the draft")
if d:
    said = decode(d, GY + 3, GX + 2, DRAFT, WHITE)
    expect(said == DRAFT,
           f"the asking shows the draft's own words (read: {said!r})")

# --- LET IT GO by press: the window closes, the draft gone ---
click(200, (GY + 6) * 16 + 8)
park()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2, ASK, GRAY) != ASK
             and pixel(d, 600, 600) == BLACK, 15)
expect(d is not None, "a press on 'Let it go' closed the window")

typewrite("editor")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 2, GX + 2,
                        "Pick a note, then press Enter to write it:", GRAY)
             == "Pick a note, then press Enter to write it:", 15)
expect(d is not None, "the editor opened afresh in its picking way")
if d:
    said = decode(d, GY + 4, GX + 4, DRAFT, GRAY)
    expect(said == " " * len(DRAFT),
           "no 'xyz' note stands in the picking list — the draft was let go")
    said = decode(d, GY + 5, GX + 2, "No notes are kept yet.", GRAY)
    expect(said == "No notes are kept yet.",
           f"the window says no notes are kept yet (read: {said!r})")

done()
