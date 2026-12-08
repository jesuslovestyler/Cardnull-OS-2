# Stone 66's gate: the SHA-256 floor against the
# FIPS 180-4 vectors, painted to the text screen by
# the gate program prove-stone66.sh builds in its work
# dir (a bare program carrying the feather door as its
# prelude). Row 0: the empty message. Row 1: "abc".
# Row 2: the 56-byte "abcdbcde...nopq" message — the
# two-block padding edge. The vectors are the ground
# truth: any mismatch fails the stone before any disc
# is booted.

E = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
A = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
M = "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1"

found = waitfor(lambda r: r[0].startswith(E), 25)
expect(found is not None,
       "the SHA-256 floor reckons the empty message to the FIPS 180-4 vector")
if found:
    expect(found[1].startswith(A),
           "the SHA-256 floor reckons 'abc' to the FIPS 180-4 vector")
    expect(found[2].startswith(M),
           "the SHA-256 floor reckons the 56-byte message (the two-block padding edge) to the FIPS 180-4 vector")

done()
