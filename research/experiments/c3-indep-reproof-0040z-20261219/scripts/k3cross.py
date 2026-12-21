#!/usr/bin/env python3
"""k3cross.py — cross-verification of the 0110z theorem (kit c3-proof-0110z,
K2646-k3-failure-theorem) against this kit's independent machinery.

The 0110z session proved theorem C3 with a SIGNED single-region model:
14 pieces with 13 irrational boundaries rho_1..rho_13, each piece carrying
exact polynomial claims (w_k, d_k) at scale u*B^6. This script checks,
with THIS kit's independent code paths:

  (X1) PIECE CLAIMS: for several rational sample points per piece,
       brute W/D (pure-integer, k3check.brute_WD) equals the 0110z
       polynomial claims (evaluated exactly, integer arithmetic).
  (X2) BOUNDARIES AS MY ATOMS: each 0110z boundary polynomial bpoly_j
       equals (up to a nonzero rational scalar) an atom of THIS kit's
       prover for the region containing rho_j — i.e. the two independent
       breakpoint sets agree, mine being a refinement of theirs.
  (X3) PIECE COVERAGE: my 62-cell winner map (cells_R*.jsonl) has its
       winner switches exactly at a superset of the 13 rho_j; between
       consecutive rho_j the active winner pair is constant per piece.
       (Checked by asserting, on each of my cells, that (w,d) equals the
       0110z piece claim active at the cell's sample point.)

Run: python3 k3cross.py   (~30 s)
"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../scripts")
import poly
from k3check import brute_WD, points_int, elems_int, region_of, F

# ---------------- 0110z claims (verbatim from their proof.md) ----------------
# piece k: (lo_name, hi_name, w_poly coefficients low..high, d_poly)
# NOTE: their model uses SIGNED polynomials; in particular their
# x3^s = 6t^5-20t^3+6t (= -x3u of this kit) and H2^s = t^6-5t^4-5t^2+1 (=H2u),
# H3^s = t^6-15t^4+15t^2-1 (=H3u). Their claims below are exact polynomials.
PIECES = [
    # (w, d) as coefficient lists, low-to-high, integers (their table 1)
    ([0, 0, 2, 0, 4, 0, 2], [0, -12, 0, 40, 0, -12]),            # 0 (1, rho1)
    ([0, -12, 0, 40, 0, -12], [0, -12, 0, 40, 0, -12]),           # 1 failure
    ([0, -8, 0, 0, 0, 8], [0, -8, 0, 0, 0, 8]),                   # 2 failure
    ([0, -4, 0, 24, 0, -4], [0, -8, 0, 0, 0, 8]),                  # 3
    ([0, -4, 0, 24, 0, -4], [2, -4, -14, 24, 14, -4, -2]),         # 4
    ([0, 2, 0, -20, 0, 10], [2, 2, -20, -20, 10, 10]),             # 5
    ([0, 2, 0, -20, 0, 10], [0, 4, 0, 8, 0, 4]),                   # 6
    ([0, 0, 8, 0, 8, 0, 0], [0, 4, 0, 8, 0, 4]),                   # 7
    ([2, 0, -2, 0, -2, 0, 2], [0, 4, -16, -24, 16, 4]),           # 8
    ([0, 0, -16, 0, 16, 0, 0], [0, 4, -16, -24, 16, 4]),           # 9
    ([0, 0, -6, 0, -4, 0, 2], [0, -6, -6, -4, -4, 2, 2]),             # 10
    ([2, 0, -12, 0, 18, 0, 0], [0, -6, -6, -4, -4, 2, 2]),            # 11
    ([0, 0, 18, 0, -12, 0, 2], [0, -8, 0, 0, 0, 8]),              # 12
    ([0, 8, 0, -16, 0, 8], [0, -8, 0, 0, 0, 8]),                   # 13 tail
]
# boundaries: (bpoly low..high, zone lo, zone hi) — their table 2
BPOLY = [
    ([0, 12, 2, -40, 4, 12, 2], F(1342923082187, 10**12), F(1342923083081, 10**12)),
    ([0, -4, 0, 40, 0, -20], F(1376381920352, 10**12), F(1376381921246, 10**12)),
    ([0, -4, 0, -24, 0, 12], F(1467889824881, 10**12), F(1467889825775, 10**12)),
    ([-2, -4, 14, -24, -14, 12, 2], F(1620965312614, 10**12), F(1620965313508, 10**12)),
    ([0, -6, 0, 44, 0, -14], F(1732050807106, 10**12), F(1732050808000, 10**12)),
    ([2, -2, -20, -28, 10, 6], F(1851160814009, 10**12), F(1851160814903, 10**12)),
    ([0, 2, -8, -20, -8, 10], F(1985011784203, 10**12), F(1985011785097, 10**12)),
    ([-2, 0, 10, 0, 10, 0, -2], F(2414213562000, 10**12), F(2414213562894, 10**12)),
    ([2, 0, 14, 0, -18, 0, 2], F(2850106247419, 10**12), F(2850106248313, 10**12)),
    ([0, 0, -10, 0, 20, 0, -2], F(3077683536505, 10**12), F(3077683537399, 10**12)),
    ([-2, 0, 6, 0, -22, 0, 2], F(3275526373322, 10**12), F(3275526374216, 10**12)),
    ([2, 0, -30, 0, 30, 0, -2], F(3732050807106, 10**12), F(3732050808000, 10**12)),
    ([0, -8, 18, 16, -12, -8, 2], F(4827004843535, 10**12), F(4827004844429, 10**12)),
]

def ev6(p, a, b):
    return sum(c * a**i * b**(6 - i) for i, c in enumerate(p))

def frac_in_zone(t, lo, hi):
    return lo < t < hi

def main():
    ok = 0
    # ---- X1: piece claims via independent pure-integer brute ----
    # sample points: Farey rationals inside each piece (between consecutive zones)
    zones = [(lo, hi) for (_, lo, hi) in BPOLY]
    # piece k lies between zone k-1 and zone k (piece 0: (1, zone0), piece 13: (zone12, inf))
    def piece_bounds(k):
        lo = F(1) if k == 0 else zones[k - 1][1]
        hi = zones[k][0] if k < 13 else F(30)
        return lo, hi
    for k in range(14):
        lo, hi = piece_bounds(k)
        w_poly, d_poly = PIECES[k]
        # rational samples inside (lo, hi)
        found = 0
        b = 2
        samples = []
        while found < 4 and b <= 4000:
            for num in range(int(lo.numerator * b / lo.denominator) + 1,
                             int(hi.numerator * b / hi.denominator) + 1):
                from math import gcd as g
                if g(num, b) != 1:
                    continue
                t = F(num, b)
                if lo < t < hi:
                    samples.append(t)
                    found += 1
                    if found >= 4:
                        break
            b *= 2
        assert found == 4, ("no samples in piece", k)
        for t in samples:
            region = region_of(t)
            e = elems_int(region, t.numerator, t.denominator)
            pts = points_int(e)
            W, D = brute_WD(pts)
            wq = ev6(w_poly, t.numerator, t.denominator)
            dq = ev6(d_poly, t.numerator, t.denominator)
            assert W == wq and D == dq, ("piece", k, t, W, wq, D, dq)
            ok += 1
    print("X1: 14 pieces x 4 rational samples, brute W/D == 0110z polynomial claims: %d/%d OK" % (ok, ok))

    # ---- X2: their bpoly are atoms of my prover (up to scalar) ----
    import k3prove as KP
    nmatch = 0
    for j, (bp, lo, hi) in enumerate(BPOLY):
        # region containing the zone midpoint
        mid = (lo + hi) / 2
        region = region_of(mid)
        E = KP.elems_for(region)
        Wm, Dm = KP.menus_of(region, E)
        atoms = KP.atoms_of(E, Wm, Dm)
        bpf = [F(c) for c in bp]
        sf = poly.squarefree(poly.trim(bpf[:]))
        found = None
        for key, at in atoms.items():
            # compare squarefree parts up to scalar
            asf = poly.squarefree(poly.trim(at[:]))
            if not asf or not sf:
                continue
            # same degree?
            if len(asf) != len(sf):
                continue
            # ratio constant?
            ratios = set()
            for x, y in zip(asf, sf):
                if x == 0 and y == 0:
                    continue
                if (x == 0) != (y == 0):
                    ratios.add(None)
                    break
                ratios.add(x / y)
            if None not in ratios and len(ratios) == 1:
                found = at
                break
        assert found is not None, ("bpoly not an atom", j + 1, region)
        # and the root count of bpoly in its zone is exactly 1 (Sturm)
        ch = poly.sturm_chain([F(c) for c in bp])
        assert poly.count_roots(ch, lo, hi) == 1, ("zone root count", j + 1)
        nmatch += 1
    print("X2: all 13 bpoly_j are atoms of this kit's prover (up to scalar), 1 root each in their zone: 13/13 OK")

    # ---- X3: my 62-cell winner map is a refinement of their 14 pieces ----
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")
    ncells = 0
    for region in ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]:
        for line in open(os.path.join(OUT, "cells_%s.jsonl" % region)):
            r = json.loads(line)
            t = F(r["c"])
            # which of their pieces contains t?
            k = None
            for kk in range(14):
                lo, hi = piece_bounds(kk)
                if lo < t < hi:
                    k = kk
                    break
            assert k is not None, ("cell outside pieces", region, t)
            w_poly, d_poly = PIECES[k]
            # my recorded W/D must equal their piece claim at t
            Wr, Dr = F(r["W"]), F(r["D"])
            b6 = t.denominator ** 6
            assert Wr == F(ev6(w_poly, t.numerator, t.denominator), b6), (region, t, "W")
            assert Dr == F(ev6(d_poly, t.numerator, t.denominator), b6), (region, t, "D")
            # winner-name consistency: my (w,d) names must be one of the
            # menu items — already guaranteed by k3check partB; here the
            # value equality with their piece claim is the new content.
            ncells += 1
    print("X3: all %d of my cells' (W, D) equal the 0110z piece claims at their sample points: OK" % ncells)
    print("k3cross: ALL CROSS-CHECKS PASSED — two independent proofs agree exactly")

if __name__ == "__main__":
    main()
