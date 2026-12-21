"""Audit part E: full theorem analysis on the known 2-ovoid and 4-ovoids of W(3,7)."""
import json, itertools, sys
import numpy as np
from audit_core2 import W3q, J4

q = 7
w = W3q(q)


def analyse(S, m, label):
    S = np.array(sorted(set(S)), dtype=np.int64)
    N = len(S)
    res = {"label": label, "m": m, "N": N}
    tr = w.trace(S)
    hist = {}
    for v in tr:
        hist[int(v)] = hist.get(int(v), 0) + 1
    res["line_trace_histogram"] = hist
    res["is_m_ovoid"] = bool(np.all(tr == m))
    if not res["is_m_ovoid"]:
        return res
    A = w.A[np.ix_(S, S)]
    d = (q + 1) * (m - 1)
    res["H"] = {}
    deg = A.sum(1)
    res["H"]["degree_set"] = sorted(set(deg.tolist()))
    res["H"]["expected_degree"] = d
    nbr_ok = True
    for a in range(N):
        nb = np.nonzero(A[a])[0]
        if len(nb) != d:
            nbr_ok = False
            break
        sub = A[np.ix_(nb, nb)]
        dd = set(sub.sum(1).tolist())
        if d and dd != {m - 2}:
            nbr_ok = False
    res["H"]["neighbourhood_(q+1)K_(m-1)"] = nbr_ok
    res["H"]["edges"] = int(A.sum() // 2)
    A2 = A @ A
    tri = int(np.trace(A2 @ A) // 6)
    res["H"]["triangles"] = tri
    res["H"]["expected_triangles"] = 400 * (m * (m - 1) * (m - 2) // 6)
    k4 = 0
    for a in range(N):
        nb = np.nonzero(A[a])[0]
        if len(nb) < 3:
            continue
        sub = A[np.ix_(nb, nb)]
        k4 += int(np.trace(sub @ sub @ sub) // 6)
    res["H"]["K4_cliques"] = k4 // 4
    res["H"]["expected_K4"] = 400 * (m * (m - 1) * (m - 2) * (m - 3) // 24)
    res["H"]["each_edge_in_(m-2)_triangles"] = bool(np.all((A2 * A)[np.nonzero(A)] == m - 2))
    # ---- I
    res["I"] = {}
    blocks = [k for k in range(w.nlines) if tr[k] >= 2]
    B = w.inc[blocks][:, S].astype(np.int64)
    res["I"]["n_blocks"] = len(blocks)
    res["I"]["A_plus_(q+1)I_eq_BBT"] = bool(np.array_equal(B.T @ B, A + (q + 1) * np.eye(N, dtype=np.int64)))
    res["I"]["rank_B"] = int(np.linalg.matrix_rank(B.astype(float)))
    evS = np.linalg.eigvalsh(A.astype(float))
    res["I"]["lambda_min"] = round(float(evS[0]), 9)
    res["I"]["mult_(-8)"] = int(np.sum(np.abs(evS + 8) < 1e-7))
    C = B @ B.T - m * np.eye(len(blocks), dtype=np.int64)
    res["I"]["C_degree_set"] = sorted(set(C.sum(1).tolist()))
    evC = np.linalg.eigvalsh(C.astype(float))
    vals, cnts = np.unique(np.round(evC, 6), return_counts=True)
    res["I"]["C_least"] = float(vals[0])
    res["I"]["mult_(-m)"] = int(np.sum(np.abs(evC + m) < 1e-7))
    res["I"]["pred_400-rankB"] = 400 - res["I"]["rank_B"]
    pred = [x + (q + 1) - m for x in evS if abs(x + 8) > 1e-7] + [-m] * (400 - res["I"]["rank_B"])
    res["I"]["dual_spectrum_ok"] = bool(len(pred) == len(evC) and np.allclose(sorted(pred), evC))
    # ---- J
    res["J"] = {"lambda1": round(float(evS[-1]), 9), "expected_d": d,
                "lambda1_eq_d": abs(evS[-1] - d) < 1e-7,
                "rest_in_[-8,6]": bool(evS[-2] <= 6 + 1e-9 and evS[0] >= -8 - 1e-9)}
    # ---- K
    e = int(A.sum() // 2)
    evn = evS[:-1]  # exclude the TOP eigenvalue d (regular graph)
    res["K"] = {"sum": round(float(np.sum(evn)), 6), "exp_-d": -d,
                "sum2": round(float(np.sum(evn ** 2)), 6), "exp_2e-d2": 2 * e - d * d,
                "sum3": round(float(np.sum(evn ** 3)), 6), "exp_6t-d3": 6 * tri - d ** 3}
    trA4 = int(np.sum(A2 * A2))
    mask = np.ones((N, N), dtype=bool)
    np.fill_diagonal(mask, False)
    nonadj = mask & (A == 0)
    cn = A2[nonadj]
    C4 = int(np.sum(cn * (cn - 1) // 2))
    sumc = int(np.sum(np.triu(A2, 1)))
    res["K"]["trA4"] = trA4
    res["K"]["C4"] = C4 // 2
    res["K"]["sum_xy_c"] = sumc
    res["K"]["exp_N*C(d,2)"] = N * (d * (d - 1) // 2)
    res["K"]["trA4_formula"] = N * d * d + 2 * sumc + 4 * C4
    res["K"]["sum4"] = round(float(np.sum(evn ** 4)), 6)
    res["K"]["trA4_minus_d4"] = trA4 - d ** 4
    res["K"]["max_c_nonadj"] = int(cn.max()) if len(cn) else None
    # ---- L
    pc = w.perp_counts(S)
    histp = {}
    for p in range(w.n):
        histp[int(pc[p])] = histp.get(int(pc[p]), 0) + 1
    res["L"] = {"pole_hist": histp, "t_in_expected": 1 + (q + 1) * (m - 1),
                "t_out_expected": (q + 1) * m,
                "sum_C(t,4)": int(sum(t * (t - 1) * (t - 2) * (t - 3) // 24 for t in pc.tolist()))}
    # ---- M
    nj = {}
    for L in w.noniso_lines:
        j = len(set(L) & set(S.tolist()))
        nj[j] = nj.get(j, 0) + 1
    res["M"] = {"n_j": {int(k): int(v) for k, v in sorted(nj.items())},
                "sum": sum(nj.values()),
                "P2": sum(j * (j - 1) // 2 * v for j, v in nj.items()),
                "P2_expected": N * (N - 1) // 2 - e,
                "K4_noniso": sum(j * (j - 1) * (j - 2) * (j - 3) // 24 * v for j, v in nj.items()),
                "L4_iso": 400 * (m * (m - 1) * (m - 2) * (m - 3) // 24),
                "symmetry": all(nj.get(j, 0) == nj.get(2 * m - j, 0) for j in range(0, 2 * m + 2))}
    # ---- N
    Col = (sum(j * (j - 1) * (j - 2) // 6 * v for j, v in nj.items())
           + 400 * (m * (m - 1) * (m - 2) // 6))
    GPT = N * (N - 1) * (N - 2) // 6 - Col
    triples = np.array(list(itertools.combinations(range(N), 3)), dtype=np.int64)
    M3 = w.X[S][triples]
    minors = np.zeros((len(triples), 4), dtype=np.int64)
    for drop in range(4):
        cols = [c for c in range(4) if c != drop]
        a = M3[:, :, cols]
        det = (a[:, 0, 0] * (a[:, 1, 1] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 1])
               - a[:, 0, 1] * (a[:, 1, 0] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 0])
               + a[:, 0, 2] * (a[:, 1, 0] * a[:, 2, 1] - a[:, 1, 1] * a[:, 2, 0]))
        minors[:, drop] = (det * ((-1) ** drop)) % q
    collinear = np.all(minors == 0, axis=1)
    pv = (J4 @ minors.T).T % q
    good = ~collinear
    pv = pv[good]
    nz = np.argmax(pv != 0, axis=1)
    first = pv[np.arange(len(pv)), nz]
    invs = np.array([pow(int(f), q - 2, q) for f in first], dtype=np.int64)
    pv = (pv * invs[:, None]) % q
    idx = np.array([w.pidx[tuple(v)] for v in pv.tolist()], dtype=np.int64)
    n_in = int(np.sum(np.isin(idx, S)))
    t_in, t_out = 1 + (q + 1) * (m - 1), (q + 1) * m
    fourD = (N - t_in) * n_in + (N - t_out) * (int(good.sum()) - n_in)
    res["N"] = {"Col": Col, "Col_from_triples": int(collinear.sum()), "GPT": GPT,
                "GPT_triples": int(good.sum()), "n_in": n_in, "4D": fourD,
                "4D_div4": fourD % 4, "D": fourD // 4}
    CN4 = N * (N - 1) * (N - 2) * (N - 3) // 24
    withiso = CN4 + q * (res["M"]["K4_noniso"] + res["M"]["L4_iso"]) - res["L"]["sum_C(t,4)"]
    without = CN4 + q * res["M"]["K4_noniso"] - res["L"]["sum_C(t,4)"]
    res["claim5"] = {"C(N,4)": CN4, "D_thmN": fourD // 4, "D_with_L4": withiso, "D_without_L4": without,
                     "match_with": withiso == fourD // 4, "match_without": without == fourD // 4,
                     "gap": withiso - without, "L4_iso": res["M"]["L4_iso"],
                     "K4_noniso": res["M"]["K4_noniso"]}
    return res


def main():
    d = json.load(open("../independent_ladder37/witnesses.json"))
    m2 = d["witnesses"]["m2_run_csp"]["points"]
    d4 = json.load(open("../independent_m4_construct/four_ovoids.json"))
    out = {"witness_source": "independent_ladder37/witnesses.json (m2_run_csp), "
                             "independent_m4_construct/four_ovoids.json (P1..P4 pairs)",
           "model_isomorphism_note": "board built with the same canonical model "
                                     "(sorted canon of GF(7)^4, B=x0y1-x1y0+x2y3-x3y2), so labels coincide"}
    res = []
    r2 = analyse(m2, 2, "known 2-ovoid m2_run_csp")
    res.append(r2)
    # the four 2-ovoids P1..P4 of the partition
    four = d4["ovoids"]
    parts = {}
    for name, rec in four.items():
        parts.setdefault(name, rec)
    # P1..P4 not stored directly; recover from the 4-ovoids: P1+P2 and P3+P4 are disjoint etc.
    for name in ["P1+P2", "P3+P4"]:
        analyse(four[name]["points"], 4, "known 4-ovoid " + name)
    for name in ["P1+P2", "P1+P3", "P1+P4", "P2+P3", "P2+P4", "P3+P4"]:
        res.append(analyse(four[name]["points"], 4, "known 4-ovoid " + name))
    out["witnesses"] = res
    json.dump(out, open("part_e.json","w"), indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))
    for r in res:
        print("==", r["label"], "N", r["N"], "movoid", r["is_m_ovoid"], r["line_trace_histogram"])
        if not r["is_m_ovoid"]:
            continue
        print("  H", r["H"])
        print("  I", {k: r["I"][k] for k in ("A_plus_(q+1)I_eq_BBT", "rank_B", "lambda_min", "mult_(-8)",
                                             "C_degree_set", "C_least", "mult_(-m)", "pred_400-rankB",
                                             "dual_spectrum_ok")})
        print("  J", r["J"])
        print("  K", r["K"])
        print("  L", r["L"])
        print("  M", r["M"])
        print("  N", r["N"])
        print("  claim5", r["claim5"])


if __name__ == "__main__":
    main()
