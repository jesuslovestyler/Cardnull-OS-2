# Stone 85 proof, boot 3: no card fitted.
# One instance of the shipped disc rises with
# '-nic none' — no network card stands in the
# machine. The word 'chirpy' opens the browser
# feather; the keeper types 'welcome' and presses
# Enter, the fetch key. The asking visit stands,
# and the host — having no card to courier with —
# carries the no-card visit home at once, and the
# window must tell, in the system's own no-card
# words, that no network card stands in this
# machine.
#
# The feather window's painting is DECODED letter
# by letter against the system's own letter shapes
# (the bench's decode, from src/font.nifla): the
# panel's cells stand at face rows 29 to 32,
# columns 8 on, in white on green.
#
# A boot the bench's SeaBIOS wedged is no verdict:
# this scenario leaves by exit 2, and
# prove-stone85.sh relaunches it. Any other
# failure is a failure.
#
# Usage: python3 proofs/stone85-boot3.py
#   <monitor.sock> <dump.ppm>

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
    a.typewrite("welcome")
    said = panel_line(a, 18, "Page: welcome")
    expect(said == "Page: welcome",
           f"the address line shows the typed name (read: {said!r})")
    a.enter()
    said = panel_line(a, 17, "No network card stands in this machine,")
    expect(said == "No network card stands in this machine,",
           f"the window tells the no-card words, first line (read: {said!r})")
    said = panel_line(a, 18, "so the page could not be fetched.")
    expect(said == "so the page could not be fetched.",
           f"the window tells the no-card words, second line (read: {said!r})")
    said = panel_line(a, 19, "Page: welcome")
    expect(said == "Page: welcome",
           f"the address line stands under the no-card words (read: {said!r})")

verdict([a])
