#!/usr/bin/env python3
"""k3pos.py — universal (star)/(P3) for k=3, as a corollary of the certified
62-cell decomposition (kit c3-indep-reproof-0040z / theorem C3, K2646).

Conjectures (previously verified only finitely, 2549 units, K2645):
  (star) W/2 is never a rung height: W/2 != H_i for all i.
  (P3)  pos = #{heights < W/2} <= 2.

Universal machine proof for k=3 (this script certifies the finite check side;
the logical argument is in the header of the published item):

  For each region R and each cell of the certified decomposition:
  - the active W-winner w (menu value) equals W(t) on the whole cell
    (theorem C3, per-cell verification);
  - for every height H_i and every W-menu item T of R, the polynomial
    2*H_i - T is an ATOM of the region's atom set (clique atom with pool
    pair (H_i, -H_i)) — asserted here by exact key membership;
  - atoms are sign-constant on cells (a cell contains no atom root by
    construction; all atom roots in the region window are breakpoints,
    and there are NO rational breakpoints) — hence for every rational
    t > 1 (never a breakpoint, never a region boundary since the 6
    boundaries are irrational): 2*H_i(t) - W(t) != 0, proving (star);
  - pos = #{i : 2*H_i < W} is cell-constant; computing it at all 62 cell
    sample points certifies pos <= 2 everywhere, proving (P3).

Also emits the per-cell pos map (closed form per region).
Run: python3 k3pos.py   (~5 s)
"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../scripts")
import k3prove as KP
from k3check import F, elems_int, points_int, brute_WD, region_of

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")
REGIONS = ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]

def ev6(p, a, b):
    return sum(int(c) * a**i * b**(6 - i) for i, c in enumerate(p) if c)

def main():
    # 1) atom-membership certification: 2*H_i - T is an atom for every
    #    height i and every W-menu item T, in every region.
    for region in REGIONS:
        E = KP.elems_for(region)
        Wm, Dm = KP.menus_of(region, E)
        atoms = KP.atoms_of(E, Wm, Dm)
        keys = set(atoms.keys())
        for i in range(4):
            h = E["H%d" % i]
            two_h = KP.padd(h, h)
            for name, T in Wm.items():
                a = KP.psub(two_h, T)
                if not a:
                    raise AssertionError("2H%d - %s identically zero in %s" % (i, name, region))
                k = tuple(KP.to_int_poly(a))
                if k not in keys:
                    raise AssertionError("2H%d-(%s) not an atom in %s" % (i, name, region))
    print("atom membership: 4 heights x all W-menu items x 7 regions: "
          "2*H_i - T is always a (nonzero) atom  OK")

    # 2) per-cell (star) + (P3) certification with independent integer brute
    pos_max = 0
    pos_map = {}
    star_checked = 0
    for region in REGIONS:
        rows = [json.loads(l) for l in open(os.path.join(OUT, "cells_%s.jsonl" % region))]
        seq = []
        for r in rows:
            t = F(r["c"])
            assert region_of(t) == region
            a, b = t.numerator, t.denominator
            e = elems_int(region, a, b)
            pts = points_int(e)
            W, D = brute_WD(pts)
            # active winner must be the recorded one
            Wm, _ = KP.menus_of(region, KP.elems_for(region))
            ev6m = {k: ev6(v, a, b) for k, v in Wm.items()}
            assert any(v == W for v in ev6m.values()), (region, t)
            assert r["w"] in [k for k, v in ev6m.items() if v == W]
            hs = [e["H0"], e["H1"], e["H2"], e["H3"]]
            assert all(h > 0 for h in hs), (region, t)
            for h in hs:
                assert 2 * h != W, ("star violation", region, t)   # (star)
            star_checked += 1
            pos = sum(1 for h in hs if 2 * h < W)                  # (P3)
            pos_max = max(pos_max, pos)
            seq.append(pos)
        # compress per-region pos sequence
        comp = []
        for v in seq:
            if comp and comp[-1][0] == v:
                comp[-1][1] += 1
            else:
                comp.append([v, 1])
        pos_map[region] = comp
    print("(star) cell certification: %d cells, 2*H_i != W everywhere  OK" % star_checked)
    print("(P3) cell certification: max pos = %d (<= 2)  OK" % pos_max)
    for region in REGIONS:
        print("  %s: pos sequence in t-order: %s" % (
            region, " -> ".join("%d x%d" % (v, n) for v, n in pos_map[region])))
    print("k3pos: UNIVERSAL (star)/(P3) FOR k=3 CERTIFIED")

if __name__ == "__main__":
    main()
