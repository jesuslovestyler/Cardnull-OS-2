# Stone 52 proof, boot 3: boot 2's disk again, a
# second adapter fitted. The press in boot 2 wrote
# the choice through to the disk's card, so the
# companion rises already on the picture page — the
# Red and Blue cells standing at their companion
# places with no choosing done this sitting — and
# the settings window shows "The kept picture"
# standing picked from the card. And when the
# minute turns, the page is painted again: the
# clock's face shows a new minute and the picture
# stands whole under it.

import re
import time

BLUE = (0, 0, 170)
RED = (170, 0, 0)
DBLUE = (0, 0, 170)
GRAY = (170, 170, 170)
WHITE = (255, 255, 255)
PALE = (200, 216, 220)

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


def dec2(d, y, sc, text):
    n = len(text)
    x0 = (1024 - n * 8 * sc) // 2
    out = []
    for i in range(n):
        rows = []
        for r in range(8):
            v = 0
            for c in range(8):
                if pixel(d, x0 + (i * 8 + c) * sc + sc // 2,
                         y + r * sc + sc // 2) == PALE:
                    v |= 1 << (7 - c)
            rows.append(v)
        bm = tuple(rows)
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


GX, GY = 5, 27
REDC = (8 + 14 * 21 + 10, 280 + 2 * 42 + 21)
BLUEC = (8 + 4 * 21 + 10, 280 + 1 * 42 + 21)

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 3000, 90)
expect(d is not None, "the main desktop stands with a second adapter fitted")
if d is None:
    done()

d2 = None
for _ in range(60):
    d2 = dump2("vga2")
    if d2 is not None and d2[0] == 1024 and d2[1] == 768:
        break
    time.sleep(0.5)
expect(d2 is not None and d2[0] == 1024 and d2[1] == 768,
       "the second head stands at 1024 by 768")
if d2 and d2[0] == 1024:
    expect(pixel(d2, *REDC) == RED,
           "the companion rises on the picture: the Red cell stands, the choice kept on the disk")
    expect(pixel(d2, *BLUEC) == DBLUE,
           "the Blue cell stands beside it")

# The settings window shows the choice the card
# kept, with no choosing done this sitting.
time.sleep(2)
d = None
for _try in range(2):
    typewrite("settings")
    enter()
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, GY + 16, GX + 4, "The kept picture", WHITE)
                 == "The kept picture", 20)
    if d is not None:
        break
expect(d is not None, "the settings window shows 'The kept picture' standing picked from the card")
if d:
    said = decode(d, GY + 15, GX + 4, "The day's verse", GRAY)
    expect(said == "The day's verse",
           f"the day's verse stands unpicked (read: {said!r})")

# When the minute turns, the page is painted again
# over the picture.
clk = dec2(d2, 215, 2, "00:00:00")
shape = (len(clk) == 8 and clk[2] == ":" and clk[5] == ":"
         and clk[3:5].isdigit())
expect(shape, f"the clock's face stands on the picture page (read: {clk!r})")
if shape:
    firstminute = clk[3:5]
    turned = None
    for _ in range(24):
        time.sleep(5)
        d2 = dump2("vga2")
        if d2 is None or d2[0] != 1024:
            continue
        clk2 = dec2(d2, 215, 2, "00:00:00")
        if (len(clk2) == 8 and clk2[2] == ":" and clk2[5] == ":"
                and clk2[3:5].isdigit() and clk2[3:5] != firstminute):
            turned = clk2
            break
    expect(turned is not None,
           f"the page is painted again when the minute turns ({clk!r} -> {turned!r})")
    if turned is not None and d2 is not None:
        expect(pixel(d2, *REDC) == RED,
               "the picture stands whole under the new minute")

done()
