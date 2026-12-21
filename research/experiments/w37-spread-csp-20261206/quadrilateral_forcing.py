"""Are 4-cycles forced in W[S]?  K1686 says no; this says "only for m <= 2".

K1686 (b) concludes "4-CYCLES ARE NOT FORCED", arguing that mu = |S cap (ps)^perp|
is not bounded by 2.  That is about the VALUE of mu being free.  It is not the
same as "W[S] can avoid 4-cycles", and the difference matters: an m-ovoid with
m >= 3 cannot avoid them at all, by pure counting.

Setup.  S is an m-ovoid of W(3,q), Gamma = W[S] the induced collinearity graph,
A = deg = (q+1)(m-1), and n0 = |S| - 1 - A is the number of points of S that are
neither p nor collinear with p.

Lemma (no triangle off a line).  Three pairwise collinear points of W(3,q) lie
on a common isotropic line.  Proof: three isotropic lines meeting pairwise in
three distinct points span a plane pi; the pole r = pi^perp is a point of pi
because B restricted to a 3-space has even rank and hence a radical; and the
isotropic lines of pi are exactly the q+1 lines through r, since a line L with
r in L satisfies L^perp >= r^perp = pi >= L, while a line L missing r maps
isomorphically into the nondegenerate 2-space pi/<r> and so is not isotropic.
Three such lines are concurrent, contradiction.

Two consequences, both used below.
 (i) For p in S and w adjacent to p, the common neighbours of p and w are
     exactly the other m-2 points of the line pw.  So lambda = m-2 and every
     triangle of Gamma is one of the 400 lines.
 (ii) For p in S, the A neighbours induce exactly (q+1)K_{m-1}  -- this is
      K1643, and (i) is what makes cross edges impossible.

Counting 2-paths out of p gives, for every p in S,

    sum_{w != p} mu_p(w) = A(A-1),      mu_p(w) = |N(p) cap N(w)|,
    sum_{w not in N(p), w != p} mu_p(w) = A(A-1) - A(m-2) = A(A-m+1).

A 4-cycle through p exists iff mu_p(w) >= 2 for some non-adjacent w.  Hence:
if A(A-m+1) <= n0, no 4-cycle is forced; if A(A-m+1) > n0, every point of S
lies on a 4-cycle.

    m = 1: A = 0, so nothing is forced (ovoids are caps).
    m = 2: A(A-m+1) = q(q+1) and n0 = 2q^2 - q, so q(q+1) <= 2q^2 - q for all
           q >= 2, with EQUALITY at q = 2.  Not forced.
    m >= 3: A(A-m+1) = q(q+1)(m-1)^2 and n0 = m(q^2+1) - 1 - (q+1)(m-1).
           m = 3: 4q(q+1) > 3q^2 - 2q for every q.
           m = 4: 9q(q+1) > 4q^2 - 3q for every q.
           Forced, always, at every point.

So the dichotomy is exactly at m = 2 versus m = 3, and the 3-ovoid case is the
first forced one.  This script verifies the two identities and the forcing
threshold on the committed q=7 objects (m = 2, 4, 6) and tabulates the predicted
lower bound for a hypothetical m = 3.
"""

import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w37-dualside-census-20261205"))

import geom  # noqa: E402

Q = 7
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)


