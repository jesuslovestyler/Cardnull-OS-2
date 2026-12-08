# Stone 64 proof, boot 1: a feather with a face. The
# shipped disc is booted at the BIOS door (the face of
# light), the word 'face' is typed, and the feather
# window's painted pixels are DECODED letter by letter
# against the system's own letter shapes (parsed here
# from src/font.nifla, the featherpaint way): the face
# standing in the window must be the FACE FEATHER's own
# painting — its name and its invitation, in its white
# on green — not the welcome feather's, whose lines are
# different words.
#
# Then the keys: a letter is sent ('a'), and the answer
# line the feather paints must name it, with the count
# line standing at 1; a second letter ('b') must be
# named in its turn, with the count at 2. The count can
# only stand at 2 if the feather's keeping — laid in
# the painted cells' row 0, which no window shows —
# survived across two separately card-checked visits:
# the doorstep is wiped and the feather's heap is fresh
# at every visit, so nothing else could carry it.
#
# Then the gate: Escape closes the feather window, the
# word 'hello' is typed and answered in the terminal
# exactly as it always is — the letter diversion is
# fully gated on the face standing forward, and leaves
# no trace when it does not.
#
# The door's honesty stands behind all of it (Stone
# 64's record): there is no interrupt service door in
# this system and none was built — every visit here
# travels the feather door as it has stood since
# Stone 5, a card-checked call at the doorstep, the
# host carrying each letter across the desk as the
# number 2000 plus the letter's byte.

import re

BLUE = (0, 0, 170)
GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GRAY = (170, 170, 170)

# The system's letter shapes, from its own font file:
# the shape for the letter of code c stands at
# (c - 32) * 8, eight row-bytes, the leftmost pixel the
# row's high bit.
_vals = {}
for _m in re.finditer(r"block\[(\d+)\] = (\d+)",
                      open("src/font.nifla").read()):
    _vals[int(_m.group(1))] = int(_m.group(2))
GLYPHS = {}
for _code in range(32, 127):
    GLYPHS[_code] = tuple(_vals.get((_code - 32) * 8 + _r, 0)
                          for _r in range(8))


def cell_bitmap(d, cx, cy, ink):
    """One letter cell's 8x8 pattern: the ink pixels at
    the centers of the cell's doubled font pixels."""
    rows = []
    for r in range(8):
        v = 0
        for c in range(8):
            if pixel(d, cx + 2 * c + 1, cy + 2 * r + 1) == ink:
                v |= 1 << (7 - c)
        rows.append(v)
    return tuple(rows)


def decode(d, prow, pcol, text, ink):
    """The writing painted at (prow, pcol), read cell by
    cell against the letter shapes — as many cells as
    the expected text holds."""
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


# The feather window's place on this face (1024x768,
# sixty-four cells across): fifty-four wide, centered —
# its left at cell 5, its top at the layout's row for
# the text face's row 14 (cell row 26). The panel's
# cells stand at rows 28 to 32, columns 6 to 57; the
# feather's lines stand at panel rows 16 to 19, which
# the window carries to face rows 29 to 32, their
# writing beginning two cells in from the panel's left
# edge, at face column 8.
GX, GY = 5, 26

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
expect(d is not None, "the desktop is drawn")
if d:
    typewrite("face")
    enter()
    d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000, 25)
    expect(d is not None, "the face feather's visit is shown: its green panel as light")
if d:
    time.sleep(1)
    d = dump()
    line1 = decode(d, GY + 3, GX + 3, "I am the face feather.", WHITE)
    expect(line1 == "I am the face feather.",
           f"the face is the feather's own painting: its name reads whole (read: {line1!r})")
    line2 = decode(d, GY + 4, GX + 3, "Press a letter and I will answer.", WHITE)
    expect(line2 == "Press a letter and I will answer.",
           f"the invitation reads whole (read: {line2!r})")
    line3 = decode(d, GY + 5, GX + 3, "No letter yet.", WHITE)
    expect(line3 == "No letter yet.",
           f"the answer line stands at no letter yet (read: {line3!r})")
    line4 = decode(d, GY + 6, GX + 3, "Letters answered: 0", WHITE)
    expect(line4 == "Letters answered: 0",
           f"the count line stands at none answered (read: {line4!r})")

    # The first letter: 'a' is carried across the desk,
    # and the feather answers it in its own painting.
    sendkey("a")
    said = None
    for _ in range(10):
        time.sleep(0.5)
        d = dump()
        if d is not None:
            said = decode(d, GY + 5, GX + 3, "You pressed: a", WHITE)
            if said == "You pressed: a":
                break
    expect(said == "You pressed: a",
           f"the answer line names the first letter (read: {said!r})")
    cnt = decode(d, GY + 6, GX + 3, "Letters answered: 1", WHITE)
    expect(cnt == "Letters answered: 1",
           f"the count stands at 1 (read: {cnt!r})")

    # The second letter: 'b', and the count at 2 — which
    # can only stand if the keeping survived in the
    # cells across two separately checked visits.
    sendkey("b")
    said = None
    for _ in range(10):
        time.sleep(0.5)
        d = dump()
        if d is not None:
            said = decode(d, GY + 5, GX + 3, "You pressed: b", WHITE)
            if said == "You pressed: b":
                break
    expect(said == "You pressed: b",
           f"the answer line names the second letter (read: {said!r})")
    cnt = decode(d, GY + 6, GX + 3, "Letters answered: 2", WHITE)
    expect(cnt == "Letters answered: 2",
           f"the count stands at 2 — the keeping survived across visits (read: {cnt!r})")

    # The gate: Escape closes the feather window, and
    # the typing answers 'hello' exactly as it always
    # has — no letter is diverted, no trace is left.
    sendkey("esc")
    time.sleep(0.8)
    d = dump()
    expect(d is not None and count(d, GREEN) < 1000,
           "Escape closed the feather window: its green panel is gone")
    typewrite("hello")
    enter()
    said = None
    for _ in range(8):
        sendkey("tab")
        time.sleep(0.6)
        d = dump()
        if d is None:
            continue
        if decode(d, 32, 6, "Terminal", WHITE) != "Terminal":
            continue
        for row in range(33, 44):
            got = decode(d, row, 7, "Hello. It is good to see you.", GRAY)
            if got == "Hello. It is good to see you.":
                said = got
                break
        if said is not None:
            break
    expect(said == "Hello. It is good to see you.",
           f"after the face is gone, 'hello' is answered in the terminal as always (read: {said!r})")

done()
