# Stone 82 proof scenario: the stick, booted as a USB
# hard disc — the doorman asks again. The checks are
# Stone 9's boot-1 checks whole (the drawn desktop, the
# clock's advance, the feather's visit), for the stick
# must bring up the same face the disc does. The one
# measure that differs is the first wait's patience:
# on this road the firmware falters on scattered reads
# and each faltering costs its own transmission
# timeout, seconds at a time, while the doorman asks
# again — so the desktop's rising is given 240 seconds
# where the disc's scenario gives 40. The first wait
# also stands on the welcome panel itself, not the
# bar alone, so the checks that follow sample a
# settled face and not a half-painted one. The later
# waits measure the running system, not the road, and
# stand as Stone 9 wrote them.

BLUE = (0, 0, 170)
GRAY = (170, 170, 170)
GREEN = (0, 170, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def band(d, y0, y1, rgb, x0=0, x1=1024):
    # Stone 83: the band is reckoned inside the frame's
    # own measure — a frame at the firmware's text
    # measure (the SeaBIOS wedge, 720x400) has no rows
    # at 704, and counting there walked off the frame's
    # end and crashed the reckoning instead of letting
    # the wait run out and the wedge be named.
    w, h, px = d
    n = 0
    for y in range(y0, min(y1, h)):
        for x in range(x0, min(x1, w)):
            o = (y * w + x) * 3
            if (px[o], px[o + 1], px[o + 2]) == rgb:
                n += 1
    return n


d = waitdump(lambda d: d is not None and d[0] == 1024 and count(d, BLUE) > 5000
             and pixel(d, 200, 120) == GRAY, 240)
if d is None:
    # Stone 83: the wedge gate, Stone 66's pattern — a
    # boot the firmware wedged at its rising is the
    # bench's no-verdict, named plainly (exit 2), so a
    # shell that relaunches wedged boots can take it
    # again.
    import sys
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "a picture screen was granted and the desktop is drawn")
if d:
    expect(d[1] == 768, f"the granted screen is 1024x768 (height {d[1]})")
    expect(pixel(d, 300, 760) == BLUE and pixel(d, 1000, 760) == BLUE,
           "the bar is blue from end to end")
    expect(band(d, 752, 768, WHITE, 32, 160) > 100,
           "the title 'Cardnull' stands in white on the bar")
    expect(pixel(d, 200, 120) == GRAY, "the welcome panel is light gray")
    expect(band(d, 112, 128, BLACK, 128, 1000) > 500,
           "the panel's first line is drawn (dark letters on the gray)")
    expect(band(d, 176, 192, BLACK, 128, 1000) > 500,
           "the panel's verse line is drawn")
    expect(band(d, 336, 352, GRAY) > 30, "the invitation is drawn")

typewrite("time")
# Stone 38: the typing line lives in the terminal
# window now, at its foot (row 44, y 704..719) — the
# echo stands there, in the same light gray.
d = waitdump(lambda d: d is not None and band(d, 704, 720, GRAY) > 30, 15)
expect(d is not None, "the typing line echoes in light")
enter()
# Stone 38: the answers live in the terminal window
# too, from its first answer row (row 33, y 528..543).
d = waitdump(lambda d: d is not None and band(d, 528, 544, GRAY) > 50, 20)
expect(d is not None, "the word 'time' is answered in light")

d1 = dump()
time.sleep(2.6)
d2 = dump()
diff = sum(1 for x in range(880, 1024) for y in range(752, 768)
           if pixel(d1, x, y) != pixel(d2, x, y))
expect(diff > 20, f"the drawn clock's hand moves ({diff} pixels changed)")

typewrite("feather")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000, 25)
expect(d is not None, "the feather's visit is shown: its green panel as light")
if d:
    expect(band(d, 448, 592, WHITE, 100, 900) > 1000,
           "the feather's own white letters are drawn in its panel")

done()
