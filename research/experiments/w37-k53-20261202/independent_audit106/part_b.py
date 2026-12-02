"""Audit part B: fresh m-ovoids of W(3,7) by local search, then Thm H,I,J,K,L,M,N + claim 5."""
import json, itertools, sys
import numpy as np
from audit_core import W3q, partial_spread

q = 7
rng = np.random.default_rng(20261202)


def build_noniso(w):
    """all non-totally-isotropic projective lines through pairs of non-perpendicular points"""
    if w.noniso_lines is not None:
        return w.noniso_lines
    seen = {}
    for i in range(w.n):
        for j in range(i + 1, w.n):
            if w.B[i, j] % q == 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    v = (a * w.X[i] + b * w.X[j]) % q
                    first = next(c for c in v if c != 0)
                    inv = pow(int(first), q - 2, q)
                    span.add(w.pidx[tuple(int(c) * inv % q for c in v)])
            key = frozenset(span)
            if key not in seen:
                seen[key] = None
    w.noniso_lines = [sorted(s) for s in seen]
    return w.noniso_lines


def m_ovoid_local_search(w, m, restarts=40, iters=200000, seed=0):
    """find T with |T|=m*(q^2+1) and |T cap L| = m for every isotropic line."""
    rng = np.random.default_rng(seed)
    n = w.n
    target_size = m * (q * q + 1)
    inc = w.inc                       # (nlines, n)
    best = None
    for rs in range(restarts):
        T = np.zeros(n, dtype=np.int64)
        T[rng.choice(n, size=target_size, replace=False)] = 1
        cnt = inc @ T
        cost = int(np.sum((cnt - m) ** 2))
        for it in range(iters):
            if cost == 0:
                return sorted(np.nonzero(T)[0].tolist()), cost
            # pick a point to remove from T and one to add
            ins = np.nonzero(T)[0]
            outs = np.nonzero(1 - T)[0]
            a = ins[rng.integers(len(ins))]
            b = outs[rng.integers(len(outs))]
            la = w.lines_at[a]
            lb = w.lines_at[b]
            old = (cnt[la] - m) ** 2 + (cnt[lb] - m) ** 2
            new = []
            # lines through a lose one; lines through b gain one; overlap handled
            tmp = {}
            for k in la:
                tmp[k] = tmp.get(k, 0) - 1
            for k in lb:
                tmp[k] = tmp.get(k, 0) + 1
            newcost = 0
            for k, d in tmp.items():
                newcost += (cnt[k] + d - m) ** 2
            # old cost of exactly the affected lines (tmp covers them)
            oldcost = 0
            for k in tmp:
                oldcost += (cnt[k] - m) ** 2
            delta = newcost - oldcost
            temp = max(0.02, 2.0 * (1 - it / iters))
            if delta <= 0 or rng.random() < np.exp(-delta / temp):
                T[a] = 0
                T[b] = 1
                for k, d in tmp.items():
                    cnt[k] += d
                cost += delta
        if best is None or cost < best[1]:
            best = (sorted(np.nonzero(T)[0].tolist()), cost)
    return best


