# Stone 52 proof, boot 1: a second adapter fitted
# and no disk. The companion rises on the day's
# verse: its head (the name large, the date in plain
# words, the clock's face), the day's verse for the
# pinned morning (Tuesday, November 24, 2026)
# wrapped in centered lines exactly as the kernel
# wraps it — fifty-six letters to a line, broken at
# word boundaries — with its reference named under
# it, and the Psalm 127 foot; every line is DECODED
# against the system's own letter shapes, and the
# expected verse is read out of src/verses.nifla
# itself, reckoned to the day by verses.nifla's own
# reckoning. The settings window — standing three
# rows higher and three rows taller for its new
# choice — carries the choice in plain words:
# "Second screen shows:", "The day's verse" standing
# picked, "The kept picture" unpicked, and the
# keeping word on its new rows. A press on "The
# kept picture" with no picture kept anywhere turns
# the settings pick, and the companion keeps the
# verse and says so plainly at its foot; a press on
# "The day's verse" takes that word away again.

import re
import time
from datetime import datetime, timezone

BLUE = (0, 0, 170)
GRAY = (170, 170, 170)
WHITE = (255, 255, 255)
GLASS = (31, 94, 110)
PALE = (200, 216, 220)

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


def dec2(d, y, sc, text):
    # One centered line of the companion page, in its
    # pale ink on its glass ground (Stone 44's way).
    n = len(text)
    x0 = (1024 - n * 8 * sc) // 2
    out = []
    for i in range(n):
        rows = []
        for r in range(8):
            v = 0
            for c in range(8):
                if pixel(d, x0 + (i * 8 + c) * sc + sc // 2,
                         y + r * sc + sc // 2) == PALE:
                    v |= 1 << (7 - c)
            rows.append(v)
        bm = tuple(rows)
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


# The day's verse for the pinned morning, by the
# kept set's own reckoning: the count of days in the
# true clock's seconds, taken around the twelve.
_src = open("src/verses.nifla").read()
_vchunk = _src.split("make versetext")[1].split("make verseref")[0]
_rchunk = _src.split("make verseref")[1].split("make verseday")[0]
_texts = dict((int(i), t) for i, t in
              re.findall(r"idx == (\d+) \{ give \"([^\"]*)\" \}", _vchunk))
_texts[0] = re.findall(r"give \"([^\"]*)\"", _vchunk)[-1]
_refs = dict((int(i), t) for i, t in
             re.findall(r"idx == (\d+) \{ give \"([^\"]*)\" \}", _rchunk))
_refs[0] = re.findall(r"give \"([^\"]*)\"", _rchunk)[-1]
_utc = int(datetime(2026, 11, 24, 12, 0,
                    tzinfo=timezone.utc).timestamp())
IDX = (_utc // 86400) % 12
VERSE = _texts[IDX]
REF = _refs[IDX]


def wrap56(text):
    # The kernel's wrapping, word for word: lines of
    # at most fifty-six letters, broken at the last
    # space the measure holds.
    lines = []
    start = 0
    n = len(text)
    while start < n and len(lines) < 5:
        end = start + 56
        if end >= n:
            end = n
        else:
            j = end
            while j > start and text[j] != " ":
                j -= 1
            if j > start:
                end = j
        lines.append(text[start:end])
        start = end
        if start < n and text[start] == " ":
            start += 1
    return lines


# The settings window's place: left cell 5, top row
# 27 now (it stood at 30 until this stone grew the
# window by its new choice's three rows, and the
# laying's clamp raised its first place by the same
# rows). Its new choice: the label at GY + 14, the
# verse's row at GY + 15, the picture's row at
# GY + 16, the keeping word at GY + 17 and its
# second line at GY + 18.
GX, GY = 5, 27

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 3000, 90)
expect(d is not None, "the main desktop stands with a second adapter fitted")
if d is None:
    done()
if d:
    said = decode(d, 2, 4, "Files", WHITE)
    expect(said == "Files",
           f"the Files icon's name reads on the main screen (read: {said!r})")

d2 = None
for _ in range(60):
    d2 = dump2("vga2")
    if d2 is not None and d2[0] == 1024 and d2[1] == 768:
        break
    time.sleep(0.5)
expect(d2 is not None and d2[0] == 1024 and d2[1] == 768,
       "the second head stands at 1024 by 768")
if d2 and d2[0] == 1024:
    expect(count(d2, GLASS) > 700000,
           f"the second screen's ground is the desktop's glass ({count(d2, GLASS)} px)")
    for (y, sc, text) in [(100, 3, "Cardnull"),
                          (170, 2, "Tuesday, November 24, 2026"),
                          (620, 2, "Unless Yahweh builds the house,"),
                          (660, 2, "they labor in vain who build it."),
                          (700, 2, "Psalm 127:1")]:
        said = dec2(d2, y, sc, text)
        expect(said == text,
               f"the page's line at {y} reads {text!r} (read: {said!r})")
    clk = dec2(d2, 215, 2, "00:00:00")
    shape = (len(clk) == 8 and clk[2] == ":" and clk[5] == ":"
             and clk[0:2].isdigit() and clk[3:5].isdigit()
             and clk[6:8].isdigit())
    expect(shape, f"the clock's face stands on the page (read: {clk!r})")
    lines = wrap56(VERSE)
    for i, line in enumerate(lines):
        said = dec2(d2, 290 + i * 46, 2, line)
        expect(said == line,
               f"the day's verse, line {i + 1}, reads {line!r} (read: {said!r})")
    said = dec2(d2, 290 + len(lines) * 46 + 8, 2, REF)
    expect(said == REF,
           f"the verse's reference stands under it (read: {said!r})")

# The settings window and its new choice.
time.sleep(2)
d = None
for _try in range(2):
    typewrite("settings")
    enter()
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and decode(d, GY, GX + 1, "Settings", WHITE) == "Settings", 20)
    if d is not None:
        break
