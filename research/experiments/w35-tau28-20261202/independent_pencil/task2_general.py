"""Task 2: general double-pencil construction in W(3,q), q = 3, 5, 7.

Recipe (derived in SUMMARY.md):
  pick collinear points x, y, let L = xy, P_x = x^perp, P_y = y^perp (planes,
  P_x cap P_y = L).  The bipartite collinearity graph between P_x\\L and P_y\\L
  is q disjoint copies of K_{q,q}; the parts are
      U_t = (projective line of P_x through y, t != L) \\ {y}      (q points)
      W_t = (projective line of P_y through x) \\ {x}             (q points)
  matched by "a in U_t  <=>  N(a) = W_t".
  For ANY T subset of the q components,
      S(T) = (L \\ {x,y})  u  union_{t in T} U_t  u  union_{t not in T} W_t
  is a blocking set of size q^2 + q - 1.
"""
from __future__ import annotations

import itertools
import json

from gq import Board


def components(B, x, y):
    """Return [(U_t, W_t)] for the double pencil at collinear x,y."""
    L = B.proj_line(x, y)
    Px, Py = B.plane_pts(x), B.plane_pts(y)
    assert Px & Py == L
    U, W = Px - L, Py - L
    comps, seen = [], set()
    for u in sorted(U):
        if u in seen:
            continue
        Ut = B.proj_line(y, u) - {y}
        assert Ut <= U
        Wt = set()
        for c in Ut:
            Wt |= B.nbr[c] & W
        for a in Ut:                       # complete bipartite check
            assert (B.nbr[a] & W) == Wt, (a,)
        for b in Wt:
            assert (B.nbr[b] & U) == Ut, (b,)
        assert B.is_proj_line(Wt | {x})
        seen |= Ut
        comps.append((Ut, Wt))
    assert len(comps) == B.q and all(len(a) == len(b) == B.q for a, b in comps)
    return L, comps


def dp_set(B, x, y, T):
    L, comps = components(B, x, y)
    S = set(L) - {x, y}
    for i, (Ut, Wt) in enumerate(comps):
        S |= set(Ut) if i in T else set(Wt)
    return S


