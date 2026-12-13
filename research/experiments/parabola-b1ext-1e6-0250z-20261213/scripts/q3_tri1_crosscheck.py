#!/usr/bin/env python3
# q3_tri1_crosscheck.py — q=3 feasibility via the tri[1]-system, an
# independent cross-check of the tri[0]-based q=3 kills (K2230-era
# quadratic heredoc) used for the new moment-surviving boards
# k=22576 and k=25884.
#
# For each c0 (t = k - c0), the exact-accounting equation for s=1,
#   tri[1](c0,c1,c2) = B[2] - c2 + d1      (c2 = t - c1),
# reduces to an exact-integer CUBIC in c1:
#   2g(x) = -x^3 + (t+c0+1)x^2 + (c0^2-2c0t-t)x + c0(t^2-t) - 2(B[2]-t+d1).
# Roots are found by critical-point segmentation + integer bisection;
# every root is re-verified by the definitional tri_of_c3 system
# (tri[s] = B[(3-s)%3] - c[(3-s)%3] + [s == su]).
#
# Validation here: the 8 published boards with known q=3 verdicts, plus
# fuzz400 vs the O(k^2) brute-force enumeration (q3_feasible_count) on
# random small synthetic boards.
#
# Dev disclosure (bugs found and fixed during development, in-session):
#   v1/v2: critical-point linear coefficient was L = c0^2-2c0t-t-2c0+2
#          (wrong by -2c0); correct is L = c0^2-2c0t-t.
#   v3: the equation used tri[1] = B[1]-c1+d1 (wrong residue index);
#          correct is tri[1] = B[2]-c2+d1, i.e. residue -1 mod 3 = 2.
# Both bugs were caught by the k=4 positive control before any claim.
import sys, time
sys.path.insert(0, ".")
from b1ext2 import tri_of_c3, board_counts3, n_b, q3_feasible_count
from math import isqrt

def q3_feasible_tri1(k, n, S, sq):
    B = board_counts3(n)
    for Sg in ([S, -S] if S else [0]):
        su = (Sg * k*(k-3)//2) % 3
        d1 = 1 if 1 == su else 0
        for c0 in range(0, k+1):
            t = k - c0
            T1 = B[2] - t + d1
            def g2(x):
                c2 = t - x
                return 2*((c0*(c0-1)//2)*x + c0*(c2*(c2-1)//2)
                          + (x*(x-1)//2)*c2 - x - T1)
            L = c0*c0 - 2*c0*t - t
            bb = 2*(t + c0 + 1); cc = L
            crit = []
            disc = bb*bb + 12*cc
            if disc >= 0:
                s = isqrt(disc)
                crit = [(bb + s)//6, (bb - s)//6]
            pts = sorted(set([0, t] + [max(0, min(t, c)) for c in crit] +
                             [max(0, min(t, c+1)) for c in crit]))
            for i in range(len(pts)-1):
                ea, eb = pts[i], pts[i+1]
                if eb <= ea: continue
                ga, gb = g2(ea), g2(eb)
                cands = []
                if ga == 0: cands = [ea]
                if gb == 0 and eb != ea: cands.append(eb)
                if ga != 0 and gb != 0 and (ga > 0) != (gb > 0):
                    while eb - ea > 1:
                        mid = (ea + eb)//2
                        gm = g2(mid)
                        if gm == 0:
                            cands = [mid]; break
                        if (gm > 0) == (ga > 0): ea, ga = mid, gm
                        else: eb, gb = mid, gm
                for c1 in set(cands):
                    c2 = t - c1
                    c = (c0, c1, c2)
                    if (c1 + 2*c2) % 3 != Sg % 3: continue
                    if (c1 + c2) % 3 != sq % 3: continue
                    if c1 > B[1] or c2 > B[2] or c0 > B[0]: continue
                    tri = tri_of_c3(c0, c1, c2)
                    if all(tri[s] == B[(3-s)%3] - c[(3-s)%3] + (1 if s == su else 0) for s in range(3)):
                        return True
    return False

def main():
    print("# tri1-solver validation:")
    allok = True
    for (k, S, sq, expect) in [(4, 1, 15, True), (8, 0, 1302, True), (11, 3, 12539, True),
                               (12, 0, 22330, False), (16, 0, 172200, True), (19, 3, 586373, True),
                               (28, 1, 9211801, False), (56, 16, 1247311816, False)]:
        n = n_b(k)
        r = q3_feasible_tri1(k, n, S, sq)
        ok = r == expect
        if not ok: allok = False
        print(f"#  k={k} S={S}: tri1={r} expect={expect} {'OK' if ok else 'FAIL'}")
    print("VALIDATION", "ALL OK" if allok else "FAILED")

    import random
    random.seed(20261213)
    mism = 0
    for trial in range(400):
        k = random.randint(3, 14)
        n = random.randint(max(2, k//2), 30)
        S = random.randint(0, 5)
        sq = random.randint(0, 40)
        a = q3_feasible_tri1(k, n, S, sq)
        b = q3_feasible_count(k, n, S, sq) > 0
        if a != b:
            mism += 1
            print(f"# MISMATCH k={k} n={n} S={S} sq={sq}: tri1={a} count={b}")
    print("FUZZ400", "ALL OK" if mism == 0 else f"{mism} MISMATCHES")

    for (k, n, S, sq) in [(22576, 958742622687, 10694, 2305934877611682169995410286),
                          (25884, 1444982522483, 10910, 6005478718063578222361487214)]:
        t0 = time.time()
        r = q3_feasible_tri1(k, n, S, sq)
        print(f"# k={k}: tri1-solver q3 = {'FEASIBLE' if r else 'KILL'}  [{time.time()-t0:.1f}s]")
    sys.exit(0 if (allok and mism == 0) else 1)

if __name__ == "__main__":
    main()
