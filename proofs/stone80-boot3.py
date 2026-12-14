# Stone 80 proof, boot 3: no network card. One
# instance of the shipped disc rises with '-nic
# none'. The word 'face' opens the face feather
# and Enter, the errand key, asks the asking
# visit; no card stands in the machine, so the
# host carries home the no-card visit (gift 3003)
# and the feather window tells it in the system's
# own no-card words, over its two lines.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict:
# exit 2, and prove-stone80.sh relaunches.
#
# Usage: python3 proofs/stone80-boot3.py
#   <monitor.sock> <dump.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, verdict,
                          wait_desktop, wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GX, GY = 5, 26


def panel_line(m, row, text, tries=30):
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
    a.typewrite("face")
    a.enter()
    d = None
    for _ in range(25):
        d = a.dump()
        if d is not None and a.count(d, GREEN) > 10000:
            break
        time.sleep(0.4)
    expect(d is not None and a.count(d, GREEN) > 10000,
           "the face feather visit is shown: its green panel")
    a.enter()
    said = panel_line(a, 18, "No network card stands in this machine,")
    expect(said == "No network card stands in this machine,",
           f"the window tells the no-card standing (read: {said!r})")
    said = panel_line(a, 19, "so the question could not be asked.")
    expect(said == "so the question could not be asked.",
           f"the window tells the question could not be asked (read: {said!r})")

verdict([a])