expect(d is not None, "the word 'settings' opened the settings window at its new place")
if d:
    said = decode(d, GY + 14, GX + 2, "Second screen shows:", GRAY)
    expect(said == "Second screen shows:",
           f"the new choice is labelled in plain words (read: {said!r})")
    said = decode(d, GY + 15, GX + 4, "The day's verse", WHITE)
    expect(said == "The day's verse",
           f"the day's verse stands picked, as the page stands (read: {said!r})")
    said = decode(d, GY + 16, GX + 4, "The kept picture", GRAY)
    expect(said == "The kept picture",
           f"the kept picture stands unpicked (read: {said!r})")
    said = decode(d, GY + 17, GX + 2, "Your choices last only for this sitting.", GRAY)
    expect(said == "Your choices last only for this sitting.",
           f"the keeping word stands on its new row (read: {said!r})")
    said = decode(d, GY + 18, GX + 2, "There is no disk fitted.", GRAY)
    expect(said == "There is no disk fitted.",
           f"its second line stands on its new row (read: {said!r})")

# A press on "The kept picture": the pick turns in
# the window, and the companion — no picture standing
# kept anywhere — keeps the verse and says so
# plainly at its foot.
click((GX + 4) * 16 + 8, (GY + 16) * 16 + 8)
park()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, GY + 16, GX + 4, "The kept picture", WHITE)
             == "The kept picture", 15)
expect(d is not None, "a press on 'The kept picture' turned the settings pick")
d2 = None
for _ in range(30):
    d2 = dump2("vga2")
    if d2 is not None and d2[0] == 1024:
        said = dec2(d2, 725, 2, "No picture stands kept yet, so the verse stands here.")
        if said == "No picture stands kept yet, so the verse stands here.":
            break
    time.sleep(0.5)
expect(d2 is not None and d2[0] == 1024
       and dec2(d2, 725, 2, "No picture stands kept yet, so the verse stands here.")
       == "No picture stands kept yet, so the verse stands here.",
       "the companion keeps the verse and says plainly that no picture stands kept")
if d2 and d2[0] == 1024:
    lines = wrap56(VERSE)
    said = dec2(d2, 290, 2, lines[0])
    expect(said == lines[0],
           f"the verse itself still stands on the page (read: {said!r})")

# A press on "The day's verse": the pick turns back,
# and the plain word at the page's foot is gone —
# its strip stands glass again.
click((GX + 4) * 16 + 8, (GY + 15) * 16 + 8)
park()
d = waitdump(lambda d: d is not None and d[0] == 1024
             and decode(d, GY + 15, GX + 4, "The day's verse", WHITE)
             == "The day's verse", 15)
expect(d is not None, "a press on 'The day's verse' turned the pick back")
gone = False
for _ in range(30):
    d2 = dump2("vga2")
    if d2 is not None and d2[0] == 1024:
        strip = [pixel(d2, x, 733) for x in range(120, 920, 40)]
        if all(p == GLASS for p in strip):
            gone = True
            break
    time.sleep(0.5)
expect(gone, "the plain word at the page's foot is gone, its strip glass again")

done()
