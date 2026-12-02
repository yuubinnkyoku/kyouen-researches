"""PROOF14: ghosts of the Hadamard power hierarchy H_d at higher degrees.

Parts
  A  board + the known 4-way 2-ovoid partition of W(3,7) (K1520 artifact)
  B  H_2 calibration at q = 3,5,7 (k-ovoid 2-valued ghost, residual ~1e-15)
  C  (2,2,2,2) partition -> H_3 ghost  (4-valued), and the d=4 quartic test
  D  GF(2) ovoid inside a 2-ovoid -> (1,1,6) partition -> H_3 ghost
  E  (2,2,4) partition (P1,P2,P3+P4) -> H_3 ghost
  F  per-line classification: Newton recursion + multiplicity-pattern search
"""
from __future__ import annotations

import itertools
import json
import os
import sys
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "independent_m3_partitions"))
from gq import Board  # noqa: E402

OUT = {}


# ---------------------------------------------------------------- helpers
def lin_regular_of_partition(board, parts):
    """Return count vector per line, or None if the partition is not line-regular."""
    q = board.q
    cnt = []
    for L in board.lines:
        v = tuple(sum(1 for p in L if p in P) for P in parts)
        cnt.append(v)
    return cnt


def is_line_regular(board, parts):
    cnt = lin_regular_of_partition(board, parts)
    return len(set(cnt)) == 1, (cnt[0] if cnt else None)


def residuals(board, x, d):
    """max_L |sum_{p in L} x_p^j - 3| for j = 1..d."""
    q = board.q
    out = []
    for j in range(1, d + 1):
        xj = x ** j
        worst = 0.0
        for L in board.lines:
            worst = max(worst, abs(xj[list(L)].sum() - 3.0))
        out.append(worst)
    return out


def incidence(board):
    key = ("A", board.q)
    if key not in _INC:
        A = np.zeros((board.nl, board.np), dtype=np.int32)
        for li, L in enumerate(board.lines):
            A[li, list(L)] = 1
        _INC[key] = A
    return _INC[key]


_INC = {}


def find_movoid(board, m, rng, max_flips=400000, restarts=30):
    """Randomised hill-climb for an m-ovoid (vectorised flips)."""
    A = incidence(board)
    n = board.np
    K = m * (board.q * board.q + 1)
    S = np.zeros(n, dtype=bool)
    best_global = None
    for _ in range(restarts):
        S[:] = False
        S[rng.choice(n, K, replace=False)] = True
        kL = A[:, S].sum(1)
        F = int(np.abs(kL - m).sum())
        for _ in range(max_flips):
            if F == 0:
                return set(np.flatnonzero(S).tolist()), 0
            out = np.flatnonzero(S)
            ins = np.flatnonzero(~S)
            p = out[rng.integers(len(out))]
            r = ins[rng.integers(len(ins))]
            d = A[:, r] - A[:, p]
            F2 = int(np.abs(kL + d - m).sum())
            if F2 <= F:
                S[p], S[r] = False, True
                kL = kL + d
                F = F2
    return set(np.flatnonzero(S).tolist()), F


def two_value_ghost(board, S, k):
    """Theorem-2 ghost x = a*1_S + b*1_rest for a k-ovoid S."""
    q = board.q
    mu = 3.0 / (q + 1)
    s2 = 3.0 * (q - 2) * (q + 1 - k) / ((q + 1) ** 2 * k)
    assert s2 > 0, s2
    s = np.sqrt(s2)
    a = mu + s
    b = mu - k * s / (q + 1 - k)
    x = np.full(board.np, b)
    x[list(S)] = a
    return x, (a, b)


