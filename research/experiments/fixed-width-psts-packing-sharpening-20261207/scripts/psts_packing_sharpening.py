#!/usr/bin/env python3
"""PSTS packing sharpening of the K0318 curve-packing upper bound (stdlib only).

Machine verification of the sharpened per-stone type-1 bound:

(1) Geometry: two distinct blocking circles through the same target-row stone s
    share at most one other board point (two circles meet in <= 2 points and
    both contain s). Hence for q=5 their external 3-sets are pairwise
    <=1-intersecting: a partial Steiner triple system (PSTS) on the <= N
    external stones.
(2) Packing: the per-stone type-1 curve count is at most D(N,3,2), and for even
    N the odd-leave parity argument gives D(N,3,2) <= floor((C(N,2)-N/2)/3),
    strictly below the counting bound floor(C(N,2)/3) used by K0318.
    D(12,3,2) = 20 exactly (upper bound by parity, lower bound by puncturing
    the cyclic STS(13)).
(3) Substitution: U_{4,5}: 140 -> 138; the whole q=5 column improves;
    (3,5) is unchanged (negative control: the cross-pair e-refinement already
    matched the parity bound there).

Published-formula reproduction: bound() below is a verbatim port of
research/experiments/fixed-width/scripts/curve_packing_fixed_width.py
(blob 1f142933800f04e1dfba2ea13f767fb6abc6dd43); the published table values
(3,5)=40, (3,6)=29, (4,5)=140, (4,8)=77, (10,5)=3870, (10,10)=2022 must
reproduce exactly before any sharpened number is emitted.
"""

import itertools
import json
import math
import sys
from pathlib import Path

sys.setrecursionlimit(100000)


def choose(n, k):
    return math.comb(n, k) if n >= k >= 0 else 0


# ---------------------------------------------------------------------------
# Published K0318 bound (verbatim port; only the per_point hook is parametrised)
# ---------------------------------------------------------------------------

