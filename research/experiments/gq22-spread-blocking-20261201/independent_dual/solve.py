#!/usr/bin/env python3
"""Self-duality test for the Kyouen game on the doily GQ(2,2).

Primal board
------------
Points : the 15 unordered pairs {i,j} of {1,...,6}.
Lines  : the 15 partitions of {1,...,6} into three pairs.
Incidence: a line consists of its three pairs.
Collinearity: two points are collinear iff the pairs are disjoint.

Dual board
----------
Points : the 15 primal lines.
Blocks : for each primal point p, the set of primal lines containing p (size 3).
A dual set S' is safe iff every block B' has |S' cap B'| <= s.

Game (parameter s)
------------------
A position is a safe subset S.  A move adds one point while keeping safety.
Normal play; Grundy g(S) = mex{ g(S+{x}) : S+{x} safe }.

This script:
  * builds and cross-checks both incidence structures,
  * computes the exact Grundy spectrum over all 2^15 subsets on both boards
    for s = 1 and s = 2,
  * compares N[k], M[k][g], maximum safe size and inclusion-maximal
    size distributions,
  * searches for and verifies an explicit incidence-preserving bijection
    (duality) between the two point sets,
  * writes result.json.

No git commands, no writes outside this experiment directory.
"""

from __future__ import annotations

import json
import time
from collections import Counter
from itertools import combinations

N = 15                      # number of points on either board
FULL = (1 << N) - 1


# ---------------------------------------------------------------------------
# 1. Geometry construction
# ---------------------------------------------------------------------------

def perfect_matchings(elems):
    """All perfect matchings of a tuple of elements (each partition once)."""
    elems = tuple(elems)
    if not elems:
        yield ()
        return
    a = elems[0]
    for idx in range(1, len(elems)):
        b = elems[idx]
        rest = elems[1:idx] + elems[idx + 1:]
        for m in perfect_matchings(rest):
            yield ((a, b),) + m


