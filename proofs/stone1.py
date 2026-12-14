# Stone 1 proof scenario: first boot.
# The bench machine is started with -m 96, so the screen must
# greet in plain words and report a memory figure that matches
# what the loader's map calls usable for a 96 MiB machine:
# the machine holds 100663296 bytes; the usable sum is a
# little less (the firmware's reserved stretches are not
# usable) — the band (94 MiB, 96 MiB], measured on this bench
# as 100137984 bytes, 95 whole megabytes.
#
# Re-aimed at Stone 83. The face this scenario was written
# against greeted at the screen's head with the memory
# figure under the greeting; the face has since become the
# desktop in words — the name stands at row 0 with the day,
# the greeting ("Welcome to Cardnull") at row 4 over the
# public-domain line, and the memory figure is spoken on
# demand, as the word 'memory' asks for it. The checks
# below judge the same things Stone 1 always judged — the
# name, the greeting, and the loader's figure read plainly
# and agreeing with itself — at the places the face now
# keeps them, the figure asked for the way a person asks.
import re

found = waitfor(lambda r: "Welcome to Cardnull" in r[4], 25)
expect(found is not None, "the welcome appeared on the screen")
if found:
    expect(found[0].startswith(" Cardnull"),
           f"row 1 is the name: {found[0][:20]!r}")
    expect(found[4][10:29] == "Welcome to Cardnull",
           f"row 5 is the greeting: {found[4][:40]!r}")
    expect(found[5][10:].startswith("This computer is public domain"),
           f"row 6 is the giving line: {found[5][:60]!r}")

typewrite("memory")
enter()
found = waitfor(
    lambda r: any(re.search(
        r"This machine has (\d+) bytes of memory \((\d+) megabytes\)\.",
        row) for row in r), 15)
expect(found is not None, "the word 'memory' was answered with the figure")
if found:
    m = None
    for row in found:
        m = re.search(
            r"This machine has (\d+) bytes of memory \((\d+) megabytes\)\.",
            row)
        if m:
            break
    total, megabytes = int(m.group(1)), int(m.group(2))
    expect(94 * 1048576 < total <= 96 * 1048576,
           f"the byte figure {total} is in the band for a 96 MiB machine")
    expect(megabytes == total // 1048576,
           f"the megabyte figure {megabytes} agrees with the bytes")
    print(f"readback: {total} bytes, {megabytes} megabytes")
done()
