# Stone 77 proof, boot 1: the exchange. Two
# instances of the shipped disc rise at the BIOS
# door, joined by the emulator's socket road in
# its stream shape: instance B listens on the
# bench port with the card address
# 52:54:00:12:34:58, instance A connects with
# 52:54:00:12:34:57. On B the keeper's word
# 'attend' opens the bounded watch; then on A the
# word 'greet' speaks. A's screen must tell the
# greeting answered, with the answer's own words;
# B's screen must tell the greeting heard, with
# the greeting's own words, and this machine's
# answer. Each machine types ONE word in this
# proof — Stone 70's recorded terminal fault (a
# word typed after the kept answers' first scroll
# is never answered) is not approached: two answer
# lines stand well inside the region.
#
# A boot the bench's SeaBIOS wedged on either
# machine (its screen still the 720x400 text mode)
# is no verdict: this scenario says so and leaves
# by exit 2, and prove-stone77.sh relaunches the
# PAIR. Any other failure is a failure.
#
# Usage: python3 proofs/stone77-boot1.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import (Machine, expect, find_line, verdict,
                          wait_desktop, wedged)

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
    a.typewrite("greet")
    a.enter()
    said = find_line(a, "A greeting went out, and the neighbour answered.")
    expect(said == "A greeting went out, and the neighbour answered.",
           f"A tells the greeting answered (read: {said!r})")
    said = find_line(a, "The neighbour answered: 'And also with you.'")
    expect(said == "The neighbour answered: 'And also with you.'",
           f"A tells the answer's own words (read: {said!r})")
    said = find_line(b, "A neighbour greeted this machine: 'Peace be with you.'")
    expect(said == "A neighbour greeted this machine: 'Peace be with you.'",
           f"B tells the greeting heard, with its own words (read: {said!r})")
    said = find_line(b, "This machine answered: 'And also with you.'")
    expect(said == "This machine answered: 'And also with you.'",
           f"B tells its own answer (read: {said!r})")

verdict([a, b])