def build_geometry():
    # Elements are 0..5; a pair is a 6-bit mask.
    point_pairs = list(combinations(range(6), 2))
    point_masks = [(1 << a) | (1 << b) for a, b in point_pairs]
    point_index = {m: i for i, m in enumerate(point_masks)}

    lines = []
    for matching in perfect_matchings(tuple(range(6))):
        line = tuple(
            sorted(point_index[(1 << a) | (1 << b)] for a, b in matching)
        )
        lines.append(line)
    lines = sorted(set(lines))

    # ---- incidence cross-checks on the primal geometry ----
    assert len(point_pairs) == 15
    assert len(lines) == 15
    point_degrees = [0] * 15
    line_size = [len(line) for line in lines]
    point_pair_line_count = Counter()
    for li, line in enumerate(lines):
        for p in line:
            point_degrees[p] += 1
        for p, q in combinations(line, 2):
            point_pair_line_count[(p, q)] += 1

    assert all(d == 3 for d in line_size)
    assert all(d == 3 for d in point_degrees)
    assert all(c == 1 for c in point_pair_line_count.values())
    assert len(point_pair_line_count) == 15 * 3  # 45 collinear pairs

    # Any two lines meet in at most one point.
    line_pair_common = Counter()
    for l1, l2 in combinations(range(15), 2):
        common = set(lines[l1]) & set(lines[l2])
        if common:
            assert len(common) == 1
            line_pair_common[(l1, l2)] = len(common)
    # 15 pencils * C(3,2) = 45 intersecting line pairs.
    assert len(line_pair_common) == 45

    # ---- primal board: points 0..14, blocks = lines (bitmasks) ----
    primal_blocks = [
        sum(1 << p for p in line) for line in lines
    ]

    # ---- dual board: points = primal lines, blocks = pencils ----
    dual_blocks = []
    for p in range(15):
        block = [li for li, line in enumerate(lines) if p in line]
        assert len(block) == 3
        dual_blocks.append(block)
    dual_block_masks = [sum(1 << li for li in block) for block in dual_blocks]

    # ---- incidence cross-checks on the dual geometry ----
    dual_point_degrees = [0] * 15
    dual_pair_block_count = Counter()
    for bi, block in enumerate(dual_blocks):
        for li in block:
            dual_point_degrees[li] += 1
        for l1, l2 in combinations(block, 2):
            dual_pair_block_count[(l1, l2)] += 1
    assert all(d == 3 for d in dual_point_degrees)
    assert len(dual_pair_block_count) == 15 * 3  # 45 dual collinear pairs
    assert all(c == 1 for c in dual_pair_block_count.values())
    assert len({tuple(b) for b in dual_blocks}) == 15
    assert len(set(primal_blocks)) == 15
    assert all(m.bit_count() == 3 for m in primal_blocks)
    assert all(m.bit_count() == 3 for m in dual_block_masks)

    # Transpose check: p in line li  <=>  li in block p.
    for p in range(15):
        for li in range(15):
            assert ((p in lines[li]) == (li in dual_blocks[p]))

    # Any two points lie on at most one common block (both boards).
    for p, q in combinations(range(15), 2):
        common = [li for li in range(15) if p in lines[li] and q in lines[li]]
        assert len(common) <= 1

    geometry = {
        "n_points": 15,
        "n_blocks": 15,
        "block_sizes": [3] * 15,
        "point_degrees": point_degrees,
        "collinear_pairs": 45,
        "checks": {
            "15_points": True,
            "15_blocks": True,
            "all_blocks_size_3": True,
            "each_point_on_3_blocks": True,
            "any_two_points_on_at_most_one_block": True,
            "any_two_lines_meet_in_at_most_one_point": True,
        },
    }
    return {
        "point_pairs": point_pairs,
        "point_masks": point_masks,
        "lines": [tuple(line) for line in lines],
        "line_sets": [set(line) for line in lines],
        "primal_blocks": primal_blocks,
        "dual_blocks": dual_blocks,
        "dual_block_masks": dual_block_masks,
        "geometry": geometry,
    }


# ---------------------------------------------------------------------------
# 2. Grundy spectrum
# ---------------------------------------------------------------------------

def analyze(blocks, block_masks, s):
    """Exact Grundy spectrum over all safe subsets of the 15 points."""
    t0 = time.perf_counter()

    # Safe masks: every block contains at most s selected points.
    safe = bytearray(1 << N)
    for mask in range(1 << N):
        ok = True
        for bm in block_masks:
            if (mask & bm).bit_count() > s:
                ok = False
                break
        safe[mask] = 1 if ok else 0

    # Descending integer order: every option mask|bit is numerically larger,
    # so its Grundy value is already known.
    grundy = [-1] * (1 << N)
    for mask in range(FULL, -1, -1):
        if not safe[mask]:
            continue
        seen = 0  # bitset of reachable Grundy values
        free = FULL ^ mask
        while free:
            bit = free & -free
            nxt = mask | bit
            if safe[nxt]:
                seen |= 1 << grundy[nxt]
            free ^= bit
        mex = 0
        while (seen >> mex) & 1:
            mex += 1
        grundy[mask] = mex

    size_dist = [0] * (N + 1)                 # N[k]
    grundy_table = [Counter() for _ in range(N + 1)]   # M[k][g]
    overall_grundy = Counter()
    maximal_by_size = Counter()               # inclusion-maximal safe sets

    for mask in range(1 << N):
        if not safe[mask]:
            continue
        k = mask.bit_count()
        g = grundy[mask]
        size_dist[k] += 1
        grundy_table[k][g] += 1
        overall_grundy[g] += 1

        # Inclusion-maximal safe set iff no single point can be added.
        free = FULL ^ mask
        terminal = True
        while free:
            bit = free & -free
            if safe[mask | bit]:
                terminal = False
                break
            free ^= bit
        if terminal:
            maximal_by_size[k] += 1

    max_safe_size = max(k for k in range(N + 1) if size_dist[k] > 0)
    max_grundy = max(overall_grundy)
    total = sum(size_dist)

    result = {
        "s": s,
        "size_distribution_N": size_dist,
        "grundy_table_M": [dict(sorted(c.items())) for c in grundy_table],
        "max_safe_size": max_safe_size,
        "max_grundy": max_grundy,
        "total_positions": total,
        "grundy_distribution": dict(sorted(overall_grundy.items())),
        "inclusion_maximal_by_size": dict(sorted(maximal_by_size.items())),
        "inclusion_maximal_total": sum(maximal_by_size.values()),
        "number_of_maximum_size_safe_sets": size_dist[max_safe_size],
        "elapsed_seconds": round(time.perf_counter() - t0, 6),
    }
    assert sum(overall_grundy.values()) == total
    return result