def main():
    pts, idx, raw = geom.build(Q)
    n = len(pts)
    lines = [tuple(sorted(L)) for L in raw]
    assert n == 400 and len(lines) == 400

    nbr = [set() for _ in range(n)]
    for L in lines:
        for p in L:
            nbr[p].update(x for x in L if x != p)
    assert set(len(s) for s in nbr) == {(Q + 1) * Q}, set(len(s) for s in nbr)

    census = json.load(open(os.path.join(
        HERE, "..", "w37-dualside-census-20261205", "output", "census_q7.json")))
    p2 = os.path.join(HERE, "..", "w35-2ovoid-class-20261201",
                      "independent_w37_m2", "result.json")
    m2 = json.load(open(p2))["ovoid_m2"] if os.path.exists(p2) else None
    src = {2: m2, 4: None, 6: None}

    res = {"geometry": {"points": n, "lines": len(lines)}, "objects": {},
           "threshold": {}}

    for m in (2, 4, 6):
        if src[m] is not None:
            S = [int(x) for x in src[m]]
        else:
            z = census["point_side"][str(m)]["z"]
            S = [j for j, v in enumerate(z) if v]
        Ss = set(S)
        A = (Q + 1) * (m - 1)
        assert len(S) == m * (Q * Q + 1), (m, len(S))

        # degrees and the (q+1)K_{m-1} neighbourhood structure
        degs = Counter(len(nbr[p] & Ss) for p in S)
        assert set(degs) == {A}, (m, degs)
        nbr_shape = Counter()
        for p in S:
            ind = nbr[p] & Ss
            comps = []
            seen = set()
            for v in ind:
                if v in seen:
                    continue
            # each neighbourhood component must be K_{m-1}; check by edges
            e = sum(1 for a in ind for b in nbr[a] & ind if a < b)
            nbr_shape[(len(ind), e)] += 1
        exp_pairs = (Q + 1) * ((m - 1) * (m - 2) // 2)
        assert set(nbr_shape) == {(A, exp_pairs)}, (m, nbr_shape)

        # triangles of Gamma all come from lines: 400 * C(m,3)
        tri = 0
        for L in lines:
            k = sum(1 for p in L if p in Ss)
            assert k == m, (m, k)
            tri += k * (k - 1) * (k - 2) // 6

        # mu sums
        n0 = len(S) - 1 - A
        bad_sum = 0
        bad_nonadj = 0
        mu_hist = Counter()
        quad_vertices = 0
        for p in S:
            tot = 0
            na = 0
            na_quad = False
            for w in S:
                if w == p:
                    continue
                mu = len(nbr[p] & nbr[w] & Ss)
                tot += mu
                mu_hist[mu] += 1
                if w not in nbr[p]:
                    na += mu
                    if mu >= 2:
                        na_quad = True
            if tot != A * (A - 1):
                bad_sum += 1
            if na != A * (A - m + 1):
                bad_nonadj += 1
            if na_quad:
                quad_vertices += 1

        res["objects"][str(m)] = {
            "size": len(S), "A": A, "n0": n0,
            "sum_mu_identity_failures": bad_sum,
            "nonadjacent_mu_identity_failures": bad_nonadj,
            "A_times_A_minus_m_plus_1": A * (A - m + 1),
            "forced": A * (A - m + 1) > n0,
            "vertices_on_a_4cycle": quad_vertices,
            "triangles": tri,
            "mu_histogram": {str(k): v for k, v in sorted(mu_hist.items())},
        }
        print(f"[m={m}] A={A} n0={n0} sum-mu-fail={bad_sum} nonadj-fail={bad_nonadj} "
              f"bound={A*(A-m+1)} forced={A*(A-m+1)>n0} "
              f"points-on-4cycle={quad_vertices}/{len(S)} tri={tri}", flush=True)

    # symbolic threshold A(A-m+1) vs n0 for m = 1..6 and small q
    for m in range(1, 7):
        row = {}
        for q in (2, 3, 5, 7, 9):
            A = (q + 1) * (m - 1)
            n0 = m * (q * q + 1) - 1 - A
            row[str(q)] = {"bound": A * (A - m + 1), "n0": n0,
                           "forced": A * (A - m + 1) > n0}
        res["threshold"][str(m)] = row
        print(f"  m={m}: " + " ".join(
            f"q={q}:{'FORCED' if row[str(q)]['forced'] else 'free'}({row[str(q)]['bound']}>{row[str(q)]['n0']})"
            for q in (2, 3, 5, 7, 9)), flush=True)

    # m=3 prediction at q=7: no object exists, so only the bound is reported
    A = (Q + 1) * 2
    n0 = 3 * (Q * Q + 1) - 1 - A
    res["m3_q7"] = {"A": A, "n0": n0, "bound": A * (A - 3 + 1),
                    "each_point_on_a_4cycle": A * (A - 3 + 1) > n0,
                    "min_4cycles_through_a_point": None}
    # exact minimum of sum_w C(mu_w,2) given sum = bound over n0 vertices
    tot = A * (A - 2)
    base, extra = divmod(tot, n0)
    res["m3_q7"]["min_4cycles_through_a_point"] = (
        (n0 - extra) * (base * (base - 1) // 2)
        + extra * ((base + 1) * base // 2))
    res["m3_q7"]["total_4cycles_lower_bound"] = (
        m3 := res["m3_q7"]["min_4cycles_through_a_point"] * 150 // 4)
    print(f"[m=3 q=7] A={A} n0={n0} bound={tot} -> every point on a 4-cycle; "
          f"min 4-cycles through a point = {res['m3_q7']['min_4cycles_through_a_point']}, "
          f"total >= {m3}", flush=True)

    json.dump(res, open(os.path.join(OUT, "quadrilateral_forcing.json"), "w"),
              indent=1)
    print("wrote", os.path.join(OUT, "quadrilateral_forcing.json"))


if __name__ == "__main__":
    main()