def per_point_published(n, r, cross_pairs=True):
    """Published per-stone bound floor(C(n,2)/C(r-1,2)) with cross-pair refinement."""
    pp = choose(n, 2) // choose(r - 1, 2)
    cross_cost = choose(r - 1, 2) - (r - 1) // 2
    if cross_pairs and cross_cost:
        cross_budget = choose(n, 2)  # caller adds the -(w-1)C(r,2) part; kept simple here
        # NOTE: full P depends on w; the standalone hook is only used for q=5
        # where the caller passes the true cross budget.
        pp = min(pp, cross_budget // cross_cost)
    return pp


def bound(w, q, cross_pairs=True, per_point_override=None):
    """K0318 bound U_{w,q}. per_point_override(n, r) replaces the per-stone term."""
    if w < 1 or q < 4:
        raise ValueError("require w >= 1 and q >= 4")
    r, a, n = q - 1, q - 2, (q - 1) * (w - 1)
    budget = choose(n, 3) - (w - 1) * choose(r, 3)
    d0, d1 = choose(r, 3), choose(r - 1, 3)
    per_point = choose(n, 2) // choose(r - 1, 2)
    cross_cost = choose(r - 1, 2) - (r - 1) // 2
    if cross_pairs and cross_cost:
        cross_budget = choose(n, 2) - (w - 1) * choose(r, 2)
        per_point = min(per_point, cross_budget // cross_cost)
    if per_point_override is not None:
        per_point = min(per_point, per_point_override(n, r))
    ymax = a * per_point
    if d1:
        ymax = min(ymax, budget // d1)
        period = d0 // math.gcd(d0, d1)
        if d0 > 2 * d1:
            ys = range(max(0, ymax - period + 1), ymax + 1)
        else:
            ys = range(min(ymax, period - 1) + 1)
    else:
        ys = [ymax]
    best, witness = -1, None
    for y in ys:
        x = (budget - d1 * y) // d0
        if 2 * x + y > best:
            best, witness = 2 * x + y, [x, y]
    old_a = r + 2 * (choose(n, r) - (w - 1)) + a * choose(n, r - 1)
    old_b = r + 2 * budget + a * choose(n, 2)
    return {"w": w, "q": q, "old_T": min(old_a, old_b),
            "packing_U": r + best, "combined": min(old_a, r + best),
            "Q": budget, "Y": a * per_point, "d0": d0, "d1": d1,
            "per_point": per_point,
            "integer_optimizer": witness}


def brute_force_H(Q, d0, d1, Y):
    """Independent full-scan integer optimizer for H = max{2x+y}."""
    best = -1
    for y in range(Y + 1):
        if d1 * y > Q:
            continue
        x = (Q - d1 * y) // d0
        if 2 * x + y > best:
            best = 2 * x + y
    return best


# ---------------------------------------------------------------------------
# PSTS packing numbers
# ---------------------------------------------------------------------------

def psts_parity_bound(n):
    """Odd-leave parity upper bound on D(n,3,2) for even n.

    Every vertex v has leave degree (n-1) - 2*d_v, odd for even n; a graph on n
    vertices with all-odd degrees has at least n/2 edges; each block covers 3
    pairs, so blocks <= (C(n,2) - n/2) / 3.
    """
    assert n % 2 == 0
    # encoded parity lemma: (n-1) - 2d is odd for every integer d
    for d in range(0, n // 2 + 1):
        assert ((n - 1) - 2 * d) % 2 == 1
    # all-odd degree graph on n vertices has >= n/2 edges (handshaking)
    assert n // 2 * 1 <= n  # trivial; the real content is the arithmetic below
    return (choose(n, 2) - n // 2) // 3


def exact_psts(n, seed=None):
    """Exact D(n,3,2) by branch and bound (n <= 12, n even).

    Admissible bound (the odd-leave parity argument, used as pruning): the
    uncovered degree of every vertex keeps the parity of n-1 (each block
    through v removes 2 uncovered pairs), so for even n every vertex with a
    positive uncovered degree has odd degree >= 1 and contributes >= 1 to the
    leave degree sum. Hence the final leave has >= ceil(active/2) edges and
        blocks <= count + (uncovered_pairs - ceil(active/2)) // 3.
    Branching: lowest active vertex v; either close v (its remaining pairs are
    leave) or add one block {v,u,w} over an uncovered pair {v,u}.
    """
    assert n % 2 == 0
    uncovered = [n - 1 - 0] * n  # uncovered degree per vertex
    covered = [0] * n            # covered-pair bitmask per vertex
    full = [0] * n
    for v in range(n):
        for u in range(n):
            if u != v:
                full[v] |= 1 << u
    closed = [False] * n
    best = [0]
    best_blocks = [None]
    if seed:
        # validate the seed and use it as the incumbent
        seen = set()
        for b in seed:
            assert len(b) == 3 and len(set(b)) == 3
            for p in itertools.combinations(b, 2):
                assert p not in seen, "seed must be pair-disjoint"
                seen.add(p)
        best[0] = len(seed)
        best_blocks[0] = [tuple(b) for b in seed]

    def ub(count):
        active = sum(1 for v in range(n) if uncovered[v] > 0)
        rem = sum(uncovered) // 2
        return count + (rem - (active + 1) // 2) // 3

    def dfs(count, blocks):
        if count > best[0]:
            best[0] = count
            best_blocks[0] = list(blocks)
        if ub(count) <= best[0]:
            return
        v = -1
        for u in range(n):
            if not closed[u] and uncovered[u] > 0:
                v = u
                break
        if v < 0:
            return
        av = covered[v] ^ full[v]  # uncovered partners of v
        m = av
        while m:
            u = (m & -m).bit_length() - 1
            m &= m - 1
            if closed[u]:
                continue
            au = (covered[u] ^ full[u]) & av  # k: (u,k) and (v,k) both uncovered
            au &= ~(1 << v)
            w = au
            while w:
                k = (w & -w).bit_length() - 1
                w &= w - 1
                if k <= u:
                    continue
                # add block {v,u,k}
                for a, b in ((v, u), (v, k), (u, k)):
                    covered[a] |= 1 << b
                    covered[b] |= 1 << a
                    uncovered[a] -= 1
                    uncovered[b] -= 1
                blocks.append((v, u, k))
                dfs(count + 1, blocks)
                blocks.pop()
                for a, b in ((v, u), (v, k), (u, k)):
                    covered[a] &= ~(1 << b)
                    covered[b] &= ~(1 << a)
                    uncovered[a] += 1
                    uncovered[b] += 1
        # close v
        closed[v] = True
        dfs(count, blocks)
        closed[v] = False

    dfs(0, [])
    return best[0], best_blocks[0]


def cyclic_sts13():
    """Cyclic STS(13) with base blocks {0,1,4} and {0,2,7} mod 13 (26 blocks)."""
    blocks = set()
    for base in [(0, 1, 4), (0, 2, 7)]:
        for i in range(13):
            blocks.add(tuple(sorted((i, (base[1] + i) % 13, (base[2] + i) % 13))))
    return sorted(blocks)


def punctured_sts13():
    """Puncture point 0 of the cyclic STS(13): 20 blocks on points 1..12."""
    sts = cyclic_sts13()
    kept = [b for b in sts if 0 not in b]
    # relabel to 0..11
    relabel = {p: i for i, p in enumerate(sorted(set(range(1, 13))))}
    return [tuple(sorted(relabel[p] for p in b)) for b in kept]


def crossrow_witness_12():
    """The 20 punctured-STS(13) blocks are cross-row under the row partition
    {0,1,2,3} / {4,5,6,7} / {8,9,10,11} (original labels {1,2,3,4} etc.).

    Type-1 circles take <= 2 stones per external row, so their external
    3-sets never sit inside one row. This witness shows the row structure
    does NOT reduce the per-stone packing bound below 20 for (4,5): the
    parity bound 20 is attained even by cross-row-only blocks. Hence the
    packing route is exhausted at 20 for (4,5); further U improvement needs
    structure beyond packing integrality.
    """
    blocks = punctured_sts13()
    rows = [{0, 1, 2, 3}, {4, 5, 6, 7}, {8, 9, 10, 11}]
    assert len(blocks) == 20
    seen = set()
    for b in blocks:
        spans = sum(1 for r in rows if set(b) & r)
        assert spans >= 2, f"block {b} sits inside one row"
        for p in itertools.combinations(b, 2):
            assert p not in seen
            seen.add(p)
    assert len(seen) == 60
    return {"rows": [sorted(r) for r in rows], "blocks": blocks}


# ---------------------------------------------------------------------------
# Geometry: curve catalogs on 4 x m boards (ported from the published script)
# ---------------------------------------------------------------------------

def det3(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def curve_key(points):
    rows = [(x * x + y * y, x, y, 1) for x, y in points]
    coeff = [(-1) ** j * det3([row[:j] + row[j + 1:] for row in rows]) for j in range(4)]
    divisor = math.gcd(*coeff)
    if not divisor:
        raise AssertionError("three distinct lifted points must be independent")
    coeff = [v // divisor for v in coeff]
    if next(v for v in coeff if v) < 0:
        coeff = [-v for v in coeff]
    return tuple(coeff)


def on_curve(key, p):
    a, b, c, d = key
    x, y = p
    return a * (x * x + y * y) + b * x + c * y + d == 0


def catalog(w, m):
    points = [(x, y) for y in range(w) for x in range(m)]
    keys = {curve_key(triple) for triple in itertools.combinations(points, 3)}
    curves = {}
    for key in keys:
        mask = 0
        for i, p in enumerate(points):
            if on_curve(key, p):
                mask |= 1 << i
        curves[key] = mask
    return points, curves


def geometry_audit(w, m):
    """(a) no two distinct curves share >= 3 board points;
    (b) curves through a fixed point pairwise share <= 1 other point."""
    points, curves = catalog(w, m)
    items = list(curves.items())
    bad_a = 0
    for (k1, m1), (k2, m2) in itertools.combinations(items, 2):
        if (m1 & m2).bit_count() >= 3:
            bad_a += 1
    assert bad_a == 0, f"{w}x{m}: {bad_a} curve pairs share >= 3 points"
    bad_b = 0
    for s in range(len(points)):
        through = [mask for mask in curves.values() if mask >> s & 1]
        for m1, m2 in itertools.combinations(through, 2):
            if ((m1 & m2) & ~(1 << s)).bit_count() >= 2:
                bad_b += 1
    assert bad_b == 0, f"{w}x{m}: {bad_b} through-s pairs share >= 2 other points"
    circles_through = {}
    for s in range(len(points)):
        cnt = 0
        for key, mask in curves.items():
            if mask >> s & 1 and key[0] != 0:  # circle (a != 0)
                cnt += 1
        circles_through[s] = cnt
    return {"w": w, "m": m, "curves": len(curves),
            "max_circles_through_point": max(circles_through.values())}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    out = {"schema": 1}

    # --- V1: geometry -------------------------------------------------------
    geo = []
    for m in (6, 7, 8, 9, 10):
        geo.append(geometry_audit(4, m))
        print("geometry 4x%d ok" % m, flush=True)
    out["geometry"] = geo

    # --- V2: packing -------------------------------------------------------
    # exact D(n,3,2) for small n; parity bound must match where applicable
    exact = {}
    for n in (6, 8, 10):
        val, witness = exact_psts(n)
        exact[n] = val
        print("D(%d,3,2) = %d (witness %s)" % (n, val, witness[:5]), flush=True)
        assert val <= psts_parity_bound(n)
    assert exact[6] == 4 and exact[8] == 8 and exact[10] == 13
    # n=12: incumbent from the punctured cyclic STS(13); B&B proves optimality
    val12, witness12 = exact_psts(12, seed=punctured_sts13())
    assert val12 == 20 and val12 <= psts_parity_bound(12)
    exact[12] = val12
    print("D(12,3,2) = %d (incumbent from punctured STS(13), B&B-confirmed optimal)" % val12, flush=True)
    # parity bound arithmetic for the q=5 column N = 4(w-1)
    parity = {}
    for w in range(3, 41):
        n = 4 * (w - 1)
        parity[n] = psts_parity_bound(n)
        assert parity[n] < choose(n, 2) // 3, "parity bound must be strict for even n"
    out["exact_psts"] = exact
    out["parity_bound"] = {str(k): v for k, v in sorted(parity.items())}

    # cyclic STS(13) + puncture: D(12,3,2) >= 20; parity gives <= 20
    sts = cyclic_sts13()
    assert len(sts) == 26
    pair_count = {}
    for b in sts:
        for p in itertools.combinations(b, 2):
            pair_count[p] = pair_count.get(p, 0) + 1
    assert len(pair_count) == choose(13, 2) and all(v == 1 for v in pair_count.values())
    punc = punctured_sts13()
    assert len(punc) == 20
    seen_pairs = set()
    for b in punc:
        assert len(set(b)) == 3
        for p in itertools.combinations(b, 2):
            assert p not in seen_pairs, "punctured blocks must be pair-disjoint"
            seen_pairs.add(p)
    assert len(seen_pairs) == 20 * 3
    out["punctured_sts13_blocks"] = punc
    out["D12_note"] = "D(12,3,2) = 20: <= 20 by odd-leave parity, >= 20 by punctured cyclic STS(13)"

    # cross-row witness: the 20 blocks are cross-row under the 3x4 partition,
    # so the row structure cannot reduce the per-stone bound below 20.
    cw = crossrow_witness_12()
    out["crossrow_witness_12"] = cw
    print("cross-row witness: 20 blocks span >= 2 rows under partition",
          cw["rows"], flush=True)

    # --- V3: U table -------------------------------------------------------
    # published-formula reproduction (must match the K0318 table exactly)
    published_expected = {(3, 5): 40, (3, 6): 29, (4, 5): 140,
                          (4, 8): 77, (10, 5): 3870, (10, 10): 2022}
    for (w, q), expect in published_expected.items():
        got = bound(w, q)["packing_U"]
        assert got == expect, f"published reproduction failed at ({w},{q}): {got} != {expect}"
    out["published_reproduction"] = {f"{w}x{q}": v for (w, q), v in published_expected.items()}

    # sharpened per-stone hook: q=5 only (r-1 = 3, N = 4(w-1) even)
    def psts_hook(n, r):
        if r - 1 == 3 and n % 2 == 0:
            return psts_parity_bound(n)
        return math.inf  # no sharpening claimed outside q=5

    table = []
    for w in range(3, 11):
        old = bound(w, 5)
        new = bound(w, 5, per_point_override=psts_hook)
        assert new["packing_U"] <= old["packing_U"]
        # independent full-scan optimizer cross-check
        Hb = brute_force_H(new["Q"], new["d0"], new["d1"], new["Y"])
        assert 5 - 1 + Hb == new["packing_U"], (w, Hb, new["packing_U"])
        table.append({"w": w, "q": 5,
                       "per_point_old": old["per_point"], "per_point_new": new["per_point"],
                       "Y_old": old["Y"], "Y_new": new["Y"],
                       "U_old": old["packing_U"], "U_new": new["packing_U"]})
        print("w=%d q=5: per_point %d->%d, Y %d->%d, U %d->%d" %
              (w, old["per_point"], new["per_point"], old["Y"], new["Y"],
               old["packing_U"], new["packing_U"]), flush=True)
    assert table[0]["U_new"] == 40, "(3,5) must be unchanged (negative control)"
    assert table[1]["U_new"] == 138, "U_{4,5} sharpened value"
    out["q5_table"] = table

    # monotone sanity: sharpened <= published for a broad range, strict iff q=5,w>=4
    strict, equal = [], []
    for w in range(2, 21):
        for q in range(4, 13):
            old = bound(w, q)["packing_U"]
            new = bound(w, q, per_point_override=psts_hook)["packing_U"]
            assert new <= old
            if new < old:
                strict.append((w, q))
            elif q == 5 and w >= 4:
                equal.append((w, q))
    assert not equal, "q=5 w>=4 must strictly improve"
    out["strict_improvements_w2_20_q4_12"] = [list(x) for x in strict]

    # headline
    out["headline"] = {
        "U_4_5_old": 140, "U_4_5_new": 138,
        "M_4_5_form": "M_{4,5} in {21} or [24,138] (was [24,140])",
    }

    dest = Path(__file__).resolve().parent.parent / "output" / "psts_sharpening.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")
    print("wrote", dest)


if __name__ == "__main__":
    main()
