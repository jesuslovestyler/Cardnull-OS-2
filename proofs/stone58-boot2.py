# Stone 58 proof, boot 2: the stick road stands
# with the USB keyboard attached.
#
# The same disc's bytes behind a master boot
# record, the stick image presented as a USB
# hard disc, and the USB keyboard on the xHCI
# controller — the very device whose presence
# wedges the CD road in boot 1. SeaBIOS survives
# this road, Cardnull's doorman runs, and the
# desktop rises and answers: the word 'tunes'
# opens its window, and the bar's clock is seen
# to advance, the machine alive with the USB
# keyboard standing on its controller.
import time
import re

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


def decode(d, prow, pcol, n, ink):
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


GX, GY = 14, 32

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None,
       "the desktop rises on the stick road with the USB "
       "keyboard on the xHCI controller")
if d is None:
    done()

bar1 = decode(d, 47, 24, 40, WHITE)
time.sleep(5)
d = None
for _try in range(2):
    typewrite("tunes")
    enter()
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, GY, GX + 1, 5, WHITE) == "Tunes",
                 20)
    if d is not None:
        break
expect(d is not None, "the machine answers its word, "
       "the USB keyboard standing attached")

time.sleep(3)
d = dump()
bar2 = decode(d, 47, 24, 40, WHITE) if d else ""
expect(bar1 != bar2,
       "the bar's clock advances, the machine alive")

done()
