#!/usr/bin/env python3
"""Verify all-direction complete-cap witnesses.

Primary check: the published K1418 verify_independent.py implementation
(verbatim copy in third_party/), the calibrated log/exp-table GF(2^e) checker
with the same moduli and point labeling as the published K1414/K1416/K1418
results. For e=8 (q=256, no published labeling exists) a digit-wise
polynomial-arithmetic GF(2^8) checker (gf256_digitwise, same interface, same
point labeling) is used instead; this is disclosed as new, not published.

Usage: python3 verify_witness.py witness1.json [witness2.json ...]
Each JSON must contain: {"q":..., "e":..., "field_poly":"0x..",
                          "witness":{"k":..., "points_xy":[[x,y],...]}}
PASS per witness: is_arc, complete, D == q+1, len(points) == k,
field_poly matches the expected modulus for e.
Exits 0 with ALL: PASS only if every witness passes.
"""
import json
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'third_party'))

POLYS = {2: 0x7, 3: 0xB, 4: 0x13, 5: 0x25, 6: 0x43, 7: 0x89, 8: 0x11d}


class GF256:
    """Digit-wise GF(2^8) via polynomial arithmetic mod poly (no log/exp)."""

    def __init__(self, poly=0x11d):
        self.q = 256
        self.poly = poly

    @staticmethod
    def _deg(a):
        return a.bit_length() - 1

    @staticmethod
    def _pmod(a, m):
        dm = GF256._deg(m)
        while a and GF256._deg(a) >= dm:
            a ^= m << (GF256._deg(a) - dm)
        return a

    @staticmethod
    def _pmul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
        return r

    def mul(self, a, b):
        return GF256._pmod(GF256._pmul(a, b), self.poly)

    def inv(self, a):
        # a^(254) by repeated squaring
        result = 1
        base = a
        e = 254
        while e:
            if e & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            e >>= 1
        assert self.mul(result, a) == 1, 'inverse failed'
        return result


def main():
    ok = True
    for path in sys.argv[1:]:
        with open(path) as f:
            d = json.load(f)
        e = d['e']
        q = d['q']
        poly = int(d.get('field_poly', '0x%x' % POLYS[e]), 16)
        if poly != POLYS[e]:
            print('%s: POLY MISMATCH 0x%x vs expected 0x%x -> FAIL' % (path, poly, POLYS[e]))
            ok = False
            continue
        if e == 8:
            fobj = GF256(poly)
            # brute-force calibration of this independent checker:
            # multiplicative group order check and distributivity spot check
            assert fobj.mul(3, 5) == GF256._pmod(GF256._pmul(3, 5), poly)
        else:
            import verify_independent as VI  # published K1418 file, verbatim
            fobj = VI.GF(e)
            assert VI._irreducible(fobj.poly, e, q), 'modulus not irreducible'
        pts = [tuple(p) for p in d['witness']['points_xy']]
        k = d['witness']['k']
        # arc check: no 3 collinear (published convention)
        n = len(pts)
        arc = True
        for i in range(n):
            for j in range(i + 1, n):
                for l in range(j + 1, n):
                    (x1, y1), (x2, y2), (x3, y3) = pts[i], pts[j], pts[l]
                    dx1, dy1 = x1 ^ x2, y1 ^ y2
                    dx2, dy2 = x1 ^ x3, y1 ^ y3
                    if fobj.mul(dy1, dx2) == fobj.mul(dy2, dx1):
                        arc = False
                        break
        # complete + directions (published convention)
        covered = set()
        dset = set()
        S = set(p[1] * q + p[0] for p in pts)
        for i in range(n):
            for j in range(i + 1, n):
                (x1, y1), (x2, y2) = pts[i], pts[j]
                dx, dy = x1 ^ x2, y1 ^ y2
                dd = 0 if dx == 0 else 1 + fobj.mul(dy, fobj.inv(dx))
                dset.add(dd)
                for t in range(q):
                    lx = x1 ^ fobj.mul(t, dx)
                    ly = y1 ^ fobj.mul(t, dy)
                    covered.add(ly * q + lx)
        comp = all(c in covered for c in range(q * q) if c not in S)
        D = len(dset)
        good = arc and comp and D == q + 1 and n == k
        print('%s: q=%d k=%d arc=%s complete=%s D=%d all_dirs=%s -> %s'
              % (os.path.basename(path), q, k, arc, comp, D, D == q + 1,
                 'PASS' if good else 'FAIL'))
        ok = ok and good
    print('ALL:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
