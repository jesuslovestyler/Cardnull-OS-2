# Stone 91 proof, boot 3: the wandering goes
# both ways. The same rising. The keeper
# fetches 'river', follows its first link to
# 'mill', and there follows the mill page's own
# first link — "Back to the [river] you go." —
# and the river page must stand in the window
# again, heading and first line, come home by
# the same road a second time. The wandering is
# a road, not a one-way trick.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone91-boot3.py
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
    a.typewrite("1")
    said = panel_line(a, 17, "The Mill Page", ink=YELLOW)
    expect(said == "The Mill Page",
           f"the mill page stands, followed from the river (read: {said!r})")
    a.typewrite("1")
    said = panel_line(a, 16, "Page: river")
    expect(said == "Page: river",
           f"the river page heads the window again (read: {said!r})")
    said = panel_line(a, 17, "The River Page", ink=YELLOW)
    expect(said == "The River Page",
           f"the river page's heading stands again (read: {said!r})")
    said = panel_line(a, 18, "The river runs down to the mill pond.")
    expect(said == "The river runs down to the mill pond.",
           f"the river page's first line stands again (read: {said!r})")

verdict([a])
