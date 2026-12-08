#!/usr/bin/env python3
# The maker's key (Stone 74): Ed25519 (RFC 8032) in
# plain Python, for the build side of Cardnull — the
# keypair's making, the signing of feathers, and the
# verifying of signatures, all in one small module
# that tools/make-maker-key.py and
# tools/sign-feather.py share.
#
# Ed25519 is a true public-key scheme: the private
# key signs and never leaves its keeping place; the
# public key may stand anywhere — in this repository
# it stands in tools/maker-public-key.txt and in the
# feather door's own source — and anyone holding it
# can verify a signature and no one holding it can
# make one. That is the road Stone 66 named and did
# not take: its keyed SHA-256 seal, whose phrase
# stands in the public source, can be re-made by any
# reader; a signature cannot.
#
# The arithmetic is the reference arithmetic of
# RFC 8032, carried in extended twisted-Edwards
# coordinates so no inversion is needed until a
# point is written down: points are (X, Y, Z, T)
# with x = X/Z, y = Y/Z, and T = XY/Z. Run as a
# program, this module proves itself against the
# RFC's own first test vector and prints PASS.

import hashlib

Q = 2 ** 255 - 19
L = 2 ** 252 + 27742317777372353535851937790883648493
D = (-121665 * pow(121666, Q - 2, Q)) % Q
D2 = (2 * D) % Q
I = pow(2, (Q - 1) // 4, Q)


def _sha512(data):
    return hashlib.sha512(data).digest()


def _point_add(P, R):
    A = (P[1] - P[0]) * (R[1] - R[0]) % Q
    B = (P[1] + P[0]) * (R[1] + R[0]) % Q
    C = D2 * P[3] * R[3] % Q
    E_ = P[2] * R[2] % Q
    DD = 2 * E_ % Q
    E = (B - A) % Q
    F = (DD - C) % Q
    G = (DD + C) % Q
    H = (B + A) % Q
    return (E * F % Q, G * H % Q, F * G % Q, E * H % Q)


def _point_double(P):
    A = P[0] * P[0] % Q
    B = P[1] * P[1] % Q
    C = 2 * P[2] * P[2] % Q
    Dd = (-A) % Q
    E = (P[0] + P[1]) * (P[0] + P[1]) - A - B
    E %= Q
    G = (Dd + B) % Q
    F = (G - C) % Q
    H = (Dd - B) % Q
    return (E * F % Q, G * H % Q, F * G % Q, E * H % Q)


def _scalarmult(P, e):
    R = (0, 1, 1, 0)
    while e > 0:
        if e & 1:
            R = _point_add(R, P)
        P = _point_double(P)
        e >>= 1
    return R


def _point_compress(P):
    zinv = pow(P[2], Q - 2, Q)
    x = P[0] * zinv % Q
    y = P[1] * zinv % Q
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


def _point_decompress(s):
    if len(s) != 32:
        return None
    y = int.from_bytes(s, "little") & (2 ** 255 - 1)
    sign = (int.from_bytes(s, "little") >> 255) & 1
    if y >= Q:
        return None
    xx = (y * y - 1) * pow(D * y * y + 1, Q - 2, Q) % Q
    x = pow(xx, (Q + 3) // 8, Q)
    if (x * x - xx) % Q != 0:
        x = x * I % Q
    if (x * x - xx) % Q != 0:
        return None
    if x & 1 != sign:
        x = Q - x
    return (x, y, 1, x * y % Q)


_BY = (4 * pow(5, Q - 2, Q)) % Q
_BX = pow((_BY * _BY - 1) * pow(D * _BY * _BY + 1, Q - 2, Q) % Q,
          (Q + 3) // 8, Q)
if (_BX * _BX - ((_BY * _BY - 1) * pow(D * _BY * _BY + 1, Q - 2, Q) % Q)) % Q != 0:
    _BX = _BX * I % Q
if _BX & 1:
    _BX = Q - _BX
B = (_BX, _BY, 1, _BX * _BY % Q)


def _secret_expand(seed):
    h = _sha512(seed)
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= (1 << 254)
    return a, h[32:]


def publickey(seed):
    """The 32-byte public key for a 32-byte private seed."""
    a, _ = _secret_expand(seed)
    return _point_compress(_scalarmult(B, a))


def sign(seed, msg):
    """The 64-byte Ed25519 signature of msg under seed."""
    a, prefix = _secret_expand(seed)
    A = _point_compress(_scalarmult(B, a))
    r = int.from_bytes(_sha512(prefix + msg), "little") % L
    R = _point_compress(_scalarmult(B, r))
    k = int.from_bytes(_sha512(R + A + msg), "little") % L
    S = (r + k * a) % L
    return R + S.to_bytes(32, "little")


def verify(pub, msg, sig):
    """True when sig is the maker's signature of msg
    under the public key pub — the reckoning the
    feather door's next stone will make its own."""
    if len(pub) != 32 or len(sig) != 64:
        return False
    A = _point_decompress(pub)
    R = _point_decompress(sig[:32])
    if A is None or R is None:
        return False
    S = int.from_bytes(sig[32:], "little")
    if S >= L:
        return False
    k = int.from_bytes(_sha512(sig[:32] + pub + msg), "little") % L
    return _point_compress(_scalarmult(B, S)) == \
        _point_compress(_point_add(R, _scalarmult(A, k)))


if __name__ == "__main__":
    # RFC 8032, Test 1: the ground truth, as the
    # house proves a hash against its vectors.
    seed = bytes.fromhex(
        "9d61b19deffd5a60ba844af492ec2cc4"
        "4449c5697b326919703bac031cae7f60")
    want_pub = bytes.fromhex(
        "d75a980182b10ab7d54bfed3c964073a"
        "0ee172f3daa62325af021a68f707511a")
    want_sig = bytes.fromhex(
        "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
        "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b")
    pub = publickey(seed)
    assert pub == want_pub, "public key does not match the RFC vector"
    sig = sign(seed, b"")
    assert sig == want_sig, "signature does not match the RFC vector"
    assert verify(pub, b"", sig), "the RFC signature does not verify"
    assert not verify(pub, b"x", sig), "a wrong message verified"
    print("PASS: Ed25519 agrees with RFC 8032's first test vector")
