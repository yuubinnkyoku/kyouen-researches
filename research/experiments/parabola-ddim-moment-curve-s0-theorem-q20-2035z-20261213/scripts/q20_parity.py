#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 addendum 2: Parity Lemma (universal, cap-free).

Lemma (proved in K2289, machine-verified here): in the s0 moment-curve
exchange graph, one unit exchange moves a stone x -> x-1 and a stone
y -> y+1, so the norm (sum of squares) changes by
    (x-1)^2 - x^2 + (y+1)^2 - y^2 = 2(y-x)+2,
which is EVEN. inc(X) = norm(X) - norm(W) telescopes along any exchange
path, hence inc(X) is even for EVERY state reachable at ANY cap.

Corollaries verified here:
  C1  every reachable inc value is even, for every cap and m sampled
      (caps 14m-70, 14m-14, 16m, 20m, 24m);
  C2  every edge applied by the census BFS has even ground-truth
      Delta inc (recomputed from norm_of, not from the BFS formula);
  C3  the BFS cumulative inc equals the ground-truth
      norm_of(X) - norm_of(W) on every reachable state (telescope
      check, semantic independence of the 2(y-x)+2 formula);
  C4  the published census (d2m_deep_census.census_states) returns
      only even values;
  C5  all 207 stable patterns and all 419 boundary families have
      (c, d) both even; all 671 one-off residual states have even inc.

Epistemic status: the lemma itself is PROVED (one line, above); this
script is the independent machine verification + data cross-check.
"""
import json
import sys

sys.path.insert(0, ".")
import q20_theorem
from q20_extract import bfs, W_blocks, sym_apply
from s0_minnorm_theorem import norm_of

CAP_C = 20


def flatten(state):
    pts = []
    for s, e in state:
        pts.extend(range(s, e + 1))
    return pts


def main():
    q20_theorem.load()
    bad = 0

    print("== C3/C2: ground-truth norm checks at cap 20m")
    for m in (13, 22, 33, 58, 100):
        seen, _ = bfs(m, CAP_C * m)
        W = W_blocks(m)
        nw = norm_of(flatten(W))
        c3 = sum(1 for st, inc in seen.items()
                 if inc != norm_of(flatten(st)) - nw)
        edges = 0
        ebad = 0
        for st in seen:
            nb = len(st)
            for i in range(nb):
                for j in range(nb):
                    x = st[i][0]
                    y = st[j][1]
                    if x == y or x == y + 2:
                        continue
                    nst = sym_apply(st, i, j)
                    if nst is None:
                        continue
                    edges += 1
                    d = norm_of(flatten(nst)) - norm_of(flatten(st))
                    if d % 2:
                        ebad += 1
        bad += c3 + ebad
        print(f"  m={m}: states={len(seen)} telescope_mismatch={c3} "
              f"edges={edges} odd_delta_edges={ebad}")

    print("== C1: all reachable incs even, across caps")
    for m in (33, 58):
        for name, cap in (("14m-70", 14 * m - 70), ("14m-14", 14 * m - 14),
                          ("16m", 16 * m), ("20m", 20 * m), ("24m", 24 * m)):
            seen, _ = bfs(m, cap)
            odd = [v for v in seen.values() if v % 2]
            bad += len(odd)
            print(f"  m={m} cap={name}({cap}): states={len(seen)} "
                  f"odd_incs={len(odd)}")

    print("== C4: published census values are even")
    from d2m_deep_census import census_states
    for m in (33, 58, 100):
        _, vs, _, nst = census_states(m, CAP_C * m)
        odd = [v for v in vs if v % 2]
        bad += len(odd)
        print(f"  m={m}: nstates={nst} values={len(vs)} odd={len(odd)}")

    print("== C5: pattern/family/one-off data parity")
    pats = json.load(open("q20_patterns.json"))
    podd = [p["tag"] for p in pats
            if p["inc"][0] % 2 or p["inc"][1] % 2]
    forms = {(p["inc"][0], p["inc"][1]) for p in pats}
    fodd = [f for f in forms if f[0] % 2 or f[1] % 2]
    bad += len(podd) + len(fodd)
    print(f"  stable patterns: {len(pats)} odd(c,d)={len(podd)}; "
          f"distinct forms: {len(forms)} odd={len(fodd)}")
    sm = json.load(open("q20_boundary_small.json"))
    fodd2 = [f["tag"] for f in sm["families"]
             if f["inc"][0] % 2 or f["inc"][1] % 2]
    bad += len(fodd2)
    print(f"  boundary families: {len(sm['families'])} odd(c,d)={len(fodd2)}")
    oo_tot = 0
    oo_odd = 0
    for ms, sts in sm["oneoffs"].items():
        m = int(ms)
        seen, _ = bfs(m, CAP_C * m)
        for st in sts:
            v = seen[tuple(tuple(b) for b in st)]
            oo_tot += 1
            if v % 2:
                oo_odd += 1
    bad += oo_odd
    print(f"  one-off residuals: {oo_tot} odd_incs={oo_odd}")

    print(f"PARITY {'OK' if bad == 0 else 'FAIL'} (bad={bad})")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
