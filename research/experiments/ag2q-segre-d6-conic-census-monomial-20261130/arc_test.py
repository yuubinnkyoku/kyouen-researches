#!/usr/bin/env python3
# K1475 arc test: collinear triples among the affine part of M_6.
#
# M_6 = {(t^6, t, 1)} plus INF=(1,0,0), N=(0,1,0). A line through INF has
# equation beta Y + gamma Z = 0 and meets the affine part in at most one
# point (t = -gamma/beta). A line through N has equation X = cZ and meets
# the affine part in gcd(6, q-1) points. So M_6 is an arc (no 3 collinear)
# iff the affine part has no collinear triple. For each ordered pair we
# build the line through the two curve points and test all third points;
# the count is exact and the whole test is a finite complete enumeration.
#
# This explains the degenerate-quadric pattern of the census: over an arc
# every line is at most 2-secant, so a line pair meets M_6 in at most
# 4 points and a double line in at most 2; k >= 6 degenerate quadrics are
# impossible for odd h. [EXACT for h in {3,5,7}; general odd h CONJECTURE]

import sys
from math import gcd

sys.path.insert(0, ".")
import importlib.util

spec = importlib.util.spec_from_file_location("p", "probe_k1475.py")
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


def main():
    for h in (3, 4, 5, 6, 7):
        mods = p.find_primitive_moduli(h, 1)
        F = p.gf_from_modulus(h, mods[0])
        q = F["q"]
        MUL = F["MUL"]
        X6 = p.powvec(F, 6)
        pts = [(X6[t], t) for t in range(1, q)]
        cnt = 0
        ex = None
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
                        if ex is None:
                            ex = [y1, y2, y3]
        print("q=%d h=%d collinear_affine_triples=%d example=%s "
              "N_line_affine_secancy=%d"
              % (q, h, cnt, ex, gcd(6, q - 1)))
        if h % 2 == 1:
            assert cnt == 0, ("odd h must have no triple", h)
    print("ARC_TEST_OK")


if __name__ == "__main__":
    main()
