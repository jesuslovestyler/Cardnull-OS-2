# Stone 77 proof, boot 3: no card fitted. The
# shipped disc is booted at the BIOS door (the face
# of light) with the house's usual '-nic none': the
# desktop must rise whole and unbothered, and both
# new words — 'greet' and 'attend' — must answer,
# DECODED letter by letter against the system's
# own letter shapes (parsed here from
# src/font.nifla, the house way), that no network
# card stands in this machine: the same no-card
# answer 'net' and 'carry' give. The line is
# COUNTED, not merely found: one standing after
# 'greet', two after 'attend', so the second
# word's answer is proved its own and not the
# first's left standing.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict on the
# stone: this scenario says so and leaves by exit
# 2, and prove-stone77.sh relaunches it. Any other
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


def count_line(text, want, tries=16):
    """Count the kept-answer rows reading exactly
    `text`, over fresh dumps, until the count
    reaches `want`; give back the best count seen."""
    best = 0
    for _ in range(tries):
        d = dump()
        if d is None or d[0] != 1024:
            time.sleep(0.5)
            continue
        n = 0
        for row in range(33, 44):
            if decode(d, row, 7, text, LIGHT) == text:
                n += 1
        best = max(best, n)
        if best >= want:
            return best
        time.sleep(0.5)
    return best


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop rises whole and unbothered, with no card fitted")
if d:
    typewrite("greet")
    enter()
    n = count_line("No network card stands in this machine.", 1)
    expect(n >= 1,
           f"'greet' answers that no network card stands in this machine (lines read: {n})")
    typewrite("attend")
    enter()
    n = count_line("No network card stands in this machine.", 2)
    expect(n >= 2,
           f"'attend' answers the same, its own line standing second (lines read: {n})")

done()
