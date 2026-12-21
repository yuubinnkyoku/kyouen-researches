"""PROOF8 machinery: arrangement-dependent constraints for a hypothetical 3-ovoid of W(3,7).

Part 1: the induced subgraph G = W[S] on an m-ovoid S.
  - exact local structure (N(x) = matching, every edge in exactly one triangle, cliques = line traces)
  - the incidence factorisation  A + (q+1) I = B B^T  (B = point/block incidence)  =>  lambda_min >= -(q+1)
  - the dual (block-graph) identity  spec(C) = {top} u {lambda_i + (q+1) - 3} u {-3^...}
  - interlacing with the ambient spectrum 56^1, 6^224, (-8)^175
  - moments  sum lambda, sum lambda^2, sum lambda^3, and the 4th moment window from the 4-cycle count
  - LP feasibility of the resulting eigenvalue-multiplicity system at (q,m) = (7,3)

Part 2: K_4 and D.
  - t_pi is 2-valued (17 / 24 at (7,3))  =>  sum_pi C(t_pi,4) exact
  - D = C(N,4) + q K_4 - sum_pi C(t_pi,4)
  - ghost parametrisation K_4 = 2625 + 6 n_0 + n_1
  - the triple count n_in and the identity 4D = (N-(q+1)m) GPT + q n_in

All arithmetic exact except the eigenvalue computations (float64, reported to 1e-9).
Writes arrangement.json; read-only w.r.t. every other directory.
"""
from __future__ import annotations

import itertools
import json
import sys
import numpy as np

OUT = {}
BINOM = {}


def C(n, k):
    if k < 0 or n < k or n < 0:
        return 0
    key = (n, k)
    if key not in BINOM:
        r = 1
        for i in range(k):
            r = r * (n - i) // (i + 1)
        BINOM[key] = r
    return BINOM[key]


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


