# Stone 107 proof, boot 2: Escape closes the
# pictures window.
#
# The word 'pictures' opens the window forward,
# its chip on the bar. Escape — which before
# this stone had no closing for the fifteenth
# window at all — puts it away, chip and all, and
# the welcome window, open since the rising and
# forward before the pictures came, stands
# forward again in its place: the new block's
# first reckoning names the welcome first. The
# witness for the welcome is a positive one
# (Stone 56's lesson): its title bar blue at the
# place Stone 14's proof reads, repainted when
# it comes forward. The word then opens the
# pictures a second time, and Escape puts it
# away a second time.
#
# The fallback reckoning is then exercised, as
# Stone 61's second boot exercised the tunes
# block's: the welcome and the feather are
# closed by Escape in turn (the terminal coming
# forward in the feather's place, by the shared
# reckoning of the first chains), the help
# window and the pictures window are opened by
# their words, and Escape on the pictures runs
# the new block with none of the first
# reckoning's four open: the fallback settles
# the forward place in its own order — the tunes
# (closed), the picture (closed), the shield
# (closed), the bible (closed), the terminal
# (open: the place is set to the terminal), the
# help window (open: the place is set again, the
# later settling standing) — and so the help
# window, not the terminal, stands forward when
# the painting is done.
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


# The pictures window's place (Stone 104), the
# help window's (Stone 53).
PX, PY = 5, 32
HX, HY = 5, 30


def title_is(d, row, col, word):
    return d is not None and d[0] == 1024 \
        and decode(d, row, col, word, WHITE) == word


def pictures_chip(d):
    return d is not None and any(
        decode(d, r, c, "Pictures", WHITE) == "Pictures"
        for r in (46, 47) for c in range(0, 40))


def pictures_gone(d):
    return d is not None and d[0] == 1024 \
        and decode(d, PY, PX + 1, "Pictures", WHITE) != "Pictures" \
        and not pictures_chip(d)


def open_word(word, row, col, title):
    d = None
    for _try in range(2):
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
       "the window's chip stands on the bar, forward")

# Escape closes it — the closing this stone adds.
sendkey("esc")
d = waitdump(lambda d: pictures_gone(d), 15)
expect(d is not None,
       "Escape put the pictures window away, chip and all")

# The succession: the welcome, open since the
# rising, stands forward again in the pictures'
# place — its title bar blue, repainted as it
# comes forward.
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None,
       "the welcome stands forward again in the pictures' place")

# The word opens it a second time; Escape puts
# it away a second time.
d = open_word("pictures", PY, PX + 1, "Pictures")
expect(d is not None, "the word 'pictures' opened the window a second time")
expect(d is not None and pictures_chip(d),
       "the window's chip stands on the bar again")
sendkey("esc")
d = waitdump(lambda d: pictures_gone(d), 15)
expect(d is not None,
       "Escape put the pictures window away a second time, chip and all")

# The fallback reckoning: close the welcome and
# the feather by Escape in turn.
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 90) == BLUE, 15)
expect(d is not None, "the welcome stands forward for the fallback walk")
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and pixel(d, 400, 426) == BLUE, 15)
expect(d is not None,
       "Escape closed the welcome; the feather stands forward")
sendkey("esc")
d = waitdump(lambda d: title_is(d, PY, 6, "Terminal"), 15)
expect(d is not None,
       "Escape closed the feather; the terminal stands forward")

# The help window by its word, then the pictures.
d = open_word("help", HY, HX + 1, "Help")
expect(d is not None, "the word 'help' opened the help window, forward")
d = open_word("pictures", PY, PX + 1, "Pictures")
expect(d is not None, "the word 'pictures' opened the pictures window, forward")

# Escape closes the pictures by the fallback
# reckoning: the terminal is settled first, the
# help window after it, and the later settling
# stands — the help window forward again.
sendkey("esc")
d = waitdump(lambda d: pictures_gone(d), 15)
expect(d is not None,
       "Escape put the pictures window away by the fallback, chip and all")
d = waitdump(lambda d: title_is(d, HY, HX + 1, "Help"), 15)
expect(d is not None,
       "the help window stands forward again in the pictures' place")

done()
