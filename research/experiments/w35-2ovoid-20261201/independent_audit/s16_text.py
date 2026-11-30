"""Verification of the prose numeric claims (K1472 moments, srg spectra) and of the
K1473 / K1472 arithmetic identities.  Also folds in the DFS replication numbers.
"""

from __future__ import annotations

import importlib.util
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = HERE / "text_claims.json"

# load s10 for the board constructions (module name starts with a digit -> importlib)
spec = importlib.util.spec_from_file_location("s10", HERE / "s10_recompute.py")
s10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s10)

t = sp.symbols("t", real=True)
res = {}


def C(n, k):
    return sp.binomial(n, k)


# ---------------------------------------------------------------- K1472 moments
def w24_moments():
    v, b, k, r, lam = 24, 759, 8, 253, 77
    lam3 = 21
    S = sp.Rational(b, r) * t            # |S| = t*b/r
    j2 = sp.expand(lam * C(S, 2) - b * C(t, 2))
    j3 = sp.expand(lam3 * C(S, 3) - b * C(t, 3))
    j3_factored = sp.factor(j3)
    out = {"S_of_t": str(S), "j2": str(sp.factor(j2)), "j3": str(j3_factored),
           "j2_linear_form": str(sp.simplify(j2 / t)) if sp.simplify(j2 / t) is not None else None}
    # the item says: j=2 gives 66t = 528 ; j=3 gives 32t^2 - 285t + 232 = 0
    item_j2 = 66 * t - 528
    out["item_j2"] = str(item_j2)
    out["j2_matches_item_up_to_factor"] = sp.simplify(j2 / (-2) - item_j2 * t / 1) == 0 or \
        sp.simplify(sp.expand(j2) + 2 * t * item_j2) == 0
    item_j3 = 32 * t ** 2 - 285 * t + 232
    out["item_j3"] = str(item_j3)
    out["j3_ratio_to_item"] = str(sp.simplify(j3 / (t * item_j3)))
    roots = sp.solve(sp.Eq(item_j3, 0), t)
    out["item_j3_roots"] = [str(sp.nsimplify(x)) for x in roots]
    out["j3_integer_roots_0_8"] = [x for x in range(9) if item_j3.subs(t, x) == 0]
    out["j2_integer_roots_0_8"] = [x for x in range(9) if item_j2.subs(t, x) == 0]
    return out


res["w24_moments"] = w24_moments()


def w22_moments():
    v, b, k, r, lam = 22, 77, 6, 21, 5
    S = sp.Rational(b, r) * t
    out = {"S_of_t": str(S)}
    admissible = [x for x in range(k + 1) if sp.denom(sp.Rational(b * x, r)) == 1]
    out["integral_t_0_k"] = admissible
    out["item_arithmetic"] = {"77*C(3,2)": int(77 * math.comb(3, 2)),
                              "5*C(11,2)": int(5 * math.comb(11, 2)),
                              "equal": 77 * math.comb(3, 2) == 5 * math.comb(11, 2)}
    j2 = sp.expand(lam * C(11, 2) - b * C(t, 2))
    out["j2_at_t3"] = int(j2.subs(t, 3))
    out["j2_polynomial"] = str(j2)
    out["j2_roots"] = [str(x) for x in sp.solve(sp.Eq(j2, 0), t)]
    return out


res["w22_moments"] = w22_moments()


def plane_moment_arguments():
    out = {}
    for q in (2, 3, 5):
        v, b, k, r = q * q + q + 1, q * q + q + 1, q + 1, q + 1
        admissible = [x for x in range(k + 1) if (x * b) % r == 0]
        out[f"PG(2,{q})"] = {"integral_t": admissible,
                             "admissible_is_0_and_k": admissible == [0, k],
                             "gcd(b,r)": math.gcd(b, r)}
    for q in (2, 3):
        v, b, k, r = q * q, q * (q + 1), q, q + 1
        S = sp.Rational(b, r) * t   # = q t
        j2 = sp.expand(1 * C(S, 2) - b * C(t, 2))
        roots = [str(x) for x in sp.solve(sp.Eq(j2, 0), t)]
        out[f"AG(2,{q})"] = {"S_of_t": str(S), "j2": str(sp.factor(j2)), "roots": roots,
                             "admissible": [x for x in range(k + 1) if (x * b) % r == 0]}
    return out


