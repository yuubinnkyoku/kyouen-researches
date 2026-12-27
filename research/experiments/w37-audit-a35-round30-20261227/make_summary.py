#!/usr/bin/env python3
"""Aggregate corrected audit results into results_summary.json (scratch only)."""
import json, hashlib, datetime
from pathlib import Path
HERE = Path(__file__).resolve().parent

def load(name):
    return json.loads((HERE/name).read_text())

highs = load("own_highs_results.json")
cpsat = load("own_cpsat_results.json")
lp = load("own_lp_results.json")
ctrl = load("counterexample_controls_results.json")

summary = {"audit_task": "task-145", "auditor": "audit-a35-30",
           "scope": "restricted S0-contained equal-incidence partial-spread trades of K3527/K3530, a=35",
           "field_model": {"definition": "F49=F7[z]/(z^2-5), independent theta=5 field model",
                           "theta": highs["theta"], "mu8": highs["MU8"]},
           "histograms": {"definition": "m_s>0 for s in B, sum m_s=5, actual class size |A_s|=7*m_s",
                          "total": 252, "counts_by_k": highs["counts_by_k"]},
           "status": "FINAL CORRECTED independent audit after fixing factor-7 row-sum bug",
           "solver_results": {}, "lp_results": {}, "positive_controls": ctrl["positive_controls"],
           "analytic_counterexample": ctrl["counterexample_B1235"],
           "corrections": {}}
for name, d in [("highs_milp", highs), ("own_cpsat", cpsat)]:
    per_k = {}
    for k in range(1, 6):
        rs = [r for r in d["results"] if r["k"] == k]
        st = {}
        for r in rs:
            key = str(r["status"])
            st[key] = st.get(key, 0) + 1
        rec = {"n": len(rs), "statuses": st,
               "max_time": max(r.get("time", r.get("wall", 0)) for r in rs),
               "sum_time": sum(r.get("time", r.get("wall", 0)) for r in rs)}
        if name == "own_cpsat":
            rec["max_conflicts"] = max(r.get("conflicts", 0) for r in rs)
            rec["max_branches"] = max(r.get("branches", 0) for r in rs)
        per_k[str(k)] = rec
    summary["solver_results"][name] = {"per_k": per_k,
        "total": len(d["results"]),
        "counts": {str(r["status"]): sum(1 for x in d["results"] if x["status"] == r["status"]) for r in d["results"]}}
summary["lp_results"] = {"description": "HiGHS linprog LP relaxation 0<=x,y<=1, sum y=35, class sums 7*m_s",
                         "counts_by_k": ctrl["lp_by_k"]}
summary["corrections"] = {
    "own_initial_bug": "First own audit_a35.py used class rows sum x=m_s (1/2) while hardcoding sum y=35 -> total x=5 vs y=35, trivially infeasible. All interim 'all252 INFEASIBLE' and 'LP all infeasible' messages from that run were VOID and retracted. Patched to sum x=7*m_s; all numbers in this summary are from the corrected run.",
    "worker_bug": "Worker a35_ilp.py line40 and certificate.py line189/221 initially used class sums m_s=1/2 with total5; after certificate.py line192 was changed to sum y=35 the ILP became trivially inconsistent. Worker fixed to 7*m[s] at 19:29-19:30; corrected certificate.out shows 66/66 CP-SAT INFEASIBLE, 66/66 HiGHS infeasible, k4 LP infeasible60, k5 LP feasible6, matching this audit.",
    "worker_analytic_overclaim": "Earlier REPORT/certificate analytic_k4_reduction claimed B_forced={1,2,3,4}, m_forced etc. Step1 null-relation inference is invalid: explicit counterexample B={1,2,3,5}, c=(1,1) direction D. Worker corrected REPORT §4 to conditional only at19:27 and certificate.json at19:30. Final verdict must not rely on analytic k4 reduction or k5 Fourier table.",
    "worker_lp_claim": "After fixing my bug, corrected LP confirms worker REPORT: k4 all60 infeasible, k5 all6 feasible fractional, k<=3 all infeasible. Earlier UPDATE2 claiming k5 LP infeasible is retracted."}
summary["verdict"] = {
    "a35": "No restricted S0-contained trade with a=35: all 6 k5 and all 60 k4 histograms infeasible in own corrected CP-SAT (exact integer) and HiGHS MILP; k<=3 analytic (round29 R1) and also computationally infeasible. No witness found.",
    "consequence": "With K3527 7|a and K3530 a=7,14,21,28 excluded, every nonempty restricted S0-contained trade has a>=42 (existence at42 not asserted/decided).",
    "proof_status": "computational (solver INFEASIBLE statuses from two independent engines/own theta=5 implementation) + inherited analytic k<=3. No DRAT/LRAT exported; no reliance on contested analytic k4 reduction. LP infeasibility for k<=4 not used for theorem; rational Farkas vector not extracted."}
for f in ["own_highs_results.json", "own_cpsat_results.json", "own_lp_results.json",
          "counterexample_controls_results.json", "audit_a35.py", "counterexample_and_controls.py"]:
    summary.setdefault("sha256", {})[f] = hashlib.sha256((HERE/f).read_bytes()).hexdigest()
summary["generated_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(HERE/"results_summary.json").write_text(json.dumps(summary, indent=1))
print(json.dumps({k:v for k,v in summary.items() if k not in ("sha256",)}, indent=1)[:5000])
