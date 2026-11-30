"""Independent brute-force check of the blocking-number identity  tau = |P| - K.

For every uniform board (all blocks of the same size L) this script enumerates
*all* subsets and checks, for every subset S, the equivalence chain

    (|S cap B| <= L-1 for every block B)
        <=>  (no block B is contained in S)
        <=>  (the complement P \\ S meets every block).

It then computes

    K    = max |S| over the sets satisfying it   (max safe size at s = L-1),
    tau  = min |C| over blocking sets C          (blocking number),
    #ext = number of sets attaining K  ( = number of minimal blocking sets ),
    and compares every board against the values recorded elsewhere in the repo.

Boards whose block list is published as a board_*.txt are read from that file.
Three boards (3x3 rook, doily GQ(2,2), 2x2x2 coplanar cube) have no board file
in the repo and are rebuilt from their defining rules.

Run:  python verify_identity.py    ->   identity_check.json
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]  # .../research/experiments/w33-blocking-20261201/independent_table


# ---------------------------------------------------------------- board loading
def load_board(rel_path: str):
    """Read a 'n m' header + 'k p1..pk' block file. Returns (n, [tuple(block)])."""
    lines = (REPO / rel_path).read_text(encoding="utf-8").splitlines()
    n, m = (int(x) for x in lines[0].split())
    blocks = []
    for line in lines[1:]:
        if not line.strip():
            continue
        parts = [int(x) for x in line.split()]
        blocks.append(tuple(parts[1:]))
        assert len(blocks[-1]) == parts[0], (rel_path, line)
    assert len(blocks) == m, (rel_path, len(blocks), m)
    return n, blocks


def rook3x3():
    """9 cells; blocks = the 3 rows and the 3 columns, all of size 3."""
    blocks = [tuple(r * 3 + c for c in range(3)) for r in range(3)]
    blocks += [tuple(r * 3 + c for r in range(3)) for c in range(3)]
    return 9, blocks


def _partitions_into_pairs():
    out = []

    def rec(rest, acc):
        if not rest:
            out.append(tuple(acc))
            return
        a = rest[0]
        for j in range(1, len(rest)):
            b = rest[j]
            rec([x for x in rest[1:] if x != b], acc + [(a, b)])

    rec(list(range(1, 7)), [])
    return out


def doily():
    """GQ(2,2): 15 points = 2-subsets of {1..6}; 15 blocks = partitions into 3 pairs."""
    pairs = [frozenset(p) for p in itertools.combinations(range(1, 7), 2)]
    idx = {p: i for i, p in enumerate(pairs)}
    blocks = {tuple(sorted(idx[frozenset(e)] for e in part))
              for part in _partitions_into_pairs()}
    return 15, sorted(blocks)


def _rank_le2(ds):
    for a, b, c in itertools.combinations(ds, 3):
        det = (a[0] * (b[1] * c[2] - b[2] * c[1])
               - a[1] * (b[0] * c[2] - b[2] * c[0])
               + a[2] * (b[0] * c[1] - b[1] * c[0]))
        if det != 0:
            return False
    return True


def inversive_M3():
    """Miquelian inversive plane of order 3: 10 points, 30 circles of size 4.

    Points are P^1(F_9) = F_9 + {inf}; circles are the images of the subline
    P^1(F_3) = {0,1,2,inf} under PGL(2,9).  GF(9) is built as F_3[t]/(t^2 - 2).
    The construction is validated below against the recorded totals of
    finite-field-kyouen-20261120/output/inversive_plane.json (30 circles, every
    triple on exactly one circle, 428 safe sets).
    """
    P = 3

    def mul(u, v):
        a, b = u
        c, d = v
        return ((a * c + 2 * b * d) % P, (a * d + b * c) % P)

    def add(u, v):
        return ((u[0] + v[0]) % P, (u[1] + v[1]) % P)

    field = [(a, b) for a in range(P) for b in range(P)]
    inv = {}
    for u in field:
        if u == (0, 0):
            continue
        for v in field:
            if mul(u, v) == (1, 0):
                inv[u] = v
    alpha = (1, 1)  # generator of F_9^* of order 8

    INF = None
    pts = field + [INF]
    idx = {p: i for i, p in enumerate(pts)}

    def mobius(kind, x):
        if kind == "S":  # x -> x + 1
            return INF if x is INF else add(x, (1, 0))
        if kind == "T":  # x -> alpha x
            return INF if x is INF else mul(alpha, x)
        if kind == "R":  # x -> 1/x
            if x is INF:
                return (0, 0)
            if x == (0, 0):
                return INF
            return inv[x]
        raise ValueError(kind)

    base = frozenset([(0, 0), (1, 0), (2, 0), INF])
    seen = {base}
    frontier = [base]
    while frontier:
        cur = frontier.pop()
        for kind in "STR":
            nxt = frozenset(mobius(kind, x) for x in cur)
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    circles = sorted(tuple(sorted(idx[x] for x in c)) for c in seen)
    assert len(circles) == 30, len(circles)
    assert all(len(c) == 4 for c in circles)
    # every triple on exactly one circle (3-(10,4,1))
    tri = {}
    for c in circles:
        for t in itertools.combinations(c, 3):
            tri[t] = tri.get(t, 0) + 1
    assert len(tri) == 120 and set(tri.values()) == {1}, (len(tri), set(tri.values()))
    return 10, circles


def cube2x2x2_coplanar():
    """8 cube vertices; blocks = the 12 planes that meet the cube in 4 vertices."""
    verts = list(itertools.product((0, 1), repeat=3))
    idx = {v: i for i, v in enumerate(verts)}
    blocks = set()
    for quad in itertools.combinations(verts, 4):
        p0 = quad[0]
        ds = [tuple(v[i] - p0[i] for i in range(3)) for v in quad[1:]]
        if _rank_le2(ds):
            blocks.add(tuple(sorted(idx[v] for v in quad)))
    return 8, sorted(blocks)


# ---------------------------------------------------------------- core check
def analyse(name, n, blocks, recorded=None):
    sizes = sorted({len(b) for b in blocks})
    assert len(sizes) == 1, f"{name}: block sizes {sizes} (not uniform)"
    L = sizes[0]
    s = L - 1
    full = (1 << n) - 1
    bmasks = [sum(1 << p for p in b) for b in blocks]
    pop = [0] * (1 << n)
    for S in range(1, 1 << n):
        pop[S] = pop[S >> 1] + (S & 1)

    max_inside = [0] * (1 << n)
    contains_block = [False] * (1 << n)
    covers_all = [True] * (1 << n)          # S meets every block
    for bm in bmasks:
        for S in range(1 << n):
            v = pop[S & bm]
            if v > max_inside[S]:
                max_inside[S] = v
            if S & bm == bm:
                contains_block[S] = True
            if S & bm == 0:
                covers_all[S] = False

    safe = [max_inside[S] <= s for S in range(1 << n)]
    mism1 = sum(1 for S in range(1 << n) if safe[S] != (not contains_block[S]))
    mism2 = sum(1 for S in range(1 << n)
                if (not contains_block[S]) != covers_all[full ^ S])

    safe_sizes, block_sizes = {}, {}
    for S in range(1 << n):
        k = pop[S]
        if safe[S]:
            safe_sizes[k] = safe_sizes.get(k, 0) + 1
        if covers_all[S]:
            block_sizes[k] = block_sizes.get(k, 0) + 1

    K = max(safe_sizes)
    ext = safe_sizes[K]
    tau = min(block_sizes)
    min_count = block_sizes[tau]
    # every blocking set of minimum size is inclusion-minimal; verify explicitly
    minimal = 0
    for S in range(1 << n):
        if not covers_all[S] or pop[S] != tau:
            continue
        if not any(covers_all[S & ~(1 << p)] for p in range(n) if (S >> p) & 1):
            minimal += 1

    row = {
        "board": name,
        "points": n,
        "blocks": len(blocks),
        "L": L,
        "s": s,
        "max_safe_size_K": K,
        "count_extremal": ext,
        "blocking_number_tau": tau,
        "count_min_blocking": min_count,
        "count_inclusion_minimal_blocking": minimal,
        "identity_K_plus_tau_eq_N": K + tau == n,
        "identity_ext_eq_minblocking": ext == min_count,
        "subsets_checked": 1 << n,
        "mismatch_safe_vs_no_block_inside": mism1,
        "mismatch_no_block_inside_vs_complement_meets_all": mism2,
        "safe_sizes": {str(k): safe_sizes[k] for k in sorted(safe_sizes)},
        "blocking_sizes": {str(k): block_sizes[k] for k in sorted(block_sizes)},
    }
    if recorded is not None:
        row["recorded"] = recorded
        row["matches_recorded_K"] = recorded.get("K") == K
        row["matches_recorded_extremal"] = recorded.get("extremal") == ext
        row["matches_recorded_tau"] = (
            None if recorded.get("tau") is None else recorded["tau"] == tau)
        row["matches_recorded_min_count"] = (
            None if recorded.get("min_count") is None
            else recorded["min_count"] == min_count)
    return row


BOARDS = [
    ("PG(2,2)",
     lambda: load_board("research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q2.txt"),
     {"K": 4, "extremal": 7, "tau": 3, "min_count": 7,
      "src": "s-parameter-kyouen-20261125/output/grundy_general.json [PG2(2)_s2].maximal_by_size {4:7}"}),
    ("PG(2,3)",
     lambda: load_board("research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q3.txt"),
     {"K": 9, "extremal": 13, "tau": 4, "min_count": 13,
      "src": "pg2q3-blocking-duality-20261128/output/minimal_blocking.json"}),
    ("AG(2,3)",
     lambda: load_board("research/experiments/s-parameter-kyouen-20261125/output/board_ag2q3.txt"),
     {"K": 4, "extremal": 54, "tau": 5, "min_count": 54,
      "src": "gq22-spread-blocking-20261201/independent_luniform/output/bruteforce_results.json [ag2q3_boundary_s2]"}),
    ("AG(2,4)",
     lambda: load_board("research/experiments/s-parameter-kyouen-20261125/output/board_ag2q4.txt"),
     {"K": 9, "extremal": 1120, "tau": 7, "min_count": 1120,
      "src": "ag2q4-blocking-duality-20261128/output/minimal_blocking.json"}),
    ("AG(3,2) = S(3,4,8)",
     lambda: load_board("research/experiments/design-kyouen-witt-20261125/output/board_ag32.txt"),
     {"K": 4, "extremal": 56, "tau": 4, "min_count": None,
      "src": "design-kyouen-witt-20261125/output/grundy_ag32.txt SIZE 4 56 56 56"}),
    ("AG(4,2) = S(3,4,16)",
     lambda: load_board("research/experiments/design-kyouen-witt-20261125/output/board_ag42.txt"),
     {"K": 6, "extremal": 448, "tau": 10, "min_count": None,
      "src": "design-kyouen-witt-20261125/output/grundy_ag42.txt SIZE 6 448 448 448"}),
    ("W_11 = S(4,5,11)",
     lambda: load_board("research/experiments/design-kyouen-witt-20261125/output/board_w11.txt"),
     {"K": 6, "extremal": 66, "tau": 5, "min_count": None,
      "src": "design-kyouen-witt-20261125/output/grundy_w11_s4.txt SIZE 6 66 66 66"}),
    ("W_12 = S(5,6,12)",
     lambda: load_board("research/experiments/design-kyouen-witt-20261125/output/board_w12.txt"),
     {"K": 6, "extremal": 792, "tau": 6, "min_count": None,
      "src": "design-kyouen-witt-20261125/output/grundy_w12_s5.txt SIZE 6 792 792 792"}),
    ("3x3 rook (rows+columns)", rook3x3,
     {"K": 6, "extremal": 6, "tau": 3, "min_count": None,
      "src": "gq22-spread-blocking-20261201/output/small_boards.json [grid3x3|s=2].maximal_by_size {5:9,6:6}"}),
    ("doily = GQ(2,2)", doily,
     {"K": 10, "extremal": 6, "tau": 5, "min_count": 6,
      "src": "gq22-spread-blocking-20261201/output/doily_spectrum.json s2.maximal_by_size + K1462 minimal-blocking catalogue"}),
    ("2x2x2 coplanar cube", cube2x2x2_coplanar,
     {"K": 5, "extremal": 8, "tau": 3, "min_count": None,
      "src": "cube-coplanar-q4-20261024/results.json maximum_safe_size=5, maximal_sizes {4:24,5:8}"}),
    ("M(3) inversive plane", inversive_M3,
     {"K": 5, "extremal": 72, "tau": 5, "min_count": None,
      "src": "finite-field-kyouen-20261120/output/inv_grundy_q34.json [q=3].max_safe_size=5 "
             "+ grundy_q3.txt SIZE 5 72 72 72"}),
]


def main():
    rows = []
    for name, maker, rec in BOARDS:
        n, blocks = maker()
        r = analyse(name, n, blocks, rec)
        rows.append(r)
        print(
            f"{name:26s} N={r['points']:2d} L={r['L']} s={r['s']} "
            f"K={r['max_safe_size_K']:2d} #ext={r['count_extremal']:6d} "
            f"tau={r['blocking_number_tau']:2d} #min={r['count_min_blocking']:6d} | "
            f"K_ok={r['matches_recorded_K']} ext_ok={r['matches_recorded_extremal']} "
            f"tau_ok={r['matches_recorded_tau']} min_ok={r['matches_recorded_min_count']} | "
            f"mism={r['mismatch_safe_vs_no_block_inside']},"
            f"{r['mismatch_no_block_inside_vs_complement_meets_all']}"
        )
    payload = {
        "purpose": "independent brute-force check of tau = |P| - K on uniform boards",
        "method": "enumerate all 2^N subsets; per-subset maximum block intersection; "
                  "enumerate all blocking sets and all inclusion-minimal ones",
        "rows": rows,
        "all_identity_checks_pass": all(
            r["identity_K_plus_tau_eq_N"]
            and r["identity_ext_eq_minblocking"]
            and r["count_inclusion_minimal_blocking"] == r["count_min_blocking"]
            and r["mismatch_safe_vs_no_block_inside"] == 0
            and r["mismatch_no_block_inside_vs_complement_meets_all"] == 0
            for r in rows),
        "all_recorded_values_reproduced": all(
            r.get("matches_recorded_K", True)
            and r.get("matches_recorded_extremal", True)
            and r.get("matches_recorded_tau") is not False
            and r.get("matches_recorded_min_count") is not False
            for r in rows),
    }
    (HERE / "identity_check.json").write_text(
        json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print()
    print("all_identity_checks_pass      =", payload["all_identity_checks_pass"])
    print("all_recorded_values_reproduced =", payload["all_recorded_values_reproduced"])


if __name__ == "__main__":
    main()
