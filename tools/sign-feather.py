#!/usr/bin/env python3
# Signs a built feather (Stone 74): reads the
# feather's card at its head, signs the maker's name
# and the program bytes with the maker's private key
# (Ed25519, RFC 8032, by tools/makerkey.py), and
# writes the card's new line —
# 'signature: <128 hex digits>' — into the card,
# after the 'seal:' line and before the blank line
# that ends the card. The feather file is rewritten
# in place.
#
# The signed bytes are the maker line's value and
# then the program bytes — the same stream the
# Stone 66 seal covers after its keyphrase — so the
# seal and the signature stand over exactly the
# same feather. The signature is verified against
# the maker's public key before it is written: a
# signature that does not reckon true is never
# laid into a card.
#
# The private key never stands in this repository.
# It is read from the file CARDNULL_MAKER_KEY names,
# or by default from its keeping place,
# ~/workspace/os2-scratch/maker-key/maker-private-key.txt
# (made once by tools/make-maker-key.py). If no key
# stands there, this tool fails and the build fails
# with it, loudly: since Stone 74 the door counts a
# card without its signature line as a damaged card,
# so a build that cannot sign must not ship feathers
# at all.
#
# Usage: python3 tools/sign-feather.py <feather-file>

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import makerkey

DEFAULT_KEEP = os.path.expanduser(
    "~/workspace/os2-scratch/maker-key/maker-private-key.txt")


def load_seed():
    keep = os.environ.get("CARDNULL_MAKER_KEY", DEFAULT_KEEP)
    if not os.path.exists(keep):
        print(f"sign-feather: no maker's key stands at {keep}; "
              "make one with tools/make-maker-key.py", file=sys.stderr)
        return None
    return bytes.fromhex(open(keep).read().strip())


def main():
    path = sys.argv[1]
    seed = load_seed()
    if seed is None:
        return 1
    data = open(path, "rb").read()
    blank = data.index(b"\n\n")
    card = data[:blank]
    program = data[blank + 2:]
    lines = card.split(b"\n")
    names = [ln.split(b":", 1)[0] for ln in lines]
    if b"signature" in names:
        print(f"sign-feather: {path} already carries a signature",
              file=sys.stderr)
        return 1
    if b"maker" not in names or b"seal" not in names:
        print(f"sign-feather: {path} carries no maker's seal yet; "
              "seal it first", file=sys.stderr)
        return 1
    maker = lines[names.index(b"maker")].split(b": ", 1)[1]
    pub = makerkey.publickey(seed)
    sig = makerkey.sign(seed, maker + program)
    if not makerkey.verify(pub, maker + program, sig):
        print(f"sign-feather: the signature for {path} does not "
              "reckon true; refusing to write it", file=sys.stderr)
        return 1
    insert = b"signature: " + sig.hex().encode() + b"\n"
    seal_at = card.index(b"seal:")
    # The seal line is the card's last line: its ending
    # newline is the first byte of the blank line's
    # pair, so it is sought in the whole feather, and
    # the signature line is laid between the seal line
    # and the blank line.
    seal_end = data.index(b"\n", seal_at) + 1
    out = data[:seal_end] + insert + data[seal_end:]
    open(path, "wb").write(out)
    print(f"Signed {path} (maker's signature: {sig.hex()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
