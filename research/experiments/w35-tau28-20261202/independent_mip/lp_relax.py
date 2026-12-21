"""LP-relaxation test for the K = 28 model.

If the *linear* relaxation of a model that contains every 28-point blocking set is
infeasible, then no 28-point blocking set exists (the integer feasible set is a subset of
the LP feasible set).  That would be a proof obtained in milliseconds, so it is tested for
each of the variant models (a), (b), (d), all with integrality dropped.

The same is done for the K = 26 control (cap <= 1), where the LP is *not* expected to be
infeasible (it is the ovoid question), which shows the LP test is not trivially strong.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

import mip28

HERE = Path(__file__).resolve().parent
VERDICT = {0: "optimal (LP feasible)", 1: "limit", 2: "INFEASIBLE", 3: "unbounded", 4: "error"}


def lp(name, K, pairs=False, profile=False, fix0=None):
    c, A, lo, hi, nv, blocks = mip28.build_model(K, pairs=pairs, profile=profile, fix0=fix0)
    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lo, hi),
               integrality=np.zeros(nv),           # <-- LP relaxation
               bounds=Bounds(0.0, 1.0),
               options={"time_limit": 120.0, "disp": False, "presolve": True})
    secs = time.time() - t0
    out = {"name": name, "K": K, "blocks": blocks, "nvars": int(nv),
           "status": int(res.status), "verdict": VERDICT.get(int(res.status)),
           "message": str(res.message), "seconds": round(secs, 3),
           "fun": None if res.fun is None else float(res.fun)}
    if res.x is not None:
        out["n_frac"] = int(sum(1 for v in res.x if 1e-6 < v < 1 - 1e-6))
        out["sum_x"] = float(np.sum(res.x[:mip28.NPT]))
        out["max_line_load"] = float(max(np.sum(res.x[:mip28.NPT][list(L)]) for L in mip28.LINES))
    (HERE / f"lp_{name}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("%-12s K=%2d status=%d %-24s %6.2fs %s" % (
        name, K, out["status"], out["message"][:24], secs,
        "" if res.x is None else "sum_x=%.3f frac=%d maxline=%.3f" % (
            out["sum_x"], out["n_frac"], out["max_line_load"])), flush=True)
    return out


def main():
    results = {}
    results["a_lp"] = lp("a", 28)
    results["b_lp"] = lp("b", 28, pairs=True)
    results["d_lp"] = lp("d", 28, profile=True)
    results["c_lp"] = lp("c", 28, pairs=True, fix0=0)
    results["ctrl26_lp"] = lp("ctrl26", 26)
    (HERE / "lp_relax.json").write_text(json.dumps(results, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
