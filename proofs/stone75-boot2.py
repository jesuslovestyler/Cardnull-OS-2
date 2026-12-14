# Boot 2 of Stone 75's proof: THE SWAPPED
# SIGNATURE — Stone 74's named limit, closed. A
# variant of the shipped welcome feather whose
# signature line carries the PAINT feather's
# signature (the making is in prove-stone75.sh,
# exactly as prove-stone74.sh built it): a true
# signature by the maker's own hand, of exactly the
# signature's shape — but made over the paint
# feather's bytes, not this one's. Its checksum
# reckons true and its seal reckons true; Stone
# 74's door let it in on the seal, and its boot 3
# proved that limit in pixels. This door reckons
# the signature after the seal, finds it false for
# these bytes, and refuses in the signature's own
# plain words; no feather panel stands in the
# pixels, and the Shield's reckoning moves to one
# turned away, none let in.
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


SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn")

typewrite("feather")
enter()
# The feather window comes forward, but no visit
# stands in it: the door reckoned the swapped
# feather's checksum and seal true — they are
# honest there — and its maker's signature false
# for these bytes, and turned it away.
d = waitdump(lambda d: d is not None
             and decode(d, 26, 6, "Feather", WHITE) == "Feather"
             and decode(d, 28, 7, "No feather has visited yet.", GRAY)
             == "No feather has visited yet.", 25)
expect(d is not None, "the swapped-signature feather never visited: the window still says so")
if d:
    expect(count(d, GREEN) < 1000,
           "no feather panel stands in the pixels")

said = terminal_line("The feather's maker's signature does not reckon")
expect(said == "The feather's maker's signature does not reckon",
       f"the refusal speaks the signature's own plain words (read: {said!r})")

typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield"
             and decode(d, SY + 12, SX + 2, "Feathers turned away: 1", BLACK)
             == "Feathers turned away: 1", 25)
expect(d is not None, "the Shield window's reckoning shows the swapped-signature feather turned away")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 0", BLACK)
    expect(said == "Feathers let in since this rising: 0",
           f"and none let in (read: {said!r})")

done()
