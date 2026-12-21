"""LP relaxation of the reduced p3_01 quotient system, exactly.

Round 38 recorded that the LP relaxation of the *unforced* full model is
feasible in all twelve cells, so no Farkas certificate exists there.  That
statement is about the unforced model.  K1736's fixed-line forcing removes all
ten fixed points of the surviving class p3_01, and the reduced system is much
smaller, so the question has to be asked again -- and if the reduced LP is
infeasible, the dual multipliers give a Farkas certificate that can be checked
in exact rational arithmetic.  Such a certificate is a proof, unlike HiGHS's
floating-point verdict (K1717).

Certificate format.  If y is a rational vector with (A^T y) >= 0 componentwise
and b^T y < 0, then no x >= 0 can satisfy A x = b: it would force
0 <= (A^T y)^T x = y^T A x = y^T b < 0.  The x <= 1 bounds are not even needed.
This script searches for y with HiGHS, then re-verifies the candidate exactly
with Fraction, and additionally reports the true per-equation weight profile
of the reduced system.

Output: output/p3_01_lp.json
"""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

import quotient as Q

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def load_reps():
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]
    return reps


def build(name):
    reps = load_reps()
    return Q.model_for(name, reps[name], q=7, m=3, verbose=False, force=True)


def profile(mod, size_rhs=150):
    """Per-equation weight profile, with the size equation identified by rhs."""
    prof = Counter()
    for rhs, terms in mod.cons:
        ws = tuple(sorted(w for _v, w in terms))
        prof[(rhs, ws)] += 1
    return {"rhs=%d weights=%s" % k: v for k, v in sorted(prof.items())}


def per_variable(mod):
    """For each variable: the multiset of weights it appears with."""
    occ = {}
    for _rhs, terms in mod.cons:
        for v, w in terms:
            occ.setdefault(v, []).append(w)
    return occ


def lp_probe(name):
    mod, info, _geo = build(name)
    if mod.trivial_fail:
        return {"name": name, "verdict": "trivial_fail", "exact": True}
    n = mod.nvars
    rows, cols, vals = [], [], []
    b = []
    for i, (rhs, terms) in enumerate(mod.cons):
        b.append(rhs)
        for v, w in terms:
            rows.append(i)
            cols.append(v)
            vals.append(w)
    A = csr_matrix((vals, (rows, cols)), shape=(len(mod.cons), n))
    res = linprog(c=np.zeros(n), A_eq=A, b_eq=np.array(b, dtype=float),
                  bounds=[(0, 1)] * n, method="highs")
    out = {"name": name, "order": info["order"], "nvars": n,
           "ncons": len(mod.cons), "lp_status": int(res.status),
           "lp_message": res.message}
    if res.status == 0:
        x = res.x
        out["verdict"] = "LP feasible"
        out["n_fractional"] = int(np.sum((x > 1e-9) & (x < 1 - 1e-9)))
        out["sum_x"] = float(np.sum(x))
        return out

    # infeasible: try to certify with the dual multipliers
    out["verdict"] = "LP reported infeasible"
    y = None
    try:
        y = np.asarray(res.eqlin.marginals, dtype=float)
    except Exception as exc:  # noqa: BLE001
        out["marginals_error"] = repr(exc)
    if y is None or y.size != len(b):
        out["certificate"] = "unavailable (no equalities marginals)"
        return out

    Afull = A.toarray()
    cert = verify_farkas(Afull, b, y)
    out["certificate"] = cert
    out["exact"] = cert.get("ok", False)
    return out


def verify_farkas(A, b, y, max_den=10 ** 6):
    """Round y to rationals and check A^T y >= 0 and b^T y < 0 exactly."""
    yq = [Fraction(v).limit_denominator(max_den) for v in y]
    n = A.shape[1]
    z = [sum(yq[i] * int(A[i][j]) for i in range(len(yq))) for j in range(n)]
    rhs = sum(yq[i] * int(b[i]) for i in range(len(b)))
    ok = all(v >= 0 for v in z) and rhs < 0
    return {"ok": bool(ok), "min_zy": str(min(z)), "bTy": str(rhs),
            "n_positive_zy": int(sum(1 for v in z if v > 0)),
            "n_zero_zy": int(sum(1 for v in z if v == 0)),
            "max_denominator": str(max(q.denominator for q in yq)),
            "y": [str(q) for q in yq]}


def main():
    OUT.mkdir(exist_ok=True)
    out = []
    for name in ("p3_01", "p5_02", "q7_22a"):
        mod, info, _geo = build(name)
        prof = profile(mod)
        occ = per_variable(mod)
        wsum = Counter()
        for v, ws in occ.items():
            wsum[tuple(sorted(ws))] += 1
        r = lp_probe(name)
        r["weight_profile"] = prof
        r["variable_signatures"] = {"%s" % (list(k),): v for k, v in
                                    sorted(wsum.items())}
        r["n_variables_by_signature"] = len(wsum)
        out.append(r)
        print(f"[{name}] {r['verdict']}  lp_status={r['lp_status']}")
        for k, v in prof.items():
            print(f"    {v:>4} x  {k}")
        for k, v in sorted(wsum.items(), key=lambda kv: -kv[1]):
            print(f"    {v:>4} vars with weight multiset {list(k)}")
        if "certificate" in r and isinstance(r["certificate"], dict):
            print(f"    Farkas ok={r['certificate'].get('ok')} "
                  f"bTy={r['certificate'].get('bTy')}")
    json.dump(out, open(OUT / "p3_01_lp.json", "w"), indent=1)


if __name__ == "__main__":
    main()
