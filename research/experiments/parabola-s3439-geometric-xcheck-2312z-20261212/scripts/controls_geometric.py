#!/usr/bin/env python3
# controls_geometric.py — negative and positive controls for the geometric
# axis (verify_geometric_s3439.py). All checks print PASS/FAIL with evidence.
#   A  deliberately unsafe 10-set is rejected by the geometric safety check
#      (G1), and a forbidden quad is exhibited geometrically (det == 0).
#   B  random safe 10-sets are correctly reported as not saturated at n=34
#      (G2) with explicit uncovered points.
#   C  the published n=33 seed t0 is safe and saturated at 33; at n=34 the
#      unique uncovered point is +34 (NOT -34): P_{-34} lies on the circle
#      through P_{-4}, P_6, P_{32} (hand-checked: that circle is
#      x^2+y^2+2128x-1117y+26112=0, and P_{-34}=(-34,1156) satisfies it).
#      This confirms the sign erratum in the published kit's hardcoded C1
#      message ("missing -34 at 34") — the assertion itself (not covers(34))
#      is correct and unaffected.
import random
import sys
from itertools import combinations
from verify_geometric_s3439 import det4, prow

def safe_geo(t):
    W = [prow(x) for x in t]
    return all(det4([W[i] for i in q]) != 0 for q in combinations(range(len(W)), 4))

def first_forbidden_quad(t):
    W = [prow(x) for x in t]
    for q in combinations(range(len(W)), 4):
        if det4([W[i] for i in q]) == 0:
            return [t[i] for i in q]
    return None

def uncovered_geo(t, n):
    Wset = set(t)
    W = [prow(x) for x in t]
    triples = [[W[i] for i in tri] for tri in combinations(range(len(W)), 3)]
    unc = []
    for p in range(-n, n + 1):
        if p in Wset:
            continue
        pr = prow(p)
        if not any(det4([pr, a, b, c]) == 0 for a, b, c in triples):
            unc.append(p)
    return unc

def main():
    ok = True
    # A: unsafe set rejected (same set as the published kit's C2)
    bad = [-26, -17, -8, -6, -4, 0, 1, 6, 30, 32]
    a_safe = safe_geo(bad)
    quad = first_forbidden_quad(bad)
    print(f"A: unsafe set geometric-safe? {a_safe} (expect False); first forbidden quad {quad} (sum {sum(quad) if quad else None})")
    ok &= (not a_safe) and quad is not None and sum(quad) == 0
    # B: random safe sets not saturated at 34
    rng = random.Random(2312)
    found = 0
    for _ in range(200):
        r = sorted(rng.sample(range(-34, 35), 10))
        if safe_geo(r):
            u = uncovered_geo(r, 34)
            if u:
                print(f"B: random safe set {r} uncovered at 34: {u[:6]}...")
                found += 1
                if found >= 2:
                    break
    ok &= found >= 2
    print(f"B: found {found} random safe sets correctly non-saturated (expect >=2)")
    # C: t0 sign erratum evidence
    t0 = [-17, -12, -8, -6, -4, 0, 1, 6, 30, 32]
    u34 = uncovered_geo(t0, 34)
    u33 = uncovered_geo(t0, 33)
    # explicit circle check: P_-34 on circle through P_-4, P_6, P_32
    d_neg = det4([prow(-34), prow(-4), prow(6), prow(32)])
    d_pos = det4([prow(34), prow(-4), prow(6), prow(32)])
    print(f"C: t0 uncovered at n=33: {u33} (expect [])")
    print(f"C: t0 uncovered at n=34: {u34} (expect [34]; published C1 message says -34)")
    print(f"C: det(P_-34, P_-4, P_6, P_32) = {d_neg} (expect 0 => -34 IS blocked)")
    print(f"C: det(P_+34, P_-4, P_6, P_32) = {d_pos} (expect nonzero)")
    ok &= (u33 == []) and (u34 == [34]) and (d_neg == 0) and (d_pos != 0)
    print("ALL CONTROLS PASS" if ok else "CONTROL FAILURE")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
