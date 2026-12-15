# Stone 90 proof, boot 2: the page read on.
# The same rising and the same marked page as
# boot 1. The page's text walks to seven display
# lines; the window holds three. After the
# fetch, the keeper presses Space — the reading
# key while a page stands — and the window must
# pass three display lines further in: the
# page's fourth, fifth, and sixth lines stand,
# and "(more)" still stands, for one line more
# stands below. Space again, and the window
# slides to the page's end: its fifth, sixth,
# and seventh lines stand, and "(more)" is
# gone. Space a third time changes nothing —
# the reading already stands at the end (the
# same three lines are read back once more).
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone90-boot2.py
#   <monitor.sock> <dump.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, row_text,
                          verdict, wait_desktop, wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 85)
GX, GY = 5, 26


def await_ears(m):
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


def panel_line(m, row, text, ink=WHITE, coloff=0, tries=60):
    got = None
    for _ in range(tries):
        d = m.dump()
        if d is not None and d[0] == 1024:
            got = decode(m, d, GY + 3 + (row - 16), GX + 3 + coloff,
                         text, ink)
            if got == text:
                return got
        time.sleep(0.5)
    return got


a = Machine(sys.argv[1], sys.argv[2], "A")

da = wait_desktop(a)
if da is None:
    if wedged(a):
        print("WEDGED: SeaBIOS left the boot in its text mode")
        a.quit()
        sys.exit(2)
expect(da is not None, "the desktop is drawn")

if da is not None:
    expect(await_ears(a), "the machine answers a benign word: its ears are open")
    a.typewrite("chirpy")
    a.enter()
    d = None
    for _ in range(25):
        d = a.dump()
        if d is not None and a.count(d, GREEN) > 10000:
            break
        time.sleep(0.4)
    expect(d is not None and a.count(d, GREEN) > 10000,
           "the Chirpy feather visit is shown: its green panel")
    a.typewrite("river")
    a.enter()
    said = panel_line(a, 17, "The River Page", ink=YELLOW)
    expect(said == "The River Page",
           f"the fetched page stands at its beginning (read: {said!r})")
    # The first reading-on: Space.
    a.sendkey("spc")
    said = panel_line(a, 17, "Its water is cold and clear.")
    expect(said == "Its water is cold and clear.",
           f"Space reads on: the fourth display line stands first (read: {said!r})")
    said = panel_line(a, 18, "Boats rest along its banks")
    expect(said == "Boats rest along its banks",
           f"the fifth display line stands (read: {said!r})")
    said = panel_line(a, 19, "where the reeds grow tall")
    expect(said == "where the reeds grow tall",
           f"the sixth display line stands (read: {said!r})")
    said = panel_line(a, 16, "(more)", ink=YELLOW, coloff=43)
    expect(said == "(more)",
           f"'(more)' still stands: one line more below (read: {said!r})")
    # The second reading-on: the window slides to
    # the page's end.
    a.sendkey("spc")
    said = panel_line(a, 17, "Boats rest along its banks")
    expect(said == "Boats rest along its banks",
           f"Space reads to the end: the fifth line stands first (read: {said!r})")
    said = panel_line(a, 19, "and the herons stand watching.")
    expect(said == "and the herons stand watching.",
           f"the page's last line stands (read: {said!r})")
    got = panel_line(a, 16, "(more)", ink=YELLOW, coloff=43, tries=4)
    expect(got != "(more)",
           f"'(more)' is gone at the page's end (read: {got!r})")
    # A third Space: nothing left to read; the
    # end stands as it stood.
    a.sendkey("spc")
    said = panel_line(a, 19, "and the herons stand watching.")
    expect(said == "and the herons stand watching.",
           f"a third Space leaves the end standing (read: {said!r})")

verdict([a])
