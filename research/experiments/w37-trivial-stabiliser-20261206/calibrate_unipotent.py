"""Calibrate the count of unipotent elements of Sp(4,q) at q = 3.

Steinberg's theorem gives |G^uni| = q^(dim G - rank G) for a simply connected
simple G.  For Sp(4) dim G = 10 and rank = 2, so the prediction is q^8:
3^8 = 6561 at q = 3 and 7^8 = 5764801 at q = 7.  Enumerating all 51840 elements
of Sp(4,3) decides whether that is the right count before it is used as the
completeness target at q = 7.  Also records the full order spectrum.
"""
import json
from collections import Counter
from itertools import product

Q = 3
IDENT = tuple(1 if i % 5 == 0 else 0 for i in range(16))


def bilin(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def canon(v, q=Q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError


def mul(a, b, q=Q):
    return tuple(sum(a[4 * i + k] * b[4 * k + j] for k in range(4)) % q
                 for i in range(4) for j in range(4))


def elem_order(a, q=Q, cap=200):
    r, e = a, 1
    while r != IDENT:
        r = mul(r, a, q)
        e += 1
        assert e <= cap
    return e


def symplectic_bases(q=Q):
    """All ordered symplectic bases (v0,v1,v2,v3) for the form of W(3,q).

    <x,y> = x0 y2 - x2 y0 + x1 y3 - x3 y1 pairs b0 with b2 and b1 with b3, so a
    symplectic basis needs <v0,v2> = <v1,v3> = 1 and all other pairings zero.
    Exactly |Sp(4,q)| such bases exist.
    """
    vecs = [v for v in product(range(q), repeat=4) if any(v)]
    for e1 in vecs:
        for e2 in vecs:
            if bilin(e1, e2, q) != 1:
                continue
            W = [v for v in vecs if bilin(v, e1, q) == 0 and bilin(v, e2, q) == 0]
            for f1 in W:
                for f2 in W:
                    if bilin(f1, f2, q) != 1:
                        continue
                    yield e1, f1, e2, f2


def main():
    seen = set()
    spec = Counter()
    for basis in symplectic_bases():
        cols = list(basis)                      # images of the standard basis
        flat = tuple(cols[j][i] for i in range(4) for j in range(4))
        assert flat not in seen, "basis enumeration repeated a matrix"
        seen.add(flat)
        spec[elem_order(flat)] += 1
    n = len(seen)
    print(f"|Sp(4,{Q})| enumerated = {n}")
    assert n == 51840, n
    print("order spectrum:", dict(sorted(spec.items())))
    unip = sum(c for o, c in spec.items() if o in (1, 3, 9))
    print(f"unipotent (order in 1,3,9) = {unip}   q^8 = {Q**8}   q^4 = {Q**4}")
    assert unip == Q ** 8, (unip, Q ** 8)
    out = dict(q=Q, group_order=n, spectrum={str(k): v for k, v in sorted(spec.items())},
               unipotent=unip, q8=Q ** 8, q4=Q ** 4,
               dim_G=10, rank_G=2,
               order3=spec.get(3, 0), order5=spec.get(5, 0))
    json.dump(out, open("output/calibrate_unipotent_q3.json", "w"), indent=1)
    print(f"CALIBRATED: |G^uni| = q^8 = {Q**8} (Steinberg); "
          f"so at q=7 the order-7 target is 7^8 - 1 = {7**8 - 1}")


if __name__ == "__main__":
    main()