# ---------------------------------------------------------------- A: board + partition
def part_A():
    board = Board(7)
    path = os.path.join(HERE, "..", "independent_m3_partitions", "partition_2ovoids.txt")
    parts = []
    cur = None
    for line in open(path):
        line = line.strip()
        if line.startswith("#"):
            if cur is not None:
                parts.append(cur)
            cur = []
        elif line:
            cur.extend(int(t) for t in line.split())
    if cur:
        parts.append(cur)
    parts = [set(P) for P in parts]
    rec = {
        "n_parts": len(parts),
        "sizes": [len(P) for P in parts],
        "disjoint": sum(len(P) for P in parts) == board.np and
                    all(parts[i].isdisjoint(parts[j])
                        for i in range(len(parts)) for j in range(i + 1, len(parts))),
        "each_2ovoid": [],
        "partition_line_regular": None,
        "count_vector": None,
    }
    for P in parts:
        h = board.verify_movoid(P, 2)[0]
        rec["each_2ovoid"].append(h)
    ok, cv = is_line_regular(board, parts)
    rec["partition_line_regular"] = ok
    rec["count_vector"] = list(cv)
    OUT["A_partition"] = rec
    print("A:", rec)
    return board, parts


# ---------------------------------------------------------------- B: H_2 calibration
def part_B():
    rec = {}
    rng = np.random.default_rng(20261203)
    # q = 7: k = 2, 4, 6 from the partition parts (P1 is a 2-ovoid; P1+P2 a 4-ovoid)
    board, parts = part_A_cached()
    P = parts
    ks = {2: set.union(P[0]), 4: set.union(P[0], P[1]), 6: set.union(P[0], P[1], P[2])}
    for k, S in ks.items():
        h = board.verify_movoid(S, k)[0]; hist = board.hist(S)
        x, (a, b) = two_value_ghost(board, S, k)
        res = residuals(board, x, 3)
        rec[f"q7_k{k}"] = {"is_kovoid": h, "a": a, "b": b,
                           "res_j1": res[0], "res_j2": res[1], "res_j3": res[2]}
    # q = 3, 5: find a 2-ovoid by local search
    for q in (3, 5):
        bd = Board(q)
        S, F = find_movoid(bd, 2, rng, max_flips=300000, restarts=40)
        h = bd.verify_movoid(S, 2)[0]; hist = bd.hist(S)
        x, (a, b) = two_value_ghost(bd, S, 2)
        res = residuals(bd, x, 2)
        rec[f"q{q}_k2"] = {"is_kovoid": h, "a": a, "b": b,
                           "res_j1": res[0], "res_j2": res[1], "hist": hist}
        # also check the 2-valued ghost dies at d=3 (theorem 3)
        res3 = residuals(bd, x, 3)
        rec[f"q{q}_k2"]["res_j3"] = res3[2]
    OUT["B_H2_calibration"] = rec
    print("B:", json.dumps(rec, indent=1))


_BOARD_CACHE = {}


def part_A_cached():
    if "b" not in _BOARD_CACHE:
        board = Board(7)
        path = os.path.join(HERE, "..", "independent_m3_partitions", "partition_2ovoids.txt")
        parts, cur = [], None
        for line in open(path):
            line = line.strip()
            if line.startswith("#"):
                if cur is not None:
                    parts.append(cur)
                cur = []
            elif line:
                cur.extend(int(t) for t in line.split())
        if cur:
            parts.append(cur)
        _BOARD_CACHE["b"] = (board, [set(P) for P in parts])
    return _BOARD_CACHE["b"]


# ---------------------------------------------------------------- C: (2,2,2,2) -> H_3
def quartic_2222():
    """values v with sum v^j = 3/2 for j=1..4  <=>  roots of t^4 - 3/2 t^3 + 3/8 t^2 + 1/16 t + 3/128."""
    e1 = Fraction(3, 2)
    p = [Fraction(0), Fraction(3, 2), Fraction(3, 2), Fraction(3, 2), Fraction(3, 2)]
    e = [Fraction(1), e1]
    for k in range(2, 5):
        acc = Fraction(0)
        for j in range(1, k + 1):
            acc += (-1) ** (j - 1) * e[k - j] * p[j]
        e.append(acc / k)
    coeffs = [1] + [(-1) ** k * e[k] for k in range(1, 5)]
    return e, coeffs


