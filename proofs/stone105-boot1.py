# Boot 1 of Stone 105's proof: the tunes feather.
# The word 'hymns' opens the feather window — the
# window the tunes feather shares with its sisters,
# not the host's tunes window — and the feather
# visits through the door: its name stands in its
# own painting, DECODED, and the three hymns stand
# by name beneath it, DECODED, the pick's '>' mark
# standing on the first hymn's row. The figure '2'
# is carried to the feather as a key visit, and
# the mark moves to the second hymn's row, DECODED.
# Then Enter — the singing key, claimed by the host
# while the feather's face stands forward — asks
# the singing visit (gift 6000): the feather paints
# "Singing: Jesus Loves Me", and the host sings its
# own playtune of the pick. The bench cannot hear
# (Stone 55's standing truth): what it proves is
# the singing's honest measurable shadow — the
# singing bracket's visits in their order, and the
# span the singing holds between them, measured by
# the clock against Jesus Loves Me's reckoned
# length (68 eighths and 25 breaths, about ten and
# a half seconds, as Stone 55 reckons it). When the
# singing ends, the sang visit (gift 6001) paints
# "Sang: Jesus Loves Me", DECODED. Escape closes
# the window, and the Shield reckons the whole
# conversation: 4 let in (the opening visit, the
# figure's visit, the singing visit, and the sang
# visit), 0 turned away.
#
# A boot the bench's SeaBIOS wedged (720x400) is
# no verdict: this scenario leaves by exit 2 and
# the proof relaunches it.

import re
import sys
import time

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


# The feather window's place, as Stone 64 keeps it:
# its left at cell 5, its top at cell row 26; the
# feather's lines stand at face rows GY+3 (its name)
# to GY+6 (the third hymn), their writing beginning
# at face column GX+3, the hymns' names at GX+5.
GX, GY = 5, 26
# The Shield window's place, as Stone 42 keeps it.
SX, SY = 5, 28

d = desktop()
expect(d is not None, "the desktop is drawn")

# The tunes feather, by its word.
typewrite("hymns")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, GY + 3, GX + 3, "I am the tunes feather.", WHITE)
             == "I am the tunes feather.", 25)
expect(d is not None, "the word 'hymns' opened the feather window with the tunes feather's own painting")
if d:
    for row, name in ((4, "Amazing Grace"), (5, "Jesus Loves Me"),
                      (6, "Joy to the World")):
        said = decode(d, GY + row, GX + 5, name, WHITE)
        expect(said == name,
               f"the hymn stands by name on its row (read: {said!r})")
    said = decode(d, GY + 4, GX + 3, ">", WHITE)
    expect(said == ">",
           f"the pick's mark stands on the first hymn's row (read: {said!r})")

    # The figure '2' chooses the second hymn: the
    # mark moves to its row, and leaves the first.
    sendkey("2")
    d = waitdump(lambda d: d is not None
                 and decode(d, GY + 5, GX + 3, ">", WHITE) == ">", 25)
    expect(d is not None, "the figure '2' moved the pick's mark to the second hymn's row")
    if d:
        said = decode(d, GY + 4, GX + 3, ">", WHITE)
        expect(said == " ",
               f"the mark left the first hymn's row (read: {said!r})")
        said = decode(d, GY + 5, GX + 5, "Jesus Loves Me", WHITE)
        expect(said == "Jesus Loves Me",
               f"the second hymn still stands by name (read: {said!r})")

    # Enter sings: the singing visit paints first,
    # then the host sings — the desktop held for
    # the tune's reckoned length — then the sang
    # visit paints. The bench measures the span
    # between the bracket's two paintings, the
    # singing's honest shadow (it cannot hear).
    enter()
    tsing = None
    t0 = time.time()
    while time.time() - t0 < 20:
        d = dump()
        if d is not None and decode(d, GY + 3, GX + 3,
                                    "Singing: Jesus Loves Me", WHITE) \
                == "Singing: Jesus Loves Me":
            tsing = time.time()
            break
        time.sleep(0.25)
    expect(tsing is not None, "the singing visit painted 'Singing: Jesus Loves Me'")
    tsang = None
    while time.time() - t0 < 40:
        d = dump()
        if d is not None and decode(d, GY + 3, GX + 3,
                                    "Sang: Jesus Loves Me", WHITE) \
                == "Sang: Jesus Loves Me":
            tsang = time.time()
            break
        time.sleep(0.25)
    expect(tsang is not None, "the sang visit painted 'Sang: Jesus Loves Me' after the singing")
    if tsing is not None and tsang is not None:
        span = tsang - tsing
        expect(7.0 < span < 16.0,
               "the singing held between its bracket visits for Jesus Loves Me's "
               "reckoned length (span %.1f s)" % span)

    # Escape closes the feather window.
    sendkey("esc")
    d = waitdump(lambda d: d is not None and count(d, GREEN) < 1000, 25)
    expect(d is not None, "Escape closed the feather window: its green panel is gone")

# The Shield's reckoning: the conversation's four
# visits let in, none turned away.
typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield", 25)
expect(d is not None, "the word 'shield' opened the Shield window")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 4", BLACK)
    expect(said == "Feathers let in since this rising: 4",
           f"the reckoning shows the conversation's four visits let in (read: {said!r})")
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
