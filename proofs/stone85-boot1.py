# Stone 85 proof, boot 1: the page fetched.
# Two instances of the shipped disc rise at the
# BIOS door, joined by the emulator's socket road
# in its stream shape: instance B listens on the
# bench port with the card address
# 52:54:00:12:34:58, instance A connects with
# 52:54:00:12:34:57. On B the keeper's word
# 'attend' opens the bounded watch. On A the word
# 'chirpy' opens the Chirpy feather — the first
# browser — in the feather window it shares with
# its sisters. The keeper types a page's name,
# 'welcome': the letters are carried to the
# feather as visits, as the face feather's letters
# are, and the feather's address line grows with
# them. Then Enter — the fetch key, the feather's
# own key while its face stands forward — asks the
# fetch visit, gift 4000. The host couriers the
# asking over the wire (the feather owns no wire);
# B's watch answers with the page from its shelf;
# the host lays the page into the shared cells and
# carries one more visit home, and A's feather
# window must show the page: its name on the
# heading row, its three lines beneath. B's
# terminal must tell the page kind's two attend
# tellings.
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
# by exit 2, and prove-stone85.sh relaunches the
# PAIR. Any other failure is a failure.
#
# Usage: python3 proofs/stone85-boot1.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, decode, expect, find_line,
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


def panel_line(m, row, text, tries=40):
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
    expect(await_ears(a), "machine A answers a benign word: its ears are open")
    expect(await_ears(b), "machine B answers a benign word: its ears are open")
    b.typewrite("attend")
    b.enter()
    time.sleep(1)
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
    said = panel_line(a, 16, "I am Chirpy, the browser feather.")
    expect(said == "I am Chirpy, the browser feather.",
           f"A's window shows Chirpy's greeting (read: {said!r})")
    # The page's name, typed letter by letter into
    # the feather: the address line grows with it.
    a.typewrite("welcome")
    said = panel_line(a, 18, "Page: welcome")
    expect(said == "Page: welcome",
           f"A's address line shows the typed name (read: {said!r})")
    # The fetch key: Enter, while Chirpy's face
    # stands forward on an empty typing line.
    a.enter()
    said = panel_line(a, 16, "Page: welcome")
    expect(said == "Page: welcome",
           f"A's window heads the fetched page with its name (read: {said!r})")
    said = panel_line(a, 17, "You are welcome here.")
    expect(said == "You are welcome here.",
           f"A's window shows the page's first line (read: {said!r})")
    said = panel_line(a, 18, "This page rode the wire home")
    expect(said == "This page rode the wire home",
           f"A's window shows the page's second line (read: {said!r})")
    said = panel_line(a, 19, "from a neighbour's shelf.")
    expect(said == "from a neighbour's shelf.",
           f"A's window shows the page's third line (read: {said!r})")
    said = find_line(b, "A neighbour asked this machine for a page.")
    expect(said == "A neighbour asked this machine for a page.",
           f"B tells the page asked for (read: {said!r})")
    said = find_line(b, "This machine sent the page it asked for.")
    expect(said == "This machine sent the page it asked for.",
           f"B tells the page sent (read: {said!r})")

verdict([a, b])