def m_matrix(result, width):
    """Rectangular Grundy table M[k][g], k=0..15, g=0..width-1."""
    return [
        [row.get(g, 0) for g in range(width)]
        for row in result["grundy_table_M"]
    ]


def compare_boards(primal, dual):
    width = max(primal["max_grundy"], dual["max_grundy"]) + 1
    pm = m_matrix(primal, width)
    dm = m_matrix(dual, width)
    pn = primal["size_distribution_N"]
    dn = dual["size_distribution_N"]
    checks = {
        "N_identical": pn == dn,
        "M_identical": pm == dm,
        "max_safe_size_identical": primal["max_safe_size"] == dual["max_safe_size"],
        "max_grundy_identical": primal["max_grundy"] == dual["max_grundy"],
        "total_positions_identical": primal["total_positions"] == dual["total_positions"],
        "grundy_distribution_identical": (
            primal["grundy_distribution"] == dual["grundy_distribution"]
        ),
        "inclusion_maximal_by_size_identical": (
            primal["inclusion_maximal_by_size"]
            == dual["inclusion_maximal_by_size"]
        ),
    }
    return all(checks.values()), checks, width


# ---------------------------------------------------------------------------
# 3. Explicit duality search
# ---------------------------------------------------------------------------

def adjacency_graphs(geom):
    point_masks = geom["point_masks"]
    line_sets = geom["line_sets"]

    primal_adj = [set() for _ in range(N)]
    for i, j in combinations(range(N), 2):
        if point_masks[i] & point_masks[j] == 0:  # disjoint pairs = collinear
            primal_adj[i].add(j)
            primal_adj[j].add(i)

    dual_adj = [set() for _ in range(N)]
    for i, j in combinations(range(N), 2):
        if line_sets[i] & line_sets[j]:           # lines meet = dual collinear
            dual_adj[i].add(j)
            dual_adj[j].add(i)
    return primal_adj, dual_adj


def triangles(adj):
    out = set()
    n = len(adj)
    for a in range(n):
        for b in adj[a]:
            if b <= a:
                continue
            for c in adj[a] & adj[b]:
                if c <= b:
                    continue
                out.add((a, b, c))
    return out


def find_isomorphism(adj1, adj2):
    """Backtracking graph isomorphism; returns (mapping, nodes) or (None, nodes).

    The search is seeded by mapping vertex 0 -> 0.  Both geometries are
    transitive enough that this loses no generality (a duality, if one
    exists, can be composed with automorphisms on either side).
    """
    n = len(adj1)
    mapping = [-1] * n
    used = [False] * n
    nodes = 0

    def candidates(v):
        out = []
        for w in range(n):
            if used[w]:
                continue
            ok = True
            for u in range(n):
                mw = mapping[u]
                if mw != -1:
                    if (u in adj1[v]) != (mw in adj2[w]):
                        ok = False
                        break
            if ok:
                out.append(w)
        return out

    def dfs(mapped):
        nonlocal nodes
        nodes += 1
        if mapped == n:
            return True
        best_v = -1
        best_cand = None
        for v in range(n):
            if mapping[v] != -1:
                continue
            cand = candidates(v)
            if not cand:
                return False
            if best_cand is None or len(cand) < len(best_cand):
                best_v, best_cand = v, cand
                if len(cand) == 1:
                    break
        for w in best_cand:
            mapping[best_v] = w
            used[w] = True
            if dfs(mapped + 1):
                return True
            mapping[best_v] = -1
            used[w] = False
        return False

    # First try without fixing anything, then with 0 -> 0.
    if dfs(0):
        return mapping, nodes
    mapping = [-1] * n
    used = [False] * n
    mapping[0] = 0
    used[0] = True
    if dfs(1):
        return mapping, nodes
    return None, nodes


