# Stone 52 proof, boot 4: no second adapter fitted,
# no disk. There is no second head to read, and the
# desktop stands exactly as before. The settings
# window's new choice stands on the desktop with no
# companion anywhere: "The day's verse" picked, and
# a press on "The kept picture" turns the pick and
# leaves the desktop whole — the choice is the
# desktop's own, and the screen that is not there
# changes nothing.

import re
import time

BLUE = (0, 0, 170)
GRAY = (170, 170, 170)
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


def park():
    move_to(60, 60)


GX, GY = 5, 27

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 3000, 90)
expect(d is not None, "the desktop stands exactly as before, with no second adapter")
if d is None:
    done()
expect(dump2("vga2") is None, "there is no second head to read")
if d:
    said = decode(d, 2, 4, "Files", WHITE)
    expect(said == "Files",
           f"the Files icon's name reads (read: {said!r})")

time.sleep(2)
d = None
for _try in range(2):
    typewrite("settings")
    enter()
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, GY + 15, GX + 4, "The day's verse", WHITE)
                 == "The day's verse", 20)
    if d is not None:
        break
expect(d is not None, "the settings window's new choice stands with no companion anywhere")
click((GX + 4) * 16 + 8, (GY + 16) * 16 + 8)
park()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, GY + 16, GX + 4, "The kept picture", WHITE)
             == "The kept picture", 15)
expect(d is not None, "a press on 'The kept picture' turned the pick, no companion standing")
if d:
    said = decode(d, 2, 4, "Files", WHITE)
    expect(said == "Files",
           f"the desktop stands whole after the press (read: {said!r})")
expect(dump2("vga2") is None, "there is still no second head")

done()
