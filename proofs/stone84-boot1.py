# Stone 84 proof, boot 1: the shipped disc itself,
# booted from the ISO file — the desktop gets its
# picture. Tyler's stained-glass art (a cardinal on a
# blossoming branch over the hills, a little stone
# church, approved by him for this place) rides the
# disc as a module, is carried up the doorman's
# bounce to its high home, lifted and unpacked at the
# rising, and laid as the desktop's ground. This
# scenario decodes the picture file itself
# (deskpic.bin, in the build's own root) and holds
# the screen against it: the ground at the rising IS
# the picture, sample for sample; the bar still
# stands at the foot; and when the welcome window is
# dragged away, the ground it stood on is the picture
# again — the wash lays the picture, not a plain
# fill. Read back by sampling the monitor's
# screendump (tools/pixels.py).

import re

BLUE = (0, 0, 170)
GRAY = (170, 170, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

_vals = {}
for _m in re.finditer(r"block\[(\d+)\] = (\d+)",
                      open("src/font.nifla").read()):
    _vals[int(_m.group(1))] = int(_m.group(2))
GLYPHS = {}
for _code in range(32, 127):
    GLYPHS[_code] = tuple(_vals.get((_code - 32) * 8 + _r, 0)
                          for _r in range(8))


def cell_bitmap(d, cx, cy, ink):
    rows = []
    for r in range(8):
        v = 0
        for c in range(8):
            if pixel(d, cx + 2 * c + 1, cy + 2 * r + 1) == ink:
                v |= 1 << (7 - c)
        rows.append(v)
    return tuple(rows)


def decode(d, prow, pcol, text, ink):
    out = []
    for i in range(len(text)):
        bm = cell_bitmap(d, (pcol + i) * 16, prow * 16, ink)
        if all(v == 0 for v in bm):
            out.append(" ")
            continue
        best, bestd = None, 999
        for code, g in GLYPHS.items():
            dist = sum(bin(a ^ b).count("1") for a, b in zip(bm, g))
            if dist < bestd:
                bestd, best = dist, code
        out.append(chr(best) if bestd <= 2 else "?")
    return "".join(out)


def welcome_top(d):
    """The welcome window's top row, found by its
    title — the title's words begin one cell in from
    the window's left (cell 6 at home), on the
    window's top row."""
    for row in range(3, 32):
        if decode(d, row, 7, "Welcome", WHITE) == "Welcome":
            return row
    return 0


def load_picture():
    """deskpic.bin decoded: (palette, indices) — the
    palette's 256 colors, then one palette number for
    each of the picture's 512 by 384 kept pixels, the
    runs walked as the system walks them."""
    try:
        with open("deskpic.bin", "rb") as f:
            data = f.read()
    except OSError:
        return None
    if len(data) < 778 or data[0:4] != b"CNDP":
        return None
    pal = []
    for i in range(256):
        o = 10 + i * 3
        pal.append((data[o], data[o + 1], data[o + 2]))
    idx = bytearray(512 * 384)
    pos = 778
    n = 0
    total = 512 * 384
    while pos + 1 < len(data) and n < total:
        run = data[pos]
        v = data[pos + 1]
        pos += 2
        for _ in range(run):
            if n >= total:
                break
            idx[n] = v
            n += 1
    if n < total:
        return None
    return pal, idx


PIC = load_picture()
expect(PIC is not None, "the picture file decodes whole (CNDP, palette, runs)")


def pic_pixel(d, x, y):
    """The picture's color at screen place (x, y),
    reckoned proportionally as the painter reckons
    it: the kept pixel its place maps to."""
    pal, idx = PIC
    w, h, _ = d
    cx = x * 512 // w
    cy = y * 384 // h
    return pal[idx[cy * 512 + cx]]


def strip_match(d, x0, x1, y0, y1, step):
    """The share of sampled ground points standing in
    the picture's own colors."""
    hit = 0
    all_n = 0
    for y in range(y0, y1, step):
        for x in range(x0, x1, step):
            all_n += 1
            if pixel(d, x, y) == pic_pixel(d, x, y):
                hit += 1
    return hit, all_n


# The desktop rises, its ground already the picture:
# the wait stands on a bare-ground sample in the
# picture's own sky, far from every window and icon.
d = waitdump(lambda d: d is not None and d[0] == 1024
             and PIC is not None
             and pixel(d, 200, 120) == GRAY
             and pixel(d, 980, 40) == pic_pixel(d, 980, 40), 240)
expect(d is not None, "the desktop rose with the picture on its ground")
if d:
    expect(d[1] == 768, f"the granted screen is 1024x768 (height {d[1]})")
    hit, all_n = strip_match(d, 200, 1001, 8, 73, 8)
    expect(hit * 20 >= all_n * 19,
           f"the ground above the windows is the picture "
           f"({hit} of {all_n} samples in the picture's colors)")
    hit, all_n = strip_match(d, 952, 1017, 350, 731, 8)
    expect(hit * 20 >= all_n * 19,
           f"the ground at the screen's right edge is the picture "
           f"({hit} of {all_n} samples in the picture's colors)")
    expect(pixel(d, 300, 760) == BLUE and pixel(d, 1000, 760) == BLUE,
           "the bar is blue from end to end, over the picture")

    # Drag the welcome window DOWN, the house way:
    # the press on its title bar's taking-hold row —
    # the window's top row alone (top row 5, so y 88;
    # a press one row lower stands in the body and
    # takes nothing, Stone 83's lesson) — the taking
    # confirmed by the bar's blue, paced steps, and
    # the drop. (Down, not right: the window is
    # nearly the screen's width, so a rightward drag
    # leaves only a sliver of vacated ground, where a
    # downward drag leaves a broad band of it.) The
    # ground it stood on must come back as the
    # picture.
    PX, PY = 506, 378

    def pointer_to(x, y):
        global PX, PY
        mousemove(x - PX, y - PY)
        PX, PY = x, y

    took = False
    for _attempt in range(3):
        pointer_to(160, 88)
        mousebutton(1)
        time.sleep(0.5)
        d = waitdump(lambda d: d is not None and pixel(d, 144, 90) == BLUE, 8)
        if d is not None:
            took = True
            break
        mousebutton(0)
        time.sleep(0.5)
    expect(took, "the press took hold of the welcome window's bar")
    if took:
        for _ in range(12):
            mousemove(0, 16)
            PY += 16
            time.sleep(0.3)
        mousebutton(0)
        time.sleep(0.6)
        pointer_to(700, 500)
    # The drag's landing is judged by the window's
    # own title, decoded on the row where it now
    # stands — the window follows the drag in whole
    # cells and lands where it lands (the guest's
    # pointer lags the walked steps), so no fixed
    # sample can say where its new edge is. A breath
    # after the title stands decoded, the wash of
    # the old place is complete, and the vacated
    # band judged is the ground between the home
    # place's top and a cell short of the window's
    # new top, across the window's broad middle —
    # clear of the icon column and the invitation.
    d = waitdump(lambda d: d is not None and welcome_top(d) >= 10, 30)
    expect(d is not None,
           "the welcome window was truly dragged from its home place")
    if d:
        time.sleep(1.0)
        d = dump()
        nt = welcome_top(d)
        hit, all_n = strip_match(d, 300, 701, 120, nt * 16 - 16, 8)
        expect(hit * 10 >= all_n * 9,
               f"the ground the window stood on is the picture again — "
               f"the washed ground is the picture, not a plain fill "
               f"({hit} of {all_n} samples in the picture's colors)")
done()
