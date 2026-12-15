# Stone 91 proof, boot 2: the second link, below
# the fold. The same rising and the same 'river'
# page as boot 1. The page's second link,
# [ford], stands on the page's fourth display
# line — BELOW the window's first three, under
# a standing "(more)". The keeper presses 2
# without reading on: the links are numbered by
# the whole page, not by the window's slice of
# it, and the ford page must stand in the
# window: "Page: ford", its heading, its first
# line — a page with no links of its own, and
# no "(more)", for it fits the window whole.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone91-boot2.py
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
           f"the river page stands (read: {said!r})")
    said = panel_line(a, 16, "(more)", ink=YELLOW, coloff=43)
    expect(said == "(more)",
           f"'(more)' stands: the second link lies below the window (read: {said!r})")
    # The second link's key, pressed from the
    # page's first window.
    a.typewrite("2")
    said = panel_line(a, 16, "Page: ford")
    expect(said == "Page: ford",
           f"the second link's page heads the window (read: {said!r})")
    said = panel_line(a, 17, "The Ford Page", ink=YELLOW)
    expect(said == "The Ford Page",
           f"the ford page's heading stands (read: {said!r})")
    said = panel_line(a, 18, "Flat stones cross the shallow water.")
    expect(said == "Flat stones cross the shallow water.",
           f"the ford page's first line stands (read: {said!r})")
    got = panel_line(a, 16, "(more)", ink=YELLOW, coloff=43, tries=4)
    expect(got != "(more)",
           f"no '(more)' stands: the ford page fits the window whole (read: {got!r})")

verdict([a])
