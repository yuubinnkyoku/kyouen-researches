#!/usr/bin/env python3
# K1476: the M_6 arc theorem, machine-verified.
#
# THEOREM (proved by hand in PROOF.md, machine-checked here):
# Over GF(2^h), three DISTINCT affine points (t1^6,t1,1),(t2^6,t2,1),
# (t3^6,t3,1) of M_6 are collinear iff h is even.
#
# Proof engine: the collinearity determinant equals
#   D = t1^6(t2+t3) + t2^6(t3+t1) + t3^6(t1+t2)
#     = (s1 s2 + s3) * (s1^4 + s1^2 s2 + s2^2)        [char-2 identity]
# with s1,s2,s3 the elementary symmetric functions. For distinct t_i the
# first factor is the discriminant (s1s2+s3 = (t1+t2)(t2+t3)(t3+t1)),
# which is nonzero. The second factor vanishes iff s1 = s2 = 0 (the three
# cube roots of s3, needs primitive cube roots of unity, i.e. 3|(q-1))
# or s1 != 0 and s2/s1^2 in {omega, omega^2}. Both routes need
# 3 | (q-1) iff h even.
#
# This script checks, for q = 8..128:
#  (a) the polynomial identity on random triples (both GF constructions);
#  (b) the characterisation count equals the direct collinear-triple
#      count (complete enumeration over all triples of distinct nonzero t);
#  (c) asserts zero collinear triples for odd h.

import itertools
import random
import sys

sys.path.insert(0, ".")


def clmod(a, modulus, h):
    while a.bit_length() > h:
        a ^= modulus << (a.bit_length() - (h + 1))
    return a


def clmul(a, b, modulus, h):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return clmod(r, modulus, h)


def find_primitive_moduli(h, want):
    q = 1 << h
    found = []
    pats = sorted(range(1, q), key=lambda v: (bin(v).count("1"), v))
    for low in pats:
        modulus = (1 << h) | low
        p = 2
        order = 1
        seen = set()
        ok = True
        while p != 1:
            if p in seen:
                ok = False
                break
            seen.add(p)
            p = clmul(p, 2, modulus, h)
            order += 1
            if order > q:
                ok = False
                break
        if ok and order == q - 1:
            found.append(modulus)
            if len(found) >= want:
                break
    return found


def gf(h, modulus):
    q = 1 << h
    LOG = [0] * q
    EXP = [0] * q
    p = 1
    i = 0
    while True:
        EXP[i] = p
        LOG[p] = i
        i += 1
        p = clmul(p, 2, modulus, h)
        if p == 1:
            break
    assert i == q - 1
    EXP[q - 1] = EXP[0]
    MUL = []
    for a in range(q):
        if a == 0:
            MUL.append([0] * q)
        else:
            la = LOG[a]
            row = [0] * q
            for b in range(1, q):
                row[b] = EXP[(la + LOG[b]) % (q - 1)]
            MUL.append(row)
    return dict(q=q, MUL=MUL, EXP=EXP, LOG=LOG)


def main():
    rng = random.Random(20261130)
    for h in (3, 4, 5, 6, 7):
        for modulus in find_primitive_moduli(h, 2):
            F = gf(h, modulus)
            q = F["q"]
            MUL = F["MUL"]

            def pwf(a, k):
                if a == 0:
                    return 0
                return F["EXP"][(F["LOG"][a] * k) % (q - 1)]

            # (a) identity on random triples
            for _ in range(500):
                t1, t2, t3 = (rng.randrange(q) for _ in range(3))
                D = (MUL[pwf(t1, 6)][t2 ^ t3] ^ MUL[pwf(t2, 6)][t3 ^ t1]
                     ^ MUL[pwf(t3, 6)][t1 ^ t2])
                s1 = t1 ^ t2 ^ t3
                s2 = MUL[t1][t2] ^ MUL[t2][t3] ^ MUL[t3][t1]
                s3 = MUL[MUL[t1][t2]][t3]
                B = pwf(s1, 4) ^ MUL[pwf(s1, 2)][s2] ^ MUL[s2][s2]
                assert D == MUL[MUL[s1][s2] ^ s3][B], \
                    ("identity", h, (t1, t2, t3))
            # (b) direct vs characterisation over all distinct triples
            pts = list(range(1, q))
            direct = 0
            for i, t1 in enumerate(pts):
                x1, y1 = pwf(t1, 6), t1
                for j in range(i + 1, len(pts)):
                    t2 = pts[j]
                    x2, y2 = pwf(t2, 6), t2
                    A = y1 ^ y2
                    Bc = x1 ^ x2
                    C = MUL[A][x1] ^ MUL[Bc][y1]
                    for k2 in range(j + 1, len(pts)):
                        t3 = pts[k2]
                        if (MUL[A][pwf(t3, 6)] ^ MUL[Bc][t3] ^ C) == 0:
                            direct += 1
            n_cube = 0
            n_B = 0
            for t1, t2, t3 in itertools.combinations(pts, 3):
                s1 = t1 ^ t2 ^ t3
                s2 = MUL[t1][t2] ^ MUL[t2][t3] ^ MUL[t3][t1]
                if s1 == 0 and s2 == 0:
                    n_cube += 1
                    continue
                if s1 != 0:
                    B = pwf(s1, 4) ^ MUL[pwf(s1, 2)][s2] ^ MUL[s2][s2]
                    if B == 0:
                        n_B += 1
            char_total = n_cube + n_B
            assert char_total == direct, ("count mismatch", h, direct,
                                          char_total)
            print("h=%d q=%d modulus=%s: collinear=%d (cube-root %d + "
                  "B-route %d) %s"
                  % (h, q, hex(modulus), direct, n_cube, n_B,
                     "ODD-h-arc" if h % 2 == 1 else ""))
            if h % 2 == 1:
                assert direct == 0, ("odd h must have no triple", h)
    print("ARC_THEOREM_OK")


if __name__ == "__main__":
    main()