def point_label(pair):
    return f"{pair[0] + 1}-{pair[1] + 1}"


def line_label(line_pairs):
    return "|".join(
        "".join(str(x + 1) for x in sorted(pair)) for pair in line_pairs
    )


def verify_duality(geom, mapping):
    """Check that mapping preserves adjacency and maps lines onto blocks."""
    point_masks = geom["point_masks"]
    lines = geom["lines"]
    dual_blocks = geom["dual_blocks"]
    dual_block_sets = {frozenset(b) for b in dual_blocks}

    assert sorted(mapping) == list(range(N))

    # Adjacency: disjoint pairs  <=>  lines that meet.
    for i, j in combinations(range(N), 2):
        primal_collinear = (point_masks[i] & point_masks[j]) == 0
        dual_collinear = bool(geom["line_sets"][mapping[i]] & geom["line_sets"][mapping[j]])
        assert primal_collinear == dual_collinear, (i, j)

    # Lines map exactly onto blocks.
    line_images = {}
    for li, line in enumerate(lines):
        img = frozenset(mapping[p] for p in line)
        assert img in dual_block_sets, (li, sorted(img))
        line_images[li] = img
    assert len(set(line_images.values())) == 15

    # Every dual block is hit exactly once.
    assert set(line_images.values()) == dual_block_sets

    # Determine the primal point whose block each line image is.
    block_to_point = {frozenset(b): p for p, b in enumerate(dual_blocks)}
    line_to_block_point = {li: block_to_point[img] for li, img in line_images.items()}

    # Polarity / order-2 check: f(q(line)) == line for every line.
    polarity = all(mapping[q] == li for li, q in line_to_block_point.items())

    # Incidence preservation, directly: p in line li  <=>
    # mapping[p] in block (line_to_block_point[li]).
    for p in range(N):
        for li in range(N):
            primal_inc = p in lines[li]
            q = line_to_block_point[li]
            dual_inc = mapping[p] in dual_blocks[q]
            assert primal_inc == dual_inc, (p, li)

    return {
        "adjacency_preserved": True,
        "lines_map_onto_blocks": True,
        "incidence_preserved": True,
        "polarity_order_2": polarity,
        "line_to_block_point": line_to_block_point,
    }


# ---------------------------------------------------------------------------
# 4. Main
# ---------------------------------------------------------------------------

