# Boot 2 of Stone 104's proof: a keeping disk
# stands in the machine, holding one kept picture
# named "garden" (prove-stone104.sh lays it: the
# canvas ground everywhere but JESUS in white on
# blue on the canvas's first row, a white X on
# green, a white Z on red, and one empty cell on
# green ground). The word 'pictures' opens the
# feather's window; the host couriers the kept
# picture into the feather's keeping, and the
# feather paints it. What stands on the glass is
# reckoned against the disk's own picture store,
# byte for byte: every canvas cell's letter is
# DECODED from the glass and compared with the
# store's letter, and every empty cell's ground
# is read at its center and compared with the
# store's color.
#
# A boot the bench's SeaBIOS wedged (720x400) is
# no verdict: this scenario leaves by exit 2 and
# the proof relaunches it.

import os
import re
import sys

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)

# The face's palette for a color byte's ground
# half (the low eight grounds), as the proofs
# have always read them off this glass.
GROUNDS = [(0, 0, 0), (0, 0, 170), (0, 170, 0), (0, 170, 170),
           (170, 0, 0), (170, 0, 170), (170, 85, 0), (170, 170, 170)]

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


# The pictures window's place, as in boot 1.
GX, GY = 5, 32

with open(os.environ["PIC104_EXPECT"], "rb") as f:
    BODY = f.read()
expect(len(BODY) == 1144, "the expected picture store stands ready")


def store_cell(r, c):
    off = (r * 52 + c) * 2
    return BODY[off], BODY[off + 1]


d = desktop()
expect(d is not None, "the desktop is drawn")

typewrite("pictures")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 3, "Picture: garden", WHITE)
             == "Picture: garden", 25)
expect(d is not None,
       "the word 'pictures' opened the window and the kept picture's name stands in it")
if d:
    said = decode(d, GY + 2, GX + 3, "I am the pictures feather.", WHITE)
    expect(said == "I am the pictures feather.",
           f"the feather's own name stands in its window (read: {said!r})")
    # The canvas, cell for cell against the store:
    # canvas cell (cr, cc) is the store's region
    # cell (4 + cr, 2 + cc), and it stands on the
    # glass at (GY + 6 + cr, GX + 3 + cc) — the
    # window's place, plus its frame's two rows,
    # plus the feather region's own offset.
    bad = []
    for cr in range(7):
        for cc in range(48):
            letter, attr = store_cell(4 + cr, 2 + cc)
            srow, scol = GY + 6 + cr, GX + 3 + cc
            if letter == 32:
                want = GROUNDS[(attr // 16) % 8]
                got = cell_pixel(d, srow, scol)
                if got != want:
                    bad.append((cr, cc, f"ground {got!r} != {want!r}"))
            else:
                got = decode(d, srow, scol, chr(letter), WHITE)
                if got != chr(letter):
                    bad.append((cr, cc, f"letter {got!r} != {chr(letter)!r}"))
    expect(not bad,
           f"the canvas stands cell for cell as the store holds it (first misses: {bad[:4]})")

done()
