# Stone 69 proof, boot 3: no card fitted. The
# shipped disc is booted at the BIOS door (the face
# of light) with the house's usual '-nic none': the
# desktop must rise whole and unbothered — the
# card's raising found nothing and held nothing —
# and the word 'carry' must answer, DECODED letter by
# letter against the system's own letter shapes
# (parsed here from src/font.nifla, the house way),
# that no network card stands in this machine.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict on the
# stone: this scenario says so and leaves by exit 2,
# and prove-stone68.sh relaunches it. Any other
# failure is a failure.

import re
import sys

BLUE = (0, 0, 170)
LIGHT = (170, 170, 170)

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


def find_line(text):
    """The terminal's kept answers stand at rows 33
    to 43, two cells in from the terminal window's
    left at cell 5 — scan them all for the line read
    exactly, over a few fresh dumps."""
    for _ in range(10):
        d = dump()
        if d is None or d[0] != 1024:
            time.sleep(0.5)
            continue
        for row in range(33, 44):
            if decode(d, row, 7, text, LIGHT) == text:
                return text
        time.sleep(0.5)
    return None


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop rises whole and unbothered, with no card fitted")
if d:
    typewrite("carry")
    enter()
    said = find_line("No network card stands in this machine.")
    expect(said == "No network card stands in this machine.",
           f"'carry' answers that no network card stands in this machine (read: {said!r})")

done()
