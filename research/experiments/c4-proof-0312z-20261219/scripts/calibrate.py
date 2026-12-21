#!/usr/bin/env python3
# calibrate.py — model vs integer T4a brute (k4farey pts_int), exact equality.
import sys
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, ".")
import c4core as C
from k4map_shim import pts_int, WD_exact  # local shim replicating k4farey logic

def main():
    cases = [(2,1),(3,1),(3,2),(4,1),(4,3),(5,2),(5,3),(5,4),(7,3),(8,3),
             (9,4),(33,16),(31,15),(12,5),(11,5),(6,1),(7,2),(9,2),(13,4),
             (21,10),(19,9),(17,8),(23,11),(29,14),(41,20),(39,19),
             # interval-1 points (t in (1, beta4) ~ (1, 1.139)):
             (21,20),(17,15),(23,20),(24,21),(11,10),(28,25),(13,12),(14,13)]
    bad = 0
    for (A,B) in cases:
        if gcd(A,B) != 1: continue
        m = Fr(A,B)
        Wm, Dm = C.brute_WD(m)
        P, xs, Hs = pts_int(A,B)
        Wi, Di = WD_exact(P)
        # ev() already scales by den^DEG = B^8, so model values are directly
        # comparable to the integer T4a coordinates
        okw = (Wm == Wi); okd = (Dm == Di)
        st = "OK " if (okw and okd) else "BAD"
        if not (okw and okd): bad += 1
        print("%s t=%d/%d  W model=%d int=%d  D model=%d int=%d  fail=%s" %
              (st, A, B, Wm, Wi, Dm, Di, Di==Wi))
    print("CALIBRATION", "OK" if bad==0 else "FAILED (%d)" % bad)
    return 0 if bad==0 else 1

if __name__ == "__main__":
    sys.exit(main())
