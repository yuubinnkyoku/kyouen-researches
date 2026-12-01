"""Probe the pair-counting identities that justify the cut E <= 18 used in the MIP.

Definitions for a point set C of size K in W(3,5):
  k_L  = |C cap L|,  e_L = k_L - 1,   X = sum_L e_L = 6K - 156
  E    = sum_L C(k_L,2)  (# collinear pairs in C)
  e(x) = sum_{L through x} e_L   (= d_x for x in C, = n_x - 6 for x not in C)
  cherries = sum_{x in C} C(d_x,2),  Q' = sum_{x not in C} C(n_x-6,2)
  sum_meeting = sum over MEETING pairs of lines of e_L e_L'
  sum_all     = sum over ALL pairs of lines of e_L e_L' = (X^2 - sum e_L^2)/2

Identity chain claimed in the sibling run (w35-close-k1-tau-20261201/independent_tau):
  (I1) sum_x C(e(x),2) = 4E + 6(C(K,2)-E) - [15*(156-K) + 6T + Q']  ... via two counts
  (I2) sum_x C(e(x),2) = cherries + Q'
  (I3) sum_x C(e(x),2) = sum_meeting + 6*sum_L C(e_L,2)
  (I4) sum_L C(e_L,2) = E - X
  (I5) sum_meeting <= sum_all = (X^2 - (2E-X))/2
The probe evaluates every quantity independently and reports which equalities/inequalities
actually hold, on random 28-sets and on a deliberately "bad" structured 28-set.
"""
from __future__ import annotations

import itertools
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOARD = HERE.parent.parent / "w35-close-k1-tau-20261201" / "independent_tau" / "board.txt"


def read_board(path):
    toks = path.read_text(encoding="utf-8").split()
    npt, nln = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    lines = [tuple(vals[i * 6:(i + 1) * 6]) for i in range(nln)]
    return npt, nln, lines


NPT, NLN, LINES = read_board(BOARD)


def stats(C):
    S = set(C)
    K = len(S)
    k = [len(S & set(L)) for L in LINES]
    e = [v - 1 for v in k]
    X = sum(e)
    E = sum(v * (v - 1) // 2 for v in k)
    # e(x) per point
    ex = [0] * NPT
    for L, ev in zip(LINES, e):
        for p in L:
            ex[p] += ev
    sum_ex_c2 = sum(v * (v - 1) // 2 for v in ex)
    d = {p: 0 for p in S}
    n = {}
    for L in LINES:
        for p in L:
            if p in S:
                d[p] += len(S & set(L)) - 1
            else:
                n[p] = n.get(p, 0) + len(S & set(L))
    cherries = sum(v * (v - 1) // 2 for v in d.values())
    Qp = sum((v - 6) * (v - 7) // 2 for v in n.values())
    Q = sum(v * (v - 1) // 2 for v in n.values())
    T = sum(v - 6 for v in n.values())
    # line-pair sums
    sum_all = (X * X - sum(v * v for v in e)) / 2.0
    meeting = set()
    for p in range(NPT):
        through = [i for i, L in enumerate(LINES) if p in L]
        for a, b in itertools.combinations(through, 2):
            meeting.add((a, b))
    sum_meeting = sum(e[a] * e[b] for a, b in meeting)
    sum_eL_c2 = sum(v * (v - 1) // 2 for v in e)
    return {
        "K": K, "X": X, "E": E,
        "sum_ex_c2": sum_ex_c2,
        "cherries_plus_Qp": cherries + Qp,
        "cherries_plus_Q": cherries + Q,
        "lhs_pairwise": 4 * E + 6 * (K * (K - 1) // 2 - E),
        "sum_meeting": sum_meeting,
        "sum_all": sum_all,
        "sum_eL_c2": sum_eL_c2,
        "tenE_minus_84": 10 * E - 84,
        "Qp": Qp, "cherries": cherries, "T": T, "Q": Q,
        "I2_holds": sum_ex_c2 == cherries + Qp,
        "I3_holds": sum_ex_c2 == sum_meeting + 6 * sum_eL_c2,
        "I4_holds": sum_eL_c2 == E - X,
        "I5_holds": sum_meeting <= sum_all + 1e-9,
        "I1_holds": sum_ex_c2 == 10 * E - 84,
    }


def main():
    out = {}
    # structured bad set: 4 disjoint lines + 4 further points
    spread_lines = []
    used = set()
    for L in LINES:                      # greedy exact cover -> a spread
        if not (set(L) & used):
            spread_lines.append(L)
            used |= set(L)
        if len(used) == NPT:
            break
    assert len(spread_lines) == 26 and len(used) == NPT
    C0 = sorted(set().union(*map(set, spread_lines[:4])))
    rest = [p for p in range(NPT) if p not in set(C0)][:4]
    structured = sorted(set(C0) | set(rest))
    out["spread_size"] = len(spread_lines)
    out["structured_28"] = stats(structured)

    random.seed(20261202)
    rs = [stats(random.sample(range(NPT), 28)) for _ in range(3)]
    out["random_28"] = rs
    out["random_summary"] = {
        "I1_all": all(r["I1_holds"] for r in rs),
        "I2_all": all(r["I2_holds"] for r in rs),
        "I3_all": all(r["I3_holds"] for r in rs),
        "I4_all": all(r["I4_holds"] for r in rs),
        "I5_all": all(r["I5_holds"] for r in rs),
        "E_values": [r["E"] for r in rs],
        "max_E": max(r["E"] for r in rs),
    }
    out["witness29_minus_one"] = stats(
        [p for p in [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
                     90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141] if p != 1]
    )
    (HERE / "probe_identity.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for key in ("structured_28", "witness29_minus_one"):
        print(key, json.dumps({k: v for k, v in out[key].items()}, indent=1))
    print("random_summary", json.dumps(out["random_summary"], indent=1))
    for r in rs:
        print("random E=%d sum_ex_c2=%d 10E-84=%d sum_meeting=%s sum_all=%s" %
              (r["E"], r["sum_ex_c2"], r["tenE_minus_84"], r["sum_meeting"], r["sum_all"]))


if __name__ == "__main__":
    main()
