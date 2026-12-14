# Stone 81, the rise scenario: NO input at all,
# and the drawn desktop must stand — the
# nowitness discipline, aimed at the shape that
# died. Before this stone, on the q35 shape the
# doorman's staging of the whole system file ran
# through the firmware's picture ground and over
# its shadowed picture code; the picture asking
# never returned, and the screen stood at the
# 720x400 text mode filled with the file's own
# string table sprayed in random colors. This
# scenario tells that screen from a wedged
# SeaBIOS boot honestly: both stand at 720 wide,
# but the wedge's screen is SeaBIOS's own sparse
# text while the spray covers the screen in
# colored letters — a dense screen is the fault
# itself and FAILS; a sparse one is the bench's
# wedge and leaves by exit 2 for a relaunch.

import sys

BLUE = (0, 0, 170)
GRAY = (170, 170, 170)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def band(d, y0, y1, rgb, x0=0, x1=1024):
    w, h, px = d
    n = 0
    for y in range(y0, y1):
        for x in range(x0, x1):
            o = (y * w + x) * 3
            if (px[o], px[o + 1], px[o + 2]) == rgb:
                n += 1
    return n


def nonblack(d):
    w, h, px = d
    n = 0
    for o in range(0, len(px), 3):
        if px[o] or px[o + 1] or px[o + 2]:
            n += 1
    return n


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 60)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        if nonblack(d) > 60000:
            expect(False, "the desktop never rose: the screen stands "
                          "filled with the staged file's spray")
        else:
            print("WEDGED: SeaBIOS left the boot in its text mode")
            sys.exit(2)
    else:
        expect(False, "with no input at all, a picture screen was "
                      "granted and the desktop is drawn")
if d is not None and d[0] == 1024:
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

done()
