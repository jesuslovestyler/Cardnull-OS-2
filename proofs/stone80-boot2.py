# Stone 80 proof, boot 2: no neighbour answers.
# The same pair as boot 1 rises on the bench wire,
# but B's keeper never types 'attend' — B's rings
# are never laid and no ear opens there. On A the
# word 'face' opens the face feather and Enter,
# the errand key, asks the asking visit; the host
# broadcasts the question and watches the
# carriage's bound, the watch ends empty, and the
# visit the host carries home (gift 3002) paints
# the honest negative in A's feather window. This
# shape was chosen over A alone with an
# unconnected peer, as Stone 77's boot 2 was: it
# proves the answer comes from the attending, not
# the wire's mere population.
#
# A boot the bench's SeaBIOS wedged on either
# machine is no verdict: exit 2, and
# prove-stone80.sh relaunches the PAIR.
#
# Usage: python3 proofs/stone80-boot2.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, verdict,
                          wait_desktop, wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GX, GY = 5, 26


def panel_line(m, row, text, tries=40):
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
    a.typewrite("face")
    a.enter()
    d = None
    for _ in range(25):
        d = a.dump()
        if d is not None and a.count(d, GREEN) > 10000:
            break
        time.sleep(0.4)
    expect(d is not None and a.count(d, GREEN) > 10000,
           "A's face feather visit is shown: its green panel")
    a.enter()
    said = panel_line(a, 17, "'What is your name?'")
    expect(said == "'What is your name?'",
           f"A's window shows the question's own words (read: {said!r})")
    said = panel_line(a, 18, "No neighbour answered.")
    expect(said == "No neighbour answered.",
           f"A's window tells the empty watch honestly (read: {said!r})")
    said = panel_line(a, 19, "Letters answered: 0")
    expect(said == "Letters answered: 0",
           f"the count line stands repainted, untouched (read: {said!r})")

verdict([a, b])
