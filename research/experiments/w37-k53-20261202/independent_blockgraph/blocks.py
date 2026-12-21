"""PROOF11 machinery -- the DUAL BLOCK GRAPH C of an m-ovoid of W(3,q).

C: vertices = the b = (q+1)(q^2+1) lines of W(3,q); L ~ L' iff L, L' share a point of S.
For an m-ovoid S (every line meets S in exactly m points) we have

  (B^T B)_{L,L'} = |S cap L cap L'|  =  m if L = L', in {0,1} otherwise,
  B^T B = A_C + m I,   B B^T = A_G + (q+1) I,  G = W[S],

so spec(C) = { lam_i + (q+1) - m }_i  u  { (-m)^(b - |S|) }   (K1523 Thm I).

PART A  calibration on real witnesses (q=7 m=2, q=7 m=4, q=5 m=3).
PART B  the forced/derived structure of C (clique partition, triangles, cliques).
PART C  an explicit NON-GEOMETRIC graph C0 with all the spectral + design data of
        the hypothetical (q=7, m=3) block graph: 21-regular, 400 vertices,
        lam_min = -3 with multiplicity exactly 250, 150 maximal 8-cliques
        partitioning the edge set, 8400 triangles -- i.e. a "fake block graph".

Pure integer arithmetic except the final numpy eigenvalues (float, checked
against exact power sums).  No repo code is imported: the geometry is rebuilt
here from the symplectic form on F_q^4, in the labelling of
independent_ladder37/board.py (canonical lex representatives, sorted), so that
the witness files can be read directly.
"""
from __future__ import annotations

import itertools
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, "..")) + os.sep