class Board:
    """W(3,q): points = canonical 1-space reps, B(x,y)=x0y1-x1y0+x2y3-x3y2."""

    def __init__(self, q):
        self.q = q
        pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        n = len(pts)
        self.n = n
        B = lambda x, y: (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q
        self.form = B
        self.perp = [frozenset(j for j in range(n) if B(pts[i], pts[j]) == 0) for i in range(n)]

        lines = set()
        idx = self.idx
        for i in range(n):
            pi = pts[i]
            for j in range(i + 1, n):
                span = {i, j}
                pj = pts[j]
                for a in range(1, q):
                    span.add(idx[canon(tuple((a * pi[k] + pj[k]) % q for k in range(4)), q)])
                if len(span) == q + 1:
                    lines.add(tuple(sorted(span)))
        lines = sorted(lines)
        self.all_lines = lines
        iso, non = [], []
        for L in lines:
            x = L[0]
            (iso if set(L) <= self.perp[x] else non).append(L)
        self.iso_lines = iso
        self.noniso_lines = non
        self.niso = len(iso)
        self.nnon = len(non)
        self.l2i = {L: k for k, L in enumerate(iso)}
        # per-point line lists, adjacency bitmasks
        self.through = [[] for _ in range(n)]
        for k, L in enumerate(iso):
            for p in L:
                self.through[p].append(k)
        self.nbr = [0] * n
        for L in iso:
            m = 0
            for p in L:
                m |= 1 << p
            for p in L:
                self.nbr[p] |= m
        for p in range(n):
            self.nbr[p] &= ~(1 << p)
        # polarity on non-isotropic lines
        self.polar = {}
        for L in non:
            inter = None
            for p in L:
                inter = self.perp[p] if inter is None else (inter & self.perp[p])
            self.polar[L] = tuple(sorted(inter))

    def sanity(self):
        q = self.q
        exp = {
            "points": q ** 3 + q ** 2 + q + 1,
            "iso_lines": (q + 1) * (q ** 2 + 1),
            "noniso_lines": q * q * (q ** 2 + 1),
            "all_lines": (q ** 2 + 1) * (q ** 2 + q + 1),
            "lines_per_point": q + 1,
            "perp_size": q ** 2 + q + 1,
        }
        got = {
            "points": self.n,
            "iso_lines": self.niso,
            "noniso_lines": self.nnon,
            "all_lines": len(self.all_lines),
            "lines_per_point": sorted({len(t) for t in self.through}),
            "perp_size": sorted({len(p) for p in self.perp}),
        }
        ok = (got["points"] == exp["points"] and got["iso_lines"] == exp["iso_lines"]
              and got["noniso_lines"] == exp["noniso_lines"] and got["all_lines"] == exp["all_lines"]
              and got["lines_per_point"] == [exp["lines_per_point"]]
              and got["perp_size"] == [exp["perp_size"]])
        return {"ok": ok, "expected": exp, "got": got}

    # ------------------------------------------------------------------ ovoid test
    def line_hist(self, S):
        S = set(S)
        h = {}
        for L in self.iso_lines:
            j = len(S.intersection(L))
            h[j] = h.get(j, 0) + 1
        return dict(sorted(h.items()))

    def nj(self, S):
        S = set(S)
        h = {}
        for L in self.noniso_lines:
            j = len(S.intersection(L))
            h[j] = h.get(j, 0) + 1
        return dict(sorted(h.items()))

    def plane_counts(self, S):
        """(t_in, t_out) = |S cap perp(p)| for p in S / p not in S; and the exact histogram."""
        S = set(S)
        h = {}
        for p in range(self.n):
            t = len(S & self.perp[p])
            h[t] = h.get(t, 0) + 1
        return dict(sorted(h.items()))

    def col_p(self, S, p):
        """#collinear triples of S inside perp(p)."""
        S = set(S)
        T = S & self.perp[p]
        # triples inside T that are collinear  <=>  triangles of the induced graph  <=>  line traces
        c = 0
        for k in self.through[p] if p in S else []:
            pass
        # general: sum over all lines L with L subset perp(p): C(|S cap L|,3)
        # L subset perp(p) <=> p in L^perp  (isotropic: L; non-isotropic: polar line)
        for L in self.iso_lines:
            if L[0] in self.perp[p] and set(L) <= self.perp[p]:
                c += C(len(S.intersection(L)), 3)
        for L in self.noniso_lines:
            if set(L) <= self.perp[p]:
                c += C(len(S.intersection(L)), 3)
        return c, len(T)

    def n_in(self, S):
        """#{(p,T): p in S, T a non-collinear 3-subset of S cap perp(p)}."""
        S = set(S)
        tot = 0
        detail = []
        for p in sorted(S):
            c, t = self.col_p(S, p)
            v = C(t, 3) - c
            tot += v
            detail.append((p, t, c, v))
        return tot, detail

    def K4(self, S):
        S = set(S)
        return sum(C(len(S.intersection(L)), 4) for L in self.noniso_lines), \
               sum(C(len(S.intersection(L)), 3) for L in self.noniso_lines), \
               sum(len(S.intersection(L)) for L in self.noniso_lines)

    def D_direct(self, S):
        """D = #{4-subsets of S spanning PG(3,q)} by explicit 4x4 determinants mod q."""
        S = sorted(set(S))
        n = len(S)
        if n < 4:
            return 0
        M = np.array([self.pts[i] for i in S], dtype=np.int64)
        q = self.q
        total = 0
        combs = np.array(list(itertools.combinations(range(n), 4)), dtype=np.int64)
        for s in range(0, len(combs), 100000):
            c = combs[s:s + 100000]
            A = M[c]
            d = (
                A[:, 0, 0] * (A[:, 1, 1] * (A[:, 2, 2] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 2])
                              - A[:, 1, 2] * (A[:, 2, 1] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 1])
                              + A[:, 1, 3] * (A[:, 2, 1] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 1]))
                - A[:, 0, 1] * (A[:, 1, 0] * (A[:, 2, 2] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 2])
                                - A[:, 1, 2] * (A[:, 2, 0] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 0])
                                + A[:, 1, 3] * (A[:, 2, 0] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 0]))
                + A[:, 0, 2] * (A[:, 1, 0] * (A[:, 2, 1] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 1])
                                - A[:, 1, 1] * (A[:, 2, 0] * A[:, 3, 3] - A[:, 2, 3] * A[:, 3, 0])
                                + A[:, 1, 3] * (A[:, 2, 0] * A[:, 3, 1] - A[:, 2, 1] * A[:, 3, 0]))
                - A[:, 0, 3] * (A[:, 1, 0] * (A[:, 2, 1] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 1])
                                - A[:, 1, 1] * (A[:, 2, 0] * A[:, 3, 2] - A[:, 2, 2] * A[:, 3, 0])
                                + A[:, 1, 2] * (A[:, 2, 0] * A[:, 3, 1] - A[:, 2, 1] * A[:, 3, 0]))
            )
            total += int(np.count_nonzero(d % q))
        return total


