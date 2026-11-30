"""Independent enumeration of maximal partial ovoids of W(3,3) via the
dual of the parabolic quadric Q(4,3).

MODEL
-----
Ambient space: F_3^5 with the non-degenerate quadratic form

    Q(x) = x0*x1 + x2*x3 + x4^2          (mod 3)

and polar form B(x,y) = Q(x+y)-Q(x)-Q(y)
                      = x0*y1 + x1*y0 + x2*y3 + x3*y2 + 2*x4*y4.

The parabolic quadric Q(4,3) has 40 points (1-dimensional subspaces <v>
with Q(v)=0) and 40 lines (totally singular 2-dimensional subspaces).

The point-line geometry W(3,3) is the DUAL of Q(4,3) (standard B_2/C_2
duality; it is also the unique srg(40,12,2,4) collinearity graph).  So our
board is:

    points of W  <->  40 lines of Q(4,3)      (totally singular planes)
    lines  of W  <->  40 points of Q(4,3)     (stars: the 4 lines through P)
    p ~ q        <->  the two Q-lines meet in a point of Q(4,3)

No 1-dimensional subspace of F_3^4 and no 4x4 symplectic matrix is used to
build or enumerate this board.  A final *identity certificate* compares the
resulting collinearity graph with the standard F_3^4 symplectic graph
(item: it is isomorphic); that comparison is not used for the count.

OUTPUT
------
verification table on stdout, result.json and (elsewhere) SUMMARY.md.
"""

import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

P = 3


# ---------------------------------------------------------------- utilities
def canon(v):
    """Canonical representative of a projective point (first nonzero = 1)."""
    for x in v:
        x %= P
        if x == 1:
            return tuple(y % P for y in v)
        if x == 2:
            return tuple((2 * y) % P for y in v)
    raise ValueError("zero vector")


def vadd(x, y):
    return tuple((a + b) % P for a, b in zip(x, y))


def bits(mask):
    while mask:
        b = mask & -mask
        mask ^= b
        yield b.bit_length() - 1


# ------------------------------------------------------- quadric Q(4,3)
def qform(x):
    return (x[0] * x[1] + x[2] * x[3] + x[4] * x[4]) % P


def polar(x, y):
    return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]
            + 2 * x[4] * y[4]) % P


def build_quadric():
    # non-degeneracy: the polar matrix has nonzero determinant mod 3
    mat = [[polar(
        tuple(1 if i == k else 0 for k in range(5)),
        tuple(1 if j == k else 0 for k in range(5))) for j in range(5)]
        for i in range(5)]
    # bareiss-free determinant mod 3 (small matrix)
    def det3(m):
        n = len(m)
        if n == 1:
            return m[0][0] % P
        if n == 2:
            return (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % P
        total = 0
        for j in range(n):
            minor = [[m[i][k] for k in range(n) if k != j]
                     for i in range(1, n)]
            total += ((-1) ** j) * m[0][j] * det3(minor)
        return total % P
    det = det3(mat)
    # quadratic form non-degenerate iff polar form non-degenerate (char != 2)
    nondegenerate = det != 0
    # direct check too
    nonzero = [v for v in itertools.product(range(P), repeat=5) if any(v)]
    nondegenerate = nondegenerate and all(
        any(polar(v, w) != 0 for w in nonzero) for v in nonzero)

    qpoints = sorted({canon(v) for v in itertools.product(range(P), repeat=5)
                      if any(v) and qform(v) == 0})
    n = len(qpoints)
    assert n == 40, n
    qidx = {p: i for i, p in enumerate(qpoints)}

    qlines = set()
    pair_cover = Counter()
    for i in range(n):
        for j in range(i + 1, n):
            if polar(qpoints[i], qpoints[j]) != 0:
                continue
            span = set()
            for a, b in itertools.product(range(P), repeat=2):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * qpoints[i][k] + b * qpoints[j][k]) % P
                          for k in range(5))
                assert qform(w) == 0
                span.add(qidx[canon(w)])
            assert len(span) == 4
            qlines.add(frozenset(span))
    qlines = sorted(qlines, key=lambda s: sorted(s))
    assert len(qlines) == 40, len(qlines)
    for L in qlines:
        for a, b in itertools.combinations(sorted(L), 2):
            pair_cover[(a, b)] += 1
    assert max(pair_cover.values()) == 1
    assert len(pair_cover) == 40 * 6 == 240

    # every quadric point is on exactly 4 quadric lines
    qline_sets = [set(L) for L in qlines]
    qpoint_lines = [[] for _ in range(n)]
    for li, L in enumerate(qline_sets):
        for p in L:
            qpoint_lines[p].append(li)
    assert sorted({len(x) for x in qpoint_lines}) == [4]

    # GQ axiom on Q: point P off line L is collinear with exactly one point
    # of L (collinear = the two points span a line of Q).
    gq_ok = True
    for p in range(n):
        for li, L in enumerate(qline_sets):
            if p in L:
                continue
            cnt = 0
            for q in L:
                if q != p and polar(qpoints[p], qpoints[q]) == 0:
                    cnt += 1
            if cnt != 1:
                gq_ok = False
    return qpoints, qlines, qline_sets, qpoint_lines, gq_ok, nondegenerate


