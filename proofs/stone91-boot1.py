# Stone 91 proof, boot 1: a link followed. One
# instance of the shipped disc rises, joined by
# the stream wire to the far page server (the
# bench program at 10.0.2.2, proofs/
# stone91-server.py), whose 'river' page links
# onward: "Walk on to the [mill]..." and "or
# rest by the [ford]...".
#
# The keeper fetches 'river'. The window must
# show the first link PAINTED as a link: its
# name and its number badge, "mill[1]", in the
# link color (cyan on the green, decoded
# against the palette's own cyan, (85, 255,
# 255)), standing in the line's flow between
# the words around it, which stand in the
# page's white. Then the keeper presses the
# link's key — the digit 1 — and the mill page
# must stand in the window, fetched by the
# feather's own road: its heading "Page: mill",
# its own heading line, its first text line.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone91-boot1.py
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
    said = panel_line(a, 19, "Walk on to the ")
    expect(said == "Walk on to the ",
           f"the link line's first words stand in white (read: {said!r})")
    said = panel_line(a, 19, "mill[1]", ink=CYAN, coloff=15)
    expect(said == "mill[1]",
           f"the link stands painted with its badge, in the link color (read: {said!r})")
    said = panel_line(a, 19, " to see the wheel,", coloff=22)
    expect(said == " to see the wheel,",
           f"the words after the link stand in white (read: {said!r})")
    # The link's key: the digit 1.
    a.typewrite("1")
    said = panel_line(a, 16, "Page: mill")
    expect(said == "Page: mill",
           f"the followed page heads the window (read: {said!r})")
    said = panel_line(a, 17, "The Mill Page", ink=YELLOW)
    expect(said == "The Mill Page",
           f"the mill page's heading stands (read: {said!r})")
    said = panel_line(a, 18, "The great wheel turns all day,")
    expect(said == "The great wheel turns all day,",
           f"the mill page's first line stands (read: {said!r})")

verdict([a])
