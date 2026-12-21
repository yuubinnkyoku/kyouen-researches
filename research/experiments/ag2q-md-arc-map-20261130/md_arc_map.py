#!/usr/bin/env python3
# K1477: experimental map of collinear triples of the affine part of
# M_d = {(t^d, t, 1)} over GF(2^h), for d = 2..12 and h = 3..8.
#
# Complete enumeration over all triples of distinct nonzero t, with both
# primitive moduli per degree (counts are representation-independent, so
# the two moduli must agree). No universal claims; see the item for the
# observed patterns:
#  - d=2: always 0 (M_2 is itself a conic).
#  - d=4 and d=6: zero exactly for odd h (d=6 is K1476's theorem; d=4
#    is the analogous finite observation, h in {3,5,7} zero, h in
#    {4,6,8?} positive).
#  - d=8 = 2^3: zero exactly when gcd(3, h) = 1 (Segre monomial-hyperoval
#    condition), modulo the reduction d mod q-1 at q=8 (t^8 = t).
#  - d=3, 5 (and others) are never arcs in the tested range.

import sys
from math import gcd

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


def count_triples(F, d):
    q = F["q"]
    MUL = F["MUL"]

    def pwf(a, k):
        if a == 0:
            return 0
        return F["EXP"][(F["LOG"][a] * k) % (q - 1)]

    pts = [(pwf(t, d), t) for t in range(1, q)]
    cnt = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        for j in range(i + 1, len(pts)):
            x2, y2 = pts[j]
            A = y1 ^ y2
            B = x1 ^ x2
            C = MUL[A][x1] ^ MUL[B][y1]
            for k2 in range(j + 1, len(pts)):
                x3, y3 = pts[k2]
                if (MUL[A][x3] ^ MUL[B][y3] ^ C) == 0:
                    cnt += 1
    return cnt


def main():
    ds = range(2, 13)
    table = {}
    for h in (3, 4, 5, 6, 7, 8):
        mods = find_primitive_moduli(h, 2)
        row = {}
        for d in ds:
            vals = []
            for m in mods:
                vals.append(count_triples(gf(h, m), d))
            assert vals[0] == vals[1], ("modulus mismatch", h, d, vals)
            row[d] = vals[0]
        table[h] = row
        print("h=%d q=%d: %s" % (h, 1 << h, " ".join(
            "%d:%d" % (d, row[d]) for d in ds)))
    # sanity anchors vs published results
    assert table[3][6] == 0 and table[4][6] == 35 and table[5][6] == 0 \
        and table[6][6] == 1281 and table[7][6] == 0, "K1476 anchors"
    assert table[3][2] == 0 and table[7][2] == 0
    print("MD_ARC_MAP_OK")


if __name__ == "__main__":
    main()
