# Stone 8 proof, boot 1: a blank hard disk is attached and
# the disc carries Eastern. The desktop must offer the
# disk plainly; the clock starts on the disc's choice
# (hour 19 against the pinned bench clock); 'setup' must
# ask behind the gate; 'yes' must give the disk its
# keeping; and 'utc' must then be answered as a choice the
# disk will remember, with the clock moving to hour 00.


def hour_of(rows_):
    return rows_[0][72:74]


def region_has(rows_, text):
    return any(text in rows_[r] for r in range(13, 23))


found = waitfor(lambda r: r[4][10:29] == "Welcome to Cardnull", 25)
expect(found is not None, "the desktop is up")
# Stone 83: the offer is waited for on its own, the way
# Stone 43's proof waits — the greeting's first frame
# can stand before the disk's offer is spoken, and a
# check sampled from that frame judged a line the
# machine was still in the middle of saying.
found = waitfor(
    lambda r: region_has(r, "A hard disk is here."), 25)
expect(found is not None,
       "the disk is offered in plain words at boot")
if found:
    expect(hour_of(found) == "19",
           f"the disc's Eastern choice rules before setup (hour {hour_of(found)})")

typewrite("setup")
enter()
found = waitfor(
    lambda r: region_has(r, "This will clear everything on the disk."), 20)
expect(found is not None, "'setup' asks behind the gate, in plain words")

typewrite("yes")
enter()
found = waitfor(
    lambda r: region_has(r, "The disk will remember your choices now."), 20)
expect(found is not None, "'yes' gives the disk its keeping")

typewrite("utc")
enter()
found = waitfor(
    lambda r: region_has(r, "The disk will remember it."), 20)
expect(found is not None, "'utc' is answered as a choice the disk keeps")
found = waitfor(lambda r: hour_of(r) == "00", 15)
expect(found is not None, "the clock moved to the world's time (hour 00)")

done()
