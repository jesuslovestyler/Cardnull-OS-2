# Stone 55 proof, boot 1: the tunes sound again — and
# the bench, which cannot hear, proves the singing
# the one way it honestly can: by the clock.
#
# Stone 51's proof watched the desktop stand whole
# after a sleep of the scenario's own choosing, and
# called that the singing's proof; it never measured
# a note's length, so the fault Stone 55 found — the
# waits running some five times too fast on the
# runtime's re-set timer channel, every hymn spent
# in under two seconds of blips — passed it by.
# This scenario measures. A press on a tune's row
# paints the pick white on blue and then sings, the
# desktop held by the singing; while it sings, the
# word 'help' is typed, and its keys wait in the
# keyboard's keeping. The help window can only come
# forward — the tunes title losing its forward
# white — when the singing is done and the keys are
# read. The span from the pick's standing to that
# moment is the tune's true sounded length, checked
# against the length its own table reckons: Jesus
# Loves Me, 68 eighths and 25 breaths, about ten
# and a half seconds; Amazing Grace, 42 eighths
# and 14 breaths, about six and a half.
import time
import re

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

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


CUR = [506, 378]


def move_to(x, y):
    while CUR[0] != x or CUR[1] != y:
        dx = max(-61, min(61, x - CUR[0]))
        dy = max(-61, min(61, y - CUR[1]))
        mousemove(dx, dy)
        CUR[0] += dx
        CUR[1] += dy


def click(x, y):
    move_to(x, y)
    mousebutton(1)
    time.sleep(0.4)
    mousebutton(0)
    time.sleep(0.4)


# The tunes window's place, as in Stone 51's proof.
GX, GY = 14, 32

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    done()

time.sleep(5)
# The rising needs a breath before the keys land —
# on a slow bench boot the first keystrokes can fall
# before the console is listening (Stone 51's
# lesson). Type, wait, and if the window has not
# stood up, type once more.
d = None
for _try in range(2):
    typewrite("tunes")
    enter()
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, GY, GX + 1, "Tunes", WHITE) == "Tunes",
                 20)
    if d is not None:
        break
expect(d is not None, "the tunes window stands")


def measure(row, name, lo, hi):
    click((GX + 6) * 16 + 8, (GY + row) * 16 + 8)
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, GY + row, GX + 2, name, WHITE) == name,
                 20)
    expect(d is not None,
           "the press picked " + name + " (the tune began)")
    tstart = time.time()
    typewrite("help")
    enter()
    tend = None
    while time.time() - tstart < 40:
        d = dump()
        if d is not None and decode(d, GY, GX + 1, "Tunes",
                                    WHITE) != "Tunes":
            tend = time.time()
            break
        time.sleep(0.25)
    span = (tend - tstart) if tend is not None else -1
    expect(lo < span < hi,
           name + " held the desktop for its reckoned length "
           "(span %.1f s)" % span)
    sendkey("esc")
    time.sleep(1)


# Jesus Loves Me: 68 eighths at 175,000 counts and
# 25 breaths at 24,000 — about ten and a half
# seconds of the speaker's road.
measure(4, "Jesus Loves Me", 7.5, 15.0)

# Amazing Grace: 42 eighths and 14 breaths — about
# six and a half seconds.
measure(3, "Amazing Grace", 4.0, 11.0)

done()