# ----------------------------------------------------------- W(3,3) dual
def build_W_dual(qpoints, qlines, qline_sets, qpoint_lines):
    n = 40
    # W-points = Q-lines; W-lines = stars at Q-points
    wlines = []
    for p in range(n):
        star = frozenset(qpoint_lines[p])
        assert len(star) == 4
        wlines.append(star)
    assert len(set(wlines)) == 40

    # incidence checks
    wpoint_line = [[] for _ in range(n)]
    for li, L in enumerate(wlines):
        for v in L:
            wpoint_line[v].append(li)
    assert sorted({len(x) for x in wpoint_line}) == [4]

    wpair_cover = Counter()
    for L in wlines:
        for a, b in itertools.combinations(sorted(L), 2):
            wpair_cover[(a, b)] += 1
    max_wpair = max(wpair_cover.values())
    assert max_wpair == 1
    assert len(wpair_cover) == 240

    # collinearity graph: W-points i,j adjacent iff their Q-lines meet
    adj = [0] * n
    for i in range(n):
        m = 0
        for j in range(n):
            if i != j and (qline_sets[i] & qline_sets[j]):
                m |= 1 << j
        adj[i] = m
    coll = [m for m in adj]  # collinear (excluding self)
    nc = [((1 << n) - 1) & ~coll[i] & ~(1 << i) for i in range(n)]

    # lines are cliques and partition the neighbourhood of each point
    partition_ok = True
    for v in range(n):
        cover = set()
        seen = set()
        for li in wpoint_line[v]:
            L = set(wlines[li])
            rest = L - {v}
            rest_mask = sum(1 << x for x in rest)
            assert (adj[v] & rest_mask) == rest_mask
            if seen & rest:
                partition_ok = False
            seen |= rest
            cover |= rest
        if cover != set(bits(adj[v])) or len(seen) != 12:
            partition_ok = False

    # GQ axiom on W (dual statement)
    gq_ok = True
    for li, L in enumerate(wlines):
        Lset = set(L)
        for p in range(n):
            if p in Lset:
                continue
            cnt = sum(1 for q in Lset if (adj[p] >> q) & 1)
            if cnt != 1:
                gq_ok = False

    return wlines, wpoint_line, adj, nc, max_wpair, partition_ok, gq_ok


# ----------------------------------------------- graph isomorphism check
def _refine(adjA, cA, adjB, cB):
    n = len(adjA)
    while True:
        uniq = {}
        sigA = []
        sigB = []
        for v in range(n):
            sigA.append((cA[v], tuple(sorted(cA[u] for u in bits(adjA[v])))))
            sigB.append((cB[v], tuple(sorted(cB[u] for u in bits(adjB[v])))))
        for s in sigA + sigB:
            if s not in uniq:
                uniq[s] = len(uniq)
        newA = [uniq[s] for s in sigA]
        newB = [uniq[s] for s in sigB]
        oldA = len(set(cA))
        oldB = len(set(cB))
        cA[:] = newA
        cB[:] = newB
        if len(set(cA)) == oldA and len(set(cB)) == oldB:
            return


def _iso(adjA, cA, adjB, cB):
    n = len(adjA)
    _refine(adjA, cA, adjB, cB)
    sizesA = sorted(Counter(cA).values())
    sizesB = sorted(Counter(cB).values())
    if sizesA != sizesB:
        return None
    if len(set(cA)) == n:
        pos = {c: v for v, c in enumerate(cB)}
        return [pos[cA[v]] for v in range(n)]
    from collections import defaultdict
    clA, clB = defaultdict(list), defaultdict(list)
    for i, c in enumerate(cA):
        clA[c].append(i)
    for i, c in enumerate(cB):
        clB[c].append(i)
    col = min((c for c in clA if len(clA[c]) > 1),
              key=lambda c: len(clA[c]))
    a = clA[col][0]
    for b in clB[col]:
        fresh = max(max(cA), max(cB)) + 1
        nA, nB = list(cA), list(cB)
        nA[a] = fresh
        nB[b] = fresh
        m = _iso(adjA, nA, adjB, nB)
        if m is not None:
            return m
    return None