def part_C():
    board, parts = part_A_cached()
    rec = {}
    # --- exact values for the H_3 ghost: free e_4 = 0 => roots {0, 1/2, (1+-sqrt(3/2))/2}
    s = np.sqrt(1.5)
    v3 = np.array([0.0, 0.5, (1 + s) / 2, (1 - s) / 2])
    x = np.zeros(board.np)
    for P, val in zip(parts, v3):
        x[list(P)] = val
    res = [float(t) for t in residuals(board, x, 5)]
    rec["H3_ghost_values"] = v3.tolist()
    rec["H3_residuals_j1..j5"] = res
    rec["H3_is_ghost"] = bool(max(res[:3]) < 1e-12 and min(res[3:]) > 1e-3)
    # exact symbolic check of p_1,p_2,p_3 per line
    sym = {
        "p1": sum(v3),
        "p2": sum(v3 ** 2),
        "p3": sum(v3 ** 3),
        "p4": sum(v3 ** 4),
    }
    rec["per_line_half_power_sums"] = {k: float(2 * v) for k, v in sym.items()}
    # --- d = 4 test: e_4 is forced to 3/128
    e, coeffs = quartic_2222()
    rec["quartic_e1..e4"] = [str(t) for t in e[1:]]
    rec["quartic_coeffs"] = [str(t) for t in coeffs]
    roots = np.roots([float(t) for t in coeffs])
    rec["quartic_roots"] = [[float(r.real), float(r.imag)] for r in roots]
    rec["quartic_n_real"] = int(sum(1 for r in roots if abs(r.imag) < 1e-9))
    rec["d4_feasible"] = rec["quartic_n_real"] == 4
    OUT["C_2222"] = rec
    print("C:", json.dumps(rec, indent=1))


# ---------------------------------------------------------------- D: (1,1,6) via GF(2)
def part_D():
    board, parts = part_A_cached()
    rec = {}
    P1 = sorted(parts[0])
    pos = {p: i for i, p in enumerate(P1)}
    rows, rhs = [], []
    for L in board.lines:
        inter = [p for p in L if p in pos]
        assert len(inter) == 2, (len(inter), L)
        row = np.zeros(len(P1), dtype=np.int8)
        row[pos[inter[0]]] ^= 1
        row[pos[inter[1]]] ^= 1
        rows.append(row)
        rhs.append(1)
    Amat = np.array(rows, dtype=np.int8) % 2
    bvec = np.array(rhs, dtype=np.int8) % 2
    # GF(2) gaussian elimination
    m, n = Amat.shape
    M = Amat.copy()
    b = bvec.copy()
    piv = []
    r = 0
    for c in range(n):
        sel = None
        for i in range(r, m):
            if M[i, c]:
                sel = i
                break
        if sel is None:
            continue
        M[[r, sel]] = M[[sel, r]]
        b[[r, sel]] = b[[sel, r]]
        for i in range(m):
            if i != r and M[i, c]:
                M[i] ^= M[r]
                b[i] ^= b[r]
        piv.append(c)
        r += 1
        if r == m:
            break
    consistent = not any(b[i] for i in range(r, m))
    rec["gf2_rank"] = r
    rec["gf2_n_unknowns"] = n
    rec["gf2_consistent"] = consistent
    if consistent:
        sol = np.zeros(n, dtype=np.int8)
        for i, c in enumerate(piv):
            sol[c] = b[i]
        O1 = {P1[i] for i in range(n) if sol[i]}
        O2 = set(P1) - O1
        rec["ovoid_sizes"] = [len(O1), len(O2)]
        rec["O1_is_1ovoid"] = board.verify_movoid(O1, 1)[0]
        rec["O2_is_1ovoid"] = board.verify_movoid(O2, 1)[0]
        parts3 = [O1, O2, set(range(board.np)) - set(P1)]
        ok, cv = is_line_regular(board, parts3)
        rec["partition_116"] = {"line_regular": ok, "count_vector": list(cv)}
        OUT["D_116"] = rec
        print("D:", json.dumps(rec, indent=1))
        return parts3
    OUT["D_116"] = rec
    print("D:", json.dumps(rec, indent=1))
    return None


