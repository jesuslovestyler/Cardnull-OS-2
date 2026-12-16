# Stone 93 proof, boot 1: the door stands in the
# house. The variant disc — the deep feather
# (proofs/stone93-deep-feather.nifla) standing in
# the welcome module's place — is booted at the
# BIOS door (the face of light). The word 'feather'
# is typed in the terminal; the deep feather
# visits: it dives 450 calls deep on the guest's
# own stack (some 43KB of frames — more than two
# and a half times the host's whole 16KB stack),
# comes back, and paints its lines, one of them
# carrying the dive's reckoning as composed text:
#
#   "I dove 450 deep, and came back whole."
#
# The painted 450 is the check that matters: a run
# the dive corrupted paints a wrong number, or no
# line at all. The terminal's answer must stand
# whole too — "The feather visited, and has gone
# home again. The visit ran N knocks." (Stone 92's
# telling; this visit is quick, so the span is
# small — the sentence's presence and a sane
# number are what is required).
#
# Then the same visit is run a SECOND time, and
# the same checks are made again: the door and its
# stack are reset cleanly between visits, and
# nothing the dive touched stayed broken — the
# house stands after the deep visit, whole.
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
# prove-stone93.sh relaunches the boot.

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


def check_visit(d, which):
    """The deep feather's painted lines, decoded in
    the feather window, the reckoning among them."""
    time.sleep(1)
    d = dump()
    said = decode(d, GY + 3, GX + 3,
                  "A deep feather is visiting", WHITE)
    expect(said == "A deep feather is visiting",
           f"the {which} visit: the feather window shows "
           f"the deep feather's first line (read: {said!r})")
    said = decode(d, GY + 4, GX + 3,
                  "I dove 450 deep, and came back whole.", WHITE)
    expect(said == "I dove 450 deep, and came back whole.",
           f"the {which} visit: the painted reckoning "
           f"stands true — the dive came back whole with "
           f"450 (read: {said!r})")
    said = decode(d, GY + 5, GX + 3,
                  "I was checked first, and I am whole.", WHITE)
    expect(said == "I was checked first, and I am whole.",
           f"the {which} visit: the feather window shows "
           f"the deep feather's third line (read: {said!r})")
    joined, span = answer_span()
    expect("The feather visited, and has gone home again."
           in joined,
           f"the {which} visit: the answer says the feather "
           f"visited and has gone home (read: {joined!r})")
    print(f"span read ({which} visit): {span}")
    expect(span is not None and 0 <= span <= 900,
           f"the {which} visit: the answer's span stands "
           f"sane, 0-900 knocks (read: {span})")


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
           "the deep feather's visit is shown: its green panel")
    if d is not None:
        check_visit(d, "first")
        # The house stands after: the same visit a
        # second time. The terminal stands forward
        # now (the answer's reading brought it), so
        # the word is typed there; the visit must
        # raise the feather window again — its title
        # read at the window's head — and paint and
        # answer again, whole.
        typewrite("feather")
        enter()
        d = waitdump(
            lambda d: d is not None and d[0] == 1024
            and decode(d, GY, GX + 1, "Feather", WHITE)
            == "Feather", 60)
        expect(d is not None,
               "the second visit raises the feather window "
               "again: the house stands after the deep dive")
        if d is not None:
            check_visit(d, "second")

done()
