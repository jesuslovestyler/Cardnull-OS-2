#!/usr/bin/env python3
# Makes the desktop picture's module (deskpic.bin) from
# Tyler's approved art (deskpic.webp, the stained-glass
# cardinal over the hills and the little church,
# approved December 8, 2026: "That's perfect").
#
# The module's shape (Stone 84):
#   bytes 0-3    the mark "CNDP"
#   bytes 4-5    the picture's width, little-endian (512)
#   bytes 6-7    the picture's height, little-endian (384)
#   bytes 8-9    the palette's count, little-endian (256)
#   then the palette: count * 3 bytes, red, green, blue
#   then the picture itself as runs over the palette:
#   pairs of (count, palette number), count 1..255, in
#   row order, until width * height pixels stand named.
#
# The picture is kept at half the desktop's measure
# each way (512x384 for the 1024x768 face) and the
# painter lays each kept pixel over its two-by-two
# ground; the stained glass's flat panes carry the
# halving kindly. The module rides the disc as a
# seventh file (boot/deskpic.bin) and is committed to
# the repository ready-made, so a build needs nothing
# but the file itself; this tool is its provenance,
# run once when the art changes.
#
# Usage: python3 tools/make-deskpic.py [source.webp] [out.bin]
import sys

from PIL import Image

PW, PH, COLORS = 512, 384, 256


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "deskpic.webp"
    out = sys.argv[2] if len(sys.argv) > 2 else "deskpic.bin"
    im = Image.open(src).convert("RGB")
    im = im.resize((PW, PH), Image.LANCZOS)
    q = im.quantize(colors=COLORS, method=Image.MEDIANCUT,
                    dither=Image.Dither.NONE)
    palette = q.getpalette()[:COLORS * 3]
    idx = list(q.getdata())
    assert len(idx) == PW * PH
    body = bytearray()
    body += b"CNDP"
    body += PW.to_bytes(2, "little")
    body += PH.to_bytes(2, "little")
    body += COLORS.to_bytes(2, "little")
    body += bytes(palette)
    run = 1
    for i in range(1, len(idx)):
        if idx[i] == idx[i - 1] and run < 255:
            run += 1
        else:
            body += bytes((run, idx[i - 1]))
            run = 1
    body += bytes((run, idx[-1]))
    open(out, "wb").write(bytes(body))
    print(f"{out}: {len(body)} bytes "
          f"({PW}x{PH}, {COLORS} colors, {len(body) - 10 - COLORS * 3} run bytes)")


if __name__ == "__main__":
    main()