# ---------------------------------------------------------------------- part 1
def induced(B, S, want_pairs=True):
    """All arrangement-dependent data of the induced subgraph G = W[S]."""
    q = B.q
    S = sorted(S)
    n = len(S)
    Smask = 0
    for v in S:
        Smask |= 1 << v
    pos = {v: i for i, v in enumerate(S)}
    A = np.zeros((n, n), dtype=np.int64)
    nb = {}
    for v in S:
        mv = B.nbr[v] & Smask
        nb[v] = mv
        w = mv
        while w:
            b = w & -w
            j = b.bit_length() - 1
            w ^= b
            A[pos[v], pos[j]] = 1

    deg = sorted(set(int(x) for x in A.sum(axis=1)))
    m_edges = int(A.sum()) // 2
    A2_all = A @ A
    c4_all = int(sum(C(int(A2_all[i, j]), 2) for i in range(n) for j in range(i + 1, n)))

    # ---- line traces of the GQ (only totally isotropic lines are edges of G)
    jl = [len(set(S) & set(L)) for L in B.iso_lines]
    tri_lines = sum(C(j, 3) for j in jl)
    quad_lines = sum(C(j, 4) for j in jl)
    # brute-force triangles, edge-triangle histogram (every edge in a unique triangle iff m=3)
    tri_total = 0
    edge_tri_hist = {}
    for i in range(n):
        for j in range(i + 1, n):
            if A[i, j]:
                c = (nb[S[i]] & nb[S[j]] & Smask).bit_count()
                edge_tri_hist[c] = edge_tri_hist.get(c, 0) + 1
                tri_total += c
    tri_total //= 3
    # local structure: G[N(v)] is a matching iff m = 3
    local_matching = True
    for v in S:
        m = nb[v]
        e = 0
        w = m
        while w:
            b = w & -w
            i = b.bit_length() - 1
            w ^= b
            e += (nb[i] & m).bit_count()
        e //= 2
        if e != m.bit_count() // 2:
            local_matching = False
    # 4-cliques: every triangle in G is a line trace (checked above); a 4-clique exists iff
    # some line trace triple has a common neighbour off its line.  Count both ways.
    four_cliques = quad_lines
    clique_escape = 0
    for L in B.iso_lines:
        pts = sorted(set(S) & set(L))
        if len(pts) < 3:
            continue
        for tri in itertools.combinations(pts, 3):
            cn = Smask
            for a in tri:
                cn &= nb[a]
            for a in tri:
                cn &= ~(1 << a)
            if cn & ~sum(1 << a for a in pts):
                clique_escape += 1

    # spectrum
    ev = np.linalg.eigvalsh(A.astype(float))[::-1]
    ambient = ambient_spectrum(B)
    th = np.array(ambient["eigenvalues_desc"])
    nA = len(th)
    interlace_ok = True
    for i in range(n):
        if ev[i] > th[i] + 1e-8:
            interlace_ok = False
        if ev[i] < th[i + nA - n] - 1e-8:
            interlace_ok = False
    lam = ev
    rest = lam[1:]
    lam4_win = None
    if want_pairs:
        # mu histogram over non-adjacent pairs
        mu_hist = {}
        adj_pairs = 0
        non_adj = 0
        mu_sum = 0
        for i in range(n):
            for j in range(i + 1, n):
                if A[i, j]:
                    adj_pairs += 1
                    continue
                non_adj += 1
                c = (nb[S[i]] & nb[S[j]] & Smask).bit_count()
                mu_hist[c] = mu_hist.get(c, 0) + 1
                mu_sum += c
        c4 = sum(C(k, 2) * v for k, v in mu_hist.items())
        A2 = A @ A
        tr4 = int((A2 * A2).sum())
        lam4_win = (tr4, c4)
    else:
        mu_hist = {}
        non_adj = 0
        mu_sum = 0
        adj_pairs = 0
        A2 = A @ A
        c4 = int(sum(C(int(A2[i, j]), 2) for i in range(n) for j in range(i + 1, n) if not A[i, j]))
        tr4 = int((A2 * A2).sum())

    # incidence factorisation A + (q+1)I = B B^T
    blocks = [k for k, L in enumerate(B.iso_lines) if len(set(S) & set(L)) >= 2]
    Bm = np.zeros((n, len(blocks)), dtype=np.int64)
    for c, k in enumerate(blocks):
        for p in B.iso_lines[k]:
            if p in pos:
                Bm[pos[p], c] = 1
    fac = bool(np.array_equal(Bm @ Bm.T, A + (q + 1) * np.eye(n, dtype=np.int64)))
    # dual block graph C = Bm^T Bm - (block size) I
    block_sizes = sorted({int(Bm[:, c].sum()) for c in range(Bm.shape[1])})
    blk = int(round(Bm[:, 0].sum()))
    Cm = Bm.T @ Bm - blk * np.eye(len(blocks), dtype=np.int64)
    evC = np.linalg.eigvalsh(Cm.astype(float))[::-1]
    # predicted spectrum: {deg_C} u {lam_i + (q+1) - blk} u {-blk^(#blocks - n + mult(-(q+1)))}
    blkdeg = int(round(Cm[0].sum()))
    nm8 = int(np.sum(np.abs(lam + (q + 1)) < 1e-8))
    pred = [blkdeg] + [float(x) + (q + 1) - blk for x in rest if abs(x + (q + 1)) > 1e-8]
    rank = len(pred)
    pred += [-float(blk)] * (len(blocks) - rank)
    pred_sorted = np.sort(np.array(pred))[::-1]
    dual_ok = bool(pred_sorted.shape == evC.shape and np.allclose(pred_sorted, evC, atol=1e-7))

    return {
        "N": n,
        "degrees": deg,
        "edges": m_edges,
        "triangles_by_line": tri_lines,
        "triangles_bruteforce": tri_total,
        "triangles_agree": bool(tri_lines == tri_total),
        "four_cliques": four_cliques,
        "clique_escape_count": clique_escape,
        "edge_triangle_hist": {str(k): v for k, v in sorted(edge_tri_hist.items())},
        "neighbourhood_is_matching": local_matching,
        "spectrum_head": [round(float(x), 9) for x in lam[:4]],
        "spectrum_tail": [round(float(x), 9) for x in lam[-4:]],
        "lambda_1": round(float(lam[0]), 9),
        "lambda_min": round(float(lam[-1]), 9),
        "sum_rest": round(float(rest.sum()), 6),
        "sum_rest2": round(float((rest ** 2).sum()), 6),
        "sum_rest3": round(float((rest ** 3).sum()), 6),
        "sum_rest4": round(float((rest ** 4).sum()), 6),
        "interlace_ambient_ok": interlace_ok,
        "lambda_ge_minus_qp1": bool(lam[-1] >= -(q + 1) - 1e-8),
        "all_but_top_le_ambient_second": bool(rest.max() <= 6 + 1e-8),
        "n_blocks": len(blocks),
        "block_sizes": block_sizes,
        "incidence_factorisation_A_plus_qp1I_eq_BBT": fac,
        "block_graph_degree": blkdeg,
        "block_graph_dual_spectrum_ok": dual_ok,
        "block_graph_lambda_min": round(float(evC[-1]), 9),
        "mult_min_blk_in_block_graph": int(np.sum(np.abs(evC + blk) < 1e-7)),
        "mult_minus_3_in_block_graph": int(np.sum(np.abs(evC + 3) < 1e-7)),
        "mult_minus_qp1_in_G": nm8,
        "mu_hist_nonadjacent": {str(k): v for k, v in sorted(mu_hist.items())},
        "nonadjacent_pairs": non_adj,
        "mu_sum": mu_sum,
        "four_cycles": c4,
        "tr_A4": tr4,
        "tr4_formula_ok": bool(tr4 == n * deg[0] * deg[0]
                               + 2 * (n * C(deg[0], 2) + 2 * c4_all)),
        "sum_rest4_vs_tr4": int(tr4 - deg[0] ** 4),
    }


