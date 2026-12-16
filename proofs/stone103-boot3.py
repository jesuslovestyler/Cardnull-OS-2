# Boot 3 of Stone 103's proof: Chirpy stands at the
# EFI door at last. The shipped disc is booted at the
# UEFI door (the bench's OVMF firmware, driven by
# prove-stone103.sh after prove-efi.sh's shape). The
# desktop must rise; the word 'chirpy' must bring the
# Chirpy feather through the door — its own line
# DECODED in the feather window — and the Shield must
# reckon her let in.
#
# Until this stone, this boot could not pass: the EFI
# doorman copied Chirpy's bytes into the modules' row
# but its table stopped at six entries and never
# pointed at her, so the kernel's hands for module 6
# came up empty and the word was answered as though
# no Chirpy rode the disc. That is the fail-before
# this boot carries: on the Stone 102 tree it fails,
# and on this stone's tree it passes.

import re

BLUE = (0, 0, 170)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 170, 0)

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
    if d[0] < (pcol + len(text)) * 16 or d[1] < (prow + 1) * 16:
        return ""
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


GX, GY = 5, 26
SX, SY = 5, 28

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 60)
expect(d is not None, "the desktop is drawn at the EFI door")
if d:
    said = decode(d, 28, 7, "No feather has visited yet.", (170, 170, 170))
    expect(said == "No feather has visited yet.",
           f"the feather window stands at the EFI door (read: {said!r})")

typewrite("chirpy")
enter()
d = waitdump(lambda d: d is not None and count(d, GREEN) > 10000
             and decode(d, GY + 3, GX + 3,
                        "I am Chirpy, the browser feather.", WHITE)
             == "I am Chirpy, the browser feather.", 30)
expect(d is not None,
       "the Chirpy feather visited at the EFI door: her own line stands in the window")

sendkey("esc")
time.sleep(0.8)

typewrite("shield")
enter()
d = waitdump(lambda d: d is not None
             and decode(d, SY, SX + 1, "Shield", WHITE) == "Shield", 25)
expect(d is not None, "the word 'shield' opened the Shield window at the EFI door")
if d:
    said = decode(d, SY + 11, SX + 2,
                  "Feathers let in since this rising: 1", BLACK)
    expect(said == "Feathers let in since this rising: 1",
           f"the reckoning shows Chirpy let in at this door (read: {said!r})")
    said = decode(d, SY + 12, SX + 2, "Feathers turned away: 0", BLACK)
    expect(said == "Feathers turned away: 0",
           f"and none turned away (read: {said!r})")

done()