res["plane_moments"] = plane_moment_arguments()


# ---------------------------------------------------------------- srg spectra
def spectrum_of(board_lines, v):
    adj = np.zeros((v, v), dtype=np.int64)
    for L in board_lines:
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                adj[L[a], L[b]] = 1
                adj[L[b], L[a]] = 1
    ev = np.linalg.eigvalsh(adj.astype(float))
    rounded = [round(x, 6) for x in ev]
    mult = {}
    for x in rounded:
        mult[x] = mult.get(x, 0) + 1
    return {"eigenvalues": {str(k): c for k, c in sorted(mult.items(), reverse=True)},
            "trace": round(float(sum(ev)), 6),
            "sum_sq": round(float(sum(x * x for x in ev)), 3),
            "v_times_k": int(adj.sum(axis=1)[0]) * v}


def spectra():
    out = {}
    pts, blocks = s10.board_doily()
    out["doily"] = spectrum_of(blocks, 15)
    for q in (3, 5, 7):
        pts, lines = s10.board_sp4(q)
        out[f"W(3,{q})"] = spectrum_of(lines, len(pts))
    return out


res["srg_spectra"] = spectra()


# ---------------------------------------------------------------- K1473 arithmetic
def k1473_arithmetic():
    checks = {
        "2*(5**2+1) == 52": 2 * (25 + 1) == 52,
        "156/52 == 3": 156 // 52 == 3,
        "52*6/2 == 156": 52 * 6 // 2 == 156,
        "156 == 5**3+5**2+5+1": 5 ** 3 + 5 ** 2 + 5 + 1 == 156,
        "1+(5+1)*(2-1) == 7": 1 + (5 + 1) * (2 - 1) == 7,
        "2*(5+1) == 12": 2 * (5 + 1) == 12,
        "52*31 == 1612": 52 * 31 == 1612,
        "52*7+104*12 == 1612": 52 * 7 + 104 * 12 == 1612,
        "1+(3+1)*(2-1) == 5": 1 + (3 + 1) * (2 - 1) == 5,
        "2*(3+1) == 8": 2 * (3 + 1) == 8,
        "20*13 == 260": 20 * 13 == 260,
        "20*5+20*8 == 260": 20 * 5 + 20 * 8 == 260,
        "2*(3**2+1) == 20": 2 * (9 + 1) == 20,
        "4*(7**2+1) == 200": 4 * (49 + 1) == 200,
        "400 == 8*50": 8 * 50 == 400,
        "7*(7**2+1)/2 == 175": 7 * (49 + 1) // 2 == 175,
        "1+7*8**2/2 == 225": 1 + 7 * 64 // 2 == 225,
        "26*6 == 156 (=|S|*lines-per-point)": 26 * 6 == 156,
    }
    return checks


res["k1473_arithmetic"] = k1473_arithmetic()
res["k1473_arithmetic_failures"] = [k for k, v in res["k1473_arithmetic"].items() if not v]

# ---------------------------------------------------------------- DFS replication
try:
    rep = json.load(open(HERE / "dfs_replication.json", encoding="utf8"))
    res["dfs_replication"] = rep
    res["dfs_replication"]["matches_item"] = {
        "t1_nodes_1253": rep["t1"]["nodes"] == 1253,
        "t1_solutions_0": rep["t1"]["solutions_found"] == 0,
        "t2_nodes_375389": rep["t2"]["nodes"] == 375389,
        "t2_solutions_1": rep["t2"]["solutions_found"] == 1,
        "t2_seconds_close_to_114": abs(rep["t2"]["seconds"] - 114) / 114 < 0.10,
    }
except FileNotFoundError:
    res["dfs_replication"] = None

OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf8")
print(json.dumps(res, indent=1, ensure_ascii=False))
print("\nwrote", OUT)