# ----------------------------------------------------------------- W(3,q)
def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def build_board(q):
    """(points, lines) of W(3,q); labels = sorted canonical representatives."""
    points = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(points)}
    n = len(points)

    def bf(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q

    perp = [[j for j in range(n) if j != i and bf(points[i], points[j]) == 0] for i in range(n)]
    lines, seen = set(), set()
    for i in range(n):
        for j in perp[i]:
            if (i, j) in seen:
                continue
            pi, pj = points[i], points[j]
            span = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    span.add(idx[canon(tuple((a * pi[k] + b * pj[k]) % q for k in range(4)), q)])
            if len(span) != q + 1:
                continue
            L = tuple(sorted(span))
            lines.add(L)
            li = list(L)
            for x in range(len(li)):
                for y in range(x + 1, len(li)):
                    seen.add((li[x], li[y]))
                    seen.add((li[y], li[x]))
    return points, sorted(lines)


def point_lines(n, lines):
    pl = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            pl[p].append(li)
    return pl


def line_hist(S, lines):
    h = {}
    for L in lines:
        c = sum(1 for p in L if p in S)
        h[c] = h.get(c, 0) + 1
    return h


# ----------------------------------------------------------------- helpers
def rank_mod_p(M, p):
    """Rank of an integer matrix over F_p (p prime); <= rank over Q, = for generic p."""
    A = [[x % p for x in row] for row in M]
    rows, cols = len(A), len(A[0]) if A else 0
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(A[i][k] - f * A[r][k]) % p for k in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def adjacency(nv, edges):
    adj = [set() for _ in range(nv)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    return adj


def count_triangles(adj):
    t = 0
    for v in range(len(adj)):
        nb = adj[v]
        for u in nb:
            if u > v:
                t += len(nb & adj[u])
    return t // 3


def count_k4(adj):
    """Number of 4-cliques (400 vertices, 8-cliques -- cheap enough)."""
    tot = 0
    for v in range(len(adj)):
        nb = sorted(x for x in adj[v] if x > v)
        for i, u in enumerate(nb):
            for w in nb[i + 1:]:
                if w in adj[u]:
                    tot += sum(1 for z in (adj[u] & adj[w]) if z > w)
    return tot


def spectrum(adj, nv):
    A = np.zeros((nv, nv))
    for v in range(nv):
        for u in adj[v]:
            A[v, u] = 1.0
    return np.linalg.eigvalsh(A)


def mult_count(ev, target, tol=1e-7):
    return int(np.sum(np.abs(ev - target) < tol))


# ----------------------------------------------------------------- PART A
def block_graph(nl, S, pl):
    """Edges of C: all pairs of lines through a common point of S."""
    edges = []
    for p in S:
        cl = pl[p]
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                edges.append((cl[i], cl[j]))
    return edges


def part_A():
    rep = {"witnesses": {}}
    boards = {}
    wit = []
    d = json.load(open(BASE + "independent_ladder37/witnesses.json", encoding="utf-8"))
    for k, v in d["witnesses"].items():
        if v.get("is_2ovoid"):
            wit.append(("q7_m2_" + k, 7, 2, v["points"]))
    d = json.load(open(BASE + "independent_m4_construct/four_ovoids.json", encoding="utf-8"))
    for k, v in d["ovoids"].items():
        wit.append(("q7_m4_" + k, 7, 4, v["points"]))
    d = json.load(open(BASE + "independent_theory4/m3_q5.json", encoding="utf-8"))
    wit.append(("q5_m3", 5, 3, [i for i, x in enumerate(d) if x == 1]))

    for name, q, m, pts in wit:
        if q not in boards:
            pts_q, lines_q = build_board(q)
            boards[q] = (pts_q, lines_q, point_lines(len(pts_q), lines_q))
            print(f"  [board q={q}] points={len(pts_q)} lines={len(lines_q)} "
                  f"widths={sorted({len(L) for L in lines_q})} "
                  f"degrees={sorted({len(x) for x in boards[q][2]})}", flush=True)
        points, lines, pl = boards[q]
        S = set(pts)
        h = line_hist(S, lines)
        nl, v = len(lines), len(points)
        ok_ovoid = (h == {m: nl})
        # incidence matrix B: |S| x nl
        B = [[1 if p in lines[L] else 0 for L in range(nl)] for p in sorted(S)]
        rk = rank_mod_p(B, 1000003)
        edges = block_graph(nl, S, pl)
        adj = adjacency(nl, edges)
        degs = sorted({len(a) for a in adj})
        E = len(edges)
        T = count_triangles(adj)
        K4 = count_k4(adj) if nl <= 160 else None
        cliques = [sorted(pl[p]) for p in sorted(S)]
        # maximality of the clique partition (a clique blocker would break it)
        maxcl = max(len(a) + 1 for a in adj)
        # spectrum
        ev = spectrum(adj, nl)
        lam_min = float(ev[0])
        mult = mult_count(ev, -m)
        # predicted: {mu + (q+1) - m} with mu the spectrum of G = W[S]
        sl = sorted(S)
        G = np.zeros((len(sl), len(sl)))
        for i, p in enumerate(sl):
            for j, r in enumerate(sl):
                if i < j and set(pl[p]) & set(pl[r]):
                    G[i, j] = G[j, i] = 1
        evG = np.linalg.eigvalsh(G)
        pred = np.sort(np.concatenate([evG + (q + 1) - m, np.full(nl - len(S), -float(m))]))
        err = float(np.max(np.abs(pred - ev)))
        rep["witnesses"][name] = {
            "q": q, "m": m, "size": len(S), "nlines": nl,
            "is_m_ovoid": ok_ovoid, "line_hist_ok": h == {m: nl},
            "rank_B": rk, "n_minus_rank": nl - rk,
            "regular": degs, "E": E, "E_pred": len(S) * (q + 1) * q // 2,
            "T": T, "T_pred": len(S) * (q + 1) * q * (q - 1) // 6,
            "K4": K4, "K4_pred": len(S) * (q + 1) * q * (q - 1) * (q - 2) // 24 if q >= 3 else None,
            "clique_number_max_deg_plus_1": maxcl,
            "n_cliques": len(cliques), "clique_sizes": sorted({len(c) for c in cliques}),
            "lam_min": round(lam_min, 9), "mult_lam_min": mult,
            "mult_pred": nl - rk,
            "spectrum_max_err_vs_predictor": err,
        }
        print(f"  {name}: |S|={len(S)} lines={nl} ovoid={ok_ovoid} deg={degs} E={E} "
              f"T={T}/{len(S) * (q + 1) * q * (q - 1) // 6} lam_min={lam_min:.6f} "
              f"mult={mult}/{nl - rk} spec_err={err:.2e}", flush=True)
    return rep


# ----------------------------------------------------------------- PART B
def part_B():
    """What the block graph of a HYPOTHETICAL 3-ovoid of W(3,7) must look like."""
    q, m = 7, 3
    v, b = 400, 400                       # points / lines of W(3,7)
    N = m * (q * q + 1)                   # |S|
    r = q + 1                             # lines through a point (and points per line of W)
    k = m * q                             # degree of C
    rep = {
        "q": q, "m": m, "v_points": v, "b_lines": b, "S": N, "deg_C": k,
        "E": b * k // 2, "E_pred": N * (r * (r - 1) // 2),
        "cliques": N, "clique_size": r,
        "T": N * (r * (r - 1) * (r - 2) // 6),
        "K4": N * (r * (r - 1) * (r - 2) * (r - 3) // 24),
        "mult_lam_min": b - N,
        "rank_B": N,
        "spectral_T": None,
    }
    # spectral prediction of T: tr(A_C^3) = 6T with the K1523 moments of G
    # sum lam = 0, sum lam^2 = 2400, sum lam^3 = 2400 (=6*400 triangles of G)
    s1, s2, s3 = 0, 2400, 2400
    trM3 = s3 + 3 * (q + 1) * s2 + 3 * (q + 1) ** 2 * s1 + N * (q + 1) ** 3
    # tr M^3 = 6T + 9*tr A^2 + 27*n  (M = A + mI, m=3)
    trA2 = 2 * rep["E"]
    T_spec = (trM3 - 9 * trA2 - 27 * b) // 6
    rep["spectral_T"] = T_spec
    rep["T_matches_spectrum"] = (T_spec == rep["T"])
    # 4th moment <-> sum lam^4 (K1524 window) and the new Cauchy-Schwarz bound
    n = b
    sum_c = sum(0 for _ in ()) or n * (k * (k - 1) // 2) - rep["E"] * (k * 0 + 6)
    # sum over unordered pairs of |N(i) cap N(j)|, adjacent pairs contribute 6 each
    tot_c = n * (k * (k - 1) // 2)
    nonadj = n * (n - 1) // 2 - rep["E"]
    sum_nonadj = tot_c - rep["E"] * 6
    cs = sum_nonadj * sum_nonadj / nonadj
    rep["cs"] = {"sum_c_all": tot_c, "nonadj_pairs": nonadj, "sum_c_nonadj": sum_nonadj,
                 "cauchy_schwarz_lower": cs}
    # tr A^4 = 478800 + 2 * sum_{nonadj} c^2  (k=21)
    rep["trA4"] = {"const": n * k * k + 2 * rep["E"] * 36, "lam4_min": 2 * cs - 43200}
    return rep


# ----------------------------------------------------------------- PART C
def part_C():
    """An explicit non-geometric graph with ALL the (q=7,m=3) block-graph data.

    Points of the dual design D: (x, y) in Z_50 x Z_8  (400 of them).
    Blocks:  B_{t,c} = { (c + t*j mod 50, j) : j in 0..7 },  t in {0,1,2}, c in Z_50.
    150 blocks of size 8, every point in exactly 3 blocks, any two blocks meet in
    at most one point (t != s => at most one j solves (t-s)j = c'-c mod 50).
    """
    q, m = 7, 3
    P = [(x, y) for x in range(50) for y in range(8)]
    pid = {p: i for i, p in enumerate(P)}
    blocks = []
    for t in range(3):
        for c in range(50):
            blocks.append([pid[((c + t * j) % 50, j)] for j in range(8)])
    # linearity + parameters
    pair_count = {}
    for bi, B in enumerate(blocks):
        for a in range(8):
            for bb in range(a + 1, 8):
                key = (min(B[a], B[bb]), max(B[a], B[bb]))
                pair_count.setdefault(key, []).append(bi)
    linear = all(len(v) == 1 for v in pair_count.values())
    per_point = [0] * 400
    for B in blocks:
        for p in B:
            per_point[p] += 1
    edges = [(key[0], key[1]) for key in pair_count]
    adj = adjacency(400, edges)
    degs = sorted({len(a) for a in adj})
    E = len(edges)
    T = count_triangles(adj)
    K4 = count_k4(adj)
    ev = spectrum(adj, 400)
    Mult = {"design": {"blocks": len(blocks), "block_size": sorted({len(B) for B in blocks}),
                       "linear": linear, "replication": sorted(set(per_point)),
                       "E": E, "degree": degs},
           "spectrum": {"lam1": round(float(ev[-1]), 9), "lam_min": round(float(ev[0]), 9),
                        "mult_lam_min": mult_count(ev, -float(m))},
           "cliques": {"T": T, "T_pred": 150 * 56, "K4": K4, "K4_pred": 150 * 70,
                       "max_clique": max(len(a) + 1 for a in adj)}}
    # the 150 blocks of D *are* the 150 K_8 cliques of C0: check
    ok_cliques = all(all((y in adj[x]) for x in B for y in B if x != y) for B in blocks)
    Mult["cliques"]["block_edges_are_cliques"] = ok_cliques
    # rank / multiplicity of -3:  A + 3I = B_D^T B_D  with B_D = 400x150 incidence
    BD = [[0] * 150 for _ in range(400)]
    for bi, B in enumerate(blocks):
        for p in B:
            BD[p][bi] = 1
    rk = rank_mod_p(BD, 1000003)
    Mult["spectrum"]["rank_BD"] = rk
    Mult["spectrum"]["v_minus_rank"] = 400 - rk
    # exact check: A + 3I is PSD  <=>  all eigenvalues >= -3 (float) and B^T B == A+3I
    A = np.zeros((400, 400))
    for v_ in range(400):
        for u in adj[v_]:
            A[v_, u] = 1.0
    BDm = np.array(BD, dtype=float)
    Mult["spectrum"]["BtB_minus_Aplus3I_maxabs"] = float(
        np.max(np.abs(BDm @ BDm.T - (A + 3 * np.eye(400)))))
    # the 4th moment of the "G side": eigenvalues mu_i = lam_i + 5 of the top 150
    top = np.sort(ev)[150:]
    mu = top - 5.0
    lam4 = float(np.sum((mu) ** 4))     # sum over the 150 (= sum lam_i^4 of the G side)
    Mult["G_side"] = {"mu_sum": round(float(np.sum(mu)), 8),
                      "mu_sum2": round(float(np.sum(mu ** 2)), 6),
                      "mu_sum3": round(float(np.sum(mu ** 3)), 4),
                      "mu_sum4": round(lam4, 2),
                      "mu_max": round(float(mu[-1]), 9),
                      "K4_from_sum4": round((lam4 + 28936) / 24, 2),
                      "D_from_sum4": round(17246775 + 7 * (lam4 + 28936) / 24, 2)}
    # local structure test: is the block-intersection graph H locally 8K_2 ?
    Hn = 150
    Hedge = []
    bsets = [set(B) for B in blocks]
    for i in range(Hn):
        for j in range(i + 1, Hn):
            if bsets[i] & bsets[j]:
                Hedge.append((i, j))
    Hadj = adjacency(Hn, Hedge)
    degH = sorted({len(a) for a in Hadj})
    local8K2 = True
    for v_ in range(Hn):
        nb = Hadj[v_]
        sub = sum(1 for u in nb for w in nb if u < w and w in Hadj[u])
        if 2 * sub != len(nb) or len(nb) != 16:
            local8K2 = False
    Mult["G_side"]["H_degrees"] = degH
    Mult["G_side"]["H_locally_8K2"] = local8K2
    return Mult


if __name__ == "__main__":
    out = {}
    print("=" * 78, "\nPART A  calibration on real m-ovoids", flush=True)
    out["A"] = part_A()
    print("=" * 78, "\nPART B  forced data for a hypothetical (q=7,m=3) block graph", flush=True)
    out["B"] = part_B()
    print(json.dumps(out["B"], indent=1), flush=True)
    print("=" * 78, "\nPART C  explicit non-geometric graph with all that data", flush=True)
    out["C"] = part_C()
    print(json.dumps(out["C"], indent=1), flush=True)
    with open(os.path.join(HERE, "blocks_out.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("\nwrote blocks_out.json")
