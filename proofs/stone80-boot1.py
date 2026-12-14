# Stone 80 proof, boot 1: the errand answered.
# Two instances of the shipped disc rise at the
# BIOS door, joined by the emulator's socket road
# in its stream shape: instance B listens on the
# bench port with the card address
# 52:54:00:12:34:58, instance A connects with
# 52:54:00:12:34:57. On B the keeper's word
# 'attend' opens the bounded watch. On A the word
# 'face' opens the face feather, and then Enter —
# the errand key, the face feather's own key while
# its face stands forward — asks the asking visit,
# gift 3000. The host couriers the feather's
# question over the wire; B's watch answers it at
# once; the host carries the answer home as one
# more visit, and A's feather window must show
# the question pair and the neighbour's answer.
# B's terminal must tell the question kind's two
# attend tellings. Last, a letter pressed on A is
# answered with the count at 1 — the errand visits
# never touched the feather's count of letters.
#
# The feather window's painting is DECODED letter
# by letter against the system's own letter shapes
# (the bench's decode, from src/font.nifla): the
# panel's cells stand at face rows 29 to 32,
# columns 8 on, in white on green (Stone 64's
# reckoning of the window's place).
#
# A boot the bench's SeaBIOS wedged on either
# machine (its screen still the 720x400 text mode)
# is no verdict: this scenario says so and leaves
# by exit 2, and prove-stone80.sh relaunches the
# PAIR. Any other failure is a failure.
#
# Usage: python3 proofs/stone80-boot1.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, find_line,
                          verdict, wait_desktop, wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GX, GY = 5, 26


def panel_line(m, row, text, tries=30):
    """Decode one feather-window line (its text-face
    row named by 'row', 16 to 19) over fresh dumps
    until it reads whole or the tries run out."""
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
    b.typewrite("attend")
    b.enter()
    time.sleep(1)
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
    # The errand key: Enter, while the face stands
    # forward on an empty typing line.
    a.enter()
    said = panel_line(a, 16, "My question for the neighbour:")
    expect(said == "My question for the neighbour:",
           f"A's window shows the question's first line (read: {said!r})")
    said = panel_line(a, 17, "'What is your name?'")
    expect(said == "'What is your name?'",
           f"A's window shows the question's own words (read: {said!r})")
    said = panel_line(a, 18, "The neighbour answered:")
    expect(said == "The neighbour answered:",
           f"A's window shows the answering (read: {said!r})")
    said = panel_line(a, 19, "'My name is Cardinal.'")
    expect(said == "'My name is Cardinal.'",
           f"A's window shows the answer's own words (read: {said!r})")
    said = find_line(b, "A neighbour asked this machine: 'What is your name?'")
    expect(said == "A neighbour asked this machine: 'What is your name?'",
           f"B tells the question heard, with its own words (read: {said!r})")
    said = find_line(b, "This machine answered: 'My name is Cardinal.'")
    expect(said == "This machine answered: 'My name is Cardinal.'",
           f"B tells its own answer (read: {said!r})")
    # The count of letters is the errand's untouched
    # neighbour: one letter pressed now is answered
    # with the count at 1, not more.
    a.sendkey("a")
    said = panel_line(a, 18, "You pressed: a")
    expect(said == "You pressed: a",
           f"A's feather answers a letter after the errand (read: {said!r})")
    said = panel_line(a, 19, "Letters answered: 1")
    expect(said == "Letters answered: 1",
           f"the count stands at 1 — the errand visits never touched it (read: {said!r})")

verdict([a, b])
