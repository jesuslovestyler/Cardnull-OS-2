# Stone 77 proof, boot 2: no neighbour attends.
# The same pair rises on the same wire, but B is
# never told to attend — B's keeper types nothing,
# so B's rings are never laid and no ear ever
# opens on B: a machine merely PRESENT on the wire
# is not a neighbour attending, and Stone 70's law
# says it must not answer. (This shape was chosen
# over booting A alone with its socket peer
# unconnected: it is the stronger check, proving
# the answer comes from the attending, not from
# the wire's mere population — and it is the
# truthful state, since B's rings are never laid.)
# On A the word 'greet' speaks, and after its
# bound A's screen must tell its honest negative.
#
# Wedge discipline as boot 1: a wedged boot on
# either machine leaves by exit 2 and the pair is
# relaunched.
#
# Usage: python3 proofs/stone77-boot2.py
#   <monitor-a.sock> <monitor-b.sock>
#   <dump-a.ppm> <dump-b.ppm>

import sys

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
expect(db is not None, "machine B's desktop is drawn, its keeper silent")

if da is not None and db is not None:
    a.typewrite("greet")
    a.enter()
    said = find_line(a, "A greeting went out; no neighbour answered.")
    expect(said == "A greeting went out; no neighbour answered.",
           f"A tells its honest negative after its bound (read: {said!r})")

verdict([a, b])
