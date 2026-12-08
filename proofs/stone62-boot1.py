# Stone 62 proof, boot 1: the help window's
# closing brings the tunes forward.
#
# The rising leaves three windows open — the
# welcome forward, the feather and the terminal
# behind. Escape closes the welcome (the feather
# comes forward), Escape closes the feather (the
# shared reckoning of the first chains brings
# the terminal forward). The help window and the
# tunes window are opened by their words, Tab
# walks from the tunes to the help and on to the
# terminal, and Escape on the terminal leaves
# the help forward — the terminal block's own
# chain names the help window last.
#
# Now the help window stands forward with the
# tunes the only other window open. Escape on
# the help runs the block this stone mends: its
# chain names only the first windows and the
# calculator, all closed, and leaves the forward
# place at nothing; the tunes reckoning the
# stone adds settles the tunes window forward
# in the help window's place. Before the stone,
# this Escape left no window forward at all.
# The witness is a positive one (Stone 56's
# lesson): the tunes title standing white at
# its place, repainted as it comes forward —
# the help window's own painting had covered
# that place while it stood forward.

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


# The tunes window's place (Stone 51), the help
# window's (Stone 53), the terminal's title row.
GX, GY = 14, 32
HX, HY = 5, 30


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

# The welcome stands forward at the rising (Stone
# 14's witness: its title bar blue at (400, 90)).
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None, "the welcome stands forward at the rising")

# Escape closes the welcome; the feather comes
# forward in its place (its title bar blue at
# (400, 426), Stone 14's witness again).
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 426) == BLUE, 15)
expect(d is not None,
       "Escape closed the welcome; the feather stands forward")

# Escape closes the feather; the shared reckoning
# of the first chains brings the terminal forward
# (its title at Stone 56's place).
sendkey("esc")
d = waitdump(lambda d: bar_blue(d, 5, GY), 15)
expect(d is not None,
       "Escape closed the feather; the terminal stands forward")

# The help window by its word, then the tunes.
d = open_word("help", HY, HX + 1, "Help")
expect(d is not None, "the word 'help' opened the help window, forward")
d = open_word("tunes", GY, GX + 1, "Tunes")
expect(d is not None, "the word 'tunes' opened the tunes window, forward")

# Tab from the tunes: the round wraps and lands
# on the help window, the first open window in
# the round's order.
sendkey("tab")
d = waitdump(lambda d: bar_blue(d, HX + 20, HY), 15)
expect(d is not None,
       "Tab brought the help window forward in the round")

# Tab again: the terminal is next in the round.
sendkey("tab")
d = waitdump(lambda d: bar_blue(d, 5, GY), 15)
expect(d is not None,
       "Tab brought the terminal forward in the round")

# Escape closes the terminal; its own chain
# names the help window, which stands forward
# again — the tunes now the only other window
# open.
sendkey("esc")
d = waitdump(lambda d: bar_blue(d, HX + 20, HY), 15)
expect(d is not None,
       "Escape closed the terminal; the help window stands forward")

# Escape closes the help window: the closing
# this stone mends. Its chain finds none of its
# windows open and the tunes reckoning the stone
# adds brings the tunes forward in its place.
sendkey("esc")
d = waitdump(lambda d: bar_blue(d, GX + 20, GY), 20)
expect(d is not None,
       "Escape closed the help window; the tunes stands forward in its place")
expect(d is not None and title_is(d, GY, GX + 1, "Tunes"),
       "the tunes window's title stands at its place, in forward dress")

done()
