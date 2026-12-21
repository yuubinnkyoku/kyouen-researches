#!/usr/bin/env python3
"""k5roots.py — global real-root inventory of the k=5 crossing polynomials
(groundwork for the C5 universal machine proof / integer criterion).

For each crossing polynomial f_a1, f_b1, f_a2, f_b2 (machine-derived in
k5bounds.py, see kit proof.md):
  - squarefree + rational-root test on (1, 30],
  - Sturm root counts on (0,1), (1,30), (30, cauchy_bound)  [no roots beyond 30],
  - isolation + refinement (width < 1e-9) of ALL real roots in (1, 30],
    exact Fraction zone endpoints -> k5roots-zones.json,
  - binding-status check of the extra roots (not the known boundaries
    a1/b1/a2/b2): exact-brute W/D and competitor subset value at rational
    points root +/- 10^-6 on both sides (evidence level: strict margins;
    the complete binding analysis is the next session's full walk).

All arithmetic exact (Fraction). Deterministic.
"""
import sys, json
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import (isolate_roots, refine_interval, sturm_chain, count_roots,
                  squarefree, to_int_poly, cauchy_bound)
from k5core import brute_WD, PX, PY, ev

POLYS = {
 "f_a1": [Fr(c) for c in [-2,12,72,-16,-252,-56,168,-16,-18,12]],
 "f_b1": [Fr(c) for c in [2,20,-40,-240,28,504,56,-240,-14,20]],
 "f_a2": [Fr(c) for c in [2,-20,-30,240,28,-504,28,240,-30,-20,2]],
 "f_b2": [Fr(c) for c in [0,-16,42,96,-224,0,196,-96,-48,16,2]],
}
# known binding boundaries (floats from k5bounds, zones re-derived here)
KNOWN = {"f_a1": [1.464136777358], "f_b1": [1.518197553614],
         "f_a2": [2.690453407637], "f_b2": [2.792852486589]}
# competitor subsets (same convention as k5bounds.py)
def idx(r, sx, sy):
    base = 2 + 4*(r-1)
    k = {(1,1):0, (1,-1):1, (-1,1):2, (-1,-1):3}[(sx, sy)]
    return base + k
C1L = [idx(1,1,1), idx(2,1,-1), idx(3,-1,-1), idx(4,-1,1), idx(5,-1,1)]
C1R = [idx(1,1,1), idx(2,1,-1), idx(3,-1,-1), idx(4,-1,-1), idx(5,-1,1)]
C2R = [idx(1,1,1), idx(2,1,1), idx(3,1,-1), idx(4,1,-1), idx(5,-1,-1)]
COMP = {"f_a1": C1L, "f_b1": C1R, "f_a2": C2R, "f_b2": C2R}

def subset_val(ids, t):
    X = [ev(PX[i], t) for i in ids]
    Y = [ev(PY[i], t) for i in ids]
    return max(max(X)-min(X), max(Y)-min(Y))

def main():
    zones_out = {}
    all_ok = True
    for name, p in POLYS.items():
        ip = to_int_poly(p)
        sf = squarefree([Fr(c) for c in ip]); sfi = to_int_poly(sf)
        ch = sturm_chain([Fr(c) for c in sfi])
        cb = Fr(int(cauchy_bound([Fr(c) for c in sfi])) + 1)
        n_0_1  = count_roots(ch, Fr(0), Fr(1))
        n_1_30 = count_roots(ch, Fr(1), Fr(30))
        n_30   = count_roots(ch, Fr(30), cb)
        irr, rat = isolate_roots(p, Fr(1), Fr(30))
        assert not rat, f"{name}: rational root in (1,30]!"
        zones = []
        for (a, b) in irr:
            a2, b2 = refine_interval(ch, a, b, Fr(1, 10**9))
            zones.append((a2, b2))
        print(f"[{name}] deg {len(p)-1} roots: (0,1)={n_0_1} (1,30)={n_1_30} "
              f"(30,{float(cb):.0f})={n_30} rational=[]")
        for (a2, b2) in zones:
            mid = float((a2+b2)/2)
            known = any(abs(mid-k) < 1e-6 for k in KNOWN[name])
            tag = "BINDING" if known else "extra"
            print(f"  {tag} root zone: ({float(a2):.12f}, {float(b2):.12f}) width={float(b2-a2):.2e}")
            if not known:
                # non-binding evidence: competitor strictly above global W at
                # rational points 1e-6 on both sides of the zone
                midf = (a2 + b2) / 2
                for sgn in (-1, 1):
                    t = midf + Fr(sgn, 10**6)
                    W, D = brute_WD(t)
                    v = subset_val(COMP[name], t)
                    ok = (v > W)
                    all_ok = all_ok and ok
                    print(f"    t={float(t):.9f}: W={float(W):.6f} D={float(D):.6f} "
                          f"competitor={float(v):.6f} competitor>W: {ok}"
                          + ("" if D > W else "  (failure point!)"))
            zones_out.setdefault(name, []).append([str(a2), str(b2), tag])
    with open(__file__.rsplit('/', 1)[0] + '/k5roots-zones.json', 'w') as f:
        json.dump(zones_out, f, indent=1)
    print("K5ROOTS", "OK" if all_ok else "FAIL")

if __name__ == "__main__":
    main()
