# Boot 1 of Stone 95's proof: new-word cards run.
# The shipped disc is booted at the BIOS door (the
# face of light), and all four feathers are visited
# — the welcome feather by its word, then paint,
# calculator and face by theirs — each received
# through the feather door, its card read, its
# checksum reckoned, its maker's seal reckoned from
# the 64-hex 'signature:' line Stone 95 writes, and
# its true signature from the 128-hex one, before it
# runs. Each visit stands in its own witness, and
# the Shield window's reckoning at the end tells
# the whole story: four let in, none turned away.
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

# The paint feather, by its word.
typewrite("paint")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, 36, 8, "Color: Red", WHITE) == "Color: Red", 25)
expect(d is not None, "the paint feather visited: its window names its first color")
sendkey("esc")
time.sleep(0.8)

# The calculator feather, by its word. (The key's
# place is reckoned as Stone 30 reckons it: the
# window carries the feather's cells with an offset.)
typewrite("calculator")
enter()
KX, KY = (35 - 8) * 16 + 8, (13 + 24) * 16 + 8
d = waitdump(lambda d: d is not None and pixel(d, KX, KY) == PURPLE, 25)
expect(d is not None, "the calculator feather visited: its keys stand painted")
if d:
    said = decode(d, 34, 8, "Press the keys to reckon a sum.", WHITE)
    expect(said == "Press the keys to reckon a sum.",
           f"the calculator feather's invitation reads whole (read: {said!r})")
sendkey("esc")
time.sleep(0.8)

# The face feather, by its word.
typewrite("face")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000
             and decode(d, GY + 3, GX + 3, "I am the face feather.", WHITE)
             == "I am the face feather.", 25)
expect(d is not None, "the face feather visited: its own face stands in the window")
sendkey("esc")
time.sleep(0.8)

# The Shield's reckoning: four let in, none turned away.
typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield", 25)
expect(d is not None, "the word 'shield' opened the Shield window")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 4", BLACK)
    expect(said == "Feathers let in since this rising: 4",
           f"the reckoning shows all four feathers let in (read: {said!r})")
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