_AMB = {}


def ambient_spectrum(B):
    key = B.q
    if key in _AMB:
        return _AMB[key]
    n = B.n
    A = np.zeros((n, n), dtype=np.int8)
    for L in B.iso_lines:
        for i in L:
            for j in L:
                if i != j:
                    A[i, j] = 1
    ev = np.linalg.eigvalsh(A.astype(float))[::-1]
    # group
    groups = []
    for x in ev:
        if groups and abs(groups[-1][0] - x) < 1e-7:
            groups[-1][1] += 1
        else:
            groups.append([float(x), 1])
    _AMB[key] = {
        "eigenvalues_desc": [float(x) for x in ev],
        "groups": [[round(g[0], 9), g[1]] for g in groups],
        "degree": int(A[0].sum()),
    }
    return _AMB[key]


# ---------------------------------------------------------------------- part 2
def P2_here(N, q, m):
    """P_2 = sum_j C(j,2) n_j  (K1520 / PROOF6 Thm A)."""
    return C(N, 2) - (q + 1) * (q * q + 1) * C(m, 2)


def part2(B, S, m, do_D=True):
    q = B.q
    S = set(S)
    N = len(S)
    hist = B.plane_counts(S)
    t_in = (q + 1) * m - q
    t_out = (q + 1) * m
    plane4 = sum(v * C(k, 4) for k, v in hist.items())
    nj = B.nj(S)
    K4, K3n, J = B.K4(S)
    # 4-subsets of S lying on a projective line: non-isotropic part K4 plus the isotropic part
    # (non-zero only when m >= 4 -- for m <= 3 PROOF6's formula is recovered exactly)
    L4_iso = sum(C(len(S.intersection(L)), 4) for L in B.iso_lines)
    L4_all = K4 + L4_iso
    n0 = nj.get(0, 0)
    n1 = nj.get(1, 0)
    n2 = nj.get(2, 0)
    D_formula = C(N, 4) + q * L4_all - plane4
    res = {
        "N": N,
        "plane_hist": {str(k): v for k, v in hist.items()},
        "t_in_expected": t_in,
        "t_out_expected": t_out,
        "plane_2valued_ok": set(hist) <= {t_in, t_out} and hist.get(t_in, 0) == N and hist.get(t_out, 0) == B.n - N,
        "sum_plane_C4": plane4,
        "nj": {str(k): v for k, v in nj.items()},
        "K4": K4,
        "K4_iso": L4_iso,
        "L4_all_lines": L4_all,
        "sum_nj_C3": K3n,
        "sum_j_nj": J,
        "D_formula": D_formula,
        "D_formula_variant_no_iso_term": C(N, 4) + q * K4 - plane4,
        "n0": n0,
        "n1": n1,
        "K4_closed_form": (P2_here(N, q, m) - 3 * (q * q * (q * q + 1)) + 6 * n0 + n1) if m == 3 else None,
        "n_in": None,
        "n_in_pred": None,
    }
    # ghost parametrisation: with n_j = n_{2m-j}, the two moment equations give
    #   n_{m-1} = A - B n_0 - C n_1 ;  K4 = K4_min + 6 n_0 + n_1   (checked per (q,m) below)
    # here we only verify the general linear relation K4 = K4min + 6 n0 + n1 numerically.
    nin, detail = B.n_in(S)
    res["n_in"] = nin
    GPT = C(N, 3) - (sum(C(len(S.intersection(L)), 3) for L in B.iso_lines)
                     + sum(C(len(S.intersection(L)), 3) for L in B.noniso_lines))
    res["GPT"] = GPT
    res["fourD_decomposition"] = (N - (q + 1) * m) * GPT + q * nin
    res["fourD_equals_4D"] = (4 * D_formula == res["fourD_decomposition"])
    if do_D:
        Dd = B.D_direct(S)
        res["D_direct"] = Dd
        res["D_relation_ok"] = (Dd == D_formula)
    return res


