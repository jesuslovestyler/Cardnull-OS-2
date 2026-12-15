# Stone 85 proof, boot 4: a name the shelf does
# not hold. The same pair as boot 1 — two
# instances of the shipped disc joined by the
# emulator's socket road, B listening with
# 52:54:00:12:34:58 and attending, A connecting
# with 52:54:00:12:34:57 — but the keeper asks
# for 'zzz', a name on no shelf. B's watch
# answers at once with the not-held page, and
# A's window must show it under the asked name:
# the heading "Page: zzz" and the not-held
# page's three lines. This proves the answer
# rides for any name, held or not — the shelf
# itself says what it does not hold.
#
# The feather window's painting is DECODED letter
# by letter against the system's own letter shapes
# (the bench's decode, from src/font.nifla): the
# panel's cells stand at face rows 29 to 32,
# columns 8 on, in white on green.
#
# A boot the bench's SeaBIOS wedged on either
# machine is no verdict: this scenario leaves by
# exit 2, and prove-stone85.sh relaunches the
# PAIR. Any other failure is a failure.
#
# Usage: python3 proofs/stone85-boot4.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect,
                          row_text, verdict, wait_desktop,
                          wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GX, GY = 5, 26


def await_ears(m):
    """The risen machine does not hear keys struck
    in its first seconds — its first breath (the
    modules lifted, the desktop's picture unpacked)
    outlasts the desktop's first painting, and keys
    struck then are lost whole, as this stone's
    first bench run proved at dump level. So the
    scenario knocks first with a benign word —
    'time', whose answer is three plain lines —
    until the machine answers it, and only then
    begins. A knock whose letters land but whose
    Enter is lost leaves the word standing; the
    next knock's letters join it, the joined word
    is refused and the line cleared, and a later
    knock lands whole — the tries are many, and
    the answer is waited for by its own words."""
    for _ in range(14):
        m.typewrite("time")
        m.enter()
        for _ in range(6):
            d = m.dump()
            if d is not None and d[0] == 1024:
                for row in range(33, 44):
                    if row_text(m, d, row).startswith(
                            "The time is"):
                        return True
            time.sleep(0.5)
    return False


def panel_line(m, row, text, tries=40):
    """Decode one feather-window line (its text-face
    row named by 'row', 16 to 19) over fresh dumps
    until it reads whole or the tries run out."""
    got = None
    for _ in range(tries):
        d = m.dump()
        if d is not None and d[0] == 1024:
            got = decode(m, d, GY + 3 + (row - 16), GX + 3,
                         text, WHITE)
            if got == text:
                return got
        time.sleep(0.5)
    return got


a = Machine(sys.argv[1], sys.argv[3], "A")
b = Machine(sys.argv[2], sys.argv[4], "B")

da = wait_desktop(a)
db = wait_desktop(b)
if da is None or db is None:
    if (da is None and wedged(a)) or (db is None and wedged(b)):
        print("WEDGED: SeaBIOS left a boot in its text mode")
        a.quit()
        b.quit()
        sys.exit(2)
expect(da is not None, "machine A's desktop is drawn")
expect(db is not None, "machine B's desktop is drawn")

if da is not None and db is not None:
    expect(await_ears(a), "machine A answers a benign word: its ears are open")
    expect(await_ears(b), "machine B answers a benign word: its ears are open")
    b.typewrite("attend")
    b.enter()
    time.sleep(1)
    a.typewrite("chirpy")
    a.enter()
    d = None
    for _ in range(25):
        d = a.dump()
        if d is not None and a.count(d, GREEN) > 10000:
            break
        time.sleep(0.4)
    expect(d is not None and a.count(d, GREEN) > 10000,
           "A's Chirpy feather visit is shown: its green panel")
    a.typewrite("zzz")
    said = panel_line(a, 18, "Page: zzz")
    expect(said == "Page: zzz",
           f"A's address line shows the typed name (read: {said!r})")
    a.enter()
    said = panel_line(a, 16, "Page: zzz")
    expect(said == "Page: zzz",
           f"A's window heads the answer with the asked name (read: {said!r})")
    said = panel_line(a, 17, "There is no page by that")
    expect(said == "There is no page by that",
           f"A's window shows the not-held page's first line (read: {said!r})")
    said = panel_line(a, 18, "name on this shelf. Ask")
    expect(said == "name on this shelf. Ask",
           f"A's window shows the not-held page's second line (read: {said!r})")
    said = panel_line(a, 19, "for 'help' to see its pages.")
    expect(said == "for 'help' to see its pages.",
           f"A's window shows the not-held page's third line (read: {said!r})")

verdict([a, b])