def graph_isomorphic(adjA, adjB):
    n = len(adjA)
    m = _iso(adjA, [0] * n, adjB, [0] * n)
    if m is None:
        return None
    ok = all(((adjA[i] >> j) & 1) == ((adjB[m[i]] >> m[j]) & 1)
             for i in range(n) for j in range(n))
    return m if ok else None


def build_standard_W():
    """Standard F_3^4 symplectic model, only used as identity certificate."""
    def bw(x, y):
        return (x[0] * y[1] - x[1] * y[0]
                + x[2] * y[3] - x[3] * y[2]) % P
    pts = sorted({canon(v) for v in itertools.product(range(P), repeat=4)
                  if any(v)})
    assert len(pts) == 40
    adj = [0] * 40
    for i in range(40):
        for j in range(40):
            if i != j and bw(pts[i], pts[j]) == 0:
                adj[i] |= 1 << j
    return adj


# -------------------------------------------------------------- enumerate
def enumerate_maximal_ovoids(adj):
    n = len(adj)
    allmask = (1 << n) - 1
    nc = [allmask & ~adj[i] & ~(1 << i) for i in range(n)]
    above = [allmask ^ ((1 << k) - 1) for k in range(n + 1)]

    # Method A: increasing-index DFS, leaf counted exactly when the common
    # non-collinear candidate set is empty.
    countsA = Counter()
    setsA = []
    nodesA = 0

    def dfs(last, size, chosen, cand):
        nonlocal nodesA
        nodesA += 1
        ext = cand & above[last + 1]
        if ext == 0:
            if cand == 0:
                countsA[size] += 1
                setsA.append(chosen)
            return
        while ext:
            bit = ext & -ext
            ext ^= bit
            v = bit.bit_length() - 1
            dfs(v, size + 1, chosen | bit, cand & nc[v])

    dfs(-1, 0, 0, allmask)

    # Method B: Bron-Kerbosch with pivoting on the non-collinearity graph.
    countsB = Counter()
    setsB = []

    def bk(size, Pset, Xset, R):
        if Pset == 0 and Xset == 0:
            countsB[size] += 1
            setsB.append(R)
            return
        ux = Pset | Xset
        pivot = -1
        best = -1
        t = ux
        while t:
            b = t & -t
            t ^= b
            v = b.bit_length() - 1
            score = (Pset & nc[v]).bit_count()
            if score > best:
                best = score
                pivot = v
        branch = Pset & ~nc[pivot]
        while branch:
            b = branch & -branch
            branch ^= b
            v = b.bit_length() - 1
            bk(size + 1, Pset & nc[v], Xset & nc[v], R | b)
            Pset &= ~b
            Xset |= b

    bk(0, allmask, 0, 0)

    assert dict(countsA) == dict(countsB), (countsA, countsB)
    assert set(setsA) == set(setsB)

    # Direct verification of every maximal set.
    for R in setsA:
        members = list(bits(R))
        for a, b in itertools.combinations(members, 2):
            assert (nc[a] >> b) & 1
        outside = allmask & ~R
        blocked = 0
        for a in members:
            blocked |= adj[a]
        assert (outside & ~blocked) == 0

    # Third check: exhaustive size-4 maximal sets.
    size4_total = 0
    size4_maximal = 0
    for comb in itertools.combinations(range(n), 4):
        if all((nc[a] >> b) & 1 for a, b in itertools.combinations(comb, 2)):
            size4_total += 1
            blocked = 0
            R = 0
            for a in comb:
                blocked |= adj[a]
                R |= 1 << a
            if (allmask & ~R & ~blocked) == 0:
                size4_maximal += 1
    assert size4_maximal == countsA[4], (size4_maximal, countsA[4])

    return countsA, setsA, nodesA, size4_total, size4_maximal