def main():
    t_start = time.perf_counter()
    geom = build_geometry()
    lines = geom["lines"]
    point_pairs = geom["point_pairs"]
    primal_adj, dual_adj = adjacency_graphs(geom)

    # Triangle structure (lines = triangles of the collinearity graph).
    primal_tri = triangles(primal_adj)
    dual_tri = triangles(dual_adj)
    primal_line_tri = {tuple(sorted(line)) for line in lines}
    dual_block_tri = {tuple(sorted(b)) for b in geom["dual_blocks"]}
    assert primal_tri == primal_line_tri
    assert dual_tri == dual_block_tri
    assert len(primal_tri) == 15 and len(dual_tri) == 15

    print("=" * 78)
    print("GEOMETRY VERIFICATION")
    print("=" * 78)
    print(f"primal points                : {len(point_pairs)}")
    print(f"primal lines / dual blocks   : {len(lines)} / {len(geom['dual_blocks'])}")
    print(f"all block sizes              : {sorted({len(b) for b in geom['dual_blocks']})}")
    print(f"each point on 3 blocks       : primal yes / dual yes")
    print(f"any two points <= 1 block    : primal yes / dual yes")
    print(f"point degrees                : {sorted(set(geom['geometry']['point_degrees']))}")
    print(f"triangles of primal graph    : {len(primal_tri)} (all lines)")
    print(f"triangles of dual graph      : {len(dual_tri)} (all pencils)")
    print(f"primal/dual regular degree   : {len(primal_adj[0])} / {len(dual_adj[0])}")
    print()

    spectra = {}
    for s in (1, 2):
        print("=" * 78)
        print(f"SPECTRUM s = {s}")
        print("=" * 78)
        p = analyze(geom["primal_blocks"], geom["primal_blocks"], s)
        d = analyze(geom["dual_blocks"], geom["dual_block_masks"], s)
        identical, checks, width = compare_boards(p, d)
        spectra[s] = (p, d, identical, checks, width)

        for name, r in (("primal", p), ("dual", d)):
            print(f"[{name}]")
            print(f"  N[k]                : {r['size_distribution_N']}")
            print(f"  max safe size       : {r['max_safe_size']}")
            print(f"  max Grundy          : {r['max_grundy']}")
            print(f"  total positions     : {r['total_positions']}")
            print(f"  Grundy distribution : {r['grundy_distribution']}")
            print(f"  maximal by size     : {r['inclusion_maximal_by_size']}")
            print("  M[k][g]:")
            for k, row in enumerate(m_matrix(r, width)):
                if any(row):
                    print(f"    k={k:2d}: {row}")
            print(f"  elapsed             : {r['elapsed_seconds']} s")
        print()
        print(f"  N identical         : {checks['N_identical']}")
        print(f"  M identical         : {checks['M_identical']}")
        print(f"  max size identical  : {checks['max_safe_size_identical']}")
        print(f"  max Grundy identical: {checks['max_grundy_identical']}")
        print(f"  total identical     : {checks['total_positions_identical']}")
        print(f"  maximal dist same   : {checks['inclusion_maximal_by_size_identical']}")
        print(f"  VERDICT             : {'IDENTICAL' if identical else 'DIFFERENT'}")
        print()

    # ---- explicit duality ----
    print("=" * 78)
    print("EXPLICIT DUALITY (incidence-preserving bijection P -> L)")
    print("=" * 78)
    t_iso = time.perf_counter()
    mapping, nodes = find_isomorphism(primal_adj, dual_adj)
    t_iso = time.perf_counter() - t_iso
    if mapping is None:
        print("search FAILED: no graph isomorphism found")
        duality = {"found": False, "search_nodes": nodes}
    else:
        checks = verify_duality(geom, mapping)
        print(f"search succeeded in {t_iso:.6f} s, {nodes} DFS nodes")
        print("mapping (primal point -> primal line = dual point):")
        for p in range(N):
            print(f"  {point_label(point_pairs[p]):>4s}  ->  "
                  f"{line_label([point_pairs[q] for q in lines[mapping[p]]])}")
        print("line -> block point (incidence):")
        for li in range(N):
            q = checks["line_to_block_point"][li]
            b = geom["dual_blocks"][q]
            print(f"  line {line_label([point_pairs[p] for p in lines[li]])}"
                  f"  ->  block at point {point_label(point_pairs[q])}"
                  f" = {sorted(b)}")
        print("adjacency preserved        :", checks["adjacency_preserved"])
        print("lines map onto blocks      :", checks["lines_map_onto_blocks"])
        print("incidence preserved        :", checks["incidence_preserved"])
        print("polarity (order 2)         :", checks["polarity_order_2"])
        duality = {
            "found": True,
            "method": "backtracking graph isomorphism on collinearity graphs, "
                      "then direct incidence verification",
            "search_nodes": nodes,
            "search_seconds": round(t_iso, 6),
            "polarity_order_2": checks["polarity_order_2"],
            "mapping": [
                {
                    "primal_point_index": p,
                    "primal_point": point_label(point_pairs[p]),
                    "dual_point_index": mapping[p],
                    "dual_point_as_primal_line": line_label(
                        [point_pairs[q] for q in lines[mapping[p]]]
                    ),
                }
                for p in range(N)
            ],
            "line_to_block_point": {
                line_label([point_pairs[p] for p in lines[li]]):
                point_label(point_pairs[checks["line_to_block_point"][li]])
                for li in range(N)
            },
            "checks": {
                "bijection": True,
                "adjacency_preserved": checks["adjacency_preserved"],
                "lines_map_onto_blocks": checks["lines_map_onto_blocks"],
                "incidence_preserved": checks["incidence_preserved"],
                "polarity_order_2": checks["polarity_order_2"],
            },
        }
    print()

    # ---- assemble JSON ----
    out = {
        "experiment": "gq22-spread-blocking-20261201/independent_dual",
        "description": (
            "Self-duality test of the Kyouen safety game on the doily GQ(2,2). "
            "Primal points are 2-subsets of {1..6}; primal lines are partitions "
            "into three pairs. Dual points are the 15 lines; dual blocks are the "
            "15 pencils. Safety parameter s in {1,2}."
        ),
        "geometry": geom["geometry"],
        "duality": duality,
    }
    for s in (1, 2):
        p, d, identical, checks, width = spectra[s]
        out[f"s{s}"] = {
            "primal": {
                "s": s,
                "n_points": 15,
                "n_blocks": 15,
                "N": p["size_distribution_N"],
                "M": m_matrix(p, width),
                "max_safe_size": p["max_safe_size"],
                "max_grundy": p["max_grundy"],
                "total_positions": p["total_positions"],
                "grundy_distribution": p["grundy_distribution"],
                "inclusion_maximal_by_size": p["inclusion_maximal_by_size"],
                "maximal_safe_size_distribution": p["inclusion_maximal_by_size"],
                "inclusion_maximal_total": p["inclusion_maximal_total"],
                "number_of_maximum_size_safe_sets":
                    p["number_of_maximum_size_safe_sets"],
                "elapsed_seconds": p["elapsed_seconds"],
            },
            "dual": {
                "s": s,
                "n_points": 15,
                "n_blocks": 15,
                "N": d["size_distribution_N"],
                "M": m_matrix(d, width),
                "max_safe_size": d["max_safe_size"],
                "max_grundy": d["max_grundy"],
                "total_positions": d["total_positions"],
                "grundy_distribution": d["grundy_distribution"],
                "inclusion_maximal_by_size": d["inclusion_maximal_by_size"],
                "maximal_safe_size_distribution": d["inclusion_maximal_by_size"],
                "inclusion_maximal_total": d["inclusion_maximal_total"],
                "number_of_maximum_size_safe_sets":
                    d["number_of_maximum_size_safe_sets"],
                "elapsed_seconds": d["elapsed_seconds"],
            },
            "identical": identical,
            "comparison": checks,
        }

    out["total_elapsed_seconds"] = round(time.perf_counter() - t_start, 6)

    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")

    print("=" * 78)
    print("SUMMARY")
    print("=" * 78)
    for s in (1, 2):
        p, d, identical, checks, _ = spectra[s]
        print(f"s={s}: identical={identical}; "
              f"primal maxG={p['max_grundy']} maxsize={p['max_safe_size']} "
              f"total={p['total_positions']}; "
              f"dual maxG={d['max_grundy']} maxsize={d['max_safe_size']} "
              f"total={d['total_positions']}")
    print(f"wrote result.json; total elapsed {out['total_elapsed_seconds']} s")


if __name__ == "__main__":
    main()
