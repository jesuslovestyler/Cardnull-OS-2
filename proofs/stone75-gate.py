# Stone 75's gate: the door's Ed25519 reckoning
# (the sigok floor of src/featherdoor.nifla) against
# ground truth, painted to the text screen by the
# gate program prove-stone75.sh builds in its work
# dir (a bare program carrying the feather door as
# its prelude). The gate program lays synthetic
# feather images in memory — each real feather's
# maker value, program bytes and signature text,
# taken from the built feathers — and paints one
# verdict row per reckoning; the last row painted
# carries every verdict at its columns:
#
#   columns 0-3: the four real feathers (welcome,
#     paint, calculator, face), each reckoned over
#     its own maker and program — all must say 1.
#   column 4: the paint feather's signature over
#     the welcome feather's bytes — must say 0.
#   column 5: a true feather with one program byte
#     flipped — must say 0.
#   column 6: a true feather with one signature
#     hex letter changed — must say 0.
#
# The expected row is "1111000". ANY mismatch fails
# the stone before a disc is built: the reckoning
# is the ground truth's, reckoned a second way —
# tools/makerkey.py, itself gated against RFC
# 8032's first test vector in the same proof.

def ready(r):
    if len(r) < 7:
        return False
    s = r[6][:7]
    return len(s) == 7 and all(c in "01" for c in s)

found = waitfor(ready, 180)
expect(found is not None,
       "the gate program painted its verdicts")
if found:
    s = found[6][:7]
    print("verdicts:", s)
    expect(s == "1111000",
           f"sigok's verdicts are 1111000 — the four true feathers reckon "
           f"true, the swapped signature, the flipped program byte and "
           f"the flipped signature letter reckon false (got {s!r})")

done()
