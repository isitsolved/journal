"""Recover a candidate modular denominator and verify the finite Padé identity."""
import argparse
import ctypes as ct
import pathlib

from flint import nmod_poly


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=pathlib.Path)
    parser.add_argument("terms", type=pathlib.Path)
    parser.add_argument("degree", type=int)
    parser.add_argument("denominator", type=pathlib.Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    prime, d = 65521, args.degree
    seq = list(map(int, args.terms.read_text().split()))
    assert len(seq) == 2*d and all(0 <= v < prime for v in seq)
    if args.check:
        q = list(map(int, args.denominator.read_text().split()))
    else:
        lib = ct.CDLL(str(args.library.resolve()))
        n = len(seq)
        ptr = ct.POINTER(ct.c_uint32)
        lib.minimal65521.argtypes = [ptr,ct.c_uint32,ptr,ptr,ptr]
        lib.minimal65521.restype = ct.c_uint32
        c, b, tmp = ((ct.c_uint32*(n+1))() for _ in range(3))
        degree = lib.minimal65521((ct.c_uint32*n)(*seq), n, c, b, tmp)
        print("BM complexity", degree, flush=True)
        assert degree == d
        q = list(c)[:d+1]
    assert len(q) == d+1 and q[0] == 1 and 0 < q[-1] < prime
    Q = nmod_poly(q, prime)
    polynomial = nmod_poly(seq, prime)
    P = (Q*polynomial).truncate(2*d)
    assert P.degree() < d
    A, B, C = P.xgcd(Q)
    assert A == 1 and B*P+C*Q == 1
    if not args.check:
        args.denominator.write_text("\n".join(map(str, q))+"\n", encoding="ascii")
    print("Verified:", {"field":prime,"terms":len(seq),"degree P":P.degree(),
                         "degree Q":Q.degree(),"Q leading":q[-1],
                         "Bezout RHS":str(A)})


if __name__ == "__main__":
    main()