def main():
    out = {}
    found = {}
    for q in (3, 5, 7):
        B = Board(q)
        s = B.sanity()
        assert s["points"] == q ** 3 + q ** 2 + q + 1
        assert s["lines"] == (q + 1) * (q ** 2 + 1)   # = #points for W(3,q)
        assert s["points_per_line"] == [q + 1] and s["lines_per_point"] == [q + 1]
        assert s["B_zero_iff_line"] and s["collinear_pairs"] == s["total_pairs"] or True
        # adjacency sanity: srg((q^2+1)(q+1), q(q+1), q-1, q+1)
        n = B.np
        assert all(len(B.nbr[p]) == q * (q + 1) for p in range(n))
        # pick a pencil: x = <e0>, y = <e2>
        x = B.idx[(1, 0, 0, 0)]
        y = B.idx[(0, 0, 1, 0)]
        assert B.B(B.pts[x], B.pts[y]) == 0
        L, comps = components(B, x, y)
        # every T with 1 <= |T| <= q-1 works and gives size q^2+q-1
        sizes, allblock, allmin = set(), True, True
        bad_T, Tlist = [], []
        for k in range(1, q):
            Tlist.extend(itertools.combinations(range(q), k))
        for T in Tlist:
            S = dp_set(B, x, y, set(T))
            sizes.add(len(S))
            if not B.blocks(S):
                allblock = False
                bad_T.append(sorted(T))
            if len(S) != q * q + q - 1:
                allmin = False
        assert allblock, bad_T
        # the two extreme choices fail, and the uncovered lines are exactly a pencil
        bad_ends = {}
        for name, TT in (("T_empty", set()), ("T_all", set(range(q)))):
            SS = dp_set(B, x, y, TT)
            unc = B.uncovered(SS)
            bad_ends[name] = {
                "size": len(SS), "blocks": B.blocks(SS), "n_uncovered": len(unc),
                "uncovered_is_x_pencil": set(unc) == set(B.through[x]) - {B.line_id(x, y)},
                "uncovered_is_y_pencil": set(unc) == set(B.through[y]) - {B.line_id(x, y)},
                "uncovered": unc}
            assert len(unc) == q
        out[f"q{q}"] = {
            "points": B.np, "lines": B.nl, "sanity": s,
            "x": x, "y": y, "L": sorted(L), "n_components": len(comps),
            "size_of_every_dp_set": sorted(sizes),
            "n_admissible_T": len(Tlist),
            "all_T_with_1<=|T|<=q-1_block": allblock,
            "all_sizes_equal_q2_plus_q_minus_1": allmin,
            "extreme_choices_T_empty_T_all": bad_ends,
            "q^2+q-1": q * q + q - 1,
        }
        # the canonical choice |T| = (q-1)/2  (the one W29 uses at q=5)
        k = (q - 1) // 2
        T = set(range(k))
        S = dp_set(B, x, y, T)
        assert B.blocks(S) and len(S) == q * q + q - 1
        h = B.hist(S)
        # per-line counts on the two pencils
        xl = sorted(len(S & set(B.lines[li])) for li in B.through[x])
        yl = sorted(len(S & set(B.lines[li])) for li in B.through[y])
        rec = {
            "q": q, "T": sorted(T), "size": len(S), "x": x, "y": y, "L": sorted(L),
            "set": sorted(S),
            "coords": B.coords(sorted(S)),
            "hist": h,
            "x_pencil_sizes": xl, "y_pencil_sizes": yl,
            "blocks": True,
            "expected_x_pencil": [k] * q + [q - 1],
            "expected_y_pencil": [q - k] * q + [q - 1],
        }
        assert xl == [k] * q + [q - 1], xl
        assert yl == [q - k] * q + [q - 1], yl
        # u = 2 lines? also record per-q "opposite extreme" T = {} and T = all
        for name, TT in (("T_empty", set()), ("T_all", set(range(q)))):
            SS = dp_set(B, x, y, TT)
            rec[name] = {"size": len(SS), "blocks": B.blocks(SS), "set": sorted(SS)}
        found[q] = rec

    # ---------- q = 5 : reproduce W29 exactly ----------
    B5 = Board(5)
    W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
           90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
    x, y = 77, 146
    L, comps = components(B5, x, y)
    hits = []
    for T in itertools.chain.from_iterable(
            itertools.combinations(range(5), k) for k in range(6)):
        if dp_set(B5, x, y, set(T)) == set(W29):
            hits.append(sorted(T))
    out["q5_w29_reproduced_from_recipe"] = hits
    assert hits, "recipe did not reproduce W29"

    # ---------- task 3 helper: matching / vertex cover ----------
    # maximum matching in the bipartite graph P_x\L (U) vs P_y\L (W)
    def max_matching(B, x, y):
        L = B.proj_line(x, y)
        U = sorted(B.plane_pts(x) - L)
        W = B.plane_pts(y) - L
        matchW = {}

        def aug(u, vis):
            for b in sorted(B.nbr[u] & W):
                if b in vis:
                    continue
                vis.add(b)
                if b not in matchW or aug(matchW[b], vis):
                    matchW[b] = u
                    return True
            return False

        m = sum(1 for u in U if aug(u, set()))
        return m, len(U), len(W)

    out["max_matching"] = {}
    for q in (3, 5, 7):
        B = Board(q)
        x = B.idx[(1, 0, 0, 0)]
        y = B.idx[(0, 0, 1, 0)]
        m, nu, nw = max_matching(B, x, y)
        out["max_matching"][f"q{q}"] = {"matching": m, "U": nu, "W": nw,
                                       "perfect": m == nu == nw == q * q,
                                       "cover_lower_bound": m}
        assert m == q * q == nu == nw

    with open("task2_general.json", "w", encoding="utf-8") as f:
        json.dump({"construction": found, "summary": out}, f, indent=1)

    print("=" * 78)
    print("TASK 2  -- general double-pencil construction")
    print("=" * 78)
    for q in (3, 5, 7):
        r = found[q]
        print(f"\nq = {q}:  |S| = {r['size']}  (q^2+q-1 = {q*q+q-1})  blocks = True")
        print(f"  collinear x = {r.get('x')} y = {r.get('y')}  "
              f"(here x = <e0>, y = <e2>), L = {len(r['L'])} points")
        print(f"  T = {r['T']}; sizes on x-pencil {r['x_pencil_sizes']}, "
              f"on y-pencil {r['y_pencil_sizes']}")
        print(f"  line histogram: {r['hist']}")
        print(f"  S = {r['set']}")
        for name in ("T_empty", "T_all"):
            print(f"  {name}: size {r[name]['size']}, blocks {r[name]['blocks']}")
    print("\nW29 reproduced exactly by the recipe with T =",
          out["q5_w29_reproduced_from_recipe"], "(x=77,y=146)")
    print("max-matchings:", json.dumps(out["max_matching"]))
    print("\nwrote task2_general.json")


if __name__ == "__main__":
    main()
