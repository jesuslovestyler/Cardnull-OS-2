# Stone 61 proof, boot 2: the new closing's
# fallback reckoning.
#
# Boot 1's closing is answered by the block's
# first reckoning (the welcome stands open), so
# the fallback below it is never reached there.
# This boot reaches it. The rising leaves three
# windows open — the welcome forward, the feather
# and the terminal behind. Escape closes the
# welcome (the feather comes forward in its
# place), Escape closes the feather (nothing of
# the first reckoning stands, and the shared
# reckoning of the first chains brings the
# terminal forward). The help window and the
# tunes window are then opened by their words.
#
# Escape on the tunes now runs the new block
# with none of the first reckoning's four open:
# the fallback settles the forward place in its
# own order — the picture (closed), the shield
# (closed), the bible (closed), the terminal
# (open: the place is set to the terminal), the
# help window (open: the place is set again, the
# later settling standing) — and so the help
# window, not the terminal, stands forward when
# the painting is done. That is the reckoning
# the code truly makes, traced before it was
# asserted, and it is what this scenario checks:
# the tunes gone, chip and all, and the help
# window's title standing white at its place,
# repainted as it comes forward.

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
# window's (Stone 53, read in Stone 56's proof).
GX, GY = 14, 32
HX, HY = 5, 30


def title_is(d, row, col, word):
    return d is not None and d[0] == 1024 \
        and decode(d, row, col, word, WHITE) == word


def tunes_gone(d):
    return d is not None and d[0] == 1024 \
        and decode(d, GY, GX + 1, "Tunes", WHITE) != "Tunes" \
        and not any(decode(d, r, c, "Tunes", WHITE) == "Tunes"
                    for r in (46, 47) for c in range(0, 30))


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
d = waitdump(lambda d: title_is(d, GY, 6, "Terminal"), 15)
expect(d is not None,
       "Escape closed the feather; the terminal stands forward")

# The help window by its word, then the tunes.
d = open_word("help", HY, HX + 1, "Help")
expect(d is not None, "the word 'help' opened the help window, forward")
d = open_word("tunes", GY, GX + 1, "Tunes")
expect(d is not None, "the word 'tunes' opened the tunes window, forward")

# Escape closes the tunes by the fallback
# reckoning: the terminal is settled first, the
# help window after it, and the later settling
# stands — the help window forward again.
sendkey("esc")
d = waitdump(lambda d: tunes_gone(d), 15)
expect(d is not None,
       "Escape put the tunes window away, chip and all")
d = waitdump(lambda d: title_is(d, HY, HX + 1, "Help"), 15)
expect(d is not None,
       "the help window stands forward again in the tunes' place")

done()