def ghost_scan(q, m):
    """Full integer solution set of the symmetric moment system, and the K4 range.

    n_j = n_{2m-j}; unknown lower half n_0..n_{m-1} plus n_m.
      sum_j n_j = NL   ->  2*sum_{j<m} n_j + n_m = NL
      sum_j C(j,2) n_j = P2 ->  sum_{j<m}(C(j,2)+C(2m-j,2)) n_j + C(m,2) n_m = P2
    Two equations, m+1 unknowns -> (m-1)-dimensional solution set.  Solved here by
    iterating over n_0..n_{m-2} and closing the last unknown n_{m-1} in closed form.
    """
    N = m * (q * q + 1)
    NL = q * q * (q * q + 1)
    P2 = C(N, 2) - (q + 1) * (q * q + 1) * C(m, 2)
    base = P2 - 3 * NL          # K_4 = base + 6 n_0 + n_1   (m = 3)
    sols = []
    K4s = set()
    if m == 3:
        for n0 in range(0, base // 9 + 1):
            r = base - 9 * n0
            for n1 in range(0, r // 4 + 1):
                n2 = r - 4 * n1
                n3 = NL - 2 * (n0 + n1 + n2)
                if n3 < 0:
                    continue
                nj = {0: n0, 1: n1, 2: n2, 3: n3, 4: n2, 5: n1, 6: n0}
                k4 = sum(C(j, 4) * v for j, v in nj.items())
                assert k4 == base + 6 * n0 + n1
                K4s.add(k4)
                if len(sols) < 12:
                    sols.append({"nj": {str(k): v for k, v in sorted(nj.items()) if v}, "K4": k4})
    elif m == 2:
        for n0 in range(0, NL + 1):
            n1 = NL - 2 * n0 - (NL - 2 * n0)  # placeholder, solved below
            # 2n0 + 2n1 + n2 = NL ; 6n0 + 3n1 + n2 = P2  =>  4n0 + n1 = P2 - NL
            n1 = P2 - NL - 4 * n0
            if n1 < 0:
                continue
            n2 = NL - 2 * n0 - 2 * n1
            if n2 < 0:
                continue
            nj = {0: n0, 1: n1, 2: n2, 3: n1, 4: n0}
            k4 = sum(C(j, 4) * v for j, v in nj.items())
            assert k4 == n0
            K4s.add(k4)
            if len(sols) < 12:
                sols.append({"nj": {str(k): v for k, v in sorted(nj.items()) if v}, "K4": k4})
    return {"q": q, "m": m, "N": N, "NL": NL, "P2": P2, "base": base,
            "count": len(K4s), "K4_min": min(K4s) if K4s else None,
            "K4_max": max(K4s) if K4s else None,
            "K4_first": sorted(K4s)[:8], "K4_last": sorted(K4s)[-8:],
            "solutions": sols}


def spectral_lp(q=7, m=3):
    """LP over eigenvalue multiplicities of a hypothetical 3-ovoid of W(3,7)."""
    from scipy.optimize import linprog
    N = m * (q * q + 1)
    d = (q + 1) * (m - 1)
    nlines = (q + 1) * (q * q + 1)
    tri = nlines * C(m, 3)
    deg = d
    nrest = N - 1
    s1 = -deg
    s2 = 2 * (deg * N // 2) - deg * deg
    s3 = 6 * tri - deg ** 3
    # 4th moment window from the 4-cycle count
    adj = N * deg // 2
    nonadj = N * (N - 1) // 2 - adj
    # sum over unordered non-adjacent pairs of mu  (= N*C(deg,2) - #adjacent pairs)
    mu_sum = N * C(deg, 2) - adj
    c4_min = 0
    lo = mu_sum // nonadj
    cnt_hi = mu_sum - lo * nonadj
    c4_min = (nonadj - cnt_hi) * C(lo, 2) + cnt_hi * C(lo + 1, 2)
    mu_max = q + 1  # |Q(x,y)| = q+1 for non-collinear x,y in W(3,q)
    c4_max = (mu_sum // mu_max) * C(mu_max, 2) + C(mu_sum % mu_max, 2)
    tr4_lo = N * deg * deg + 2 * (N * C(deg, 2) + 2 * c4_min)
    tr4_hi = N * deg * deg + 2 * (N * C(deg, 2) + 2 * c4_max)
    lam4_lo = tr4_lo - deg ** 4
    lam4_hi = tr4_hi - deg ** 4
    grid = np.arange(-(q + 1), 6 + 0.125, 0.125)
    cols = [np.ones_like(grid), grid, grid ** 2, grid ** 3]
    Aeq = np.array(cols)
    beq = np.array([nrest, s1, s2, s3], dtype=float)
    obj4 = grid ** 4
    r_lo = linprog(obj4, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(grid), method="highs")
    r_hi = linprog(-obj4, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(grid), method="highs")
    out = {
        "N": N, "degree": deg, "triangles": tri,
        "nrest": nrest, "sum1": s1, "sum2": s2, "sum3": s3,
        "nonadjacent_pairs": nonadj, "mu_sum": mu_sum,
        "c4_min": c4_min, "c4_max": c4_max,
        "tr4_window": [tr4_lo, tr4_hi], "lam4_window": [lam4_lo, lam4_hi],
        "lp_feasible": bool(r_lo.status == 0 and r_hi.status == 0),
        "lam4_min": None, "lam4_max": None, "witness_min": None, "witness_max": None,
    }
    if r_lo.status == 0:
        out["lam4_min"] = float(r_lo.fun)
        out["witness_min"] = {round(float(g), 6): round(float(x), 6) for g, x in zip(grid, r_lo.x) if x > 1e-9}
    if r_hi.status == 0:
        out["lam4_max"] = float(-r_hi.fun)
        out["witness_max"] = {round(float(g), 6): round(float(x), 6) for g, x in zip(grid, r_hi.x) if x > 1e-9}
    out["window_intersects"] = bool(out["lam4_min"] is not None and out["lam4_max"] is not None
                                    and out["lam4_min"] <= lam4_hi and out["lam4_max"] >= lam4_lo)
    return out


# ---------------------------------------------------------------------- witnesses
def load_witnesses(base):
    out = []
    p = base + "independent_ladder37/witnesses.json"
    d = json.load(open(p, encoding="utf-8"))
    for k, v in d["witnesses"].items():
        if v.get("is_2ovoid"):
            out.append(("q7_m2_" + k, 7, 2, v["points"]))
    p = base + "independent_m4_construct/four_ovoids.json"
    d = json.load(open(p, encoding="utf-8"))
    for k, v in d["ovoids"].items():
        out.append(("q7_m4_" + k, 7, 4, v["points"]))
    p = base + "independent_theory4/m3_q5.json"
    d = json.load(open(p, encoding="utf-8"))
    out.append(("q5_m3", 5, 3, [i for i, x in enumerate(d) if x == 1]))
    return out


def main():
    base = "../"
    rep = {"boards": {}, "witnesses": {}, "ghost_scan": {}, "lp": {}, "ambient": {}}
    boards = {}
    for q in (3, 5, 7):
        B = Board(q)
        boards[q] = B
        rep["boards"][str(q)] = B.sanity()
        a = ambient_spectrum(B)
        rep["ambient"][str(q)] = {"groups": a["groups"], "degree": a["degree"]}
        print(f"q={q} board ok={rep['boards'][str(q)]['ok']} ambient groups={a['groups']}", flush=True)

    ws = load_witnesses(base)
    for name, q, m, pts in ws:
        B = boards[q]
        S = set(pts)
        hist = B.line_hist(S)
        ok = (hist == {m: B.niso})
        print(f"[{name}] |S|={len(S)} line_hist={hist} is_{m}ovoid={ok}", flush=True)
        if not ok:
            rep["witnesses"][name] = {"size": len(S), "line_hist": {str(k): v for k, v in hist.items()},
                                      "is_movoid": False}
            continue
        ind = induced(B, S, want_pairs=(len(S) <= 120))
        p2 = part2(B, S, m, do_D=(len(S) <= 120))
        rep["witnesses"][name] = {"q": q, "m": m, "induced": ind, "part2": p2}
        print("   induced:", {k: ind[k] for k in ("N", "degrees", "edges", "triangles_by_line",
                                                  "four_cliques", "lambda_min", "interlace_ambient_ok",
                                                  "lambda_ge_minus_qp1", "all_but_top_le_ambient_second",
                                                  "incidence_factorisation_A_plus_qp1I_eq_BBT",
                                                  "block_graph_dual_spectrum_ok",
                                                  "mult_minus_3_in_block_graph", "mult_minus_qp1_in_G")}, flush=True)
        print("   part2:", {k: p2.get(k) for k in ("N", "plane_hist", "sum_plane_C4", "K4", "D_formula",
                                                 "D_direct", "D_relation_ok", "n_in", "GPT",
                                                 "fourD_decomposition", "fourD_equals_4D")}, flush=True)

    for (q, m) in ((7, 3), (5, 3), (7, 2)):
        g = ghost_scan(q, m)
        smp = g.pop("solutions")
        rep["ghost_scan"][f"{q}_{m}"] = g
        rep["ghost_scan"][f"{q}_{m}_sample"] = smp[:12]
        # verify the closed form K4 = base + 6 n_0 + n_1 for every solution
        k4base = g["base"]
        bad = [s for s in smp if s["K4"] != k4base + 6 * s["nj"].get("0", 0) + s["nj"].get("1", 0)]
        g["K4_closed_form_ok"] = (len(bad) == 0)
        print("ghost_scan", q, m, {k: g[k] for k in ("N", "NL", "P2", "base", "count", "K4_min", "K4_max")},
              "closed_form_ok=", g["K4_closed_form_ok"], flush=True)

    lp = spectral_lp(7, 3)
    rep["lp"] = lp
    print("LP:", {k: lp[k] for k in ("lp_feasible", "lam4_min", "lam4_max", "window_intersects",
                                     "lam4_window", "c4_min", "c4_max", "mu_sum", "tr4_window")}, flush=True)
    print("   witness_min:", lp["witness_min"], flush=True)

    with open("arrangement.json", "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1)
    print("wrote arrangement.json")


if __name__ == "__main__":
    main()
