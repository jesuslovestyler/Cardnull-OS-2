# Stone 53 proof, boot 2: the completeness walk —
# the end-to-end pass over the whole desktop the
# First Day pages teach. The bar's menu opens and
# all fifteen of its choices are decoded in their
# order, Welcome first and Rest last. Then every
# window the help pages name is opened by its typed
# word, one at a time, and found standing — by its
# title at its own place, by its chip on the bar, or
# by the visiting feather's own invitation inside
# it — and Escape puts it away before the next word
# is typed. Fourteen windows in all: Welcome,
# Feather, Files, Settings, Editor, Paint, Verse,
# Calculator, Help, Terminal, Bible, Shield,
# Picture, Tunes. Nothing is pressed inside them;
# the walk proves the desktop the first-day pages
# describe stands whole, every door opening by the
# word the pages teach.

import re
import time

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


def park():
    move_to(60, 60)


def stands_anywhere(d, title):
    """The window's title stands somewhere on the
    face — the laying cascade sets a window's place
    by what has stood before it, so the walk reads
    the title wherever it stands (rows above the
    bar only, so a chip cannot answer for a title)."""
    return any(decode(d, r, c, title, WHITE) == title
               for r in range(4, 46)
               for c in range(0, 64 - len(title)))


def chip(d, name):
    """The window's chip stands on the bar, its name
    in white on the bar's two rows."""
    return any(decode(d, r, c, name, WHITE) == name
               for r in (46, 47) for c in range(0, 40))


def open_by_word(word, stands, why):
    """Type the word; the window stands as `stands`
    reads it. Typed twice at most — the word only
    ever brings its window forward."""
    d = None
    for _try in range(2):
        typewrite(word)
        enter()
        d = waitdump(lambda d: d is not None and d[0] == 1024
                     and stands(d), 20)
        if d is not None:
            break
    expect(d is not None, why)
    return d


def put_away():
    sendkey("esc")
    time.sleep(0.7)


MT = 31  # the menu's top: 48 rows less its fifteen and the bar's two

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 150)
expect(d is not None, "the desktop is drawn")
if d is None:
    done()

# The menu: a press on the start button opens it,
# and all fifteen choices decode in their order.
time.sleep(3)
click(16, 752)
park()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, MT, 1, "Welcome", WHITE) == "Welcome", 15)
expect(d is not None, "a press on the start button opened the menu")
if d:
    for i, word in enumerate(("Welcome", "Feather", "Files", "Editor",
                              "Paint", "Calculator", "Verse", "Help",
                              "Settings", "Terminal", "Bible", "Shield",
                              "Picture", "Tunes", "Rest")):
        said = decode(d, MT + i, 1, word, WHITE)
        expect(said == word,
               f"the menu's choice {i + 1} reads {word!r} (read: {said!r})")
sendkey("esc")
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, MT + 14, 1, "Rest", WHITE) != "Rest", 15)
expect(d is not None, "Escape put the menu away")

# The walk: every window by its word.
d = open_by_word(
    "welcome",
    lambda d: pixel(d, 700, 5 * 16 + 8) == BLUE
    and decode(d, 5, 7, "Welcome", WHITE) == "Welcome",
    "the word 'welcome' brought the welcome window forward")
put_away()

d = open_by_word(
    "feather",
    lambda d: stands_anywhere(d, "Feather"),
    "the word 'feather' asked the feather in, its window standing")
put_away()

for word, title, gx, gy in (
        ("files", "Files", 5, 29),
        ("settings", "Settings", 5, 27),
        ("editor", "Editor", 5, 32),
        ("verse", "Verse", 5, 32),
        ("terminal", "Terminal", 5, 32),
        ("bible", "Bible", 5, 30),
        ("shield", "Shield", 5, 28),
        ("help", "Help", 5, 30)):
    d = open_by_word(
        word,
        lambda d, t=title, x=gx, y=gy:
            decode(d, y, x + 1, t, WHITE) == t,
        f"the word '{word}' opened the {title} window")
    put_away()

d = open_by_word(
    "picture",
    lambda d: stands_anywhere(d, "Picture"),
    "the word 'picture' opened the Picture window")
put_away()

d = open_by_word(
    "paint",
    lambda d: decode(d, 34, 8, "Pick a color, then draw below.", WHITE)
    == "Pick a color, then draw below." and chip(d, "Paint"),
    "the word 'paint' opened the paint window, the feather visiting")
put_away()

d = open_by_word(
    "calculator",
    lambda d: decode(d, 34, 8, "Press the keys to reckon a sum.", WHITE)
    == "Press the keys to reckon a sum." and chip(d, "Calculator"),
    "the word 'calculator' opened the calculator window, the feather visiting")
put_away()

d = open_by_word(
    "tunes",
    lambda d: decode(d, 32, 15, "Tunes", WHITE) == "Tunes",
    "the word 'tunes' opened the tunes window")
if d:
    expect(decode(d, 35, 16, "Amazing Grace", WHITE) == "Amazing Grace",
           "Amazing Grace stands named in it, picked")
    expect(decode(d, 36, 16, "Jesus Loves Me", BLACK) == "Jesus Loves Me",
           "Jesus Loves Me stands named in it")
    expect(decode(d, 37, 16, "Joy to the World", BLACK) == "Joy to the World",
           "Joy to the World stands named in it")
put_away()

done()
