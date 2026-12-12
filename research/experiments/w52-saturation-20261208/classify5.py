"""Structural classification of the maximal caps of W(5,2).

The saturation spectrum is {3: 336, 5: 2016, 7: 288}.  This module asks what
the three strata *are*, and checks the answer against group-theoretic counts
computed independently of the search:

  * non-degenerate 2-spaces (lines of PG(5,2) meeting their perp trivially):
    [6,2]_2 - (q^2+q+1)(q^3+1)(q^2+1) = 651 - 315 = 336.
  * non-degenerate 4-spaces: each is a W(3,2) whose maximum caps have 5 points,
    and K1827 says W(3,2) has exactly 6 maximum caps.

Every hypothesis is a numeric prediction, so agreement is evidence and
disagreement is a refutation; neither is assumed.
"""

import itertools

import geom5 as g
import sat


def q_binom(n, k, q):
    num = 1
    den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (k - i) - 1
    return num // den


def counts(n, q):
    """Group-theoretic counts in PG(2n-1,q), independent of any search."""
    total2 = q_binom(2 * n, 2, q)
    iso1 = (q ** (2 * n) - 1) // (q - 1)
    iso2 = (q + 1) * (q ** 2 + 1) * ((q ** (2 * n - 2) - 1) // (q - 1)) // (q + 1)
    # isotropic lines of W(2n-1,q): points * (lines through a point) / (points per line)
    through = (q ** (2 * n - 2) - 1) // (q - 1)
    iso2 = iso1 * through // (q + 1)
    total4 = q_binom(2 * n, 4, q)
    return {
        "points": iso1,
        "two_spaces": total2,
        "isotropic_lines": iso2,
        "nondeg_two_spaces": total2 - iso2,
        "four_spaces": total4,
    }


def span_signature(cap, pts, q):
    """(dim, degenerate) of the span of a cap."""
    vecs = [pts[i] for i in cap]
    bas = g.basis_of(vecs, q)
    return len(bas), g.is_degenerate(vecs, q)


def main():
    n, q = 3, 2
    pts = g.points(n, q)
    adj = g.adjacency_form(n, q, pts)
    m = len(pts)
    idx = {v: i for i, v in enumerate(pts)}
    c = counts(n, q)
    out = {"n": n, "q": q, "counts": c}

    # --- stratum 3: are all 336 maximal 3-caps non-degenerate 2-spaces? -------
    r3 = sat.enumerate_maximal_caps(adj, m, 3, fix0=True, node_cap=4_000_000,
                                    keep=10_000)
    sig3 = {}
    for cap in r3["samples"]:
        sig = span_signature(cap, pts, q)
        sig3[sig] = sig3.get(sig, 0) + 1
    out["stratum3"] = {"count": r3["count_all"], "signatures": repr(sig3),
                       "nondeg_two_spaces": c["nondeg_two_spaces"]}

    # --- stratum 5 and 7 ------------------------------------------------
    for k in (5, 7):
        r = sat.enumerate_maximal_caps(adj, m, k, fix0=True, node_cap=4_000_000,
                                       keep=10_000)
        sig = {}
        four_ok = 0
        for cap in r["samples"]:
            s = span_signature(cap, pts, q)
            sig[s] = sig.get(s, 0) + 1
            if s == (4, False):
                four_ok += 1
        out["stratum%d" % k] = {
            "count": r["count_all"],
            "signatures": repr(sig),
            "span_dim4_nondegenerate": four_ok,
        }

    # --- every 5-cap inside a non-degenerate 4-space? ---------------------
    # a 5-cap spans a 4-space U; check U is non-degenerate and the cap is an
    # ovoid of the W(3,q) structure on U.
    r5 = sat.enumerate_maximal_caps(adj, m, 5, fix0=True, node_cap=4_000_000,
                                    keep=10_000)
    ovoid_ok = 0
    for cap in r5["samples"]:
        vecs = [pts[i] for i in cap]
        if span_signature(cap, pts, q) != (4, False):
            continue
        # inside U the collinearity graph is that of W(3,q); the cap is an
        # ovoid iff every point of U is collinear with exactly one member
        U = g.span_points(g.basis_of(vecs, q), q)
        uidx = [idx[v] for v in U]
        hits = [sum(1 for j in cap if (adj[i] >> j) & 1) for i in uidx]
        if all(h == 1 for i, h in zip(uidx, hits) if i not in cap):
            ovoid_ok += 1
    out["stratum5_ovoids_of_U"] = {"checked_fixed0": len(r5["samples"]),
                                   "ovoid_ok": ovoid_ok}
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(main(), indent=2, sort_keys=True))
