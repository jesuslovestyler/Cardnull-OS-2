# Stone 107 proof, boot 1: the pictures window
# joins the Tab round, and its chip stands on
# the bar.
#
# Since Stone 104 the pictures feather's window
# stood fifteenth on the face but outside the
# round the Tab key walks — the round's reckoning
# still counted fourteen, the number from before
# the window joined — so Tab passed it by
# forever, and the bar carried no chip for it.
# This scenario opens the pictures window (its
# chip decoded on the bar), then the tunes and
# help windows over the three windows of the
# rising (welcome, feather, terminal), and walks
# the round by Tab alone: from the help window
# forward, Tab to the terminal, Tab again past
# the closed bible, shield and picture to the
# tunes window, Tab on to the pictures window —
# the step that could not be taken before this
# stone — Tab on to the welcome, and Tab once
# more to the feather, the round standing whole
# at fifteen.
#
# The witnesses are positive ones, each read at
# the moment the round lands: a window come
# forward is repainted whole, so its title
# stands where the window behind it had covered
# or dimmed it (Stone 56's lesson).
#
# A boot the bench's SeaBIOS wedged (720x400) is
# no verdict: this scenario leaves by exit 2 and
# the proof relaunches it.

import re
import sys
import time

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
    try:
        return _decode(d, prow, pcol, text, ink)
    except IndexError:
        return ""


def _decode(d, prow, pcol, text, ink):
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


# The pictures window's place (Stone 104: left 5,
# top 32 on this grid), the tunes window's
# (Stone 51), the help window's (Stone 53).
PX, PY = 5, 32
GX, GY = 14, 32
HX, HY = 5, 30


def title_is(d, row, col, word):
    return d is not None and d[0] == 1024 \
        and decode(d, row, col, word, WHITE) == word


def pictures_chip(d):
    return d is not None and any(
        decode(d, r, c, "Pictures", WHITE) == "Pictures"
        for r in (46, 47) for c in range(0, 40))


def open_word(word, row, col, title, tries=2):
    d = None
    for _try in range(tries):
        typewrite(word)
        enter()
        d = waitdump(lambda d: title_is(d, row, col, title), 25)
        if d is not None:
            break
    return d


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn")
if d is None:
    done()

time.sleep(5)
d = open_word("pictures", PY, PX + 1, "Pictures")
expect(d is not None, "the word 'pictures' opened the pictures window, forward")
expect(d is not None and pictures_chip(d),
       "the pictures window's chip stands on the bar")

d = open_word("tunes", GY, GX + 1, "Tunes")
expect(d is not None, "the tunes window stands by its word")

d = open_word("help", HY, HX + 1, "Help")
expect(d is not None, "the help window stands forward")

# Tab from the help window: the terminal is next
# in the round, and its title stands again where
# the help window had covered it.
sendkey("tab")
d = waitdump(lambda d: title_is(d, PY, 6, "Terminal"), 15)
expect(d is not None,
       "Tab brought the terminal forward in the round")

# Tab again: the round steps past the closed
# bible, shield and picture windows and lands on
# the tunes window.
sendkey("tab")
d = waitdump(lambda d: title_is(d, GY, GX + 1, "Tunes"), 15)
expect(d is not None,
       "Tab brought the tunes window forward in the round")

# Tab on: the pictures window — the step this
# stone adds, the fifteenth place of the round.
# The witness is the window come forward, not
# merely its title standing: a behind window's
# title keeps its white letters on its gray bar
# where nothing covers it (Stone 56's lesson),
# so the title bar's own blue is read too, at a
# cell of the bar no letter touches.
sendkey("tab")
d = waitdump(lambda d: title_is(d, PY, PX + 1, "Pictures")
             and pixel(d, (PX + 40) * 16 + 8, PY * 16 + 8) == BLUE, 15)
expect(d is not None,
       "Tab brought the pictures window forward in the round")

# Tab on: the round wraps past fifteen to the
# welcome window, first of the fifteen — its
# title bar blue at the place Stone 14's proof
# reads.
sendkey("tab")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None,
       "Tab wrapped the round to the welcome window")

# Tab once more: the feather window, second of
# the fifteen — the round stands whole.
sendkey("tab")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 426) == BLUE, 15)
expect(d is not None,
       "Tab brought the feather window forward, the round whole")

done()
