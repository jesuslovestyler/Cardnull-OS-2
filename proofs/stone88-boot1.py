#!/usr/bin/env python3
# Stone 88: the USB road walks every UHCI on the bus.
#
# One scenario, four wirings (the wiring is chosen by
# the shell script; this file is told which truth to
# expect):
#
#   second   — two PIIX3 UHCI controllers, the
#              keyboard on the SECOND. The keys
#              themselves travel the USB road (the
#              emulator gives its keystrokes to the
#              USB keyboard when one stands), so the
#              word 'usb' can only be typed at all if
#              the road found the keyboard; its
#              answer must then name it ready, with
#              its count of brought keys.
#   second9  — the same, with two standalone ICH9
#              UHCI controllers (the silicon of the
#              companion stack, without the EHCI).
#   ehci     — the UTM USB 2.0 wiring: an EHCI with
#              its three UHCI companions, the
#              keyboard on the EHCI bus. The
#              emulator's own ledger is read instead:
#              the keyboard stands on the EHCI at
#              high speed (480 Mb/s) — a road
#              Cardnull does not speak — and no
#              companion holds it. This boot passes
#              before and after the stone; it is the
#              evidence, not the discriminator.
#   none     — no USB at all: 'usb' typed over PS/2
#              must keep its old answer, "No USB
#              keyboard is plugged in."
#
# A wedged boot (the SeaBIOS 720-wide screen) leaves
# by exit 2 and the shell relaunches it.
#
# Keys struck in the machine's first seconds are
# lost whole (Stone 85's bench lesson), so the word
# is knocked — typed and Entered again every few
# seconds — until its answer stands or the watch
# runs out.

import re
import sys
import time

sys.path.insert(0, "proofs")
from stone77bench import Machine, decode, wait_desktop, wedged

sock, dump, mode = sys.argv[1], sys.argv[2], sys.argv[3]
m = Machine(sock, dump, "stone88-" + mode)
if wedged(m):
    print("wedged boot — no verdict", flush=True)
    m.quit()
    sys.exit(2)
d = wait_desktop(m, 60)
if d is None:
    print("NOT OK: the desktop did not rise", flush=True)
    m.quit()
    sys.exit(1)
print("ok: the desktop is drawn", flush=True)

GRAY = (170, 170, 170)
FAILS = []


def expect2(cond, msg):
    print(("ok: " if cond else "NOT OK: ") + msg, flush=True)
    if not cond:
        FAILS.append(msg)


def answer_rows(d):
    rows = {}
    if d is None:
        return rows
    for prow in range(33, 45):
        t = decode(m, d, prow, 7, "x" * 48, GRAY).rstrip()
        if t.strip(". "):
            rows[prow] = t
    return rows


def knock_until(wanted, secs=50):
    """Type 'usb' and Enter, again and again, until a
    row holding `wanted` stands in the keeping."""
    end = time.time() + secs
    while time.time() < end:
        m.typewrite("usb")
        m.enter()
        time.sleep(2.0)
        for t in answer_rows(m.dump()).values():
            if wanted in t:
                return True
        time.sleep(3.0)
    return False


if mode in ("second", "second9"):
    found = knock_until("A USB keyboard is ready.")
    expect2(found,
            "the keyboard on the second UHCI is found and read: "
            "'usb' is answered 'A USB keyboard is ready.'")
    if found:
        rows = answer_rows(m.dump())
        joined = " ".join(rows.values())
        expect2("keys" in joined and "so far." in joined
                and "brought" in joined,
                "the answer tells the keys the road has brought")
elif mode == "ehci":
    info = m.command("info usb")
    expect2("QEMU USB Keyboard" in info and "480 Mb/s" in info,
            "the emulator's ledger: the keyboard stands on the "
            "EHCI at 480 Mb/s, where no UHCI companion holds it")
elif mode == "none":
    found = knock_until("No USB keyboard is plugged in.")
    expect2(found,
            "with no USB in the machine, 'usb' keeps its old "
            "answer: 'No USB keyboard is plugged in.'")
else:
    print("unknown mode: " + mode, flush=True)
    sys.exit(1)

print("FAIL" if FAILS else "PASS", flush=True)
m.quit()
sys.exit(1 if FAILS else 0)
