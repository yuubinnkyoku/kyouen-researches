"""Assemble the machine-readable results of this experiment into results.json."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def best_unc(path):
    p = HERE / path
    if not p.exists():
        return None
    rows = [ln.split() for ln in p.read_text().strip().split("\n") if ln.strip()]
    if not rows:
        return None
    uncs = [int(r[0]) for r in rows]
    witness = next(([int(x) for x in r[2:]] for r in rows if int(r[0]) == 0), None)
    return {"rows": len(rows), "best_uncovered": min(uncs), "witness_size": None if witness is None else len(witness)}


def load(name):
    p = HERE / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


ver = load("verify_w37.json")
milp_two = load("milp_results_two.json")
milp_glob = load("milp_results_global.json")
milp_pen = load("milp_results_pencil.json")
verwit = load("verify_witness_k55_localsearch_witness_q5_k29_localsearch_witness_k55_ilp_twopencil.json")

res = {
    "experiment": "w37-small-blocking-20261202",
    "question": "Is q^2+q-1 = 55 optimal for tau(W(3,7))?  (published: tau >= 53)",
    "geometry": ver,
    "local_search": {
        "program": "ls_blocking.c (C, OpenMP, 16 threads)",
        "move": "1-swap (add/remove) tabu search, greedy + targeted-on-uncovered-line moves, "
                "tenure 10-34, restarts with kick, symmetry break: point 0 forced in the set",
        "runs": [
            {"name": "run A (weak params: tenure 6-15, patience 3000)", "seconds": 300,
             "budgets": {str(k): best_unc(f"res_w37_k{k}.txt") for k in (52, 53, 54, 55)}},
            {"name": "run B (improved: tenure 10-34, patience 25000)", "seconds": 240,
             "budgets": {str(k): best_unc(f"res2_w37_k{k}.txt") for k in (53, 54, 55)}},
        ],
        "sanity_checks": {
            "W(3,3)": {"expected_tau": 11, "k=10": "no witness", "k=11": "witness (verified)"},
            "W(3,5)": {"expected_tau": 29, "k=28": "no witness", "k=29": "witness (verified)"},
        },
        "verdict": "HEURISTIC ONLY: no blocking set of size 52, 53 or 54 was found; "
                   "55-point blocking sets were found repeatedly and verified.",
    },
    "ilp": {
        "solver": "scipy.optimize.milp -> HiGHS, exact B&B (MIP gap 0) unless noted",
        "two_pencil": milp_two,
        "pencil": milp_pen,
        "full_problem_attempt": milp_glob,
    },
    "verified_witnesses": verwit,
    "conclusion": {
        "proved_upper_bound": 55,
        "proved_lower_bound": 53,
        "published_lower_bound_source": "Klein-Metsch 2005, Thm 1.3 (q odd): "
                                        "|B| >= q^2 - 3/2 - q + sqrt(8q^2+20q+25)/2, at q=7 -> 52.35, so tau >= 53",
        "status": "53 <= tau(W(3,7)) <= 55.  Both 53 and 54 are excluded only heuristically "
                  "(local search) - not proved.  55 is attained by explicit verified sets.",
    },
}
(HERE / "results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: res["local_search"]["runs"][i]["budgets"] for i, k in enumerate(["A", "B"])}, indent=1))
print("wrote results.json")
