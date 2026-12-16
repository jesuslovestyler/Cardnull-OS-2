# Stone 94 proof, boot 1: the house takes back a
# spinning feather. The variant disc — the spinner
# (proofs/stone94-spinner-feather.nifla) standing in
# the welcome module's place — is booted at the BIOS
# door (the face of light). The word 'feather' is
# typed in the terminal; the spinner visits, paints
# its lines, and spins forever. The house's watch
# (Stone 94) reckons the visit over its budget of
# 500 knocks — five seconds — asks for the
# taking-back, and the timer takes the feather back
# at that knock. The checks:
#
#   (a) the spinner's painted lines stand in the
#       feather window — it started, and painted,
#       before it hung;
#   (b) within a bounded wait the terminal's answer
#       stands whole: "The feather stopped
#       answering, so the house took it back." —
#       and the went-home answer does NOT stand for
#       this visit;
#   (c) the house stands after: the word 'time' is
#       answered in the terminal, and, the terminal
#       left, the desktop's face stands — its icon
#       names and the bottom bar's clock.
#
# One preparation, and its reason stands plainly:
# the feather window shows a feather's cells only
# once a visit has stood in it (the window's
# standing, desk 184 — set by a stood visit, and
# NOT set by a taken-back one: a taking-back
# leaves the window keeping whatever stood there
# before). A lone spinner visit, taken back,
# would leave the window showing its
# before-any-visit face, and the spinner's own
# painting — laid in the shared cells — would
# stand nowhere on the screen to be read. So the
# shipped face feather is visited first: its
# opening visit stands in the same window (the
# two feathers share it and its cells), the
# window's standing is set, and the terminal is
# brought forward again. Then the spinner's
# visit: it paints the shared cells, hangs, and
# is taken back — and its lines stand in the
# window to be read, the window having kept its
# standing through the taking-back, exactly as
# the stone's keeping discipline says.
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
# prove-stone94.sh relaunches the boot.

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


def terminal_forward():
    d = dump()
    return d is not None and d[0] == 1024 and \
        decode(d, 32, 6, "Terminal", WHITE) == "Terminal"


def bring_terminal_forward(tries=10):
    for _ in range(tries):
        if terminal_forward():
            return True
        sendkey("tab")
        time.sleep(0.6)
    return terminal_forward()


def joined_answers():
    """The terminal's kept answers, read whole:
    every answer row joined, whitespace folded."""
    d = dump()
    if d is None or d[0] != 1024:
        return ""
    rows = [row_text(d, row) for row in range(33, 44)]
    joined = " ".join(r for r in rows if r)
    return re.sub(r"\s+", " ", joined)


GX, GY = 5, 26

d = desktop()
expect(d is not None, "the desktop is drawn")

if d is not None:
    expect(await_ears(),
           "the machine answers a benign word: its ears are open")

    # The preparation (see the header): the face
    # feather's opening visit stands in the shared
    # feather window, setting the window's standing,
    # and the terminal is brought forward again —
    # with the terminal forward, the typing's
    # diversion (which carries letters to a feather
    # only while its window stands forward) leaves
    # the typing line alone.
    typewrite("face")
    enter()
    d = waitdump(lambda d: d is not None
                 and count(d, GREEN) > 10000, 30)
    expect(d is not None,
           "the face feather's visit is shown: its green "
           "panel stands in the shared feather window")
    expect(bring_terminal_forward(),
           "the terminal stands forward after the face visit")
    joined = joined_answers()
    expect("The face feather visited." in joined,
           "the face visit stood, whole (read: "
           f"{joined!r})")

    # The visit: the spinner is asked for, and the
    # bench waits — bounded — for the house to take
    # it back. The budget is 500 knocks (five
    # seconds); the bench allows thirty.
    typewrite("feather")
    t0 = time.time()
    enter()
    answer = ""
    elapsed = None
    deadline = t0 + 30
    while time.time() < deadline:
        if terminal_forward():
            answer = joined_answers()
            if "The feather stopped answering, so the house " \
                    "took it back." in answer:
                elapsed = time.time() - t0
                break
        else:
            sendkey("tab")
        time.sleep(0.5)
    if elapsed is None:
        answer = joined_answers()
    expect(elapsed is not None,
           "the taking-back answer stands within the "
           f"bounded wait (read: {answer!r})")
    if elapsed is not None:
        print(f"taking-back answer stood after {elapsed:.1f}s "
              "of bench time")
        expect("The feather stopped answering, so the house "
               "took it back." in answer,
               "the answer says the feather stopped answering "
               "and the house took it back")
    expect("The feather visited, and has gone home again."
           not in answer,
           "the went-home answer does NOT stand for this visit")

    # (a) The spinner's painted lines in the feather
    # window: cycle the windows until the feather
    # window stands forward, then decode its lines.
    feather_fwd = False
    for _ in range(12):
        d = dump()
        if d is not None and d[0] == 1024 and \
                decode(d, GY, GX + 1, "Feather", WHITE) == "Feather":
            feather_fwd = True
            break
        sendkey("tab")
        time.sleep(0.6)
    expect(feather_fwd, "the feather window stands forward")
    if feather_fwd:
        d = dump()
        said = decode(d, GY + 3, GX + 3,
                      "A spinning feather is visiting", WHITE)
        expect(said == "A spinning feather is visiting",
               "the feather window shows the spinner's first "
               f"line — it started (read: {said!r})")
        said = decode(d, GY + 4, GX + 3,
                      "I am going round and round.", WHITE)
        expect(said == "I am going round and round.",
               "the feather window shows the spinner's second "
               f"line (read: {said!r})")
        said = decode(d, GY + 5, GX + 3,
                      "I was checked first, and I am whole.", WHITE)
        expect(said == "I was checked first, and I am whole.",
               "the feather window shows the spinner's third "
               f"line (read: {said!r})")

    # (c) The house stands after: 'time' answered in
    # the terminal — a NEW telling of it, counted
    # against the answers standing before — and
    # then the terminal left and the desktop's face
    # standing.
    expect(bring_terminal_forward(),
           "the terminal stands forward again")
    before = joined_answers().count("The time is")
    typewrite("time")
    enter()
    told = False
    for _ in range(24):
        if joined_answers().count("The time is") > before:
            told = True
            break
        time.sleep(0.5)
    expect(told, "the house answers 'time' after the "
                 "taking-back: it stands")
    for _ in range(3):
        sendkey("tab")
        time.sleep(0.6)
    d = dump()
    expect(d is not None and d[0] == 1024,
           "the desktop's face stands after the terminal is left")
    if d is not None and d[0] == 1024:
        said = decode(d, 2, 4, "Files", WHITE)
        expect(said == "Files",
               "the desktop's icon names stand (read: "
               f"{said!r})")
        said = decode(d, 47, 56, "19:", WHITE)
        expect(said == "19:",
               "the bottom bar's clock stands, telling the "
               f"time (read: {said!r})")

done()