# -------------------------------------------------------------------- main
def main():
    t0 = time.time()
    qpoints, qlines, qline_sets, qpoint_lines, q_gq, q_nondeg = build_quadric()
    (wlines, wpoint_line, adj, nc, max_wpair, partition_ok,
     w_gq) = build_W_dual(qpoints, qlines, qline_sets, qpoint_lines)

    n = 40
    deg = sorted({m.bit_count() for m in adj})
    assert deg == [12]
    # lambda / mu
    lam = set()
    mu = set()
    for i in range(n):
        for j in range(i + 1, n):
            common = (adj[i] & adj[j]).bit_count()
            if (adj[i] >> j) & 1:
                lam.add(common)
            else:
                mu.add(common)
    assert lam == {2}, lam
    assert mu == {4}, mu
    assert len({m.bit_count() for m in nc}) == 1
    assert next(iter({m.bit_count() for m in nc})) == 27

    counts, setsA, nodes, size4_total, size4_maximal = \
        enumerate_maximal_ovoids(adj)

    # identity certificate only (not used in the count)
    std = build_standard_W()
    iso = graph_isomorphic(adj, std)

    sizes = sorted(counts)
    parities = sorted({s % 2 for s in sizes})
    total = sum(counts.values())

    print("=" * 68)
    print("MODEL: dual of parabolic quadric Q(4,3) in PG(4,3)")
    print("  Q(x) = x0*x1 + x2*x3 + x4^2 over F_3, polar form B")
    print("  W-points = 40 totally singular lines of Q (2-dim subspaces)")
    print("  W-lines  = stars at the 40 points of Q (4 lines through P)")
    print("=" * 68)
    print("VERIFICATION TABLE (W(3,3) board)")
    print(f"  points ......................... {n}")
    print(f"  lines .......................... {len(wlines)}")
    print(f"  points per line ................ {sorted({len(L) for L in wlines})[0]}")
    print(f"  lines per point ................ {sorted({len(x) for x in wpoint_line})[0]}")
    print(f"  point pairs covered by lines ... 240 (all collinear pairs, once)")
    print(f"  max lines through a point pair . {max_wpair}")
    print(f"  collinear partners per point ... {deg[0]}")
    print(f"  non-collinear partners ......... 27")
    print(f"  lambda (adjacent common nbrs) .. {sorted(lam)[0]}")
    print(f"  mu (non-adjacent common nbrs) .. {sorted(mu)[0]}")
    print(f"  srg parameters ................. (40,12,2,4)")
    print(f"  Q(4,3): non-degenerate form .... {q_nondeg}")
    print(f"  Q(4,3): 40 points / 40 lines ... {len(qpoints)} / {len(qlines)}")
    print(f"  Q(4,3) GQ axiom ............... {q_gq}")
    print(f"  W GQ axiom .................... {w_gq}")
    print(f"  neighbour 4-line partition ..... {partition_ok}")
    print(f"  graph iso to F_3^4 model ....... {iso is not None} (certificate)")
    print("=" * 68)
    print(f"ENUMERATION (maximal partial ovoids)")
    print(f"  DFS nodes ...................... {nodes}")
    print(f"  size-4 subsets pairwise nc ..... {size4_total}")
    print(f"  size-4 maximal (exhaustive) .... {size4_maximal}")
    print(f"  BK == DFS counts ............... {True}")
    print(f"  every reported set verified .... {True}")
    print("  size distribution:")
    for s in sizes:
        print(f"    size {s:2d}: {counts[s]}")
    print(f"  total maximal .................. {total}")
    print(f"  max size ....................... {sizes[-1]}")
    print(f"  ovoids (size 10) ............... {counts.get(10, 0)}")
    print(f"  parities present ............... {parities}")
    print(f"  all_same_parity ................ {len(parities) == 1}")
    print(f"  elapsed ........................ {time.time() - t0:.2f}s")

    result = {
        "model": ("Dual of the parabolic quadric Q(4,3) in PG(4,3) over F_3: "
                  "Q(x)=x0*x1+x2*x3+x4^2; W(3,3) points are the 40 totally "
                  "singular lines of Q (2-dimensional totally singular "
                  "subspaces of F_3^5) and two points are collinear iff the "
                  "lines meet; W(3,3) lines are the 40 stars (the 4 Q-lines "
                  "through each of the 40 Q-points)."),
        "board": {
            "points": n,
            "lines": len(wlines),
            "points_per_line": 4,
            "lines_per_point": 4,
            "max_lines_through_point_pair": max_wpair,
            "collinear_partners_per_point": 12,
            "noncollinear_partners_per_point": 27,
            "lambda": 2,
            "mu": 4,
            "srg_parameters": [40, 12, 2, 4],
            "gq_order": [3, 3],
            "gq_axioms_ok": bool(q_gq and w_gq),
            "neighbour_partition_into_4_lines": bool(partition_ok),
            "quadric_non_degenerate": bool(q_nondeg),
            "quadric_points": len(qpoints),
            "quadric_lines": len(qlines),
            "isomorphic_to_F3_4_symplectic_model": iso is not None,
        },
        "maximal_by_size": {str(s): counts[s] for s in sizes},
        "total_maximal": total,
        "max_size": sizes[-1],
        "parities_present": parities,
        "all_same_parity": len(parities) == 1,
    }

    outdir = Path(__file__).resolve().parent
    with open(outdir / "result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    print("wrote", outdir / "result.json")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
