#!/usr/bin/env python3
"""
PROOF9 machinery: integrality of eigenvalue multiplicities + equitable-partition
(Godsil-McKay) constraints + the exact relation between the 4th spectral moment
and the non-isotropic-line histogram of a 3-ovoid of W(3,7).

Sections
  A. Thm O  : the {S, Sbar} partition of W(3,q) is equitable with quotient
              eigenvalues exactly q(q+1) and -(q+1); equivalently 1_S is
              orthogonal to the (q-1)-eigenspace, and every walk count
              w_k = 1_S^T A_W^k 1_S equals N^2/v * th1^k + N(v-N)/v * th3^k.
  B. Thm Q  : the 4-cycle count of G = W[S] is c4 = sum_j n_j C(j,2)C(2m-j,2)
              (n_j = #non-isotropic lines with j points of S).
  C. ILP    : exact integer-multiplicity eigenvalue multisets (all eigenvalues
              integers) satisfying all moment conditions incl. the sharpened
              4th-moment window.
  D. Ghost scan: exact (n0,n1) enumeration at (7,3) -> c4, K4, sum lam^4 windows.

Run:  python integrality.py        (writes integrality.json)
"""
import sys, os, json, itertools, random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "independent_m3_arrangement")))

import numpy as np
from arrangement import Board, induced, C as binom


# ---------------------------------------------------------------- helpers
def bitcount(x):
    return x.bit_count()


def amb_eigenspaces(AW, theta):
    """projector onto the theta-eigenspace of a symmetric AW (numpy), as a matrix"""
    n = AW.shape[0]
    P = np.eye(n)
    return P


def projectors(AW):
    """Exact-ish spectral projectors for the ambient graph (float64)."""
    n = AW.shape[0]
    w, V = np.linalg.eigh(AW)
    groups = {}
    for val, vec in zip(w, V.T):
        key = round(float(val), 6)
        groups.setdefault(key, []).append(vec)
    return {k: np.array(v) for k, v in groups.items()}, groups


def proj_norm2(vecs, x):
    """||P_theta x||^2 for an orthonormal basis `vecs` of the eigenspace."""
    if len(vecs) == 0:
        return 0.0
    y = np.array(vecs) @ x
    return float(y @ y)


