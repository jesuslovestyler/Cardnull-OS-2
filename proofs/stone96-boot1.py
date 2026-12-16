# Stone 96 proof, boot 1: Chirpy steps back.
# One instance of the shipped disc rises, joined
# by the stream wire to the far page server
# (the bench program at 10.0.2.2, proofs/
# stone96-server.py), whose 'river' page links
# onward to 'mill' and 'ford'.
#
# The keeper fetches 'river', follows link 1 to
# 'mill', then presses B — the stepping-back
# key, heard by the host while a page stands —
# and the river page must stand in the window
# again, whole: its heading, its lines, its
# first link painted as a link. B pressed again
# finds the path empty (the mill page stepped
# away from was not kept, and the river page
# was popped, not copied): the plain telling
# "There is no page behind this one." stands in
# the page area, the address line still names
# 'river', and the river page is still the
# standing page — its second link is followed
# to 'ford'. B once more, and the river page
# stands again, stepped back to over the ford
# page, which the following had laid behind it.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone96-boot1.py
#   <monitor.sock> <dump.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, row_text,
                          verdict, wait_desktop, wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 85)
CYAN = (85, 255, 255)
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
    # Follow the first link to the mill page.
    a.typewrite("1")
    said = panel_line(a, 16, "Page: mill")
    expect(said == "Page: mill",
           f"the followed page heads the window (read: {said!r})")
    said = panel_line(a, 17, "The Mill Page", ink=YELLOW)
    expect(said == "The Mill Page",
           f"the mill page's heading stands (read: {said!r})")
    # B: step back. The river page stands again.
    a.typewrite("b")
    said = panel_line(a, 16, "Page: river")
    expect(said == "Page: river",
           f"the stepped-back page heads the window again (read: {said!r})")
    said = panel_line(a, 17, "The River Page", ink=YELLOW)
    expect(said == "The River Page",
           f"the river page's heading stands again (read: {said!r})")
    said = panel_line(a, 18, "The river runs down to the mill pond.")
    expect(said == "The river runs down to the mill pond.",
           f"the river page's first line stands again (read: {said!r})")
    said = panel_line(a, 19, "mill[1]", ink=CYAN, coloff=15)
    expect(said == "mill[1]",
           f"the stepped-back page's link stands painted again (read: {said!r})")
    # B again: the path stands empty now.
    a.typewrite("b")
    said = panel_line(a, 17, "There is no page behind this one.")
    expect(said == "There is no page behind this one.",
           f"the no-page-behind telling stands in the page area (read: {said!r})")
    said = panel_line(a, 18, "Page: river")
    expect(said == "Page: river",
           f"the address line still names the standing page (read: {said!r})")
    # The river page is still the standing page:
    # its second link is followed to 'ford'.
    a.typewrite("2")
    said = panel_line(a, 16, "Page: ford")
    expect(said == "Page: ford",
           f"the stepped-back page's second link fetches its page (read: {said!r})")
    said = panel_line(a, 17, "The Ford Page", ink=YELLOW)
    expect(said == "The Ford Page",
           f"the ford page's heading stands (read: {said!r})")
    said = panel_line(a, 18, "Flat stones cross the shallow water.")
    expect(said == "Flat stones cross the shallow water.",
           f"the ford page's first line stands (read: {said!r})")
    # B: the river page was laid behind the ford
    # page by that following, and stands again.
    a.typewrite("b")
    said = panel_line(a, 16, "Page: river")
    expect(said == "Page: river",
           f"the river page heads the window once more (read: {said!r})")
    said = panel_line(a, 17, "The River Page", ink=YELLOW)
    expect(said == "The River Page",
           f"the river page's heading stands once more (read: {said!r})")

verdict([a])
