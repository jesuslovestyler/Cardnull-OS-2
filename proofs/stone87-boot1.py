# Stone 87 proof, boot 1: the keys belong to the
# focused window.
#
# Tyler's word from his UTM witness of December 14,
# 2026: "can you make it so when you click the screen
# and type it doesnt go to terminal?" Until this
# stone, every letter typed anywhere went to the
# face's one typing line — Stone 38 even raised the
# terminal at a line's first key, wherever the user
# stood. Now the typing line is the terminal's alone:
# letters, Backspace, and a line's Enter reach it
# only while the keys stand with the terminal. The
# keys are taken by one gesture alone — a press on
# the bare ground gives them to the desktop itself —
# and they come home by a press on the terminal or
# by Escape.
#
# The session walked here:
#   1. at the rising, the keys stand with the
#      terminal as they always have: 'usb' is typed
#      and answered in the terminal's keeping;
#   2. a press on the bare ground (the picture at the
#      screen's right edge, clear of every window and
#      icon), then 'calculator' typed and Entered:
#      NOTHING opens — the word never reaches the
#      line (before this stone, the calculator opens);
#   3. a press on the terminal window's body, then
#      'calculator' typed and Entered: the calculator
#      opens — the face's words work when the
#      terminal is genuinely in use;
#   4. the calculator's 7 key still reckons, then a
#      press on the bare ground takes the keys even
#      with the window open: 'usb' typed and Entered
#      adds no second answer to the terminal's
#      keeping (read once Escape has closed the
#      calculator and revealed it); and Escape
#      brings the keys home — 'usb' typed again,
#      with no click at all, is answered again.

import re
import time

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


def decode_row(d, prow, pcol, n, ink):
    out = []
    for i in range(n):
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


def usb_answers(d):
    """How many of the terminal's kept lines carry the
    'usb' answer, read in its window (top row 32, its
    lines from the row under the title)."""
    n = 0
    for prow in range(33, 46):
        if "No USB keyboard is plugged in." in decode_row(d, prow, 7, 48, GRAY):
            n += 1
    return n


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
    time.sleep(0.3)
    mousebutton(1)
    time.sleep(0.4)
    mousebutton(0)
    time.sleep(0.6)


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
expect(d is not None, "the desktop is drawn")

# ---- 1: the rising's words work, as always ----
typewrite("usb")
enter()
d = waitdump(lambda d: d is not None and usb_answers(d) >= 1, 20)
expect(d is not None,
       "at the rising, 'usb' is answered in the terminal")

# ---- 2: a ground press, and typing goes nowhere ----
click(990, 400)
typewrite("calculator")
enter()
time.sleep(1.5)
d = dump()
expect(decode(d, 32, 6, "Calculator", WHITE) != "Calculator",
       "after a press on the bare ground, the typed word opens nothing")
expect(usb_answers(d) == 1,
       "the ground-typed word added nothing to the terminal")

# ---- 3: the terminal clicked, and the words work ----
click(400, 560)
typewrite("calculator")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, 32, 6, "Calculator", WHITE) == "Calculator", 25)
expect(d is not None,
       "with the terminal focused, 'calculator' opens the calculator")

# ---- 4: the ground takes the keys even with a
# window open; Escape brings them home ----
# The calculator stands open (summoned by the word
# in stage 3). A press on its 7 key still reckons —
# working in a window is untouched by this stone —
# and the keys still stand with the terminal. Then
# the bare ground at the desktop's right is pressed,
# and the keys are the desktop's: 'usb' typed now
# must not be answered. The reckoning is read once
# Escape has closed the calculator and revealed the
# terminal (they share the first place): under the
# old road the answer would stand in its keeping;
# under the new one it was never taken, and the
# keeping holds the one answer from stage 1 alone.
# And Escape itself brings the keys home: 'usb'
# typed again, with no click at all, is answered
# again.
time.sleep(0.8)
click(168, 600)
time.sleep(0.8)
d = dump()
expect(decode(d, 35, 9, "7", BLACK) == "7",
       "the press on the calculator's 7 key reckons")
click(990, 400)
time.sleep(0.6)
typewrite("usb")
enter()
time.sleep(1.5)
sendkey("esc")
time.sleep(1.0)
d = dump()
expect(usb_answers(d) == 1,
       "typed after the ground was pressed, 'usb' is not answered")
typewrite("usb")
enter()
d = waitdump(lambda d: d is not None and usb_answers(d) >= 2, 20)
expect(d is not None,
       "after Escape, the keys are home and 'usb' is answered again")

done()
