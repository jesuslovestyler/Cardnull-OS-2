#!/usr/bin/env python3
# Makes the maker's keypair (Stone 74), once.
#
# The private seed is written to its keeping place
# OUTSIDE this repository — by default
# ~/workspace/os2-scratch/maker-key/maker-private-key.txt,
# or the file CARDNULL_MAKER_KEY names — with the
# owner's eyes only (mode 0600). It is never written
# into the repository: a private key that stands in
# a public source is no longer private, and a
# signature anyone can make proves nothing.
#
# The public key is written into the repository at
# tools/maker-public-key.txt, and stands besides in
# the feather door's own source: a public key is
# meant to be public — it lets any reader verify a
# feather's signature, and lets no one make one.
#
# The tool refuses to run twice: if a private key
# already stands in the keeping place, it stops.
# Making a new key is a deliberate act — every
# feather signed by the old key would fail the new
# key's reckoning — and belongs to its own stone,
# with the public key in the door changed the same
# day.
#
# Usage: python3 tools/make-maker-key.py

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import makerkey

DEFAULT_KEEP = os.path.expanduser(
    "~/workspace/os2-scratch/maker-key/maker-private-key.txt")


def main():
    keep = os.environ.get("CARDNULL_MAKER_KEY", DEFAULT_KEEP)
    if os.path.exists(keep):
        print(f"make-maker-key: a maker's key already stands at {keep}; "
              "refusing to make another", file=sys.stderr)
        return 1
    seed = os.urandom(32)
    os.makedirs(os.path.dirname(keep), exist_ok=True)
    fd = os.open(keep, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(seed.hex() + "\n")
    pub = makerkey.publickey(seed)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "maker-public-key.txt"), "w") as f:
        f.write(pub.hex() + "\n")
    print(f"Made the maker's keypair: the private seed keeps at {keep} "
          "(outside this repository, mode 0600); the public key stands "
          "in tools/maker-public-key.txt:")
    print(pub.hex())
    return 0


if __name__ == "__main__":
    sys.exit(main())
