# Stone 96 proof, boot 2: B with an empty path.
# The same rising and the same 'river' page as
# boot 1. The keeper fetches 'river' — the first
# page of the wandering, with no page behind
# it — and presses B. The plain telling "There
# is no page behind this one." must stand in
# the page area, in the no-neighbour telling's
# manner: Chirpy's name on the heading row, the
# telling under it, and the address line still
# naming the standing page. And the river page
# must still stand whole: its first link is
# followed afterwards, and the mill page comes
# home by it — the telling touched neither the
# page the host holds nor the page's standing
# in the feather.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone96-boot2.py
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
    said = panel_line(a, 16, "Page: river")
    expect(said == "Page: river",
           f"the window heads the fetched page with its name (read: {said!r})")
    said = panel_line(a, 17, "The River Page", ink=YELLOW)
    expect(said == "The River Page",
           f"the river page's heading stands (read: {said!r})")
    # B, with no page behind this one.
    a.typewrite("b")
    said = panel_line(a, 17, "There is no page behind this one.")
    expect(said == "There is no page behind this one.",
           f"the no-page-behind telling stands in the page area (read: {said!r})")
    said = panel_line(a, 16, "I am Chirpy, the browser feather.")
    expect(said == "I am Chirpy, the browser feather.",
           f"the telling stands in the fetch tellings' manner (read: {said!r})")
    said = panel_line(a, 18, "Page: river")
    expect(said == "Page: river",
           f"the address line still names the standing page (read: {said!r})")
    # The river page still stands whole: its
    # first link is followed to the mill page.
    a.typewrite("1")
    said = panel_line(a, 16, "Page: mill")
    expect(said == "Page: mill",
           f"the standing page's first link fetches its page (read: {said!r})")
    said = panel_line(a, 17, "The Mill Page", ink=YELLOW)
    expect(said == "The Mill Page",
           f"the mill page's heading stands (read: {said!r})")
    said = panel_line(a, 18, "The great wheel turns all day,")
    expect(said == "The great wheel turns all day,",
           f"the mill page's first line stands (read: {said!r})")

verdict([a])
