"""The polar-line calibration trap: an equality that looks valid, is not, and would
"prove" the non-existence of m-ovoids that provably exist.

Every m-ovoid of W(3,q) satisfies, for an isotropic line L,

    sum_{p in L} x_p = m .                                                    (ISO)

A polar (non-isotropic) line L also carries m points *on average*: each point lies on
q^2 polar lines and there are q^2(q^2+1) of them, so the mean of |S & L| is
m(q^2+1) q^2 / (q^2(q^2+1)) = m.  The average therefore agrees, which makes the
strengthening

    sum_{p in L} x_p = m   for every polar line L                            (POL, FALSE)

look harmless.  It is not: combined with (ISO) in the degree-2 relaxation it reads

    (q+1) alpha = m delta        [p in L^perp, p not in L: all q+1 points of L are perp to p]
    q alpha     = (m-1) delta    [p on L]

whose residual is -m(q+1-m)/(q(q+1)) != 0 for 1 <= m <= q.  So (POL) is incompatible
with *every* nontrivial m-ovoid, in particular with the (5,2), (5,3) and (7,2) ovoids
that exist.  This script refutes (POL) three ways:

  1. algebraically (the residual above, and the forced m = q+1);
  2. by exhibiting stored/fresh witnesses whose polar-line histogram is spread out
     (mean m, but values below and above m), so (POL) fails pointwise;
  3. by solving the (POL)-augmented integer system at (5,3) and (7,2): infeasible,
     although the unaugmented system has the witnesses of (2).

Contrast: the *inequality* |S & L| <= 2m (Theorem PP, K1579) is valid and is checked
here on the same witnesses.  Inequality: keep.  Equality: discard.

Usage: python polar_trap.py [--out out.json]
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
GEOM = HERE.parents[1] / "w37-polar-line-histogram-20261203/scripts"
sys.path.insert(0, str(GEOM))
from w37geom import build  # noqa: E402

REPO = HERE.parents[3]
AUDIT = REPO / "research/experiments/w37-k53-20261202/independent_audit101"


def incidences(lines, n):
    rows, cols, data, ptr = [], [], [], [0]
    for L in lines:
        for p in sorted(L):
            cols.append(p)
            data.append(1.0)
        ptr.append(len(cols))
    A = csr_matrix((data, cols, ptr), shape=(len(lines), n))
    return A


def solve_movoid(q, m, polar_equalities=False, time_limit=60.0):
    """0/1 feasibility for an m-ovoid, optionally with the FALSE polar equalities."""
    pts, iso, pol = build(q)
    n = len(pts)
    v = (q + 1) * (q * q + 1)
    Aiso = incidences(iso, n)
    blocks = [Aiso]
    lb = [m] * Aiso.shape[0]
    ub = [m] * Aiso.shape[0]
    if polar_equalities:
        Apol = incidences(pol, n)
        blocks.append(Apol)
        lb += [m] * Apol.shape[0]
        ub += [m] * Apol.shape[0]
    blocks.append(csr_matrix(np.ones((1, n))))
    lb.append(m * (q * q + 1))
    ub.append(m * (q * q + 1))
    A = csr_matrix(np.vstack([B.toarray() for B in blocks]))
    res = milp(
        c=np.zeros(n),
        constraints=LinearConstraint(A, np.array(lb), np.array(ub)),
        integrality=np.ones(n),
        bounds=Bounds(np.zeros(n), np.ones(n)),
        options={"time_limit": time_limit, "disp": False},
    )
    return res, (pts, iso, pol)


def polar_histogram(witness, pol, q):
    counts = [len(set(witness) & set(L)) for L in pol]
    return Counter(counts), counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE.parent / "output" / "polar_trap.json"))
    args = ap.parse_args()

    report = {"algebra": {
        "residual_of_POL_plus_ISO": "-m(q+1-m)/(q(q+1))",
        "POL_forces": "m = q+1   (i.e. every nontrivial m-ovoid is refuted)",
        "note": "verified symbolically in level1_closure.py: false_polar_forces_m_eq_q_plus_1",
    }, "witnesses": [], "trap_models": []}

    # ---- (2) witnesses and their polar-line histograms -------------------------
    stored = json.loads((AUDIT / "audit_movoid_q7_m2_verified.json").read_text(encoding="utf-8"))
    cases = [(7, 2, stored["2ovoid_points"])]

    res53, geom53 = solve_movoid(5, 3)
    assert res53.status == 0 and res53.x is not None, res53.message
    w53 = [i for i, x in enumerate(res53.x) if x > 0.5]
    cases.append((5, 3, w53))

    for q, m, wit in cases:
        pts, iso, pol = build(q)
        wt = set(wit)
        ok = all(len(wt & set(L)) == m for L in iso)
        hist, counts = polar_histogram(wt, pol, q)
        mean = sum(counts) / len(counts)
        assert ok, "witness is not an m-ovoid"
        assert abs(mean - m) < 1e-12, (mean, m)
        spread = {int(j): int(hist[j]) for j in sorted(hist)}
        entry = {
            "q": q, "m": m, "size": len(wt), "is_m_ovoid": ok,
            "polar_lines": len(pol), "polar_mean": mean,
            "polar_histogram": spread,
            "max_on_polar_line": max(spread),
            "POL_holds": set(spread) == {m},
            "inequality_2m_holds": max(spread) <= 2 * m,
        }
        print(f"q={q} m={m}: witness size {len(wt)}, polar histogram {spread}, "
              f"mean {mean}, POL holds: {entry['POL_holds']}")
        assert entry["inequality_2m_holds"]
        assert not entry["POL_holds"], "POL should fail on a real witness"
        report["witnesses"].append(entry)

    # ---- (3) the (POL)-augmented integer systems are infeasible ---------------
    for q, m in [(5, 3), (7, 2)]:
        res, _ = solve_movoid(q, m, polar_equalities=True, time_limit=120.0)
        feasible = res.status == 0 and res.x is not None
        print(f"trap model (q,m)=({q},{m}): feasible={feasible} status={res.status} {res.message[:70]}")
        assert not feasible, f"POL-augmented system was feasible at ({q},{m}) -- trap analysis is wrong"
        report["trap_models"].append({"q": q, "m": m, "feasible_with_POL": feasible,
                                      "status": int(res.status), "message": str(res.message)[:200]})

    report["verdict"] = ("POL is refuted on three independent grounds; any relaxation that "
                         "imposes it is infeasible for every 1 <= m <= q and would wrongly kill "
                         "the known (5,2), (5,3), (7,2) ovoids. Use only |S & L| <= 2m (K1579).")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("ALL CHECKS PASS ->", out)


if __name__ == "__main__":
    main()
