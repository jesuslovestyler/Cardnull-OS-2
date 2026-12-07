# Stone 54 proof, boot 1: the Drag Healed. The
# shipped disc is booted at the BIOS door and two
# windows are dragged by their title bars with the
# harness's own hand, slow and fast:
#
#   The files window (opened by its typed word,
#     standing at left cell 5, top row 29) is taken
#     hold of at (400, 472): the press itself is
#     witnessed first — the title still standing
#     after the button goes down, where the
#     unmended tree wedged inside the press and
#     never painted again. Four settled moves of
#     (20, -40) carry it up and right; midway the
#     title is decoded at (24, 8), and after the
#     release it stands at (19, 11), the exact
#     reckoning of the press point's offsets.
#   The help window (opened by its word, standing
#     at left 5, top 30) is dragged by a FAST burst
#     — the harness's unsettled words pouring the
#     pointer's road at full speed, (200, -288) in
#     three bursts — and is found standing, moved
#     up and right, the machine answering after:
#     Escape closes it.
#   The files window is then brought forward by a
#     press on its dragged title bar and closed by
#     a press on its close mark at its dragged
#     place — the close that hung on the press road
#     since Stone 51 — and asked for again by its
#     word, and found standing at the place the
#     drag left it, the desktop alive throughout.

import re
import time

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)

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


def find_word(d, word):
    hits = []
    for row in range(10, 46):
        for col in range(0, 59):
            if decode(d, row, col, word, WHITE) == word:
                hits.append((row, col))
    return hits


CUR = [506, 378]


def move_to(x, y):
    while CUR[0] != x or CUR[1] != y:
        dx = max(-61, min(61, x - CUR[0]))
        dy = max(-61, min(61, y - CUR[1]))
        mousemove(dx, dy)
        CUR[0] += dx
        CUR[1] += dy


def drag_by(dx, dy):
    mousemove(dx, dy)
    CUR[0] += dx
    CUR[1] += dy


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
expect(d is not None, "the desktop is drawn")

# The files window, by its word.
typewrite("files")
enter()
d = waitdump(lambda d: d is not None
             and (29, 6) in find_word(d, "Files"), 25)
expect(d is not None, "the files window opened at (29, 6)")

# The moves alone are innocent: the title stands.
move_to(400, 472)
time.sleep(0.5)
d = dump()
expect((29, 6) in find_word(d, "Files"),
       "the files title stands after the pointer arrives")

# The press: the take-hold itself. On the unmended
# tree the machine wedged here and never painted
# again; the title must still stand.
mousebutton(1)
time.sleep(0.6)
d = dump()
expect((29, 6) in find_word(d, "Files"),
       "the files title stands after the press takes hold")

# Mid-drag: two settled moves of (20, -40).
drag_by(20, -40)
drag_by(20, -40)
time.sleep(0.6)
d = dump()
expect((24, 8) in find_word(d, "Files"),
       "the files title follows mid-drag at (24, 8)")

# The drop: two more moves, then the release.
drag_by(20, -40)
drag_by(20, -40)
mousebutton(0)
time.sleep(0.8)
d = dump()
expect((19, 11) in find_word(d, "Files"),
       "the files title rests at the dragged place (19, 11)")

# Put the files window away with Escape, so the
# typed word reaches the desktop's word road
# again (as the completeness walk does).
sendkey("esc")
d = waitdump(lambda d: d is not None
             and find_word(d, "Files") == [], 25)
expect(d is not None, "Escape puts the files window away")

# The help window, by its word.
typewrite("help")
enter()
d = waitdump(lambda d: d is not None
             and (30, 6) in find_word(d, "Help"), 25)
expect(d is not None, "the help window opened at (30, 6)")

# The fast burst: the pointer's road poured at
# full speed, no settling sleeps.
move_to(300, 488)
mousebutton_fast(1)
mousemove_fast(100, -100)
CUR[0] += 100
CUR[1] += -100
mousemove_fast(100, -100)
CUR[0] += 100
CUR[1] += -100
mousemove_fast(0, -88)
CUR[1] += -88
mousebutton_fast(0)
time.sleep(1.0)
d = dump()
help_hits = [(r, c) for (r, c) in find_word(d, "Help")
             if r <= 16 and c >= 9]
expect(len(help_hits) >= 1,
       "the help window stands moved up and right after "
       "the fast burst: %s" % (find_word(d, "Help"),))

# The machine answers after the flood.
sendkey("esc")
time.sleep(0.8)
d = dump()
expect([(r, c) for (r, c) in find_word(d, "Help") if c >= 7] == [],
       "Escape closes the help window after the fast drag")

# Ask for the files window again: it reopens at
# the place the drag left it.
typewrite("files")
enter()
d = waitdump(lambda d: d is not None
             and (19, 11) in find_word(d, "Files"), 25)
expect(d is not None,
       "the files window reopens at its dragged place "
       "(19, 11)")

# Resync the pointer at the corner: the fast
# burst may have outrun the guest's packet road,
# so drive the pointer hard into the top-left
# clamp, where both reckonings agree again.
for _ in range(20):
    mousemove(-61, -61)
CUR[0] = 0
CUR[1] = 0
time.sleep(0.5)

# Bring files forward by its dragged title bar,
# then close it by its close mark at the dragged
# place — the close that hung since Stone 51.
move_to(400, 312)
mousebutton(1)
time.sleep(0.4)
mousebutton(0)
time.sleep(0.6)
move_to(1000, 312)
mousebutton(1)
time.sleep(0.4)
mousebutton(0)
time.sleep(0.8)
d = dump()
expect(find_word(d, "Files") == [],
       "the close mark closes the files window at its "
       "dragged place")

# Ask for it again: it stands where the drag left
# it, and the desktop is alive.
typewrite("files")
enter()
d = waitdump(lambda d: d is not None
             and (19, 11) in find_word(d, "Files"), 25)
expect(d is not None,
       "the files window reopens at the place the drag "
       "left it")

done()
