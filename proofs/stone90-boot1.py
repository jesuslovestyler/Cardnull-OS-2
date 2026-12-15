# Stone 90 proof, boot 1: the page read plainly.
# One instance of the shipped disc rises, joined
# by the stream wire to the far page server (the
# bench program at 10.0.2.2, proofs/
# stone90-server.py), which keeps a MARKED page:
# 'river' now wears a heading line ("# " at its
# head), a line long enough to wrap at the
# window's width, and more lines than the
# window's three rows hold.
#
# The keeper fetches 'river' by Chirpy's road.
# The window must show the page READ PLAINLY:
#   - the heading line stands without its mark,
#     in the heading color (yellow on the green,
#     decoded against the palette's own yellow,
#     (255, 255, 85));
#   - the long line stands wrapped at the last
#     space the width holds: "...to the mill" on
#     the second row, "pond, and turns the great
#     wheel." on the third;
#   - "(more)" stands at the heading row's end,
#     in the heading color, because more of the
#     page stands below the window.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone90-boot1.py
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
    said = panel_line(a, 18, "Page: river")
    expect(said == "Page: river",
           f"the address line shows the typed name (read: {said!r})")
    a.enter()
    said = panel_line(a, 16, "Page: river")
    expect(said == "Page: river",
           f"the window heads the fetched page with its name (read: {said!r})")
    said = panel_line(a, 17, "The River Page", ink=YELLOW)
    expect(said == "The River Page",
           f"the heading line stands without its mark, in the heading color (read: {said!r})")
    said = panel_line(a, 18, "The river runs down from the hills to the mill")
    expect(said == "The river runs down from the hills to the mill",
           f"the long line stands wrapped at the width's last space (read: {said!r})")
    said = panel_line(a, 19, "pond, and turns the great wheel.")
    expect(said == "pond, and turns the great wheel.",
           f"the wrapped line's remainder stands on the third row (read: {said!r})")
    said = panel_line(a, 16, "(more)", ink=YELLOW, coloff=43)
    expect(said == "(more)",
           f"'(more)' stands at the heading row's end (read: {said!r})")

verdict([a])
