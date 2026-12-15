# Stone 89 proof, boot 2: the far shelf silent.
# The same rising as boot 1, but the bench
# program at the wire's other end hears
# everything and answers nothing — not the
# page-ask broadcast, not the wire's
# address-asking, not an addressed ask. The
# keeper asks the Chirpy feather for 'river'
# all the same. Both watches end empty, and the
# window must tell the empty watch in the
# system's own words, exactly as Stone 85's
# unattended fetch told it: the far road's
# silence is told as plainly as the
# neighbour's.
#
# A boot the bench's SeaBIOS wedged is no
# verdict: exit 2, and the proof script
# relaunches. Any other failure is a failure.
#
# Usage: python3 proofs/stone89-boot2.py
#   <monitor.sock> <dump.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, row_text,
                          verdict, wait_desktop, wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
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


def panel_line(m, row, text, tries=80):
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
    said = panel_line(a, 17, "No neighbour answered.")
    expect(said == "No neighbour answered.",
           f"the window tells the empty watch (read: {said!r})")
    said = panel_line(a, 19, "The shelf may be unattended.")
    expect(said == "The shelf may be unattended.",
           f"the window tells the shelf unattended (read: {said!r})")

verdict([a])