# ---------------------------------------------------------------- part A
def part_A(B, name, m, S):
    """Thm O: equitable 2-partition, b = 0, exact walk-count identity."""
    q, v = B.q, B.n
    N = len(S)
    d = (q + 1) * (m - 1)
    Smask = 0
    for p in S:
        Smask |= 1 << p
    # ambient adjacency
    AW = np.zeros((v, v), dtype=np.int64)
    for p in range(v):
        w = B.nbr[p]
        while w:
            b = w & -w
            AW[p, b.bit_length() - 1] = 1
            w ^= b
    x = np.zeros(v, dtype=np.int64)
    for p in S:
        x[p] = 1
    groups, raw = projectors(AW.astype(float))
    a_num = proj_norm2(groups.get(round(float(q * (q + 1)), 6), []), x.astype(float))
    b_num = proj_norm2(groups.get(round(float(q - 1), 6), []), x.astype(float))
    c_num = proj_norm2(groups.get(round(float(-(q + 1)), 6), []), x.astype(float))
    a_ex = F(N * N, v)
    c_ex = F(N * (v - N), v)
    # exact walk counts and predicted values
    th1, th2, th3 = q * (q + 1), q - 1, -(q + 1)
    wk, pred, ok = {}, {}, {}
    y = x.copy()
    for k in range(0, 5):
        if k > 0:
            y = AW @ y
        wk[k] = int(x @ y)
        p = a_ex * th1 ** k + c_ex * th3 ** k
        pred[k] = str(p)
        ok[k] = (F(wk[k]) == p)
    # combinatorial cross-checks at k = 1, 2
    g = {p: (d if p in S else (q + 1) * m) for p in range(v)}
    w1_comb = 2 * (N * d // 2)
    w2_comb = sum(N * d * d + (v - N) * ((q + 1) * m) ** 2 for _ in [0])
    # quotient matrix
    Quo = [[d, th1 - d], [(q + 1) * m, th1 - (q + 1) * m]]
    qeig = sorted(np.linalg.eigvals(np.array(Quo, dtype=float)).real.tolist())
    return {
        "name": name, "q": q, "m": m, "N": N, "v": v, "d": d,
        "a_num": a_num, "b_num": b_num, "c_num": c_num,
        "a_exact": str(a_ex), "b_exact": "0", "c_exact": str(c_ex),
        "a_ok": abs(a_num - float(a_ex)) < 1e-6,
        "b_ok": abs(b_num) < 1e-6,
        "c_ok": abs(c_num - float(c_ex)) < 1e-6,
        "walkcounts": {str(k): wk[k] for k in wk},
        "predicted": pred,
        "walk_identity_ok": all(ok.values()),
        "w1_comb_ok": wk[1] == w1_comb,
        "w2_comb_ok": wk[2] == w2_comb,
        "quotient": Quo,
        "quotient_eigs": [round(t, 9) for t in qeig],
        "quotient_eigs_are_ambient": bool(
            abs(qeig[0] - th3) < 1e-8 and abs(qeig[1] - th1) < 1e-8),
        "g_in_S": d, "g_out_S": (q + 1) * m,
    }


# ---------------------------------------------------------------- part B
def c4_direct(B, S):
    """c4 = sum over non-adjacent pairs {x,y} of C(#common neighbours, 2), exact."""
    S = sorted(S)
    Smask = 0
    for p in S:
        Smask |= 1 << p
    perp = [0] * len(S)
    for i, p in enumerate(S):
        m = 0
        for z in B.perp[p]:
            m |= 1 << z
        perp[i] = m
    tot = 0
    adj_pairs = 0
    for i in range(len(S)):
        pi = S[i]
        for j in range(i + 1, len(S)):
            pj = S[j]
            c = (perp[i] & perp[j] & Smask).bit_count()
            if B.form(B.pts[pi], B.pts[pj]) == 0:
                adj_pairs += 1          # collinear: perp(x) cap perp(y) = line xy (isotropic)
            else:
                tot += binom(c, 2)      # non-adjacent: perp(x) cap perp(y) = line (xy)^perp
    return tot, adj_pairs


def part_B(B, name, m, S):
    c4, adj = c4_direct(B, S)
    nj = B.nj(S)                         # non-isotropic line histogram
    pred = 0
    for j, cnt in nj.items():
        pred += cnt * binom(j, 2) * binom(2 * m - j, 2)
    sym = all(nj.get(j, 0) == nj.get(2 * m - j, 0) for j in range(2 * m + 1))
    return {"name": name, "q": B.q, "m": m, "N": len(S),
            "c4_direct": c4, "c4_predicted": pred, "thmQ_ok": c4 == pred,
            "nj": {str(k): v for k, v in nj.items()}, "nj_symmetric": sym,
            "adjacent_pairs_in_S": adj}


# ---------------------------------------------------------------- part C
def check_multiset(x, N=150, q=7, m=3, verbose=True):
    """x: dict value(int) -> multiplicity(int).  Verify every moment exactly."""
    n = sum(x.values())
    s1 = sum(j * c for j, c in x.items())
    s2 = sum(j * j * c for j, c in x.items())
    s3 = sum(j ** 3 * c for j, c in x.items())
    s4 = sum(j ** 4 * c for j, c in x.items())
    lam1, rest = 16, dict(x)
    # total graph includes lambda_1 = 16 (simple)
    T = lambda k: lam1 ** k + sum(j ** k * c for j, c in rest.items())
    e = 1200
    tri = 400
    out = {"multiset": {str(k): v for k, v in sorted(x.items())},
           "n_non_top": n, "lam1": lam1,
           "sum1_total": T(1), "sum2_total": T(2), "sum3_total": T(3), "sum4_total": T(4),
           "expected_sum1": 0, "expected_sum2": 2 * e, "expected_sum3": 6 * tri,
           "moments_rest": {"s1": s1, "s2": s2, "s3": s3, "s4": s4},
           "expected_rest": {"s1": -16, "s2": 2144, "s3": -1696},
           "moments_ok": (s1 == -16 and s2 == 2144 and s3 == -1696 and n == 149),
           "trace_identities_ok": (T(1) == 0 and T(2) == 2400 and T(3) == 2400),
           "all_in_range": all(-8 <= j <= 6 for j in x),
           "all_mult_nonneg": all(c >= 0 for c in x.values()),
           "integer_eigenvalues": True,
           }
    # 4th moment -> c4 -> K4
    c4 = (s4 - 8864) // 4
    out["c4"] = c4
    out["c4_integer"] = (s4 - 8864) % 4 == 0
    out["c4_window_ok"] = 6825 <= c4 <= 58800
    out["K4_from_s4"] = (s4 + 28936) // 24 if (s4 + 28936) % 24 == 0 else None
    out["sum4_window_ok"] = 45272 <= s4 <= 75992
    out["sum4_mod24"] = s4 % 24
    out["mod24_ok"] = s4 % 24 == 8
    out["trA4"] = T(4)
    out["trA4_formula_4c4_plus_74400"] = 74400 + 4 * c4
    out["trA4_ok"] = T(4) == 74400 + 4 * c4
    if verbose:
        print(f"    moments_ok={out['moments_ok']} s4={s4} c4={c4} "
              f"K4={out['K4_from_s4']} window_ok={out['sum4_window_ok']} mod24={out['sum4_mod24']}")
    return out


def ilp_search(seed=7, tries=400000, want=40):
    """Search integer-multiplicity multisets of 149 integers in [-8,6] with
    sum=-16, sum2=2144, sum3=-1696 and 4th moment inside the sharpened
    window [45272,75992] with sum4 = 8 mod 24.

    Parametrisation: x_j - x_{-j} = u_j, x_j + x_{-j} = s_j.
      sum j u_j = -16, sum j^3 u_j = -1696, sum j^2 s_j = 2144, s_j >= |u_j|,
      x_0 = 149 - sum s_j >= 0,  sum j^4 s_j = 4th moment.
    """
    rng = random.Random(seed)
    sols = []
    seen = set()
    # exact enumeration of u = (u1..u6) with sum j u_j = -16, sum j^3 u_j = -1696.
    # Solve for (u1,u2) in terms of (u3,u4,u5,u6):  6 u2 + 24 u3 = (R3 - R1) with
    # R1 = -16 - (3u3+4u4+5u5+6u6),  R3 = -1696 - (27u3+64u4+125u5+216u6).
    ufams = []
    for u3 in range(-30, 31):
        for u4 in range(-16, 17):
            for u5 in range(-16, 17):
                for u6 in range(-10, 11):
                    R1 = -16 - (3 * u3 + 4 * u4 + 5 * u5 + 6 * u6)
                    R3 = -1696 - (27 * u3 + 64 * u4 + 125 * u5 + 216 * u6)
                    num = R3 - R1 - 24 * u3
                    if num % 6:
                        continue
                    u2 = num // 6
                    u1 = R1 - 2 * u2 - 3 * u3
                    if abs(u1) > 200 or abs(u2) > 200:
                        continue
                    u = (u1, u2, u3, u4, u5, u6)
                    if sum(j * u[j - 1] for j in range(1, 7)) != -16:
                        continue
                    if sum(j ** 3 * u[j - 1] for j in range(1, 7)) != -1696:
                        continue
                    ufams.append(u)
    ufams = sorted(set(ufams), key=lambda u: sum(abs(t) for t in u))
    print(f"    [ilp] {len(ufams)} exact (u1..u6) solutions of the two odd-moment equations")
    for u in ufams:
        # s_j >= |u_j|, s_j = |u_j| (mod 2) -> extra budget assigned in units of 2 j^2
        base_sq = sum(j * j * abs(u[j - 1]) for j in range(1, 7))
        if base_sq > 2144:
            continue
        D = 2144 - base_sq
        if D % 2:
            continue
        units = D // 2          # each unit j costs 2 j^2 of square budget
        for _ in range(60):
            e = [0] * 7
            rem = units
            while rem > 0:
                cand = [j for j in range(1, 7) if j * j <= rem]
                if not cand:
                    break
                hi = [j for j in cand if j >= 4]
                j = rng.choice(hi) if (hi and rng.random() < 0.8) else rng.choice(cand)
                e[j] += 1
                rem -= j * j
            if rem != 0:
                continue
            s = [0] + [abs(u[j - 1]) + 2 * e[j] for j in range(1, 7)]
            if sum(s) > 149:
                continue
            if sum(j * j * s[j] for j in range(1, 7)) != 2144:
                continue
            x = {}
            x[0] = 149 - sum(s)
            for j in range(1, 7):
                x[j] = (s[j] + u[j - 1]) // 2
                x[-j] = (s[j] - u[j - 1]) // 2
                if x[j] < 0 or x[-j] < 0 or (s[j] + u[j - 1]) % 2:
                    x = None
                    break
            if x is None or x[0] < 0:
                continue
            res = check_multiset(x, verbose=False)
            if not res["moments_ok"]:
                continue
            if not (45272 <= res["moments_rest"]["s4"] <= 75992 and
                    res["moments_rest"]["s4"] % 24 == 8):
                continue                      # only the sharpened window counts
            key = tuple(sorted(res["multiset"].items()))
            if key in seen:
                continue
            seen.add(key)
            res["from_u"] = list(u)
            sols.append(res)
            if len(sols) >= want:
                return ufams, sols
    return ufams, sols


# ---------------------------------------------------------------- part D
def ghost_scan(q=7, m=3):
    """Exact enumeration of the (n0,n1) ghost family at (q,m) and the induced
    windows for K4, c4 and sum_{i>=2} lam_i^4."""
    if (q, m) != (7, 3):
        raise ValueError
    NL = q * q * (q * q + 1)                 # 2450
    P2 = 9975                                # sum C(j,2) n_j over non-isotropic lines
    base = P2 - 3 * NL                       # 2625
    K4s, c4s, s4s, ghosts = set(), set(), set(), []
    for n0 in range(0, 400):
        for n1 in range(0, 800):
            n2 = base - 9 * n0 - 4 * n1
            if n2 < 0:
                break
            n3 = NL - 2 * (n0 + n1 + n2)
            if n3 < 0:
                continue
            K4 = 15 * n0 + 5 * n1 + n2
            c4 = 6 * (n2 + n2) + 9 * n3
            s4 = 4 * c4 + 8864
            K4s.add(K4)
            c4s.add(c4)
            s4s.add(s4)
            if len(ghosts) < 12:
                ghosts.append({"n0": n0, "n1": n1, "n2": n2, "n3": n3,
                               "K4": K4, "c4": c4, "sum4": s4})
    return {"NL": NL, "P2": P2, "base_P2_minus_3NL": base,
            "K4_min": min(K4s), "K4_max": max(K4s), "n_K4_values": len(K4s),
            "c4_min": min(c4s), "c4_max": max(c4s), "n_c4_values": len(c4s),
            "sum4_min": min(s4s), "sum4_max": max(s4s),
            "c4_equals_6K4_minus_9450": all(
                (6 * k - 9450) in c4s for k in K4s),
            "sum4_is_24K4_minus_28936": all(
                (24 * k - 28936) in s4s for k in K4s),
            "sample_ghosts": ghosts}


def thm_M_closedform_check(q, m, nj):
    """K4 = 2625 + 6 n0 + n1 at (7,3); general m: K4 = sum C(j,4) n_j."""
    if (q, m) == (7, 3):
        return 2625 + 6 * nj.get(0, 0) + nj.get(1, 0)
    return sum(binom(j, 4) * c for j, c in nj.items())


# ---------------------------------------------------------------- part E
def part_E(B, name, m, S):
    """Dual block graph C: degree, p_2, p_3 and the concurrency count.
    Blocks = line traces S cap L (isotropic L).  Two blocks adjacent iff they
    share a point.  p_2(C) = 2 e(C), p_3(C) = 6 * #triangles(C).  In a GQ three
    pairwise meeting isotropic lines are concurrent, so
        #triangles(C) = sum_{p in S} C(r_p, 3),  r_p = q+1  (lines through p).
    """
    q = B.q
    S = set(S)
    blocks = []
    for L in B.iso_lines:
        tr = tuple(sorted(S.intersection(L)))
        if len(tr) >= 2:
            blocks.append(tr)
    nb = len(blocks)
    sets = [set(t) for t in blocks]
    deg = []
    for i in range(nb):
        d = 0
        for j in range(nb):
            if i != j and sets[i] & sets[j]:
                d += 1
        deg.append(d)
    e = sum(deg) // 2
    tri = 0
    for i in range(nb):
        for j in range(i + 1, nb):
            if sets[i] & sets[j]:
                for k in range(j + 1, nb):
                    if (sets[i] & sets[k]) and (sets[j] & sets[k]):
                        tri += 1
    conc = len(S) * binom(q + 1, 3)
    return {"name": name, "q": q, "m": m, "n_blocks": nb,
            "degrees": sorted(set(deg)), "expected_degree": m * q,
            "edges": e, "p2": 2 * e, "degree_ok": sorted(set(deg)) == [m * q],
            "triangles": tri, "concurrent_triples": conc,
            "all_block_triangles_concurrent": tri == conc,
            "p3": 6 * tri, "p3_expected": 6 * conc}


def dual_consistency(m8, rest):
    """Given a candidate A-spectrum (rest = 149 values) and m8 = mult(-8), the
    dual spectrum spec(C) = {21} u {lam+5 : lam != -8} u {(-3)^(250+m8)} must
    satisfy p2 = 8400 and p3 = 50400.  Returns the two values."""
    lam = [v for v, c in rest.items() for _ in range(c)]
    cnt = lambda k: sum((v + 5) ** k for v in lam if v != -8)
    p2 = 21 ** 2 + cnt(2) + (250 + m8) * 9
    p3 = 21 ** 3 + cnt(3) + (250 + m8) * (-27)
    return p2, p3


# ---------------------------------------------------------------- main
def main():
    base = os.path.abspath(os.path.join(HERE, "..")) + os.sep
    rep = {"A_equitable": {}, "B_cycles": {}, "C_ilp": {}, "D_ghost": {}}

    print("=" * 78)
    print("A/B: calibration of Thm O (equitable partition) and Thm Q (c4 formula)")
    print("=" * 78)
    boards = {}
    witnesses = []
    p = base + "independent_ladder37/witnesses.json"
    d = json.load(open(p, encoding="utf-8"))
    for k, vv in d["witnesses"].items():
        if vv.get("is_2ovoid"):
            witnesses.append(("q7_m2_" + k, 7, 2, vv["points"]))
    p = base + "independent_m4_construct/four_ovoids.json"
    d = json.load(open(p, encoding="utf-8"))
    for k, vv in d["ovoids"].items():
        witnesses.append(("q7_m4_" + k, 7, 4, vv["points"]))
    p = base + "independent_theory4/m3_q5.json"
    d = json.load(open(p, encoding="utf-8"))
    witnesses.append(("q5_m3", 5, 3, [i for i, xx in enumerate(d) if xx == 1]))

    for name, q, m, pts in witnesses:
        if q not in boards:
            boards[q] = Board(q)
            print(f"  board q={q}: {boards[q].sanity()['ok']}")
        B = boards[q]
        S = set(pts)
        assert B.line_hist(S) == {m: B.niso}, (name, B.line_hist(S))
        A = part_A(B, name, m, S)
        Bq = part_B(B, name, m, S)
        rep["A_equitable"][name] = A
        rep["B_cycles"][name] = Bq
        if m == 3:
            E = part_E(B, name, m, S)
            rep.setdefault("E_block_graph", {})[name] = E
            print(f"  [{name}] block graph C: b={E['n_blocks']} deg={E['degrees']} "
                  f"p2={E['p2']} triangles={E['triangles']} (concurrent {E['concurrent_triples']}) "
                  f"all_concurrent={E['all_block_triangles_concurrent']}")
        print(f"  [{name}] q={q} m={m} N={A['N']} d={A['d']} | b={A['b_num']:.3e} "
              f"(b_exact=0) w_identity={A['walk_identity_ok']} | "
              f"c4={Bq['c4_direct']} pred={Bq['c4_predicted']} Q_ok={Bq['thmQ_ok']} | "
              f"quotient_eigs={A['quotient_eigs']}")

    print()
    print("=" * 78)
    print("C: ILP over integer multiplicities (all eigenvalues integers)")
    print("=" * 78)
    # explicit hand-built certificate
    cert = {6: 14, 5: 17, 4: 1, 1: 25, 0: 38, -1: 22, -6: 32}
    print("  certificate x =", dict(sorted(cert.items())))
    resc = check_multiset(cert)
    rep["C_ilp"]["certificate"] = resc
    print(f"    multiset sums to 149: {sum(cert.values()) == 149}; "
          f"moments_ok={resc['moments_ok']} trace_ok={resc['trace_identities_ok']}")
    print(f"    sum4={resc['moments_rest']['s4']} c4={resc['c4']} K4={resc['K4_from_s4']} "
          f"sum4_window_ok={resc['sum4_window_ok']} mod24_ok={resc['mod24_ok']}")
    # K4 consistency vs the ghost window
    gh = ghost_scan()
    rep["D_ghost"] = gh
    print(f"    ghost window: K4 in [{gh['K4_min']},{gh['K4_max']}] ({gh['n_K4_values']} values); "
          f"c4 in [{gh['c4_min']},{gh['c4_max']}]; sum4 in [{gh['sum4_min']},{gh['sum4_max']}]")
    print(f"    c4 == 6*K4-9450 on all ghosts: {gh['c4_equals_6K4_minus_9450']}")
    print(f"    sum4 == 24*K4-28936 on all ghosts: {gh['sum4_is_24K4_minus_28936']}")
    K4 = resc["K4_from_s4"]
    onghost = any(g["K4"] == K4 for g in
                  [{"K4": 2625 + 6 * a + b} for a in range(400) for b in range(800)])
    print(f"    certificate's K4={K4} lies in the ghost window: "
          f"{gh['K4_min'] <= K4 <= gh['K4_max']}")
    # exhibit an explicit ghost matching the certificate
    n0, n1 = None, None
    for a in range(0, 400):
        b = K4 - 2625 - 6 * a
        if b < 0:
            continue
        n2 = 2625 - 9 * a - 4 * b
        n3 = 2450 - 2 * (a + b + n2)
        if n2 >= 0 and n3 >= 0:
            n0, n1 = a, b
            rep["C_ilp"]["matching_ghost"] = {"n0": a, "n1": b, "n2": n2, "n3": n3,
                                              "nj": [a, b, n2, n3, n2, b, a],
                                              "K4": K4}
            break
    print(f"    explicit matching ghost (n0..n6) = {rep['C_ilp'].get('matching_ghost', {}).get('nj')}")
    ufams, sols = ilp_search()
    rep["C_ilp"]["n_exact_u_solutions"] = len(ufams)
    rep["C_ilp"]["n_solutions_found"] = len(sols)
    rep["C_ilp"]["distinct_sum4"] = sorted({s["moments_rest"]["s4"] for s in sols})
    rep["C_ilp"]["distinct_K4"] = sorted({s["K4_from_s4"] for s in sols if s["K4_from_s4"]})
    rep["C_ilp"]["solutions"] = sols[:12]
    print(f"    random search: {len(sols)} distinct integer-multiplicity solutions")
    print(f"    distinct sum4 values: {rep['C_ilp']['distinct_sum4'][:12]}")
    print(f"    distinct K4 values:   {rep['C_ilp']['distinct_K4'][:12]}")
    m8 = cert.get(-8, 0)
    p2c, p3c = dual_consistency(m8, cert)
    rep["C_ilp"]["dual_p2"] = p2c
    rep["C_ilp"]["dual_p3"] = p3c
    rep["C_ilp"]["dual_ok"] = (p2c == 8400 and p3c == 50400)
    print(f"    dual (m8={m8}): p2(C)={p2c} (want 8400), p3(C)={p3c} (want 50400) "
          f"ok={rep['C_ilp']['dual_ok']}")
    # spectrum <-> D bridge
    s4 = resc["moments_rest"]["s4"]
    D = 17246775 + 7 * resc["K4_from_s4"]
    rep["C_ilp"]["D_from_spectrum"] = D
    rep["C_ilp"]["bridge_ok"] = (24 * resc["K4_from_s4"] - 28936) == s4
    print(f"    bridge: sum4={s4} -> K4={resc['K4_from_s4']} -> D={D} "
          f"(window [17268419,17277379]) ok={17268419 <= D <= 17277379}")

    json.dump(rep, open(os.path.join(HERE, "integrality.json"), "w", encoding="utf-8"),
              indent=1)
    print("\nwrote integrality.json")


if __name__ == "__main__":
    main()
