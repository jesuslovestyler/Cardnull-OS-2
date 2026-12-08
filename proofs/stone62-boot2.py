# Stone 62 proof, boot 2: the Shield window's
# closing brings the tunes forward.
#
# The rising's welcome and feather are closed by
# Escape in turn, as in boot 1, leaving the
# terminal forward. The Shield window and the
# tunes window are opened by their words. Tab
# from the tunes wraps the round to the
# terminal, and Escape on the terminal runs its
# own block: its chain names none of the windows
# still open (the Shield is not in it), and the
# tunes reckoning this stone adds to that block
# settles the tunes forward — the scenario does
# not rest on that landing, only passes through
# it: Tab from wherever the forward place stands
# brings the Shield forward next, the first open
# window in the round's order either way.
#
# Now the Shield stands forward with the tunes
# the only other window open. Escape on the
# Shield runs the fallback reckoning this stone
# mends: the tunes test now stands at its head,
# and every settling after it names a closed
# window, so the tunes stands forward when the
# painting is done. Before the stone, the
# fallback never tested the tunes at all, and
# this Escape left no window forward. The
# witness is positive (Stone 56's lesson): the
# tunes window's title bar blue — the forward
# dress, which a window behind never wears;
# its title's white letters read the same in
# both dresses and are no witness here.

import re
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


# The tunes window's place (Stone 51), the
# Shield window's (Stone 42), the terminal's
# title row.
GX, GY = 14, 32
SX, SY = 5, 28


def title_is(d, row, col, word):
    return d is not None and d[0] == 1024 \
        and decode(d, row, col, word, WHITE) == word


def bar_blue(d, col, row):
    # A window's title bar is blue only while the
    # window stands forward, quiet gray while it
    # stands behind (winframe's own rule) — the
    # forward witness the title's white letters
    # cannot give, for they read the same in both
    # dresses. The point stands in the bar's plain
    # stretch, clear of the title's letters.
    return d is not None and d[0] == 1024 \
        and pixel(d, col * 16 + 8, row * 16 + 10) == BLUE


def open_word(word, row, col, title):
    d = None
    for _try in range(2):
        typewrite(word)
        enter()
        d = waitdump(lambda d: title_is(d, row, col, title), 20)
        if d is not None:
            break
    return d


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    # A wedged boot (the bench's SeaBIOS trouble)
    # means nothing else in this scenario can speak.
    done()

time.sleep(5)

d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None, "the welcome stands forward at the rising")

sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 426) == BLUE, 15)
expect(d is not None,
       "Escape closed the welcome; the feather stands forward")

sendkey("esc")
d = waitdump(lambda d: bar_blue(d, 5, GY), 15)
expect(d is not None,
       "Escape closed the feather; the terminal stands forward")

# The Shield window by its word, then the tunes.
d = open_word("shield", SY, SX + 1, "Shield")
expect(d is not None, "the word 'shield' opened the Shield window, forward")
d = open_word("tunes", GY, GX + 1, "Tunes")
expect(d is not None, "the word 'tunes' opened the tunes window, forward")

# Tab from the tunes: the round wraps and lands
# on the terminal, the first open window in the
# round's order.
sendkey("tab")
d = waitdump(lambda d: bar_blue(d, 5, GY), 15)
expect(d is not None,
       "Tab brought the terminal forward in the round")

# Escape closes the terminal (its chain names
# none of the windows still open), and Tab then
# brings the Shield forward — the first open
# window in the round's order from wherever the
# forward place was left.
sendkey("esc")
time.sleep(2)
sendkey("tab")
d = waitdump(lambda d: bar_blue(d, SX, SY), 20)
expect(d is not None,
       "Tab brought the Shield window forward; the tunes its only companion")

# Escape closes the Shield: the fallback this
# stone mends, its new head settling the tunes
# forward in the Shield's place.
sendkey("esc")
d = waitdump(lambda d: bar_blue(d, GX + 20, GY), 20)
expect(d is not None,
       "Escape closed the Shield; the tunes stands forward in its place")
expect(d is not None and title_is(d, GY, GX + 1, "Tunes"),
       "the tunes window's title stands at its place, in forward dress")

done()
