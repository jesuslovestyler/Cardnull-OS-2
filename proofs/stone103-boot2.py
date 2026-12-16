# Boot 2 of Stone 103's proof: the berths are real.
# A variant disc — laid by prove-stone103.sh with two
# inert dummy files in the berths, a pictures dummy of
# 40,000 bytes (too long for one 32 KiB window: it
# rides two) and a tunes dummy of 9,000 bytes — is
# booted at the BIOS door. The doorman must carry both
# dummies through the staging window into the modules'
# row, name them in the table's eighth and ninth
# entries, and hand over a whole machine: the desktop
# rises, and the sisters standing before the berths in
# the row — the welcome feather at its head and Chirpy
# at its end — visit exactly as on the shipped disc,
# which is the proof the row was laid true and the
# berths' carrying broke nothing before them. The
# dummies are inert: no card stands at their heads,
# the kernel routes nothing to them, and no feather
# answers for them in this stone.
#
# A boot the bench's SeaBIOS wedged (720x400) is no
# verdict: this scenario leaves by exit 2 and the
# proof relaunches it.

import re
import sys

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 170, 0)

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


def desktop():
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and count(d, BLUE) > 5000, 40)
    if d is None:
        d = dump()
        if d is not None and d[0] == 720:
            print("WEDGED: SeaBIOS left the boot in its text mode")
            sys.exit(2)
    return d


GX, GY = 5, 26
SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn on the berth-carrying disc")

# The welcome feather, at the row's head.
typewrite("feather")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000, 25)
expect(d is not None, "the welcome feather visited on the berth-carrying disc")
if d:
    said = decode(d, GY + 4, GX + 3,
                  "Hello. I am a small program, here as a feather.", WHITE)
    expect(said == "Hello. I am a small program, here as a feather.",
           f"the welcome feather's own line reads whole (read: {said!r})")
sendkey("esc")
time.sleep(0.8)

# Chirpy, at the row's end, just before the berths:
# her visit proves her own laying — and the row's —
# survived the berths' carrying after her.
typewrite("chirpy")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000
             and decode(d, GY + 3, GX + 3,
                        "I am Chirpy, the browser feather.", WHITE)
             == "I am Chirpy, the browser feather.", 25)
expect(d is not None, "the Chirpy feather visited on the berth-carrying disc")
sendkey("esc")
time.sleep(0.8)

# The Shield's reckoning: the two sisters let in,
# none turned away — and nothing let in for the
# inert dummies, which no door was ever asked to open.
typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield", 25)
expect(d is not None, "the word 'shield' opened the Shield window")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 2", BLACK)
    expect(said == "Feathers let in since this rising: 2",
           f"the reckoning shows the two sisters let in (read: {said!r})")
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
