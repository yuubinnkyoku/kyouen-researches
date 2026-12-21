#!/usr/bin/env python3
"""
PROOF10 machinery: the FIFTH spectral moment of G = W[S] for an m-ovoid S of W(3,q),
and the question whether tr(A^5) (equivalently the number C5 of 5-cycles of G) is
determined by the arrangement-blind data (the line histogram n_j and the moment
equations up to order 4).

Sections
  A. THEOREM 1 (the 5-walk formula).  For every finite simple graph,
         tr(A^5) = 10*C5 + 30*T + 10 * sum_{triangles {a,b,c}} (d_a + d_b + d_c - 6)
     and for a d-regular graph  tr(A^5) = 10*C5 + 30*T*(d-1).
     Proof: partition-lattice (Moebius) expansion of hom(C5, G); verified by brute
     force on random graphs.  Corollary at (q,m) = (7,3): tr(A^5) = 10*C5 + 180000.

  B. Calibration on the known m-ovoids (2-ovoids, 4-ovoids of W(3,7), 3-ovoid of
     W(3,5)): exact tr(A^5), exact C5 by formula and by direct enumeration, n_j,
     moments 1..4.

  G. Ghost test.  Two eigenvalue multisets with identical power sums p0..p4 but
     different p5 (an exact integer zero-move found in the integer kernel of the
     5x7 power matrix) => the 5th moment is NOT a consequence of the moment
     equations, i.e. it is a genuinely new invariant.

  D. The window for sum_{i>=2} lambda_i^5 and for C5:
     rigorous window from lambda in [-8,6] and the 4th-moment window, and the
     numerically exact LP window over the moment space.

Run:  python fifth.py [A|B|G|D|all]
Writes fifth.json in this directory.  Read-only w.r.t. every other directory.
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys
from fractions import Fraction as F

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, ".."))
OUT = {}


# --------------------------------------------------------------------------
# W(3,q) board (self-contained, independent of the other experiment dirs)
# --------------------------------------------------------------------------
def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


class Board:
    """W(3,q) with points = canonical 1-spaces and x0y1-x1y0+x2y3-x3y2 as form."""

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
        self.iso_lines = [L for L in lines if set(L) <= self.perp[L[0]]]
        self.noniso_lines = [L for L in lines if not set(L) <= self.perp[L[0]]]
        self.niso = len(self.iso_lines)
        self.nnon = len(self.noniso_lines)
        self.nbr = [0] * n
        for L in self.iso_lines:
            m = 0
            for p in L:
                m |= 1 << p
            for p in L:
                self.nbr[p] |= m
        for p in range(n):
            self.nbr[p] &= ~(1 << p)
        self.through = [[] for _ in range(n)]
        for k, L in enumerate(self.iso_lines):
            for p in L:
                self.through[p].append(k)

    def sanity(self):
        q = self.q
        exp = {"points": q ** 3 + q ** 2 + q + 1,
               "iso_lines": (q + 1) * (q ** 2 + 1),
               "noniso_lines": q * q * (q ** 2 + 1),
               "lines_per_point": q + 1,
               "perp_size": q ** 2 + q + 1}
        got = {"points": self.n, "iso_lines": self.niso, "noniso_lines": self.nnon,
               "lines_per_point": sorted({len(t) for t in self.through}),
               "perp_size": sorted({len(p) for p in self.perp})}
        ok = (got["points"] == exp["points"] and got["iso_lines"] == exp["iso_lines"]
              and got["noniso_lines"] == exp["noniso_lines"]
              and got["lines_per_point"] == [exp["lines_per_point"]]
              and got["perp_size"] == [exp["perp_size"]])
        return {"ok": ok, "expected": exp, "got": got}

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


# --------------------------------------------------------------------------
# Section A: the 5-walk formula
# --------------------------------------------------------------------------
def tr5(A):
    """exact tr(A^5) for a symmetric integer matrix"""
    A2 = A @ A
    A3 = A2 @ A
    return int((A2 * A3).sum())


def tri_data(A):
    """(T, sum over triangles of (d_a+d_b+d_c-6)) by brute force"""
    n = A.shape[0]
    d = [int(A[i].sum()) for i in range(n)]
    T = 0
    s = 0
    for i in range(n):
        Ni = set(np.nonzero(A[i])[0].tolist())
        for j in sorted(x for x in Ni if x > i):
            for k in sorted(x for x in (Ni & set(np.nonzero(A[j])[0].tolist())) if x > j):
                T += 1
                s += d[i] + d[j] + d[k] - 6
    return T, s


def count_c5(A):
    """direct enumeration of 5-cycles (x is the minimum label, a < y fixes orientation)"""
    n = A.shape[0]
    nb = [0] * n
    for i in range(n):
        for j in np.nonzero(A[i])[0].tolist():
            nb[i] |= 1 << j
    total = 0
    for x in range(n):
        above = ~((1 << (x + 1)) - 1)          # x is the minimum label of the cycle
        Nx = nb[x] & above
        if not Nx:
            continue
        for a in bits(Nx):
            Na = nb[a] & above & ~(1 << x)
            for b in bits(Na):
                ab = (1 << x) | (1 << a) | (1 << b)
                for c in bits(nb[b] & above & ~ab):
                    m = Nx & nb[c] & ~ab & ~(1 << c)
                    m &= ~((1 << (a + 1)) - 1)      # y > a  (fix orientation)
                    total += m.bit_count()
    return total


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def formula5(A):
    """Thm 1 right hand side"""
    T, s = tri_data(A)
    return 10 * count_c5(A) + 30 * T + 10 * s


def random_graph(n, p, rng):
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                A[i, j] = A[j, i] = 1
    return A


def section_A(trials=300, seed=20261202):
    rng = random.Random(seed)
    tested = 0
    fails = []
    for t in range(trials):
        n = rng.randint(4, 9)
        p = rng.choice([0.2, 0.35, 0.5, 0.7, 0.9])
        A = random_graph(n, p, rng)
        lhs = tr5(A)
        rhs = formula5(A)
        tested += 1
        if lhs != rhs:
            fails.append({"trial": t, "n": n, "p": p, "lhs": lhs, "rhs": rhs})
    # a few structured graphs
    extra = {}
    for name, A in (("K4", np.ones((4, 4), dtype=np.int64) - np.eye(4, dtype=np.int64)),
                    ("K3", np.ones((3, 3), dtype=np.int64) - np.eye(3, dtype=np.int64)),
                    ("C5", cycle(5)), ("K33", complete_bipartite(3, 3)),
                    ("Petersen", petersen())):
        extra[name] = {"tr5": tr5(A), "formula": formula5(A),
                       "C5": count_c5(A), "T": tri_data(A)[0]}
    res = {"trials": tested, "failures": fails, "n_failures": len(fails),
           "structured": extra,
           "all_ok": len(fails) == 0 and all(v["tr5"] == v["formula"] for v in extra.values())}
    OUT["A_theorem1"] = res
    print("[A] theorem 1 verified on", tested, "random graphs +", len(extra),
          "structured; failures =", len(fails), flush=True)
    print("    structured:", {k: (v["tr5"], v["formula"], v["C5"], v["T"]) for k, v in extra.items()},
          flush=True)
    return res


def cycle(n):
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        A[i, (i + 1) % n] = A[(i + 1) % n, i] = 1
    return A


def complete_bipartite(a, b):
    n = a + b
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(a):
        for j in range(a, n):
            A[i, j] = A[j, i] = 1
    return A


def petersen():
    A = cycle(10).copy()
    for i in range(5):
        A[i, i + 5] = A[i + 5, i] = 1
    return A


# --------------------------------------------------------------------------
# Section B: calibration on the known m-ovoids
# --------------------------------------------------------------------------
def induced_matrix(B, S):
    S = sorted(S)
    n = len(S)
    pos = {v: i for i, v in enumerate(S)}
    A = np.zeros((n, n), dtype=np.int64)
    for v in S:
        w = B.nbr[v]
        for j in bits(w):
            if j in pos:
                A[pos[v], pos[j]] = 1
    return A, S


def powersums(ev, kmax=5):
    return [sum(F(x) ** k for x in ev) for k in range(1, kmax + 1)]


def witness_report(name, q, m, pts, do_direct=True):
    B = get_board(q)
    S = set(pts)
    A, Sl = induced_matrix(B, S)
    n = len(Sl)
    d = sorted(set(int(x) for x in A.sum(axis=1)))
    t5 = tr5(A)
    T, s = tri_data(A)
    c5f = (t5 - 30 * T - 10 * s) // 10
    okdiv = ((t5 - 30 * T - 10 * s) % 10 == 0)
    c5d = count_c5(A) if do_direct else None
    ev = np.linalg.eigvalsh(A.astype(float))
    ps = powersums(ev.tolist())
    hist = B.nj(S)
    rec = {"name": name, "q": q, "m": m, "N": n, "degrees": d, "edges": t5 and int(A.sum()) // 2,
           "T": T, "tri_sum_deg_minus_2": s, "trA5": t5,
           "formula_det_term": 30 * T + 10 * s,
           "C5_from_formula": c5f, "C5_direct": c5d,
           "divisible_by_10": okdiv,
           "C5_agrees": (c5d is None or c5d == c5f),
           "line_hist_iso": {str(k): v for k, v in B.line_hist(S).items()},
           "line_hist_noniso": {str(k): v for k, v in hist.items()},
           "nj_incidence_check": sum(int(k) * v for k, v in hist.items()),
           "powersums_float": [float(x) for x in ps],
           "sum_lam5_rest": None if not d else int(round(t5 - d[0] ** 5)),
           "sum_lam4_rest": None if not d else int(round(ps[3] - d[0] ** 4)),
           "lam_min": float(ev[0]), "lam_max": float(ev[-1])}
    if d and len(d) == 1:
        rec["regular_ok"] = (t5 == 10 * c5f + 30 * T * (d[0] - 1))
    OUT.setdefault("B_witnesses", {})[name] = rec
    print(f"[B] {name}: N={n} d={d} T={T} trA5={t5} C5={c5f} direct={c5d} "
          f"agree={rec['C5_agrees']} div10={okdiv} n_j={hist}", flush=True)
    return rec


def section_B():
    ws = load_witnesses()
    reps = {}
    for name, q, m, pts in ws:
        reps[name] = witness_report(name, q, m, pts, do_direct=True)
    OUT["B_witnesses"] = reps
    # pairwise comparison of C5 among witnesses with equal n_j and equal moments
    keys = list(reps)
    cmp = []
    for a, b in itertools.combinations(keys, 2):
        ra, rb = reps[a], reps[b]
        if ra["m"] != rb["m"] or ra["q"] != rb["q"]:
            continue
        same_nj = ra["line_hist_noniso"] == rb["line_hist_noniso"]
        same_m4 = ra["sum_lam4_rest"] == rb["sum_lam4_rest"]
        cmp.append({"pair": [a, b], "same_nj": same_nj, "same_m4": same_m4,
                    "C5": [ra["C5_from_formula"], rb["C5_from_formula"]],
                    "delta_C5": rb["C5_from_formula"] - ra["C5_from_formula"]})
    OUT["B_pairs"] = cmp
    print("[B] pairs with equal n_j and different C5:",
          [c for c in cmp if c["same_nj"] and c["delta_C5"] != 0], flush=True)
    return reps


_BOARDS = {}


def get_board(q):
    if q not in _BOARDS:
        B = Board(q)
        _BOARDS[q] = B
        OUT.setdefault("boards", {})[str(q)] = B.sanity()
        print("[board] q =", q, B.sanity()["ok"], flush=True)
    return _BOARDS[q]


def load_witnesses():
    out = []
    p = os.path.join(BASE, "independent_ladder37", "witnesses.json")
    d = json.load(open(p, encoding="utf-8"))
    for k, v in d["witnesses"].items():
        if v.get("is_2ovoid"):
            out.append(("q7_m2_" + k, 7, 2, v["points"]))
    p = os.path.join(BASE, "independent_m3_partitions", "partition_2ovoids.json")
    d = json.load(open(p, encoding="utf-8"))
    for k, v in d["parts"].items():
        out.append(("q7_m2_P" + str(k), 7, 2, v))
    p = os.path.join(BASE, "independent_m4_construct", "four_ovoids.json")
    d = json.load(open(p, encoding="utf-8"))
    for k, v in d["ovoids"].items():
        out.append(("q7_m4_" + k, 7, 4, v["points"]))
    p = os.path.join(BASE, "independent_theory4", "m3_q5.json")
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        out.append(("q5_m3", 5, 3, [i for i, x in enumerate(d) if x == 1]))
    return out


# --------------------------------------------------------------------------
# Section G: the ghost test -- an exact zero-move on p0..p4 changing p5
# --------------------------------------------------------------------------
def kernel_basis(rows, ncols):
    """exact kernel basis (list of Fraction vectors) of the integer matrix `rows`"""
    M = [[F(x) for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        f = M[r][c]
        M[r] = [x / f for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                g = M[i][c]
                M[i] = [a - g * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        vec = [F(0)] * ncols
        vec[fc] = F(1)
        for i, c in enumerate(piv):
            vec[c] = -M[i][fc]
        basis.append(vec)
    return basis, piv, free


def section_G(cert=None):
    """Ghost test: do two spectra exist with identical p0..p4 (all four moments forced
    by the arrangement-blind data) and different p5?  Exact integer certificates by MILP."""
    from scipy.optimize import milp, LinearConstraint, Bounds
    vals = list(range(-8, 7))                      # candidate integer eigenvalues
    V = np.array([[v ** j for v in vals] for j in range(5)], dtype=float)   # p0..p4
    t5 = np.array([v ** 5 for v in vals], dtype=float)
    M4_LO, M4_HI = 45272, 75992
    res = {"values": vals, "m4_window": [M4_LO, M4_HI]}

    # ---- (i) integer kernel of (p0..p4): how much freedom is there at all?
    basis, piv, free = kernel_basis([[v ** j for v in vals] for j in range(5)], len(vals))
    intbasis = []
    for b in basis:
        L = 1
        for x in b:
            L = L * x.denominator // _gcd(L, x.denominator)
        intbasis.append([int(x * L) for x in b])
    res["rank_p0_to_p4"] = len(piv)
    res["kernel_dim"] = len(basis)
    res["integer_kernel_basis"] = intbasis
    print("[G] values", vals[0], "..", vals[-1], "rank(p0..p4) =", len(piv),
          " kernel dim =", len(basis), flush=True)

    # ---- (ii) sharp integer certificates by MILP  (scipy.milp MINIMISES c.x)
    out = {}
    for sgn, tag in ((1.0, "min"), (-1.0, "max")):
        cons = [LinearConstraint(V[0], 149, 149), LinearConstraint(V[1], -16, -16),
                LinearConstraint(V[2], 2144, 2144), LinearConstraint(V[3], -1696, -1696),
                LinearConstraint(V[4], M4_LO, M4_HI)]
        r = milp(c=sgn * t5, constraints=cons, integrality=np.ones(len(vals)),
                 bounds=Bounds(np.zeros(len(vals)), np.full(len(vals), 149.0)))
        assert r.status == 0, r.message
        c = np.round(r.x).astype(int)
        p = [int(sum(c[i] * vals[i] ** j for i in range(len(vals)))) for j in range(1, 6)]
        out[tag] = {"counts": {str(v): int(x) for v, x in zip(vals, c.tolist()) if x},
                    "size": int(c.sum()), "p1..p5": p,
                    "C5": (p[4] + 868576) // 10,
                    "C5_is_nonneg_int": (p[4] + 868576) % 10 == 0 and (p[4] + 868576) >= 0}
        print("[G] MILP", tag, ": size", int(c.sum()), "p5 =", p[4],
              " C5 =", (p[4] + 868576) / 10, flush=True)
    res["milp"] = out
    # exact re-verification of both certificates (no floating point)
    for tag in ("min", "max"):
        c = out[tag]["counts"]
        p = [sum(cnt * int(v) ** j for v, cnt in c.items()) for j in range(1, 6)]
        out[tag]["p1..p5_verifies"] = (p == out[tag]["p1..p5"]
                                       and p[0] == -16 and p[1] == 2144 and p[2] == -1696
                                       and M4_LO <= p[3] <= M4_HI)
        out[tag]["p5_mod10"] = p[4] % 10
    same14 = out["min"]["p1..p5"][0:4] == out["max"]["p1..p5"][0:4]
    res["m1_m2_m3_equal"] = (out["min"]["p1..p5"][0:3] == out["max"]["p1..p5"][0:3] == [-16, 2144, -1696])
    res["blindness_proved"] = bool(res["m1_m2_m3_equal"]
                                   and out["min"]["p1..p5"][4] != out["max"]["p1..p5"][4]
                                   and out["min"]["p1..p5_verifies"]
                                   and out["max"]["p1..p5_verifies"])
    res["C5_window_milp"] = [out["min"]["C5"], out["max"]["C5"]]
    print("[G] both certificates verify exactly:", out["min"]["p1..p5_verifies"],
          out["max"]["p1..p5_verifies"], " p1,p2,p3 identical:", res["m1_m2_m3_equal"],
          " p5 mod 10:", [out["min"]["p5_mod10"], out["max"]["p5_mod10"]], flush=True)
    print("[G] spectra:", {"min": out["min"]["counts"], "max": out["max"]["counts"]}, flush=True)

    # ---- (ii-b) the decisive form: FIX m4 = 70544 (the K1524 value) and vary p5
    fixed = {}
    for M4 in (45272, 52890, 70544, 75992):
        r2 = {}
        for sgn, tag in ((1.0, "min"), (-1.0, "max")):
            cons = [LinearConstraint(V[0], 149, 149), LinearConstraint(V[1], -16, -16),
                    LinearConstraint(V[2], 2144, 2144), LinearConstraint(V[3], -1696, -1696),
                    LinearConstraint(V[4], M4, M4)]
            r = milp(c=sgn * t5, constraints=cons, integrality=np.ones(len(vals)),
                     bounds=Bounds(np.zeros(len(vals)), np.full(len(vals), 149.0)))
            if r.status != 0:
                r2[tag] = {"feasible": False}
                continue
            c = np.round(r.x).astype(int)
            p = [int(sum(c[i] * vals[i] ** j for i in range(len(vals)))) for j in range(1, 6)]
            r2[tag] = {"feasible": True, "p5": p[4], "p1..p4": p[:4],
                       "counts": {str(v): int(x) for v, x in zip(vals, c.tolist()) if x},
                       "C5": (p[4] + 868576) // 10,
                       "verifies": p[:4] == [-16, 2144, -1696, M4]}
        if all(v.get("feasible") for v in r2.values()):
            r2["spread_p5"] = r2["max"]["p5"] - r2["min"]["p5"]
            r2["C5_window"] = [r2["min"]["C5"], r2["max"]["C5"]]
            print("[G] fixed m4 =", M4, ": p5 in", [r2["min"]["p5"], r2["max"]["p5"]],
                  " spread", r2["spread_p5"], " C5 in", r2["C5_window"], flush=True)
        else:
            print("[G] fixed m4 =", M4, ": infeasible for integer eigenvalues", flush=True)
        fixed[str(M4)] = r2
    res["fixed_m4"] = fixed
    res["blindness_fixed_m4_proved"] = any(
        v.get("spread_p5", 0) > 0 and v["min"].get("verifies") and v["max"].get("verifies")
        for v in fixed.values())

    # ---- (iii) both extremes with the necessary congruence p5 = 4 (mod 10)
    out2 = {}
    for sgn, tag in ((1.0, "min"), (-1.0, "max")):
        # p5 - 10 t = 4, t an unbounded integer
        A = np.zeros((6, len(vals) + 1))
        A[:5, :len(vals)] = V
        A[5, :len(vals)] = t5
        A[5, len(vals)] = -10.0
        cons = [LinearConstraint(A[0], 149, 149), LinearConstraint(A[1], -16, -16),
                LinearConstraint(A[2], 2144, 2144), LinearConstraint(A[3], -1696, -1696),
                LinearConstraint(A[4], M4_LO, M4_HI), LinearConstraint(A[5], 4, 4)]
        cvec = np.zeros(len(vals) + 1)
        cvec[:len(vals)] = sgn * t5
        r = milp(c=cvec, constraints=cons, integrality=np.ones(len(vals) + 1),
                 bounds=Bounds(np.concatenate([np.zeros(len(vals)), [-1e6]]),
                               np.concatenate([np.full(len(vals), 149.0), [1e6]])))
        if r.status != 0:
            out2[tag] = {"feasible": False, "message": r.message}
            print("[G] congruence-constrained MILP", tag, "infeasible:", r.message, flush=True)
            continue
        c = np.round(r.x[:len(vals)]).astype(int)
        p = [int(sum(c[i] * vals[i] ** j for i in range(len(vals)))) for j in range(1, 6)]
        out2[tag] = {"feasible": True,
                     "counts": {str(v): int(x) for v, x in zip(vals, c.tolist()) if x},
                     "size": int(c.sum()), "p1..p5": p, "C5": (p[4] + 868576) // 10}
        print("[G] MILP(+congruence)", tag, ": size", int(c.sum()), "p5 =", p[4],
              " C5 =", (p[4] + 868576) // 10, flush=True)
    res["milp_congruence"] = out2
    if all(v.get("feasible") for v in out2.values()):
        res["C5_window_milp_congruence"] = [out2["min"]["C5"], out2["max"]["C5"]]
    OUT["G_ghost_test"] = res
    return res


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


# --------------------------------------------------------------------------
# Section D: the window for sum_{i>=2} lambda_i^5 / for C5
# --------------------------------------------------------------------------
def cert_spectrum():
    vals = [-6, -1, 0, 1, 4, 5, 6]
    cert = [32, 22, 38, 25, 1, 17, 14]
    return [v for v, c in zip(vals, cert) for _ in range(c)]


def section_D():
    """(i) rigorous crude window from lambda in [-8,6]; (ii) LP window over moment space"""
    M4_LO, M4_HI = 45272, 75992
    res = {"m4_window": [M4_LO, M4_HI], "n_rest": 149}
    # (i) lambda^5 >= -8 lambda^4 and lambda^5 <= 6 lambda^4 on [-8,6]
    lo = -8 * M4_HI
    hi = 6 * M4_HI
    base = 16 ** 5
    # sum_{i>=2} lam^5 = tr(A^5) - 16^5 = 10*C5 + 180000 - 16^5
    DET = 180000 - 16 ** 5              # = -868576
    res["row1_rigorous"] = {
        "sum_lam5_rest_in": [lo, hi],
        "note": "C5 = (sum_lam5_rest - DET)/10, DET = 180000-16^5 = -868576"}
    res["row1_rigorous"]["C5_lower"] = max(0, ceildiv(lo - DET, 10))
    res["row1_rigorous"]["C5_upper"] = floordiv(hi - DET, 10)
    print("[D] rigorous (lambda in [-8,6], m4 <= 75992):",
          res["row1_rigorous"]["sum_lam5_rest_in"],
          "=> C5 in", [res["row1_rigorous"]["C5_lower"], res["row1_rigorous"]["C5_upper"]],
          flush=True)
    # (ii) LP over the moment space: min/max m5 s.t. p0=149, p1=-16, p2=2144, p3=-1696,
    #      m4 in [45272,75992], support in [-8,6]
    from scipy.optimize import linprog
    grid = np.linspace(-8.0, 6.0, 1401)
    V = np.array([[t ** j for t in grid] for j in range(4)])       # p0..p3 equalities
    b = np.array([149.0, -16.0, 2144.0, -1696.0])
    t4 = grid ** 4
    t5v = grid ** 5
    A_ub = np.vstack([t4, -t4])
    b_ub = np.array([M4_HI, -M4_LO])
    out = {}
    for tag in ("min", "max"):
        sgn = 1.0 if tag == "min" else -1.0        # linprog always minimises
        r = linprog(sgn * t5v, A_ub=A_ub, b_ub=b_ub, A_eq=V, b_eq=b,
                    bounds=[(0, None)] * len(grid), method="highs")
        assert r.status == 0, r.message
        val = float(t5v @ r.x)                     # recomputed at the returned point
        supp = [(float(grid[i]), float(r.x[i])) for i in np.nonzero(r.x > 1e-9)[0]]
        out[tag] = {"m5": val, "support": supp,
                    "C5_real": (val - DET) / 10.0,
                    "C5_int": (ceildiv(int(round(val)) - DET, 10) if tag == "min"
                               else floordiv(int(round(val)) - DET, 10)),
                    "m4_at_optimum": float(t4 @ r.x)}
    res["row2_lp"] = out
    res["row2_lp"]["C5_window"] = [out["min"]["C5_int"], out["max"]["C5_int"]]
    print("[D] LP (0.01 grid) window for sum_lam5_rest:",
          [round(out["min"]["m5"], 3), round(out["max"]["m5"], 3)],
          " => C5 in", res["row2_lp"]["C5_window"], flush=True)
    print("     min support:", [(round(t, 3), round(w, 3)) for t, w in out["min"]["support"]], flush=True)
    print("     max support:", [(round(t, 3), round(w, 3)) for t, w in out["max"]["support"]],
          flush=True)
    # (iii) sanity: the K1524 certificate spectrum lies in the LP window
    sp = cert_spectrum()
    ps = [sum(F(v) ** k for v in sp) for k in range(1, 6)]
    res["row3_certificate"] = {"size": len(sp), "p1..p5": [str(x) for x in ps],
                               "C5": int((ps[4] + 868576) / 10),
                               "inside_LP_window": bool(out["min"]["m5"] <= float(ps[4]) <= out["max"]["m5"])}
    print("[D] K1524 certificate: p5 =", ps[4], "C5 =", res["row3_certificate"]["C5"],
          "inside window:", res["row3_certificate"]["inside_LP_window"], flush=True)
    OUT["D_window"] = res
    return res


def ceildiv(a, b):
    return -((-a) // b)


def floordiv(a, b):
    return a // b


# --------------------------------------------------------------------------
def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "A"):
        section_A()
    if which in ("all", "B"):
        section_B()
    if which in ("all", "G"):
        section_G()
    if which in ("all", "D"):
        section_D()
    with open(os.path.join(HERE, "fifth.json" if which == "all" else f"fifth_{which}.json"),
              "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1)
    print("wrote", "fifth.json" if which == "all" else f"fifth_{which}.json", flush=True)


if __name__ == "__main__":
    main()
