# Boot 2 of Stone 95's proof: THE OLD WORD. A
# variant of the shipped welcome feather whose seal
# line's word is rewritten from 'signature:' back to
# 'seal:', its value untouched (the making is in
# prove-stone95.sh). Neither the seal nor the
# signature covers the card word itself — both cover
# the maker value and then the program bytes — so
# this card's reckonings stand exactly as they stood
# before Stone 95, and the door honors the old word:
# the feather is let in, its panel stands, and the
# Shield's reckoning shows one let in, none turned
# away.
#
# A wedged SeaBIOS boot leaves by exit 2, as in
# boot 1.

import re
import sys

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 170, 0)
GRAY = (170, 170, 170)
PURPLE = (170, 0, 170)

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


def cell_center(row, col):
    return (col * 16 + 8, row * 16 + 8)


def cell_pixel(d, row, col):
    x, y = cell_center(row, col)
    return pixel(d, x, y)


def desktop():
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and count(d, BLUE) > 5000, 40)
    if d is None:
        d = dump()
        if d is not None and d[0] == 720:
            print("WEDGED: SeaBIOS left the boot in its text mode")
            sys.exit(2)
    return d


def terminal_line(needle):
    """Cycle the windows with Tab until the terminal
    stands forward, then scan its answer rows for the
    needle's first line (Stone 64's way)."""
    for _ in range(8):
        sendkey("tab")
        time.sleep(0.6)
        d = dump()
        if d is None:
            continue
        if decode(d, 32, 6, "Terminal", WHITE) != "Terminal":
            continue
        for row in range(33, 44):
            got = decode(d, row, 7, needle, GRAY)
            if got == needle:
                return got
    return None


# The feather window's place, as Stone 64 keeps it.
GX, GY = 5, 26
# The Shield window's place, as Stone 42 keeps it.
SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn")

# The welcome feather, by its word.
typewrite("feather")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000, 25)
expect(d is not None, "the welcome feather visited: its green panel stands")
if d:
    said = decode(d, GY + 4, GX + 3,
                  "Hello. I am a small program, here as a feather.", WHITE)
    expect(said == "Hello. I am a small program, here as a feather.",
           f"the welcome feather's own line reads whole (read: {said!r})")
sendkey("esc")
time.sleep(0.8)

# The Shield's reckoning: one let in, none turned away.
typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield", 25)
expect(d is not None, "the word 'shield' opened the Shield window")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 1", BLACK)
    expect(said == "Feathers let in since this rising: 1",
           f"the reckoning shows the old-word feather let in (read: {said!r})")
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
