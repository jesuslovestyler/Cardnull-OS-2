# Stone 61 proof, boot 1: Escape closes the tunes
# window.
#
# The word 'tunes' opens the window forward, its
# chip on the bar. Escape — which before this
# stone had no closing for the fourteenth window
# at all — puts it away, chip and all, and the
# welcome window, open since the rising and
# forward before the tunes came, stands forward
# again in its place: the new block's first
# reckoning names the welcome first. The witness
# for the welcome is a positive one (Stone 56's
# lesson): its title bar blue at the place Stone
# 14's proof reads, repainted when it comes
# forward — never a behind window's stale dress.
# The word then opens the tunes a second time,
# and Escape puts it away a second time.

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


# The tunes window's place, as in Stone 51's proof.
GX, GY = 14, 32


def tunes_forward(d):
    return d is not None and d[0] == 1024 \
        and decode(d, GY, GX + 1, "Tunes", WHITE) == "Tunes"


def tunes_chip(d):
    return any(decode(d, r, c, "Tunes", WHITE) == "Tunes"
               for r in (46, 47) for c in range(0, 30))


def tunes_gone(d):
    return d is not None and d[0] == 1024 \
        and decode(d, GY, GX + 1, "Tunes", WHITE) != "Tunes" \
        and not tunes_chip(d)


def open_tunes():
    # The rising needs a breath before the keys
    # land (Stone 51's lesson, kept by Stone 55):
    # type, wait, and if the window has not stood
    # up, type once more.
    d = None
    for _try in range(2):
        typewrite("tunes")
        enter()
        d = waitdump(lambda d: tunes_forward(d), 20)
        if d is not None:
            break
    return d


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    # A wedged boot (the bench's SeaBIOS trouble)
    # means nothing else in this scenario can speak.
    done()

time.sleep(5)
d = open_tunes()
expect(d is not None, "the word 'tunes' opened the tunes window, forward")
expect(d is not None and tunes_chip(d),
       "the window's chip stands on the bar, forward")

# Escape closes it — the closing this stone adds.
sendkey("esc")
d = waitdump(lambda d: tunes_gone(d), 15)
expect(d is not None,
       "Escape put the tunes window away, chip and all")

# The succession: the welcome, open since the
# rising, stands forward again in the tunes'
# place — its title bar blue, repainted as it
# comes forward (Stone 14's place, Stone 56's
# positive-witness lesson).
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None,
       "the welcome stands forward again in the tunes' place")

# The word opens it a second time; Escape puts
# it away a second time.
d = open_tunes()
expect(d is not None, "the word 'tunes' opened the window a second time")
expect(d is not None and tunes_chip(d),
       "the window's chip stands on the bar again")
sendkey("esc")
d = waitdump(lambda d: tunes_gone(d), 15)
expect(d is not None,
       "Escape put the tunes window away a second time, chip and all")

done()
