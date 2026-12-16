# Stone 92 proof, boot 1: the watch wakes in the
# house. The variant disc — the slow feather
# (proofs/stone92-slow-feather.nifla) standing in
# the welcome module's place — is booted at the
# BIOS door (the face of light). The word 'feather'
# is typed in the terminal; the slow feather
# visits, paints its lines, burns its calibrated
# time inside, and goes home. The house's watch
# (Stone 92) has reckoned on every knock while the
# visit stood open, and the terminal's answer must
# tell the visit's span in knocks:
#
#   "The feather visited, and has gone home again.
#    The visit ran N knocks."
#
# with N within the band 40 to 900. The feather
# window's own painted lines are decoded too, so
# the visit itself stands witnessed, not just its
# telling.
#
# The feather window's painting and the terminal's
# kept answers are DECODED letter by letter against
# the system's own letter shapes (parsed here from
# src/font.nifla), in the house's proof pattern.
#
# The risen machine does not hear keys struck in
# its first seconds (Stone 85's bench truth), so
# the scenario knocks first with a benign word —
# 'time' — until the machine answers it, and only
# then begins.
#
# A boot the bench's SeaBIOS wedged (720x400) is
# no verdict: this scenario leaves by exit 2 and
# prove-stone92.sh relaunches the boot.

import re
import sys

BLUE = (0, 0, 170)
GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GRAY = (170, 170, 170)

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


def row_text(d, row, width=48):
    return decode(d, row, 7, " " * width, GRAY).rstrip()


def desktop():
    d = waitdump(lambda d: d is not None and d[0] == 1024
                 and count(d, BLUE) > 5000, 40)
    if d is None:
        d = dump()
        if d is not None and d[0] == 720:
            print("WEDGED: SeaBIOS left the boot in its text mode")
            sys.exit(2)
    return d


def await_ears():
    """Knock with 'time' until the machine answers
    it — the stone85 way, waiting on the thing
    itself."""
    for _ in range(14):
        typewrite("time")
        enter()
        for _ in range(6):
            d = dump()
            if d is not None and d[0] == 1024:
                for row in range(33, 44):
                    if decode(d, row, 7, "The time is",
                              GRAY) == "The time is":
                        return True
            time.sleep(0.5)
    return False


def answer_span():
    """Bring the terminal forward (Tab, as the
    feather-paint proof does) and read its kept
    answers whole: every row joined, the visit's
    telling sought in the joined words. Gives back
    (joined_text, span_or_None)."""
    for _ in range(8):
        d = dump()
        if d is not None and d[0] == 1024 and \
                decode(d, 32, 6, "Terminal", WHITE) == "Terminal":
            break
        sendkey("tab")
        time.sleep(0.6)
    joined = ""
    span = None
    for _ in range(20):
        d = dump()
        if d is not None and d[0] == 1024:
            rows = [row_text(d, row) for row in range(33, 44)]
            joined = " ".join(r for r in rows if r)
            joined = re.sub(r"\s+", " ", joined)
            m = re.search(
                r"The feather visited, and has gone home again\."
                r" The visit ran (\d+) knocks\.", joined)
            if m:
                span = int(m.group(1))
                break
        time.sleep(0.5)
    return joined, span


GX, GY = 5, 26

d = desktop()
expect(d is not None, "the desktop is drawn")

if d is not None:
    expect(await_ears(),
           "the machine answers a benign word: its ears are open")
    typewrite("feather")
    enter()
    d = waitdump(lambda d: d is not None
                 and count(d, GREEN) > 10000, 60)
    expect(d is not None,
           "the slow feather's visit is shown: its green panel")
    if d is not None:
        time.sleep(1)
        d = dump()
        said = decode(d, GY + 3, GX + 3,
                      "A slow feather is visiting", WHITE)
        expect(said == "A slow feather is visiting",
               f"the feather window shows the slow feather's "
               f"first line (read: {said!r})")
        said = decode(d, GY + 4, GX + 3,
                      "I take my time, and then I go home.", WHITE)
        expect(said == "I take my time, and then I go home.",
               f"the feather window shows the slow feather's "
               f"second line (read: {said!r})")
        joined, span = answer_span()
        expect("The feather visited, and has gone home again."
               in joined,
               f"the answer says the feather visited and has "
               f"gone home (read: {joined!r})")
        print(f"span read: {span}")
        expect(span is not None and 40 <= span <= 900,
               f"the answer's span stands within the band "
               f"40-900 knocks (read: {span})")

done()
