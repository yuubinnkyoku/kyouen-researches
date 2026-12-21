"""Spectra, the defect identity, and why the spectrum cannot settle Q9.1.

Both point graphs -- W(3,7) on points, and its dual Q(4,7) on lines -- are
SRG(400,56,6,8), so both have adjacency spectrum 56^1, 6^224, (-8)^175.

For a 150-subset S with indicator u and centred indicator w = u - (3/8)*1:

    2 e(S) = <u, A u> = <w, A w> + (9/64) * 56 * 400
    defect(S) = sum over lines of (|S cap L| - 3)^2 = 2 e(S) - 2400

and since w is orthogonal to 1 and the only eigenvalues are 56, 6, -8,

    <w, A w> = 6 ||w_6||^2 - 8 ||w_{-8}||^2,  ||w||^2 = 93.75,

so <w, A w> = 14 ||w_6||^2 - 750 and therefore

    *** defect(S) = 14 * ||Pi_6 w||^2. ***

Consequences:
  * defect >= 0 always, with equality iff w lies exactly in the -8 eigenspace;
    so an m=3 solution is precisely a 150-subset whose centred indicator is a
    -8 eigenvector (this is the tight-set/expander-equality condition);
  * the local-search floor defect = 14 recorded for W(3,7) says the smallest
    value of ||Pi_6 w||^2 over 150-subsets is exactly 1, not 0.

The identity depends only on the spectrum and the line count, so it holds
verbatim for Q(4,7).  Q(4,7) does have a 3-ovoid, which is therefore a
150-subset with w_6 = 0 on the Q side.  Hence no argument that uses only the
SRG parameters, the spectrum, or the local structure can prove that W(3,7)
has no 3-ovoid: the same data admits a solution on the dual.
"""

import json

import numpy as np

import geom

TARGET_M = 3
SIZE = TARGET_M * (7 * 7 + 1)


def spectrum_report(A, tol=1e-6):
    ev = np.linalg.eigvalsh(A.astype(np.float64))
    vals = []
    for x in ev:
        placed = False
        for v in vals:
            if abs(v["value"] - x) < tol:
                v["mult"] += 1
                placed = True
                break
        if not placed:
            vals.append({"value": round(float(x), 6), "mult": 1})
    return vals


def eight_cliques(A):
    """All 8-cliques, found as {v} + component of N(v) (no search involved)."""
    n = A.shape[0]
    found = {}
    comp_sizes = set()
    for v in range(n):
        nbr = np.flatnonzero(A[v])
        # connected components of the subgraph induced on N(v)
        seen = set()
        for s in nbr:
            if s in seen:
                continue
            stack = [s]
            seen.add(s)
            comp = []
            while stack:
                x = stack.pop()
                comp.append(x)
                for y in np.flatnonzero(A[x]):
                    if y in seen or y == v or not A[v, y]:
                        continue
                    seen.add(y)
                    stack.append(y)
            comp_sizes.add(len(comp))
            key = frozenset(comp + [v])
            found[key] = True
    return list(found), comp_sizes


def defect_of(u, line_points):
    loads = np.zeros(len(line_points), dtype=np.int64)
    for li, L in enumerate(line_points):
        loads[li] = sum(int(u[p]) for p in L)
    return int(((loads - TARGET_M) ** 2).sum()), loads


def pi6(w, A, P8):
    """Projection onto the 6-eigenspace; w is assumed orthogonal to 1."""
    return w - P8 @ w


def main():
    g = geom.build(7)
    A = g["col"].astype(np.float64)
    AQ = g["dual"].astype(np.float64)
    n = A.shape[0]

    rep = {}
    rep["spectrum_W"] = spectrum_report(A)
    rep["spectrum_Q"] = spectrum_report(AQ)
    rep["cospectral"] = rep["spectrum_W"] == rep["spectrum_Q"]

    # projections, built from the spectrum alone
    P8 = (A - 56 * np.eye(n)) @ (A - 6 * np.eye(n)) / 896.0
    P8Q = (AQ - 56 * np.eye(n)) @ (AQ - 6 * np.eye(n)) / 896.0
    rep["P8_row_sum_max_abs"] = float(np.abs(P8.sum(axis=1)).max())

    # 8-cliques of both graphs, and the disjointness invariant
    cw, comp_w = eight_cliques(g["col"])
    cq, comp_q = eight_cliques(g["dual"])
    rep["n_8cliques_W"] = len(cw)
    rep["n_8cliques_Q"] = len(cq)
    rep["neighbourhood_components_W"] = sorted(comp_w)
    rep["neighbourhood_components_Q"] = sorted(comp_q)

    def disjoint_pairs(cliques):
        cnt = 0
        for i in range(len(cliques)):
            ci = cliques[i]
            for j in range(i + 1, len(cliques)):
                if not (ci & cliques[j]):
                    cnt += 1
        return cnt

    rep["disjoint_8clique_pairs_W"] = disjoint_pairs(cw)
    rep["disjoint_8clique_pairs_Q"] = disjoint_pairs(cq)
    rep["non_isomorphic_witness"] = (
        rep["disjoint_8clique_pairs_W"] != rep["disjoint_8clique_pairs_Q"])

    # the identity, on random 150-subsets of each side
    rng = np.random.default_rng(11)
    pt_lines = [[] for _ in range(n)]
    for li, L in enumerate(g["line_points"]):
        for p in L:
            pt_lines[p].append(li)
    lines_w = [list(L) for L in g["line_points"]]
    lines_q = [sorted(pt_lines[p]) for p in range(n)]
    checks = []
    for side, AA, PP, lines in (("W", A, P8, lines_w), ("Q", AQ, P8Q, lines_q)):
        for _ in range(5):
            u = np.zeros(n, dtype=np.int64)
            u[rng.choice(n, SIZE, replace=False)] = 1
            d, loads = defect_of(u, lines)
            w = u.astype(np.float64) - 0.375
            w6 = pi6(w, AA, PP)
            checks.append({
                "side": side,
                "defect": d,
                "fourteen_norm_w6_sq": round(14.0 * float(w6 @ w6), 9),
                "match": abs(d - 14.0 * float(w6 @ w6)) < 1e-6,
                "load_histogram": {int(k): int(v) for k, v in
                                   zip(*np.unique(loads, return_counts=True))},
            })
    rep["identity_checks"] = checks
    rep["identity_ok"] = all(c["match"] for c in checks)

    with open("output/spectral.json", "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1, sort_keys=True)

    for k in ("spectrum_W", "spectrum_Q", "cospectral", "n_8cliques_W",
              "n_8cliques_Q", "neighbourhood_components_W",
              "neighbourhood_components_Q", "disjoint_8clique_pairs_W",
              "disjoint_8clique_pairs_Q", "non_isomorphic_witness",
              "identity_ok"):
        print(f"  {k}: {rep[k]}")
    print("wrote output/spectral.json")
    return rep


if __name__ == "__main__":
    main()
