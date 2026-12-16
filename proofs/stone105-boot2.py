# Boot 2 of Stone 105's proof: the two tunes
# standings side by side, neither confused with
# the other. The word 'hymns' opens the tunes
# FEATHER in the feather window (its name DECODED
# there); Escape closes it. Then the word 'tunes'
# opens the HOST's own tunes window — its title
# DECODED at its own place — and a press on the
# first hymn's row sings it by the host's own
# road, as it always has: the pick stands and the
# desktop is held for Amazing Grace's reckoned
# length (42 eighths and 14 breaths, about six
# and a half seconds), measured by the clock as
# Stone 55 measures it — the bench cannot hear,
# here either.
#
# A boot the bench's SeaBIOS wedged (720x400) is
# no verdict: this scenario leaves by exit 2 and
# the proof relaunches it.

import re
import sys
import time

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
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


CUR = [506, 378]


def move_to(x, y):
    mousemove(x - CUR[0], y - CUR[1])
    CUR[0], CUR[1] = x, y


def click(x, y):
    move_to(x, y)
    mousebutton(1)
    time.sleep(0.4)
    mousebutton(0)
    time.sleep(0.4)


# The feather window's place (Stone 64) and the
# host tunes window's place (Stone 51/55).
FX, FY = 5, 26
GX, GY = 14, 32

d = desktop()
expect(d is not None, "the desktop is drawn")
if d:
    time.sleep(2)
    # First the feather, by its own word.
    d = None
    for _try in range(2):
        typewrite("hymns")
        enter()
        d = waitdump(lambda d: d is not None
                     and decode(d, FY + 3, FX + 3,
                                "I am the tunes feather.", WHITE)
                     == "I am the tunes feather.", 20)
        if d is not None:
            break
    expect(d is not None, "the word 'hymns' opened the tunes feather in the feather window")
    sendkey("esc")
    d = waitdump(lambda d: d is not None and count(d, GREEN) < 1000, 25)
    expect(d is not None, "Escape closed the feather window")

    # Then the host's window, by its own word, whole.
    d = None
    for _try in range(2):
        typewrite("tunes")
        enter()
        d = waitdump(lambda d: d is not None
                     and decode(d, GY, GX + 1, "Tunes", WHITE) == "Tunes",
                     20)
        if d is not None:
            break
    expect(d is not None, "the word 'tunes' opened the host's tunes window")

    # A press on the first hymn's row picks it and
    # sings it: the desktop is held for its
    # reckoned length, as Stone 55 measures.
    if d:
        click((GX + 6) * 16 + 8, (GY + 3) * 16 + 8)
        d = waitdump(lambda d: d is not None
                     and decode(d, GY + 3, GX + 2, "Amazing Grace", WHITE)
                     == "Amazing Grace", 20)
        expect(d is not None, "the press picked Amazing Grace in the host's window")
        tstart = time.time()
        typewrite("help")
        enter()
        tend = None
        while time.time() - tstart < 30:
            d = dump()
            if d is not None and decode(d, GY, GX + 1, "Tunes",
                                        WHITE) != "Tunes":
                tend = time.time()
                break
            time.sleep(0.25)
        span = (tend - tstart) if tend is not None else -1
        expect(4.0 < span < 11.0,
               "the host's window still sings by press, for Amazing Grace's "
               "reckoned length (span %.1f s)" % span)
        sendkey("esc")
        time.sleep(1)

done()
