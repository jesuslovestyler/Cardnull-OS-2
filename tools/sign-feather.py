#!/usr/bin/env python3
# Signs a built feather (Stone 74): reads the
# feather's card at its head, signs the maker's name
# and the program bytes with the maker's private key
# (Ed25519, RFC 8032, by tools/makerkey.py), and
# writes the card's new line —
# 'signature: <128 hex digits>' — into the card,
# after the seal line and before the blank line
# that ends the card. The feather file is rewritten
# in place. Since Stone 95 the seal line itself is
# written under the word 'signature:' (its value
# exactly 64 hex digits), so this tool finds the
# seal line under either word — 'seal:', or a
# 'signature:' line whose value is exactly 64 hex
# digits — and a card already carries a signature
# only when a 'signature:' line's value is exactly
# 128 hex digits.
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

    def value(ln):
        return ln.split(b": ", 1)[1] if b": " in ln else b""

    # The seal line stands under either word (Stone
    # 95): a line named 'seal', or a line named
    # 'signature' whose value is exactly 64 hex
    # digits. A true signature already carried is a
    # 'signature' line whose value is exactly 128
    # hex digits.
    seal_idx = None
    has_signature = False
    for i, ln in enumerate(lines):
        if names[i] == b"seal":
            seal_idx = i
        elif names[i] == b"signature":
            if len(value(ln)) == 64:
                seal_idx = i
            elif len(value(ln)) == 128:
                has_signature = True
    if has_signature:
        print(f"sign-feather: {path} already carries a signature",
              file=sys.stderr)
        return 1
    if b"maker" not in names or seal_idx is None:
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
    # Walk the card's lines to the seal line's end:
    # the seal line is the card's last line, its
    # ending newline the first byte of the blank
    # line's pair, and the signature line is laid
    # between the seal line and the blank line.
    seal_end = 0
    for i, ln in enumerate(lines):
        seal_end += len(ln) + 1
        if i == seal_idx:
            break
    out = data[:seal_end] + insert + data[seal_end:]
    open(path, "wb").write(out)
    print(f"Signed {path} (maker's signature: {sig.hex()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
