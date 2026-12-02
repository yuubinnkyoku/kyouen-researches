"""Audit 2: are the "excess identity" and the "1 point per spread class + m extras"
the same linear functional as sum_p x_p = k ?  Algebraic + LP invariance check.
"""
import json
import sys
import numpy as np
from pathlib import Path
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402
from lp_audit import Model, spread_milp  # noqa: E402


def run(q, k):
    g = build(q)
    M = Model(g)
    A, n, nL = g["A"], g["n"], g["nL"]
    out = {"q": q, "k": k}
    # (1) excess row is exactly (q+1) * cardinality row
    excess = np.zeros(n)
    for L in g["lines"]:
        excess[list(L)] += 1.0
    out["excess_row = (q+1)*ones"] = bool(np.allclose(excess, (q + 1) * np.ones(n)))
    out["excess_row_scalar"] = float(excess[0])
    lhs_const = nL  # sum_L 1
    out["excess_LHS"] = f"sum_L(|C cap L|-1) = {q+1}*|C| - {lhs_const}"
    out["excess_RHS_at_k"] = (q + 1) * k - lhs_const
    out["excess_RHS_formula"] = f"{q+1}*{k} - {lhs_const} = {(q+1)*k - lhs_const}"
    # (2) spread classes: sum over classes of |C cap class| = |C| identically
    sp = spread_milp(g)
    cls = [int(v) for v in np.flatnonzero(sp)] if sp is not None else []
    out["spread_classes"] = len(cls)
    if cls:
        rng = np.random.default_rng(0)
        maxdev = 0.0
        for _ in range(20):
            x = rng.random(n)
            tot = sum(g["A"][li] @ x for li in cls)
            maxdev = max(maxdev, abs(tot - x.sum()))
        out["max_|sum_class_loads - sum_x|"] = float(maxdev)
        out["class_rows_are_cover_rows"] = all(
            any(tuple(g["lines"][li]) == tuple(L) for L in g["lines"]) for li in cls)
    # (3) LP invariance: add both constraint families on top of the strongest LP
    base = M.solve(cover=True, spread=True, perp=True, card_eq=k, x0=0)
    extra = []
    # excess identity row (as equality, moved to <=/-form for A_ub is awkward; use two <=)
    er = (q + 1) * np.ones(n)
    extra.append((-er.reshape(1, -1), np.array([-(q + 1) * k]), "excess_ge"))
    extra.append((er.reshape(1, -1), np.array([(q + 1) * k]), "excess_le"))
    for li in cls:                     # "1 point per spread class"
        row = -g["A"][li].reshape(1, -1).astype(float)
        extra.append((row, np.array([-1.0]), "spreadclass1"))
    aug = M.solve(cover=True, spread=True, perp=True, card_eq=k, x0=0, extra=extra)
    out["base_obj"] = base["obj"]
    out["augmented_obj"] = aug["obj"]
    out["obj_delta"] = (None if base["obj"] is None or aug["obj"] is None
                        else float(abs(base["obj"] - aug["obj"])))
    out["same_optimum"] = out["obj_delta"] is not None and out["obj_delta"] < 1e-7
    # (4) the only genuinely new per-line content: |C cap L| <= k - q^2 (spread cut + |C|=k)
    out["per_line_cap_from_spread_cut"] = k - q * q
    return out


if __name__ == "__main__":
    res = {}
    for (q, k) in [(7, 53), (7, 54), (5, 28), (3, 10)]:
        r = run(q, k)
        res[f"q{q}_k{k}"] = r
        print(f"q={q} k={k}: excess row scalar={r['excess_row_scalar']} "
              f"excess RHS={r['excess_RHS_at_k']} (= {q+1}*{k}-{q*(q*q+q+1)+q*(q+1)+1+0}) | "
              f"spread classes={r['spread_classes']} maxdev={r.get('max_|sum_class_loads - sum_x|')} | "
              f"LP base={r['base_obj']} augmented={r['augmented_obj']} delta={r['obj_delta']} | "
              f"cap={r['per_line_cap_from_spread_cut']}")
    Path(HERE / "claim2_audit.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print("wrote claim2_audit.json")
