# Stone 85 proof, boot 2: no neighbour answers.
# The same pair as boot 1 — two instances of the
# shipped disc joined by the emulator's socket
# road, B listening with 52:54:00:12:34:58, A
# connecting with 52:54:00:12:34:57 — but B's
# keeper never types 'attend': B's rings are never
# laid and no ear opens there. On A, 'chirpy'
# opens the browser feather, the keeper types
# 'welcome' and presses Enter, the fetch key. The
# host couriers the asking over the wire and
# watches; the watch ends empty, and A's window
# must tell "No neighbour answered." This shape
# was chosen over A alone with an unconnected
# peer, as Stone 77's boot 2 was: it proves the
# page comes from the attending, not the wire's
# mere population.
#
# The feather window's painting is DECODED letter
# by letter against the system's own letter shapes
# (the bench's decode, from src/font.nifla): the
# panel's cells stand at face rows 29 to 32,
# columns 8 on, in white on green.
#
# A boot the bench's SeaBIOS wedged on either
# machine is no verdict: this scenario leaves by
# exit 2, and prove-stone85.sh relaunches the
# PAIR. Any other failure is a failure.
#
# Usage: python3 proofs/stone85-boot2.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect,
                          row_text, verdict, wait_desktop,
                          wedged)

GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
GX, GY = 5, 26


def await_ears(m):
    """The risen machine does not hear keys struck
    in its first seconds — its first breath (the
    modules lifted, the desktop's picture unpacked)
    outlasts the desktop's first painting, and keys
    struck then are lost whole, as this stone's
    first bench run proved at dump level. So the
    scenario knocks first with a benign word —
    'time', whose answer is three plain lines —
    until the machine answers it, and only then
    begins. A knock whose letters land but whose
    Enter is lost leaves the word standing; the
    next knock's letters join it, the joined word
    is refused and the line cleared, and a later
    knock lands whole — the tries are many, and
    the answer is waited for by its own words."""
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
    """Decode one feather-window line (its text-face
    row named by 'row', 16 to 19) over fresh dumps
    until it reads whole or the tries run out. The
    fetch watch is three hundred heartbeats, so
    the tries are many."""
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
    expect(await_ears(a), "machine A answers a benign word: its ears are open")
    a.typewrite("chirpy")
    a.enter()
    d = None
    for _ in range(25):
        d = a.dump()
        if d is not None and a.count(d, GREEN) > 10000:
            break
        time.sleep(0.4)
    expect(d is not None and a.count(d, GREEN) > 10000,
           "A's Chirpy feather visit is shown: its green panel")
    a.typewrite("welcome")
    said = panel_line(a, 18, "Page: welcome", tries=40)
    expect(said == "Page: welcome",
           f"A's address line shows the typed name (read: {said!r})")
    a.enter()
    said = panel_line(a, 17, "No neighbour answered.")
    expect(said == "No neighbour answered.",
           f"A's window tells the empty watch (read: {said!r})")
    said = panel_line(a, 19, "The shelf may be unattended.", tries=10)
    expect(said == "The shelf may be unattended.",
           f"A's window adds the unattended word (read: {said!r})")

verdict([a, b])
