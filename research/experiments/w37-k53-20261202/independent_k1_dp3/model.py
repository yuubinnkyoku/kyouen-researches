"""H'(q) := induced subgraph of the chart of W(3,q) on the level t != 0.

Chart point (t,u2,u3) <-> projective point (1,t,u2,u3) of PG(3,q);
adjacency  (t,u) ~ (s,v)  <=>  t - s + w(u,v) = 0,  w(u,v) = u2 v3 - u3 v2.

The task's formulation: pick T_u subset of F_q^* for each of the q^2 fibres
u in F_q^2; constraint for u != v:  (T_u + w(u,v)) cap T_v = empty.
This module (a) builds the graph both ways, (b) checks they agree, (c) checks
the graph against the committed line list w37_board.txt (q = 7).
"""
from __future__ import annotations
import itertools, json, sys
from pathlib import Path

BOARD = Path(__file__).resolve().parents[2] / "tau-q7-and-w35-census-20261202" / "w37_board.txt"


def w(u, v, q):
    return (u[0] * v[1] - u[1] * v[0]) % q


def level_points(q, full=False):
    """(t,u2,u3) with t in F_q^* (H') or all of F_q (full chart H)."""
    tv = range(q) if full else range(1, q)
    return [(t, a, b) for (a, b) in itertools.product(range(q), repeat=2) for t in tv]


def edges(points, q):
    idx = {p: i for i, p in enumerate(points)}
    E = []
    for i, (t, a, b) in enumerate(points):
        for j in range(i + 1, len(points)):
            s, c, d = points[j]
            if (t - s + a * d - b * c) % q == 0:
                E.append((i, j))
    return E


def adj_sets(points, q):
    E = edges(points, q)
    n = len(points)
    A = [set() for _ in range(n)]
    for i, j in E:
        A[i].add(j); A[j].add(i)
    return A, E


# ---------------------------------------------------------------- board (q=7)
def board_vec(t, a, b):
    """Model point (t,u2,u3) as a projective vector of PG(3,7).

    The model adjacency is  t - s + (u2 v3 - u3 v2) = 0  (the task's convention,
    w(u,v) = u1 v2 - u2 v1 with adjacency w(u,v) = s - t).  The board form is
    B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2, so B = 0 reads
    s - t + (u2 v3 - u3 v2) = 0: the two differ by u -> (u3,u2).  Hence the
    projective embedding is (t,u2,u3) -> (1, t, u3, u2).  (u -> swapped u is a
    graph automorphism, so this is a relabelling only; verified below.)
    """
    return (1, t, b, a)


def board_points():
    """Rebuild exactly the enumeration of tau-.../build_w37.py."""
    Q = 7
    def canon(v):
        for x in v:
            if x % Q:
                inv = pow(int(x), -1, Q)
                return tuple((inv * y) % Q for y in v)
        raise ValueError
    return sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})


def board_lines(path=BOARD):
    L = []
    with open(path) as f:
        n, m = [int(x) for x in f.readline().split()]
        for line in f:
            L.append(tuple(int(x) for x in line.split()))
    assert len(L) == m, (len(L), m)
    return L


def check_against_board(points, q=7, path=BOARD):
    """Isomorphism test: fibre-model adjacency == board collinearity, restricted
    to the points with t != 0 (and to t = 0 when full)."""
    pts = board_points()
    bidx = {p: i for i, p in enumerate(pts)}
    vec = [board_vec(t, a, b) for (t, a, b) in points]
    ids = [bidx[v] for v in vec]
    assert len(set(ids)) == len(ids)
    # board adjacency induced on ids
    S = set(ids)
    bA = {i: set() for i in ids}
    for L in board_lines(path):
        on = [i for i in L if i in S]
        for x in on:
            for y in on:
                if x != y:
                    bA[x].add(y)
    A, E = adj_sets(points, q)
    mism = 0
    for i, (t, a, b) in enumerate(points):
        mine = {ids[j] for j in A[i]}
        if mine != bA[ids[i]]:
            mism += 1
    return dict(points=len(points), board_points=len(pts), edges=len(E),
                adjacency_mismatches=mism,
                iso_to_board=(mism == 0),
                degrees=sorted({len(A[i]) for i in range(len(points))}))


def check_structure(q, full=False):
    """the claims of the task: cosets, fibres, degrees, matchings, pencils"""
    points = level_points(q, full)
    A, E = adj_sets(points, q)
    n = len(points)
    fib = {}
    for i, (t, a, b) in enumerate(points):
        fib.setdefault((a, b), []).append(i)
    out = dict(q=q, full=full, points=n, edges=len(E),
               fibres=len(fib), fibre_sizes=sorted({len(v) for v in fib.values()}),
               fibres_independent=all(not (A[i] & set(v)) for v in fib.values() for i in v),
               degrees=sorted({len(A[i]) for i in range(n)}))
    # between two fibres: perfect matching, shift = w(u,v)
    ok_match = True
    shift_ok = True
    for ua, ub in itertools.combinations(sorted(fib), 2):
        d = w(ua, ub, q)
        for i in fib[ua]:
            t = points[i][0]
            imgs = [s for s, c, e in points if (c, e) == ub and (s - t - d) % q == 0]
            nbrs = [j for j in A[i] if points[j][1:] == ub]
            if len(nbrs) != 1:
                ok_match = False
            if [points[j][0] for j in nbrs] != imgs:
                shift_ok = False
    out["between_fibres_perfect_matching"] = ok_match
    out["adjacency_is_shift_s_equals_t_plus_w"] = shift_ok
    # same-pencil pairs: w = 0  <=>  T_u, T_v disjoint requirement
    same = sum(1 for ua, ub in itertools.combinations(sorted(fib), 2) if w(ua, ub, q) == 0)
    out["same_pencil_pairs"] = same
    out["pencils"] = q + 1
    return out


def max_check(points, q, S):
    """S: set of indices; is it independent?"""
    A, E = adj_sets(points, q)
    return all(j not in A[i] for i in S for j in S if i != j)


if __name__ == "__main__":
    res = {}
    for q, full, want in ((3, False, None), (5, False, None), (7, False, None), (7, True, None)):
        key = f"q{q}{'_full' if full else '_prime'}"
        res[key] = check_structure(q, full)
        print(key, json.dumps(res[key]))
    res["board_iso_q7_prime"] = check_against_board(level_points(7, False), 7)
    res["board_iso_q7_full"] = check_against_board(level_points(7, True), 7)
    print("board_iso_q7_prime", json.dumps(res["board_iso_q7_prime"]))
    print("board_iso_q7_full", json.dumps(res["board_iso_q7_full"]))
    Path(__file__).with_name("model_checks.json").write_text(json.dumps(res, indent=1))
