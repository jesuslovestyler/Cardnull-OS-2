#!/usr/bin/env python3
# Seals a built feather (Stone 66): reads the feather's
# card at its head, computes the maker's seal over the
# program bytes, and writes the card's two new lines —
# 'maker: Cardnull' and 'seal: <64 hex digits>' — into
# the card, after the 'checksum:' line and before the
# blank line that ends the card. The feather file is
# rewritten in place.
#
# The seal is a KEYED SHA-256 seal (secret-prefix):
#
#   seal = SHA-256( keyphrase || maker value || program )
#
# where the program bytes are exactly the bytes the
# card's 'bytes:' line counts (the card itself, and so
# the 'bytes:' and 'checksum:' lines, are untouched by
# the sealing and stay valid). The keyphrase bytes
# below must match, byte for byte, the keyphrase table
# inside the seal floor in src/featherdoor.nifla — if
# they drift apart, every feather is refused at the
# door, and Stone 66's proof (Boot 1) fails loudly.
# That loud failure is the guard.
#
# Honesty, recorded in the README at Stone 66: the
# keyphrase stands in this public source, so anyone
# who reads it can seal a feather. This is NOT
# public-key signing. The seal proves these bytes are
# exactly what Cardnull's build sealed, against anyone
# who does not deliberately re-seal with Cardnull's
# own published phrase.
#
# Usage: python3 tools/seal-feather.py <feather-file>

import hashlib
import sys

KEYPHRASE = b"Cardnull seals its feathers by the maker's hand"
MAKER = b"Cardnull"


def main():
    path = sys.argv[1]
    data = open(path, "rb").read()
    blank = data.index(b"\n\n")
    card = data[:blank]
    program = data[blank + 2:]
    lines = card.split(b"\n")
    names = [ln.split(b":", 1)[0] for ln in lines]
    if b"maker" in names or b"seal" in names:
        print(f"seal-feather: {path} already carries a seal", file=sys.stderr)
        return 1
    seal = hashlib.sha256(KEYPHRASE + MAKER + program).hexdigest()
    insert = b"maker: " + MAKER + b"\nseal: " + seal.encode() + b"\n"
    out = data[:blank + 1] + insert + data[blank + 1:]
    open(path, "wb").write(out)
    print(f"Sealed {path} (maker: Cardnull, seal: {seal})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
