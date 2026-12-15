# Stone 89 proof, boot 1: the page fetched from
# the far shelf. One instance of the shipped
# disc rises at the BIOS door, joined by the
# emulator's socket road in its stream shape to
# a bench program that is NOT this system
# (proofs/stone89-server.py): a page server
# standing at the road's near-end number,
# 10.0.2.2. No neighbour attends — no Cardnull
# machine answers anything on this wire.
#
# The keeper opens the Chirpy feather, types the
# name 'river' — a page that stands on no
# neighbour's shelf — and presses the fetch key.
# The neighbour's watch ends empty; the host
# then asks the far shelf BY NUMBER: the wire's
# address-asking learns the near end's card
# address, the ask is addressed to it alone, and
# the server answers with the page. The feather
# window must show it: its name on the heading
# row, its three lines beneath — the same
# painting Stone 85's fetched page wears, come
# home by the farther road. The server's own
# log, reckoned by the proof script, tells the
# road the page rode: the broadcast ask heard
# and NOT answered, the address-asking
# answered, the addressed ask answered with the
# page.
#
# The feather window's painting is DECODED
# letter by letter against the system's own
# letter shapes, as Stone 85's proof decodes it.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict:
# this scenario leaves by exit 2 and the proof
# script relaunches. Any other failure is a
# failure.
#
# Usage: python3 proofs/stone89-boot1.py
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
    """Knock with the benign word 'time' until the
    machine answers it, as Stone 85's scenarios
    knock: the risen machine does not hear keys
    struck in its first seconds."""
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


def panel_line(m, row, text, tries=60):
    """Decode one feather-window line (its
    text-face row named by 'row', 16 to 19) over
    fresh dumps until it reads whole or the
    tries run out. The far fetch walks two
    watches before the page stands, so the tries
    stand longer than Stone 85's."""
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
    said = panel_line(a, 16, "I am Chirpy, the browser feather.")
    expect(said == "I am Chirpy, the browser feather.",
           f"the window shows Chirpy's greeting (read: {said!r})")
    a.typewrite("river")
    said = panel_line(a, 18, "Page: river")
    expect(said == "Page: river",
           f"the address line shows the typed name (read: {said!r})")
    a.enter()
    said = panel_line(a, 16, "Page: river")
    expect(said == "Page: river",
           f"the window heads the fetched page with its name (read: {said!r})")
    said = panel_line(a, 17, "The river runs down from")
    expect(said == "The river runs down from",
           f"the window shows the page's first line (read: {said!r})")
    said = panel_line(a, 18, "the hills to the mill pond,")
    expect(said == "the hills to the mill pond,",
           f"the window shows the page's second line (read: {said!r})")
    said = panel_line(a, 19, "and turns the great wheel.")
    expect(said == "and turns the great wheel.",
           f"the window shows the page's third line (read: {said!r})")

verdict([a])
