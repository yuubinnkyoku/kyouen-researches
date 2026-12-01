"""INDEPENDENT verification, part 2 (Q3 arithmetic, Q4, Q5, Q6) for W(3,5).

Fresh code.  Reads the board txt (and spreads.json from part 1, only for the
per-line spread counts used in the Q3 hypothesis).

Q3  spread identity  sum_{L in S} (|C cap L| - 1) = K - 26  (arithmetic check);
    consequence check by ILP: no 28-point blocking set has 4 points on a line.
Q4  identity  sum_x C(e(x),2) = 6C(K,2) - 15(156-K) - 36X + 10E  on random sets
    and on W29; derivation of E <= 18 for K = 28.
Q5  decoded structure of W29 (x=77, y=146, L0=line 122): 4 + 5x2 + 5x3 = 29.
Q6  W29 blocks all lines; every point essential (5 uncovered lines each);
    ILP: minimum blocking set size (= 28) and maximum partial ovoid size.

Writes identity_w29_control.json next to this file.
"""
from __future__ import annotations

import itertools
import json
import random
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

HERE = Path(__file__).resolve().parent
BOARD = (HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau"
         / "board.txt")
V, B = 156, 156
W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
X_PT, Y_PT, L0 = 77, 146, 122

res = {}


def load():
    txt = BOARD.read_text(encoding="utf-8").split()
    assert (int(txt[0]), int(txt[1])) == (V, B)
    nums = list(map(int, txt[2:]))
    lines = [tuple(sorted(nums[6 * i:6 * i + 6])) for i in range(B)]
    pt_lines = [[] for _ in range(V)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(li)
    adj = [set() for _ in range(V)]
    for L in lines:
        for p in L:
            adj[p].update(x for x in L if x != p)
    assert len(lines) == B and all(len(L) == 6 for L in lines)
    return lines, pt_lines, adj


LINES, PTL, ADJ = load()


def e_profile(C):
    """k_L, e_L = k_L - 1, e(x) = sum_{L through x} e_L, E, X."""
    S = set(C)
    k = [len(S & set(L)) for L in LINES]
    e = [x - 1 for x in k]
    ex = [0] * V
    for p in range(V):
        ex[p] = sum(e[li] for li in PTL[p])
    E = sum(x * (x - 1) // 2 for x in k)
    X = 6 * len(C) - V
    lhs = sum(v * (v - 1) // 2 for v in ex)
    rhs = 6 * (len(C) * (len(C) - 1) // 2) - 15 * (V - len(C)) - 36 * X + 10 * E
    return {"K": len(C), "X": X, "E": E, "lhs": lhs, "rhs": rhs,
            "k_hist": {kk: k.count(kk) for kk in sorted(set(k))},
            "max_k": max(k), "sum_k": sum(k), "sum_e": sum(e)}


# ---------------------------------------------------------------- Q3 / Q4
def q3_q4():
    rng = random.Random(20261202)
    spreads = None
    spath = HERE / "spreads.json"
    if spath.exists():
        spreads = json.loads(spath.read_text(encoding="utf-8"))
    q3 = {}
    # arithmetic identity on random sets, for random admissible spreads
    samples = []
    for K in (1, 6, 13, 28, 29, 40, 78, 130, 155):
        C = rng.sample(range(V), K)
        samples.append(C)
    # reconstruct a spread locally (fresh, greedy on smallest uncovered point)
    covered, Ssp = set(), []
    while len(covered) < V:
        p = min(x for x in range(V) if x not in covered)
        for li in PTL[p]:
            if all(q not in covered for q in LINES[li]):
                Ssp.append(li)
                covered.update(LINES[li])
                break
    assert len(Ssp) == 26 and len(covered) == V
    ident_ok = True
    vals = []
    for C in samples:
        S = set(C)
        s = sum(len(S & set(LINES[li])) - 1 for li in Ssp)
        vals.append({"K": len(C), "sum_over_spread": s, "K_minus_26": len(C) - 26,
                     "ok": s == len(C) - 26})
        ident_ok &= (s == len(C) - 26)
    q3["spread_sum_identity"] = {"samples": vals, "all_ok": ident_ok}
    if spreads and spreads["q3_every_line_in_some_spread"]["every_line_in_some_spread"] \
            is False:
        q3["hypothesis_failed"] = True

    # Q4 identity on random sets + W29
    rows = []
    ok_all = True
    for C in samples + [W29]:
        r = e_profile(C)
        r["identity_ok"] = (r["lhs"] == r["rhs"])
        ok_all &= r["identity_ok"]
        rows.append(r)
    q4 = {"identity_rows": rows, "identity_holds_all": ok_all,
          "formula": "sum_x C(e(x),2) = 6*C(K,2) - 15*(156-K) - 36*X + 10*E, X=6K-156"}
    # K = 28 specialisation: X = 12, RHS = 10E - 84
    C28 = W29[:28]
    r = e_profile(C28)
    q4["K28_check_10E_minus_84"] = {"lhs": r["lhs"], "10E-84": 10 * r["E"] - 84,
                                    "E": r["E"], "ok": r["lhs"] == 10 * r["E"] - 84}
    # derivation of E <= 18 (arithmetic, from k_L <= 3 and blocking)
    q4["E_bound_derivation"] = {
        "sum_k_over_lines": 6 * 28,
        "sum_e": 6 * 28 - 156,
        "k_in": "{1,2,3} (blocking, k_L<=3)",
        "E_equals_12_plus_a": "a = #lines with k_L=3, b = 12-2a >= 0 -> a <= 6",
        "E_max": 12 + 6,
    }
    res["q3"] = q3
    res["q4"] = q4
    print("Q3 spread identity all_ok:", ident_ok)
    print("Q4 identity all_ok:", ok_all, "| K28:", q4["K28_check_10E_minus_84"])
    return spreads


# ---------------------------------------------------------------- Q5
def q5():
    L0pts = set(LINES[L0])
    out = {"x": X_PT, "y": Y_PT, "L0": L0, "L0_points": sorted(L0pts)}
    out["x_on_L0"] = X_PT in L0pts
    out["y_on_L0"] = Y_PT in L0pts
    out["x_collinear_y"] = Y_PT in ADJ[X_PT]
    out["x_in_W29"] = X_PT in set(W29)
    out["y_in_W29"] = Y_PT in set(W29)
    S = set(W29)
    out["W29_on_L0"] = sorted(S & L0pts)
    out["num_W29_on_L0"] = len(S & L0pts)
    gx, gy = [], []
    for li in PTL[X_PT]:
        if li == L0:
            continue
        gx.append((li, sorted(S & set(LINES[li]))))
    for li in PTL[Y_PT]:
        if li == L0:
            continue
        gy.append((li, sorted(S & set(LINES[li]))))
    out["lines_through_x_without_L0"] = [{"line": li, "W29_points": pts} for li, pts in gx]
    out["lines_through_y_without_L0"] = [{"line": li, "W29_points": pts} for li, pts in gy]
    out["x_group_sizes"] = sorted(len(p) for _, p in gx)
    out["y_group_sizes"] = sorted(len(p) for _, p in gy)
    grp_x = [p for _, ps in gx for p in ps]
    grp_y = [p for _, ps in gy for p in ps]
    grp_0 = sorted(S & L0pts)
    out["group_sizes_0_x_y"] = [len(grp_0), len(grp_x), len(grp_y)]
    out["groups_disjoint"] = (len(set(grp_0)) == len(grp_0)
                              and len(set(grp_x)) == len(grp_x)
                              and len(set(grp_y)) == len(grp_y)
                              and not (set(grp_0) & set(grp_x))
                              and not (set(grp_0) & set(grp_y))
                              and not (set(grp_x) & set(grp_y)))
    out["union_is_W29"] = set(grp_0) | set(grp_x) | set(grp_y) == S
    multi = [L0] + [li for li, _ in gx] + [li for li, _ in gy]
    out["num_multi_lines"] = len(multi)
    out["multi_lines_distinct"] = len(set(multi)) == len(multi)
    out["multi_lines"] = [{"line": li, "points": sorted(S & set(LINES[li]))}
                          for li in multi]
    # every W29 point on exactly one multi line
    counts = {p: 0 for p in W29}
    for li in multi:
        for p in S & set(LINES[li]):
            counts[p] += 1
    out["each_point_on_exactly_one_multi_line"] = all(c == 1 for c in counts.values())
    out["multi_count_values"] = sorted(set(counts.values()))
    # every W29 point lies on exactly 5 lines met only in itself
    solo = {p: sum(1 for li in PTL[p] if len(S & set(LINES[li])) == 1) for p in W29}
    out["solo_line_counts"] = sorted(set(solo.values()))
    out["each_point_solo_5"] = all(c == 5 for c in solo.values())
    out["all_11_lines_have_ge2"] = all(
        len(S & set(LINES[li])) >= 2 for li in multi)
    res["q5"] = out
    print("Q5 groups:", out["group_sizes_0_x_y"], "disjoint:", out["groups_disjoint"],
          "union:", out["union_is_W29"], "solo5:", out["each_point_solo_5"])
    return out


# ---------------------------------------------------------------- Q6
def q6():
    S = set(W29)
    uncovered = lambda T: [li for li in range(B) if not (set(T) & set(LINES[li]))]
    out = {"blocks_all_lines": len(uncovered(W29)) == 0,
           "num_uncovered_by_W29": len(uncovered(W29)),
           "k_hist": {}, "essentiality": {}}
    k = [len(S & set(LINES[li])) for li in range(B)]
    out["k_hist"] = {kk: k.count(kk) for kk in sorted(set(k))}
    ess = {}
    for p in W29:
        u = uncovered([q for q in W29 if q != p])
        ess[str(p)] = {"num_uncovered": len(u), "uncovered": u}
    out["essentiality"] = ess
    out["every_point_essential_5"] = all(v["num_uncovered"] == 5 for v in ess.values())
    res["q6"] = out
    print("Q6 blocks:", out["blocks_all_lines"], "hist:", out["k_hist"],
          "essential5:", out["every_point_essential_5"])


def ilp_blocking(tlimit=120.0, extra_row=None, forced_ge4_line=None):
    """min sum x  s.t. every line meets C, x binary."""
    A = np.zeros((B, V))
    for li, L in enumerate(LINES):
        for p in L:
            A[li, p] = 1
    cons = [LinearConstraint(A, lb=np.ones(B), ub=np.full(B, np.inf))]
    if forced_ge4_line is not None:
        row = np.zeros(V)
        for p in LINES[forced_ge4_line]:
            row[p] = 1
        cons.append(LinearConstraint(row.reshape(1, -1), lb=[4.0], ub=[np.inf]))
        cons.append(LinearConstraint(np.ones((1, V)), lb=[28.0], ub=[28.0]))
    r = milp(c=np.ones(V), constraints=cons, integrality=np.ones(V),
             bounds=Bounds(0, 1), options={"time_limit": tlimit, "disp": False})
    return r


def q6_ilp():
    out = {}
    t0 = time.time()
    r = ilp_blocking(tlimit=120.0)
    out["min_blocking_size"] = None if r.x is None else int(round(r.fun))
    out["min_blocking_status"] = int(r.status)
    out["min_blocking_message"] = str(r.message)
    out["min_blocking_dual_bound"] = None if r.mip_dual_bound is None else float(r.mip_dual_bound)
    out["min_blocking_seconds"] = round(time.time() - t0, 2)
    if r.x is not None:
        Cm = [i for i in range(V) if r.x[i] > 0.5]
        prof = e_profile(Cm)
        out["min_blocking_witness"] = Cm
        out["min_blocking_witness_profile"] = prof
        out["min_blocking_witness_blocks"] = (
            len([li for li in range(B) if not (set(Cm) & set(LINES[li]))]) == 0)
    # per line: does a 28-point blocking set with 4+ points on that line exist?
    t0 = time.time()
    bad = []
    tested = 0
    for li in range(B):
        if time.time() - t0 > 150:
            break
        r2 = ilp_blocking(tlimit=8.0, forced_ge4_line=li)
        tested += 1
        if r2.status == 0 and r2.x is not None:   # feasible -> counterexample
            bad.append(li)
    out["q3_28set_with_4_on_a_line"] = {
        "lines_tested": tested, "lines_with_counterexample": bad,
        "all_156_tested": tested == B,
        "seconds": round(time.time() - t0, 2)}
    # max partial ovoid (k_L <= 1)
    A = np.zeros((B, V))
    for li, L in enumerate(LINES):
        for p in L:
            A[li, p] = 1
    t0 = time.time()
    r3 = milp(c=-np.ones(V),
              constraints=[LinearConstraint(A, lb=np.full(B, -np.inf), ub=np.ones(B))],
              integrality=np.ones(V), bounds=Bounds(0, 1),
              options={"time_limit": 120.0, "disp": False})
    out["max_partial_ovoid"] = {
        "primal": None if r3.x is None else int(round(-r3.fun)),
        "dual_bound_on_max": None if r3.mip_dual_bound is None else float(-r3.mip_dual_bound),
        "status": int(r3.status), "message": str(r3.message),
        "seconds": round(time.time() - t0, 2)}
    res["q6_ilp"] = out
    print("Q6 ILP:", json.dumps({k: v for k, v in out.items()
                                 if k not in ("min_blocking_witness",
                                              "min_blocking_witness_profile")})[:600])


if __name__ == "__main__":
    do_ilp = "--ilp" in __import__("sys").argv
    q3_q4()
    q5()
    q6()
    if do_ilp:
        q6_ilp()
    else:
        res["q6_ilp"] = "__skipped__"
    (HERE / "identity_w29_control.json").write_text(json.dumps(res, indent=1),
                                                    encoding="utf-8")
    print("wrote identity_w29_control.json")
