"""Independent exact enumeration of maximal partial ovoids of W(3,3)=GQ(3,3).

Construction is built from scratch over F_3 (no external packages).
Points: 1-dimensional subspaces of F_3^4.
Lines: totally isotropic 2-dimensional subspaces for
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 3).
Backtracking enumerates partial ovoids in increasing point-index order and
counts a leaf as maximal iff its common non-collinearity mask is empty.

Writes result.json in this directory (plus progress on stdout).
"""
import itertools
import json
import sys
import time
from collections import Counter

MOD = 3


def canon(v):
    """Lexicographically smallest nonzero scalar multiple of v."""
    for x in v:
        x %= MOD
        if x == 1:
            return tuple(y % MOD for y in v)
        if x == 2:
            return tuple((2 * y) % MOD for y in v)
    raise ValueError("zero vector has no projective point")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % MOD


def vadd(x, y):
    return tuple((x[i] + y[i]) % MOD for i in range(4))


def vscale(c, x):
    return tuple((c * x[i]) % MOD for i in range(4))


def main():
    t0 = time.time()

    # ---- Points: all 1-dimensional subspaces, canonical representatives ----
    points = sorted({canon(v) for v in itertools.product(range(MOD), repeat=4)
                     if any(v)})
    n = len(points)
    assert n == 40, n
    pidx = {p: i for i, p in enumerate(points)}

    # ---- Verification of the symplectic form ----
    # Alternating: B(x,x)=0 for every vector.
    alternating = all(bform(v, v) == 0
                      for v in itertools.product(range(MOD), repeat=4))
    # Non-degeneracy: every nonzero vector pairs nontrivially with something.
    nonzero = [v for v in itertools.product(range(MOD), repeat=4) if any(v)]
    nondegenerate = all(any(bform(v, w) != 0 for w in nonzero)
                        for v in nonzero)

    # Linearity check, full: B(x+y,z) == B(x,z)+B(y,z) and B(cx,y)=cB(x,y).
    linear = True
    vecs = list(itertools.product(range(MOD), repeat=4))
    for x in vecs:
        for y in vecs:
            for z in vecs:
                if (bform(vadd(x, y), z) % MOD !=
                        (bform(x, z) + bform(y, z)) % MOD):
                    linear = False
                    break
            if not linear:
                break
        if not linear:
            break

    # ---- Lines: totally isotropic 2-dimensional subspaces ----
    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if bform(points[i], points[j]) == 0:
                span = {pidx[canon(points[i])],
                        pidx[canon(points[j])],
                        pidx[canon(vadd(points[i], points[j]))],
                        pidx[canon(vadd(points[i], vscale(2, points[j])))]}
                assert len(span) == 4
                lines.add(frozenset(span))
    lines = sorted(lines, key=lambda s: sorted(s))
    line_count = len(lines)
    assert line_count == 40, line_count

    # Every line has exactly 4 points (by construction) and every point lies
    # on exactly 4 lines.
    points_per_line = sorted({len(L) for L in lines})
    point_line_counts = [0] * n
    for L in lines:
        for p in L:
            point_line_counts[p] += 1
    lines_per_point = sorted(set(point_line_counts))
    assert points_per_line == [4], points_per_line
    assert lines_per_point == [4], lines_per_point

    # Any two distinct points lie on at most one line (count incidences).
    pair_line_counts = Counter()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            pair_line_counts[(a, b)] += 1
    max_lines_per_pair = max(pair_line_counts.values())
    assert max_lines_per_pair == 1, max_lines_per_pair
    assert len(pair_line_counts) == sum(len(L) * (len(L) - 1) // 2
                                       for L in lines) == 240

    # ---- Collinearity and non-collinearity neighbourhoods as bitsets ----
    all_mask = (1 << n) - 1
    collinear = [0] * n
    for i in range(n):
        m = 0
        for j in range(n):
            if i != j and bform(points[i], points[j]) == 0:
                m |= 1 << j
        collinear[i] = m
    collinear_counts = [m.bit_count() for m in collinear]
    assert sorted(set(collinear_counts)) == [12], sorted(set(collinear_counts))

    nc = [all_mask & ~collinear[i] & ~(1 << i) for i in range(n)]
    nc_counts = [m.bit_count() for m in nc]
    assert sorted(set(nc_counts)) == [27], sorted(set(nc_counts))
    # Non-collinearity is symmetric.
    for i in range(n):
        for j in range(n):
            if i != j:
                assert ((nc[i] >> j) & 1) == ((nc[j] >> i) & 1)

    # above[k] has bits k..n-1 set.
    above = [all_mask ^ ((1 << k) - 1) for k in range(n + 1)]

    # ---- Backtracking over all cliques of the non-collinearity graph ----
    counts = Counter()
    nodes = 0
    max_depth = 0
    LIMIT = 30_000_000
    last_report = time.time()
    sys.setrecursionlimit(10000)

    def rec(last, size, cand):
        nonlocal nodes, max_depth, last_report
        nodes += 1
        if nodes > LIMIT:
            raise RuntimeError(
                f"node limit exceeded: nodes={nodes} counts={dict(counts)}")
        if size > max_depth:
            max_depth = size
        if nodes % 500_000 == 0:
            now = time.time()
            print(f"progress nodes={nodes} elapsed={now - t0:.1f}s "
                  f"max_depth={max_depth} distinct_sizes={sorted(counts)} "
                  f"partial_counts={dict(counts)}", flush=True)
            last_report = now
        ext = cand & above[last + 1]
        if ext == 0:
            # cand==0 iff no point at all is non-collinear with the clique:
            # exactly maximality.  If cand!=0, all compatible points have
            # smaller index and belong to another branch; not maximal.
            if cand == 0:
                counts[size] += 1
            return
        while ext:
            bit = ext & -ext
            ext ^= bit
            v = bit.bit_length() - 1
            rec(v, size + 1, cand & nc[v])

    rec(-1, 0, all_mask)

    elapsed = time.time() - t0
    sizes = sorted(counts)
    parities = sorted({s % 2 for s in sizes})
    total = sum(counts.values())
    max_size = max(sizes)
    ovoids = counts.get(10, 0)

    result = {
        "board": {
            "points": n,
            "lines": line_count,
            "points_per_line": points_per_line[0],
            "lines_per_point": lines_per_point[0],
            "max_lines_through_point_pair": max_lines_per_pair,
            "collinear_partners_per_point": collinear_counts[0],
            "noncollinear_partners_per_point": nc_counts[0],
            "alternating": alternating,
            "bilinear": linear,
            "nondegenerate": nondegenerate,
        },
        "maximal_by_size": {str(s): counts[s] for s in sizes},
        "total_maximal": total,
        "max_size": max_size,
        "parities_present": parities,
        "all_same_parity": len(parities) == 1,
    }
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
        f.write("\n")

    print(f"DONE elapsed={elapsed:.2f}s nodes={nodes} max_depth={max_depth}")
    print(json.dumps(result, indent=2))
    print("Size distribution:")
    for s in sizes:
        print(f"  size {s:2d}: {counts[s]}")
    print(f"  total    : {total}")
    print(f"  parities present: {parities}")
    print(f"  all_same_parity: {len(parities) == 1}")
    print(f"  ovoids (size 10): {ovoids}")


if __name__ == "__main__":
    main()
