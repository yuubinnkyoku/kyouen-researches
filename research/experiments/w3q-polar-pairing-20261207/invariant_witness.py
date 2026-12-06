"""Witnesses of the polar-pairing identity at q=7, from two non-conjugate involutions.

Random swaps fail at q=7 because 2-ovoids are ~10^-91 of all 100-subsets.  Instead a
witness is forced to be invariant under a group element g, which turns the 400-point
system into a small 0/1 feasibility problem over the orbits of g; HiGHS solves it and
the answer is then *verified in exact integers* against every W-line, so the floating
point solver is only a candidate generator.

Two elements are used, with non-conjugate stabilisers in PGSp(4,7):

  g_pseudo = [[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]   g^2 = -I, no fixed point
  g_outer  = [[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]]     B(gx,gy) = -B(x,y)

Round 46 counted 47040 and 13104 invariant 2-ovoids for these two classes, and their
stabilisers are not conjugate, so witnesses from the two runs lie in different orbits.
That is what makes the comparison of their non-isotropic line spectra meaningful.
"""

import argparse
import json
import time

import numpy as np
from scipy.optimize import LinearConstraint, milp

import pg

G_PSEUDO = [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]
G_OUTER = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]


def perm_from_matrix(G, M):
    q = G.q
    out = []
    for p in G.pts:
        v = tuple(sum(M[i][j] * p[j] for j in range(4)) % q for i in range(4))
        out.append(G.index[pg.canon(v, q)])
    assert sorted(out) == list(range(len(G.pts)))
    return out


def orbits_of(perm):
    seen = [False] * len(perm)
    orbs = []
    for i in range(len(perm)):
        if seen[i]:
            continue
        orb, j = [], i
        while not seen[j]:
            seen[j] = True
            orb.append(j)
            j = perm[j]
        orbs.append(tuple(sorted(orb)))
    return orbs


def solve_invariant(G, orbs, m, rng, known=()):
    """One 0/1 solution over orbit variables, as a point bitmask, or None."""
    orb_of = {}
    for oi, orb in enumerate(orbs):
        for i in orb:
            orb_of[i] = oi
    rows = []
    for li in G.iso:
        mult = {}
        for i in G.lines[li]:
            oi = orb_of[i]
            mult[oi] = mult.get(oi, 0) + 1
        row = np.zeros(len(orbs))
        for oi, k in mult.items():
            row[oi] = k
        rows.append(row)
    A = np.array(rows)
    constraints = [LinearConstraint(A, lb=m, ub=m)]
    # exclude the witnesses already found (no-good cuts)
    for S in known:
        row = np.zeros(len(orbs))
        for oi, orb in enumerate(orbs):
            if any((S >> i) & 1 for i in orb):
                row[oi] = 1
        # eliminate exactly this witness: sum over its orbits <= (its orbit count) - 1
        k = int(row.sum())
        constraints.append(LinearConstraint(row.reshape(1, -1), lb=-np.inf, ub=k - 1))
    res = milp(c=rng.random(len(orbs)), constraints=constraints,
               integrality=np.ones(len(orbs)), bounds=(0, 1))
    if res.x is None:
        return None
    S = 0
    for oi, orb in enumerate(orbs):
        if res.x[oi] > 0.5:
            for i in orb:
                S |= 1 << i
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=2)
    ap.add_argument("--witnesses", type=int, default=3)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    t0 = time.time()
    G = pg.Geometry(7)
    print("q=7 points=%d lines=%d isotropic=%d nonisotropic=%d (%.1fs)"
          % (len(G.pts), len(G.lines), len(G.iso), len(G.noniso), time.time() - t0),
          flush=True)
    rng = np.random.default_rng(20261207)
    report = {"q": 7, "m": args.m, "classes": {}}

    for name, M in (("pseudo", G_PSEUDO), ("outer", G_OUTER)):
        perm = perm_from_matrix(G, M)
        orbs = orbits_of(perm)
        sizes = sorted({len(o) for o in orbs})
        print("%s: %d orbits, sizes %s" % (name, len(orbs), sizes), flush=True)
        entry = {"orbits": len(orbs), "orbit_sizes": sizes, "witnesses": []}
        known = []
        for k in range(args.witnesses):
            S = solve_invariant(G, orbs, args.m, rng, known)
            if S is None:
                print("  %s: no (further) invariant witness" % name, flush=True)
                break
            known.append(S)
            assert G.is_movoid(S, args.m), "solver candidate is NOT an m-ovoid"
            bad, hist = G.verify_pairing(S, args.m)
            rec = {
                "size": bin(S).count("1"),
                "identity_violations": len(bad),
                "histogram": {str(k): v for k, v in sorted(hist.items())},
                "max_k": max(hist),
                "min_k": min(hist),
                "bound_2m": 2 * args.m,
                "bound_attained": 2 * args.m in hist,
                "bitmask_hex": format(S, "x"),
            }
            entry["witnesses"].append(rec)
            print("  %s #%d: |S|=%d violations=%d min_k=%d max_k=%d hist=%s"
                  % (name, k, rec["size"], rec["identity_violations"], rec["min_k"],
                     rec["max_k"], rec["histogram"]), flush=True)
        entry["histograms_equal"] = (
            len({json.dumps(w["histogram"], sort_keys=True)
                 for w in entry["witnesses"]}) == 1)
        report["classes"][name] = entry
        print("  %s: %d witnesses, histograms equal=%s"
              % (name, len(entry["witnesses"]), entry["histograms_equal"]), flush=True)

    hists = {name: [json.dumps(w["histogram"], sort_keys=True) for w in e["witnesses"]]
             for name, e in report["classes"].items()}
    flat = [h for v in hists.values() for h in v]
    report["all_histograms_equal_across_classes"] = len(set(flat)) == 1
    with open(args.out, "w", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("across classes equal=%s; wrote %s (%.1fs)"
          % (report["all_histograms_equal_across_classes"], args.out,
             time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
