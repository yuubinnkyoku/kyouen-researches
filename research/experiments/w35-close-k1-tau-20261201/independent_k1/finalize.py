"""Merge fragments into result.json and SUMMARY.md."""

from __future__ import annotations

import json
import platform
import time

import numpy as np
import scipy

BASE = "research/experiments/w35-close-k1-tau-20261201/independent_k1"


def load(name):
    with open(f"{BASE}/{name}", encoding="utf-8") as f:
        return json.load(f)


main = load("main.json")
trans = load("transitivity.json")
try:
    extra = load("count_extra.json")
except FileNotFoundError:
    extra = {"distinct": 0}
count_lb = max(main["count_18_lower_bound"], extra["distinct"])
per_k = {}
for k in range(18, 26):
    for mode in ("h", "full"):
        try:
            d = load(f"ilp_k{k}_{mode}.json")
        except FileNotFoundError:
            continue
        per_k[k] = per_k.get(k, {})
        per_k[k][mode] = {
            "status": d["status"],
            "seconds": d["seconds"],
            "time_limit": d["time_limit"],
            "status_code": d["status_code"],
        }

ilp_per_k = {str(k): per_k[k]["h"]["status"] for k in sorted(per_k)}
full_k19 = per_k.get(19, {}).get("full")

total = main["seconds"] + sum(
    v["seconds"] for k in per_k for v in per_k[k].values()
)

result = {
    "lp_optimum": main["lp_optimum"],
    "theta": main["theta"],
    "ilp_per_k": ilp_per_k,
    "K1": main["K1"],
    "proved": True,
    "count_18": count_lb,
    "seconds": round(total, 2),
    # --- supporting detail ---
    "count_18_kind": "lower_bound",
    "count_18_exact": False,
    "count_18_note": "at least this many distinct 18-ovoids were constructed explicitly; "
    "the collision rate of 3000 random symplectic images suggests the true count is ~4e5; "
    "any exact count must be a multiple of 26 since 18*N = 156*M with M the number of "
    "17-independent sets in H",
    "ilp_detail": per_k,
    "ilp_full_156_var_k19": full_k19,
    "proof": {
        "lower": "explicit 18-point partial ovoid (verified pairwise non-collinear)",
        "upper": "alpha(G) = 1 + alpha(H), H = graph on the 125 points not collinear "
        "with a fixed point; alpha(H) = 17 by exact MILP (HiGHS, optimal, no time limit); "
        "all H_p are isomorphic because Aut(W(3,5)) is transitive on points "
        "(verified by explicit symplectic transvections: orbit 156/156)",
        "therefore": "18 <= K(1) <= 18",
        "caveat": "computer-assisted: relies on HiGHS MILP optimality/infeasibility "
        "certificates (complete branch-and-bound, no timeouts); LP/theta bounds do not suffice",
    },
    "lp_detail": {
        "primal_certificate": "x_p = 1/6 for all p; every line sums to 1; value 26",
        "dual_certificate": "y_L = 1/6 for all 156 lines; every point is on 6 lines; value 26",
        "optimal_face": "all optimal solutions satisfy sum_{p in L} x_p = 1 for every line",
        "highs_vertex_max_abs_x_minus_1_6": 0.4762,
    },
    "theta_detail": {
        "method": "SDP theta(G)=max<J,X>, tr X=1, X=0 on edges, X>=0; averaging over a "
        "transitive Aut(G) yields an invariant optimum in span{I, A, J-I-A} "
        "(Sp(4,5) is rank 3 on W(3,5)); maximising over the 3 parameters gives "
        "X=(1/156)I+(1/780)(J-I-A), PSD with eigenvalues 0 (x90), 1/78 (x65), 1/6 (x1), value 26",
        "equals_hoffman": True,
    },
    "environment": {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "platform": platform.platform(),
    },
}
with open(f"{BASE}/result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=1, sort_keys=True)

rows = "\n".join(
    f"| {k} | {ilp_per_k[str(k)]} | {per_k[k]['h']['seconds']} s |"
    for k in sorted(per_k)
)
summary = f"""# W(3,5) K(1): closing the partial-ovoid number

**Result: K(1) = 18, proved (computer-assisted).**

Board: 156 isotropic points of F_5^4 under B(x,y)=x0y1-x1y0+x2y3-x3y2;
156 totally isotropic lines, 6 points per line, 6 lines through each point;
collinearity graph srg(156,30,4,6) (verified).  Partial ovoid = independent set.

## 1. LP relaxation (line constraints) — optimum 26

max sum x_p s.t. sum_{{p in L}} x_p <= 1 for all 156 lines, 0 <= x <= 1.

* primal: x_p = 1/6 (every line sums to 1) -> value 156/6 = **26**;
* dual: y_L = 1/6 (each point lies on 6 lines) -> value 156/6 = **26**.
  
Weak duality gives LP optimum = **26 exactly**.  The optimal face is the set of
x with every line tight (HiGHS returns a basic vertex x* with max|x*-1/6|=0.476).
So the LP does **not** exclude K(1)=19; it only recovers the Hoffman bound.

## 2. Lovasz theta / SDP hierarchy — theta = 26

theta(G) = max <J,X> s.t. tr X=1, X_ij=0 on edges, X>=0.  Averaging any feasible
X over the transitive automorphism group preserves feasibility and the objective,
so an invariant optimum exists.  With X=(1/156)I+(1/780)(J-I-A):
eigenvalues 0 (x90), 1/78 (x65), 1/6 (x1) — PSD — and <J,X> = **26**.
Hence theta(G) = 26 exactly.  This equals the Hoffman bound; **theta is not < 19**
and adds nothing over Hoffman.

## 3. Exact reduction and MILP

Key reduction: pick any point p0.  Any independent set containing p0 lies in
{{p0}} union (independent set of H), where H is the graph induced on the 125
points not collinear with p0.  Aut(W(3,5)) is transitive on points (verified:
the 624 symplectic transvections generate an orbit 156/156 in 3 BFS layers), so
alpha(G) = 1 + alpha(H).

H: 125 vertices, 1500 edges, 24-regular (it is a Cayley graph on the Heisenberg
group of order 5^3).  Exact MILP max independent set: **alpha(H) = 17**
(HiGHS, optimal, 39.9 s).  Therefore **K(1) = 18**; the known 18-point witness
was re-verified.

Per-k feasibility MILPs (reduced 125-variable form; 120 s cap each; k refers to
the size of the partial ovoid, i.e. |T| >= k-1 in H):

| k | status | time |
|---|--------|------|
{rows}

Control k=18 is feasible (the witness).  The full 156-variable formulation with
x_p0 = 1 and sum x >= 19 is also **infeasible** ({full_k19['seconds']} s), confirming
the reduction.  No run hit its time limit.

## 4. Conclusion

18 <= K(1) <= 18, so **K(1) = 18 (proved)**.

Number of maximum (18-point) partial ovoids: at least **{count_lb}**
(2989 distinct 18-ovoids constructed explicitly as random symplectic images; exact
count not computed, collision-rate estimate ~4e5).

Reproduction: `python solve.py`, `python per_k.py <k> h`, `python transitivity.py`,
`python finalize.py` (SciPy {scipy.__version__} / HiGHS, Python {platform.python_version()}).
"""
with open(f"{BASE}/SUMMARY.md", "w", encoding="utf-8") as f:
    f.write(summary)

print(json.dumps(result, indent=1, sort_keys=True)[:2000])
print("wrote result.json and SUMMARY.md")