# ---------------------------------------------------------------- E: three-value solver
def solve_three_value(nvec, d=3, starts=400, seed=0):
    """Find real (v1,v2,v3) with sum_i n_i v_i^j = 3 for j=1..d."""
    from scipy.optimize import least_squares
    rng = np.random.default_rng(seed)
    nvec = np.asarray(nvec, dtype=float)
    js = np.arange(1, d + 1)
    r = len(nvec)

    def F(v):
        return np.array([(nvec * v ** j).sum() - 3.0 for j in js])

    def J(v):
        return np.array([[nvec[i] * j * v[i] ** (j - 1) for i in range(len(nvec))] for j in js])

    sols = []
    for _ in range(starts):
        v0 = rng.uniform(-1.5, 2.5, len(nvec))
        try:
            res = least_squares(F, v0, jac=J, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        except Exception:
            continue
        if np.max(np.abs(F(res.x))) < 1e-12:
            sols.append(res.x)
    # dedupe
    uniq = []
    for v in sols:
        for u in uniq:
            if np.max(np.abs(np.sort(v) - np.sort(u))) < 1e-7:
                break
        else:
            uniq.append(v)
    return uniq


def report_partition_ghost(board, parts, name, dmax=5):
    ok, cv = is_line_regular(board, parts)
    rec = {"line_regular": ok, "count_vector": list(cv),
           "sizes": [len(P) for P in parts]}
    nvec = list(cv)
    sub = [sum(c) for k in range(1, 4) for c in itertools.combinations(nvec, k)]
    rec["has_3_subset"] = 3 in sub
    out = {}
    for d in range(1, dmax + 1):
        sols = solve_three_value(nvec, d=d, starts=400, seed=d)
        real = [v for v in sols]
        # keep only exact-zero residual on all j<=d, classify
        non01 = [v for v in real
                 if not all(abs(t) < 1e-9 or abs(t - 1) < 1e-9 for t in v)]
        out[f"d{d}"] = {"n_solutions": len(real),
                        "values": [[float(t) for t in np.sort(v)] for v in real][:6],
                        "n_non01": len(non01)}
        if non01:
            v = non01[0]
            x = np.zeros(board.np)
            for P, val in zip(parts, v):
                x[list(P)] = val
            out[f"d{d}"]["residuals"] = residuals(board, x, dmax)
    rec["solve"] = out
    OUT[name] = rec
    print(name, ":", json.dumps(rec, indent=1, default=float))
    return rec


# ---------------------------------------------------------------- F: per-line
def newton_e(p, n=8):
    """Elementary symmetric functions from power sums p[1..] (Fractions)."""
    e = [Fraction(1)]
    for k in range(1, n + 1):
        acc = Fraction(0)
        for j in range(1, k + 1):
            pj = p.get(j)
            if pj is None:
                return e, k
            acc += (-1) ** (j - 1) * e[k - j] * pj
        e.append(acc / k)
    return e, None


def part_F():
    rec = {}
    # exact Newton recursion with p_j = 3 for j = 1..8
    p = {j: Fraction(3) for j in range(1, 9)}
    e, stop = newton_e(p, 8)
    rec["genuine_e"] = [str(t) for t in e[1:]]
    # per degree d: which e_k are determined
    rec["determined_by_d"] = {}
    for d in range(1, 9):
        pd = {j: Fraction(3) for j in range(1, d + 1)}
        ed, _ = newton_e(pd, 8)
        rec["determined_by_d"][d] = {"determined": [str(t) for t in ed[1:d + 1]],
                                     "free": 8 - d}
    # dimension of the multiset family = 8 - rank(Jacobian at the genuine point)
    for d in range(1, 9):
        # rows j*x_i^{j-1}, x = (1,1,1,0,0,0,0,0)
        x = np.array([1.0, 1, 1, 0, 0, 0, 0, 0])
        Jm = np.array([[j * x[i] ** (j - 1) for i in range(8)] for j in range(1, d + 1)])
        rec["determined_by_d"][d]["jacobian_rank_at_genuine"] = int(np.linalg.matrix_rank(Jm))
    # sampling the free coefficients: is the family real-rooted away from e=0?
    rng = np.random.default_rng(7)
    samp = {}
    for d in range(4, 8):
        nfree = 8 - d
        cnt_real = 0
        trials = 4000
        best = None
        for _ in range(trials):
            # f(t) = t^8 - 3t^7 + 3t^6 - t^5 + sum_{k>d} (-1)^k e_k t^{8-k}
            coef = np.zeros(9)
            coef[0] = 1.0
            for k in range(1, d + 1):
                ek = [3.0, 3.0, 1.0, 0.0, 0.0, 0.0, 0.0][k - 1]
                coef[k] = (-1) ** k * ek
            scale = 10 ** rng.uniform(-2, 1)
            for k in range(d + 1, 9):
                coef[k] = (-1) ** k * scale * rng.normal()
            roots = np.roots(coef)
            nr = int(sum(1 for r in roots if abs(r.imag) < 1e-7 * max(1, abs(r))))
            if nr == 8:
                cnt_real += 1
                if best is None:
                    best = np.sort(roots.real)
        samp[f"d{d}"] = {"trials": trials, "all_real": cnt_real,
                         "example_multiset": None if best is None else [float(t) for t in best]}
    rec["free_coefficient_sampling"] = samp
    # multiplicity-pattern search: for each composition of 8, solve p_1..p_d = 3
    comps = []
    for r in range(1, 9):
        for c in itertools.combinations(range(7), r - 1):
            cuts = (0,) + tuple(x + 1 for x in c) + (8,)
            comp = tuple(cuts[i + 1] - cuts[i] for i in range(r))
            comps.append(comp)
    rec["n_compositions"] = len(comps)
    pat = {}
    for d in (3, 4, 5):
        found = []
        for comp in comps:
            r = len(comp)
            if r > 4:
                continue
            if r < 3:
                continue
            v = solve_pattern(comp, d)
            if v is not None:
                found.append({"pattern": list(comp), "values": [float(t) for t in v]})
        pat[f"d{d}"] = found
    rec["patterns_found_r3_r4"] = pat
    OUT["F_perline"] = rec
    print("F:", json.dumps(rec, indent=1, default=float))


def solve_pattern(comp, d, starts=120, seed=1):
    """Real values (one per distinct part of the composition) with sum n_i v_i^j = 3, j=1..d."""
    from scipy.optimize import least_squares
    rng = np.random.default_rng(seed)
    n = np.asarray(comp, dtype=float)
    r = len(comp)
    m = max(r, d)  # number of equations we impose

    def F(v):
        return np.array([(n * v ** j).sum() - 3.0 for j in range(1, d + 1)])

    def J(v):
        return np.array([[n[i] * j * v[i] ** (j - 1) for i in range(r)] for j in range(1, d + 1)])

    for _ in range(starts):
        v0 = rng.uniform(-1.0, 2.0, r)
        try:
            res = least_squares(F, v0, jac=J, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        except Exception:
            continue
        if np.max(np.abs(F(res.x))) < 1e-12:
            return res.x
    return None


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "A"):
        part_A()
        OUT.pop("A_partition", None)
    if which in ("all", "B"):
        part_B()
    if which in ("all", "C"):
        part_C()
    if which in ("all", "D"):
        p3 = part_D()
        if p3:
            report_partition_ghost(Board(7), p3, "D_116_ghost")
    if which in ("all", "E"):
        board, parts = part_A_cached()
        parts3 = [parts[0], parts[1], parts[2] | parts[3]]
        report_partition_ghost(board, parts3, "E_224_ghost")
        report_partition_ghost(board, parts, "C_2222_ghost")
    if which in ("all", "F"):
        part_F()
    with open(os.path.join(HERE, "ghost14_out.json"), "w") as f:
        json.dump(OUT, f, indent=1, default=float)
    print("\nwritten ghost14_out.json")




