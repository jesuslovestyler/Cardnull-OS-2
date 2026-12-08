# Stone 56 proof, boot 1: the tunes window joins
# the Tab round.
#
# Since Stone 51 the tunes window stood outside
# the round the Tab key walks — the round's
# reckoning still counted thirteen, the number
# from before the window existed — so Tab passed
# the tunes window by forever, and only its word
# or a press could bring it forward. This
# scenario opens the tunes window and the help
# window over the three windows of the rising
# (welcome, feather, terminal), then walks the
# round by Tab alone: from the help window
# forward, Tab to the terminal, Tab again past
# the closed bible, shield and picture to the
# tunes window — the step that could not be
# taken before this stone — Tab on to the
# welcome, and Tab once more to the feather,
# the round standing whole at fourteen.
#
# The witnesses are positive ones, each read at
# the moment the round lands: a window come
# forward is repainted whole, so its title
# stands where the window behind it had covered
# or dimmed it. (A behind window's title is no
# witness at all: the face repaints only what
# the new forward window touches, and a title
# outside that touch keeps its old dress.)
import time
import re

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)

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


# The tunes window's place (Stone 51), the help
# window's (Stone 53), the terminal's title.
GX, GY = 14, 32
HX, HY = 5, 30


def title_is(d, row, col, word):
    return d is not None and d[0] == 1024 \
        and decode(d, row, col, word, WHITE) == word


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    done()

time.sleep(5)
d = None
for _try in range(2):
    typewrite("tunes")
    enter()
    d = waitdump(lambda d: title_is(d, GY, GX + 1, "Tunes"), 20)
    if d is not None:
        break
expect(d is not None, "the tunes window stands by its word")

d = None
for _try in range(2):
    typewrite("help")
    enter()
    d = waitdump(lambda d: title_is(d, HY, HX + 1, "Help"), 20)
    if d is not None:
        break
expect(d is not None, "the help window stands forward")

# Tab from the help window: the terminal is next
# in the round, and its title stands again where
# the help window had covered it.
sendkey("tab")
d = waitdump(lambda d: title_is(d, GY, 6, "Terminal"), 15)
expect(d is not None,
       "Tab brought the terminal forward in the round")

# Tab again: the round steps past the closed
# bible, shield and picture windows and lands on
# the tunes window — the step this stone adds.
sendkey("tab")
d = waitdump(lambda d: title_is(d, GY, GX + 1, "Tunes"), 15)
expect(d is not None,
       "Tab brought the tunes window forward in the round")

# Tab on: the round wraps to the welcome window,
# first of the fourteen — its title bar blue at
# the place Stone 14's proof reads.
sendkey("tab")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None,
       "Tab wrapped the round to the welcome window")

# Tab once more: the feather window, second of
# the fourteen — the round stands whole.
sendkey("tab")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 426) == BLUE, 15)
expect(d is not None,
       "Tab brought the feather window forward, the round whole")

done()