def analyse(w, S, m, label):
    """Thm H, I, J, K, L, M, N on the m-ovoid S."""
    S = np.array(sorted(S), dtype=np.int64)
    n = w.n
    N = len(S)
    qq = q
    res = {"label": label, "m": m, "N": N}
    # m-ovoid property
    tr = w.trace(S)
    hist = {}
    for v in tr:
        hist[int(v)] = hist.get(int(v), 0) + 1
    res["line_trace_histogram"] = hist
    res["is_m_ovoid"] = bool(np.all(tr == m))
    if not res["is_m_ovoid"]:
        return res
    # ---- adjacency of induced subgraph
    A = w.A[np.ix_(S, S)]
    deg = A.sum(axis=1)
    res["H"] = {}
    res["H"]["regular_degree"] = sorted(set(deg.tolist()))
    res["H"]["expected_degree"] = (qq + 1) * (m - 1)
    # neighbourhood structure (q+1)K_{m-1}
    nbr_ok = True
    tri_per_edge = set()
    four_cliques = 0
    three_cliques = 0
    for a in range(N):
        nb = np.nonzero(A[a])[0]
        sub = A[np.ix_(nb, nb)]
        # components of the neighbourhood graph must be (q+1) cliques K_{m-1}
        dd = sorted(set(sub.sum(axis=1).tolist()))
        if dd and dd != [m - 2]:
            nbr_ok = False
        if len(nb) != (qq + 1) * (m - 1):
            nbr_ok = False
    res["H"]["neighbourhood_is_(q+1)K_(m-1)"] = nbr_ok
    edges = int(A.sum() // 2)
    res["H"]["edges"] = edges
    # triangles: count via A^3/6
    A2 = A @ A
    tri = int(np.trace(A @ A2) // 6)
    res["H"]["triangles"] = tri
    res["H"]["expected_triangles_400*C(m,3)"] = 400 * (m * (m - 1) * (m - 2) // 6)
    # 4-cliques: trace(A^4)-ish; use count of K4 via A^3
    K4g = int(np.trace(A @ A @ A @ A) // 24)  # closed 4-walks not K4! placeholder replaced below
    # exact K4 count: sum over edges of common-neighbour pairs w/ edges
    k4 = 0
    for a in range(N):
        nb = np.nonzero(A[a])[0]
        if len(nb) < 3:
            continue
        sub = A[np.ix_(nb, nb)]
        k4 += int(np.trace(sub @ sub @ sub) // 6)   # triangles in neighbourhood
    res["H"]["K4_cliques"] = k4
    res["H"]["expected_K4_400*C(m,4)"] = 400 * (m * (m - 1) * (m - 2) * (m - 3) // 24)
    # edges per triangle
    res["H"]["edges_in_exactly_1_triangle"] = bool(
        np.all((A2 * A)[np.nonzero(A)] == (m - 2)))
    # ---- Thm I
    res["I"] = {}
    trs = w.trace(S)
    blocks = [k for k in range(w.nlines) if trs[k] >= 2]
    B = w.inc[blocks][:, S].astype(np.int64)
    BB = B @ B.T
    res["I"]["rank_B"] = int(np.linalg.matrix_rank(B.astype(float)))
    res["I"]["A_plus_q1I_eq_BBT"] = bool(np.array_equal(BB, A + (qq + 1) * np.eye(N, dtype=np.int64)))
    evS = np.linalg.eigvalsh(A.astype(float))
    res["I"]["lambda_min"] = round(float(evS[0]), 9)
    res["I"]["lambda_min_ge_-(q+1)"] = bool(evS[0] >= -(qq + 1) - 1e-9)
    res["I"]["mult_lambda_minus_q+1"] = int(np.sum(np.abs(evS + qq + 1) < 1e-7))
    C = B.T @ B - m * np.eye(len(blocks), dtype=np.int64)
    res["I"]["blockgraph_vertices"] = len(blocks)
    res["I"]["blockgraph_degree"] = sorted(set(C.sum(axis=1).tolist()))
    evC = np.linalg.eigvalsh(C.astype(float))
    vals, cnts = np.unique(np.round(evC, 6), return_counts=True)
    res["I"]["blockgraph_spectrum"] = {float(v): int(c) for v, c in zip(vals, cnts)}
    res["I"]["mult(-m)"] = int(np.sum(np.abs(evC + m) < 1e-7))
    res["I"]["pred_400_-_rankB"] = 400 - res["I"]["rank_B"]
    res["I"]["mult(-m)_eq_400-rankB"] = res["I"]["mult(-m)"] == res["I"]["pred_400_-_rankB"]
    # dual spectrum check
    pred = []
    for x in evS:
        if abs(x + qq + 1) < 1e-7:
            continue
        pred.append(x + (qq + 1) - m)
    pred += [-m] * (400 - res["I"]["rank_B"])
    ok_dual = (len(pred) == len(evC)) and bool(np.allclose(sorted(np.round(pred, 6)), np.round(evC, 6)))
    res["I"]["dual_spectrum_formula_ok"] = ok_dual
    # ---- Thm J
    res["J"] = {}
    res["J"]["lambda1"] = round(float(evS[-1]), 9)
    res["J"]["lambda1_eq_d"] = abs(evS[-1] - (qq + 1) * (m - 1)) < 1e-7
    res["J"]["all_but_top_in_[-8,6]"] = bool(evS[-2] <= 6 + 1e-9 and evS[0] >= -8 - 1e-9)
    res["J"]["ambient"] = {56: 1, 6: 224, -8: 175}
    # ---- Thm K
    d = (qq + 1) * (m - 1)
    res["K"] = {}
    res["K"]["sum"] = round(float(np.sum(evS[1:])), 6)
    res["K"]["sum_expected_-d"] = -d
    res["K"]["sum2"] = round(float(np.sum(evS[1:] ** 2)), 6)
    res["K"]["sum2_expected_2e-d^2"] = 2 * edges - d * d
    res["K"]["sum3"] = round(float(np.sum(evS[1:] ** 3)), 6)
    res["K"]["sum3_expected_6t-d^3"] = 6 * tri - d ** 3
    # tr A^4 = sum_{i,j} c_ij^2, c = A^2
    c = A2
    trA4 = int(np.sum(c * c))
    # C4 = sum_{x<y nonadj} C(c_xy,2)
    mask = np.ones((N, N), dtype=bool)
    np.fill_diagonal(mask, False)
    nonadj = mask & (A == 0)
    C4 = int(np.sum((c[nonadj] * (c[nonadj] - 1)) // 2))
    res["K"]["trA4"] = trA4
    res["K"]["C4"] = C4
    res["K"]["trA4_formula"] = N * d * d + 2 * (int(np.sum(c[nonadj][c[nonadj] >= 0]) * 0) + 0)  # placeholder
    sum_xy = int(np.sum(np.triu(c, 1)))
    res["K"]["sum_c_xy_upper"] = sum_xy
    res["K"]["sum_c_xy_expected_N*C(d,2)"] = N * d * (d - 1) // 2
    res["K"]["trA4_reconstructed"] = N * d * d + 2 * sum_xy + 4 * C4
    res["K"]["sum4_from_eigs"] = round(float(np.sum(evS[1:] ** 4)), 6)
    res["K"]["trA4_minus_d4"] = trA4 - d ** 4
    # ---- Thm L: plane 2-valuedness
    pc = w.perp_counts(S)   # |perp(p) cap S| for all p (poles)
    res["L"] = {}
    histp = {}
    for p in range(w.n):
        histp[int(pc[p])] = histp.get(int(pc[p]), 0) + 1
    res["L"]["pole_trace_histogram"] = histp
    res["L"]["t_in_expected"] = 1 + (qq + 1) * (m - 1)
    res["L"]["t_out_expected"] = (qq + 1) * m
    Sset = set(S.tolist())
    sumC4 = 0
    for p in range(w.n):
        t = int(pc[p])
        sumC4 += t * (t - 1) * (t - 2) * (t - 3) // 24
    res["L"]["sum_planes_C(t,4)"] = sumC4
    res["L"]["n_poles_in_S"] = N
    # ---- Thm M / n_j over non-isotropic lines
    nis = build_noniso(w)
    res["M"] = {}
    res["M"]["noniso_line_count"] = len(nis)
    nj = {}
    for L in nis:
        j = len(Sset.intersection(L))
        nj[j] = nj.get(j, 0) + 1
    res["M"]["n_j"] = {int(k): int(v) for k, v in sorted(nj.items())}
    res["M"]["sum_n_j"] = sum(nj.values())
    P2 = sum((j * (j - 1) // 2) * v for j, v in nj.items())
    res["M"]["P2"] = P2
    res["M"]["P2_expected_C(N,2)-edges"] = N * (N - 1) // 2 - edges
    K4_lines = sum((j * (j - 1) * (j - 2) * (j - 3) // 24) * v for j, v in nj.items())
    res["M"]["K4_noniso_line_subsets"] = K4_lines
    L4_iso = 400 * (m * (m - 1) * (m - 2) * (m - 3) // 24)
    res["M"]["L4_iso_line_subsets"] = L4_iso
    # symmetry n_j = n_{2m-j}
    res["M"]["symmetry_ok"] = all(nj.get(j, 0) == nj.get(2 * m - j, 0) for j in range(0, 2 * m + 1))
    # ---- Thm N: 4D = (N-t_in) n_in + (N-t_out)(GPT-n_in); D counted by triples
    Col = sum((j * (j - 1) * (j - 2) // 6) * v for j, v in nj.items()) + 400 * (m * (m - 1) * (m - 2) // 6)
    res["N"] = {}
    res["N"]["Col"] = Col
    res["N"]["GPT"] = N * (N - 1) * (N - 2) // 6 - Col
    # count independent triples whose pole lies in S  (vectorised minors)
    triples = np.array(list(itertools.combinations(range(N), 3)), dtype=np.int64)
    Xp = w.X[S]                                   # (N,4)
    M3 = Xp[triples]                              # (T,3,4)
    # 3x3 minors -> null vector of the 3x4 matrix, then multiply by J to pass to the symplectic perp
    minors = np.zeros((len(triples), 4), dtype=np.int64)
    for drop in range(4):
        cols = [c for c in range(4) if c != drop]
        m3 = M3[:, :, cols]
        det = (m3[:, 0, 0] * (m3[:, 1, 1] * m3[:, 2, 2] - m3[:, 1, 2] * m3[:, 2, 1])
               - m3[:, 0, 1] * (m3[:, 1, 0] * m3[:, 2, 2] - m3[:, 1, 2] * m3[:, 2, 0])
               + m3[:, 0, 2] * (m3[:, 1, 0] * m3[:, 2, 1] - m3[:, 1, 1] * m3[:, 2, 0]))
        minors[:, drop] = det * ((-1) ** drop)
    minors %= q
    rank2 = np.all(minors == 0, axis=1)          # projectively dependent => collinear triple
    res["N"]["collinear_triples_counted"] = int(np.sum(rank2))
    res["N"]["Col_from_traces"] = Col
    res["N"]["collinear_ok"] = int(np.sum(rank2)) == Col
    # pole p with B(p,x)=0 for the triple:  B(p,x) = (J4^T p).x  => p = J4 @ minors (up to scalar)
    from audit_core import J4
    pv = (J4 @ minors.T).T % q                   # (T,4)
    # normalise
    inv = None
    nz = np.argmax(pv != 0, axis=1)
    first = pv[np.arange(len(pv)), nz]
    invs = np.array([pow(int(f), q - 2, q) for f in first], dtype=np.int64)
    pv = (pv * invs[:, None]) % q
    idx = np.array([w.pidx[tuple(v)] for v in pv.tolist()], dtype=np.int64)
    good = ~rank2
    inS = np.isin(idx[good], S)
    n_in = int(np.sum(inS))
    GPT = int(np.sum(good))
    res["N"]["GPT_vectorised"] = GPT
    res["N"]["n_in"] = n_in
    t_in = 1 + (qq + 1) * (m - 1)
    t_out = (qq + 1) * m
    D = ((N - t_in) * n_in + (N - t_out) * (GPT - n_in)) // 4
    res["N"]["D_from_thmN"] = D
    res["N"]["4D_exact"] = (N - t_in) * n_in + (N - t_out) * (GPT - n_in)
    res["N"]["4D_divisible_by_4"] = res["N"]["4D_exact"] % 4 == 0
    # D from the closed form: C(N,4) + q*(K4+L4) - sum_planes C(t,4)
    CN4 = N * (N - 1) * (N - 2) * (N - 3) // 24
    res["claim5"] = {}
    res["claim5"]["C(N,4)"] = CN4
    res["claim5"]["D_from_thmN"] = D
    res["claim5"]["pred_with_L4incl_iso"] = CN4 + q * (K4_lines + L4_iso) - sumC4
    res["claim5"]["pred_without_iso400"] = CN4 + q * K4_lines - sumC4
    res["claim5"]["match_with_iso"] = (CN4 + q * (K4_lines + L4_iso) - sumC4) == D
    res["claim5"]["match_without_iso"] = (CN4 + q * K4_lines - sumC4) == D
    res["claim5"]["gap"] = (CN4 + q * (K4_lines + L4_iso) - sumC4) - (CN4 + q * K4_lines - sumC4)
    res["D"] = D
    return res


def main():
    w = W3q(q)
    out = {}
    # --- fresh 2-ovoid and 4-ovoid
    T2, c2 = m_ovoid_local_search(w, 2, restarts=25, iters=60000, seed=3)
    out["search_2"] = {"cost": c2, "size": len(T2) if T2 else None}
    T4, c4 = m_ovoid_local_search(w, 4, restarts=25, iters=60000, seed=5)
    out["search_4"] = {"cost": c4, "size": len(T4) if T4 else None}
    results = []
    if c2 == 0:
        results.append(analyse(w, T2, 2, "fresh 2-ovoid"))
    if c4 == 0:
        results.append(analyse(w, T4, 4, "fresh 4-ovoid"))
    out["witnesses"] = results
    with open("part_b.json", "w") as f:
        json.dump(out, f, indent=1)
    for r in results:
        print("=== ", r["label"], "N=", r["N"], "is_movoid", r["is_m_ovoid"])
        print("  H degree", r["H"]["regular_degree"], "nbhd ok", r["H"]["neighbourhood_is_(q+1)K_(m-1)"],
              "edges", r["H"]["edges"], "tri", r["H"]["triangles"], "K4", r["H"]["K4_cliques"],
              "edge1tri", r["H"]["edges_in_exactly_1_triangle"])
        print("  I rankB", r["I"]["rank_B"], "BBT", r["I"]["A_plus_q1I_eq_BBT"], "lmin", r["I"]["lambda_min"],
              "mult(-m)", r["I"]["mult(-m)"], "pred", r["I"]["pred_400_-_rankB"], "dual", r["I"]["dual_spectrum_formula_ok"],
              "Cdeg", r["I"]["blockgraph_degree"])
        print("  J", r["J"])
        print("  K", {k: r["K"][k] for k in ("sum", "sum_expected_-d", "sum2", "sum2_expected_2e-d^2",
                                            "sum3", "sum3_expected_6t-d^3", "trA4", "C4", "trA4_reconstructed",
                                            "sum4_from_eigs")})
        print("  L", r["L"]["pole_trace_histogram"], r["L"]["sum_planes_C(t,4)"])
        print("  M n_j", r["M"]["n_j"], "P2", r["M"]["P2"], "K4", r["M"]["K4_noniso_line_subsets"],
              "L4", r["M"]["L4_iso_line_subsets"], "sym", r["M"]["symmetry_ok"])
        print("  N GPT", r["N"]["GPT"], "n_in", r["N"]["n_in"], "D", r["N"]["D_from_thmN"])
        print("  claim5", r["claim5"])


if __name__ == "__main__":
    main()
