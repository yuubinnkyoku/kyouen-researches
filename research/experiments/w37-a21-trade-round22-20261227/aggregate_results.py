#!/usr/bin/env python3
"""Aggregate per-case compact results and tracked-input facts into results_summary.json."""
from __future__ import annotations
import argparse
import hashlib
import json
import statistics
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402

OUT = HERE / "output"
ROUND9 = REPO / "research/experiments/w37-trade-round9-20261226/output/pattern_bounds.json"
RUNS9 = REPO / "research/experiments/w37-trade-round9-20261226/output/runs_summary.json"
ROUND19 = REPO / "research/experiments/w37-a19-trade-round19-20261226/output/results_summary.json"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def summarize_a(a, tag, n2_upper):
    st = ST.Structure(a)
    aroot = OUT / f"a{a}"
    cpsat = aroot / "cpsat"
    summary_path = cpsat / f"{tag}_summary.json"
    outdir = cpsat / tag
    audit_path = aroot / "audit_compact.json"
    rec = dict(a=a, tag=tag, summary_path=str(summary_path.relative_to(HERE)).replace("\\", "/"),
               per_case_dir=str(outdir.relative_to(HERE)).replace("\\", "/"))
    if not summary_path.exists():
        rec["completion"] = "summary missing (run not completed)"
        rec["n_raw_case_json"] = len(list(outdir.glob("*.json"))) if outdir.exists() else 0
        rec["expected_cases"] = len(st.patterns) * len(ST.REPS)
        return rec
    summary = json.loads(summary_path.read_text())
    expected = [(pn, rep) for pn in st.patterns for rep in ST.REPS]
    raws = {}
    errors = []
    for pn, rep in expected:
        path = outdir / f"{pn}_{rep[0]}{rep[1]}.json"
        if not path.exists():
            errors.append(f"missing {path.name}")
            continue
        raw = json.loads(path.read_text())
        if raw.get("a") != a or raw.get("pattern") != pn or raw.get("rep") != list(rep):
            errors.append(f"metadata mismatch {path.name}")
        # Per-case JSONs are written by pattern_model.py (worker output); the
        # driver's in-memory tag/returncode/process_wall annotations live in
        # the summary only.  If a raw file carries them, they must agree.
        if raw.get("tag") is not None and raw.get("tag") != tag:
            errors.append(f"tag mismatch {path.name}: {raw.get('tag')}")
        if raw.get("returncode") is not None and raw.get("returncode") != 0:
            errors.append(f"nonzero returncode {path.name}: {raw.get('returncode')}")
        raws[(pn, rep)] = raw
    # Cross-check every summary row against the worker JSON on disk.
    sum_rows = {}
    for sr in summary.get("cases", []):
        key = (sr["pattern"], tuple(sr["rep"]))
        sum_rows[key] = sr
        raw = raws.get(key)
        if raw is None:
            errors.append(f"summary row without raw JSON: {key}")
            continue
        if sr.get("status") != raw.get("status"):
            errors.append(f"summary/raw status mismatch {key}: {sr.get('status')} vs {raw.get('status')}")
        for k in ("solve_s", "wall_s", "build_s", "conflicts", "branches", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints"):
            if sr.get(k) != raw.get(k):
                errors.append(f"summary/raw {k} mismatch {key}: {sr.get(k)} vs {raw.get(k)}")
        if sr.get("tag") != tag:
            errors.append(f"summary row tag mismatch {key}: {sr.get('tag')}")
        if isinstance(sr.get("process_wall_measured"), (int, float)) is False:
            errors.append(f"summary row missing process_wall_measured {key}: {sr.get('process_wall_measured')}")
    if set(sum_rows) != set(expected):
        errors.append(f"summary row key set differs from expected: missing={len(set(expected)-set(sum_rows))} extra={len(set(sum_rows)-set(expected))}")
    extra = sorted(set(p.name for p in outdir.glob("*.json")) - {f"{pn}_{r[0]}{r[1]}.json" for pn, r in expected})
    status_counts = dict(sorted(Counter(r["status"] for r in raws.values()).items()))
    feasible = [r for r in raws.values() if r["status"] in ("FEASIBLE", "OPTIMAL")]
    found = [r for r in raws.values() if r.get("FOUND")]
    infeasible = [r for r in raws.values() if r["status"] == "INFEASIBLE"]
    def stats(key, rows):
        vals = [r[key] for r in rows if isinstance(r.get(key), (int, float))]
        if not vals:
            return None
        return dict(n=len(vals), min=round(min(vals), 3), max=round(max(vals), 3),
                    median=round(statistics.median(vals), 3), sum=round(sum(vals), 3))
    rec.update(
        completion="summary present",
        n_cases_expected=len(expected),
        n_cases_raw=len(raws),
        summary_n_cases=summary.get("n_cases"),
        summary_matches_raw=(summary.get("n_cases") == len(raws) == len(expected) == len(sum_rows)
                             and not errors and not extra),
        errors=errors, extra_json=extra,
        tags=[tag],
        final_status_counts=status_counts,
        summary_status_counts=summary.get("status_counts"),
        all_infeasible=(len(raws) == len(expected) and len(infeasible) == len(expected)
                        and summary.get("all_infeasible") is True),
        n_infeasible=len(infeasible),
        n_feasible_or_optimal=len(feasible),
        any_found=bool(found),
        found=[dict(pattern=r["pattern"], rep=r["rep"], status=r["status"], A=r.get("A"), R=r.get("R"),
                    hex_A=r.get("hex_A"), hex_R=r.get("hex_R"), model_x_count=r.get("model_x_count"),
                    verification=r.get("verification")) for r in found],
        non_infeasible=[dict(pattern=r["pattern"], rep=r["rep"], status=r["status"],
                             solve_s=r.get("solve_s"), wall_s=r.get("wall_s"),
                             process_wall_measured=r.get("process_wall_measured")) for r in raws.values()
                        if r["status"] != "INFEASIBLE"],
        encoding=dict(
            patterns=len(st.patterns), reps=[list(r) for r in ST.REPS], OTHER=st.OTHER,
            MAX_DEG=st.MAX_DEG, EDGE_SUM=st.EDGE_SUM, MAX_S=st.MAX_S, MIN_S=st.MIN_S,
            Pc="a0=r0-1,a1=r1d-1,r1=6+s1,r2=6+s2,none=a-12-S",
            Nc="a0=6+r0,a1=6+r1d,r1=s1-1,r2=s2-1,none=a-12-S",
            n2_upper=n2_upper, n2_fixed=None,
            constraints=("equal incidence k<=2 at all400 points; x_p iff k_p=2; exact class counts/totals; "
                         "disjoint candidate lines; selected Gamma degree<=a-15; exact fixed-line degrees; "
                         "adjacent selected same-side degree sum<=a-14; sum x_p<=n2_upper")),
        internal_limit_s=summary.get("internal_limit_s"),
        workers_per_case=summary.get("workers_per_case"),
        parallel_processes=summary.get("parallel_processes"),
        seed=summary.get("seed"),
        solver="OR-Tools CP-SAT (ortools " + __import__("ortools").__version__ + ")",
        driver_total_wall_s=summary.get("total_wall_s"),
        raw_process_wall_s=stats("process_wall_measured", sum_vals := list(sum_rows.values())),
        raw_build_s=stats("build_s", sum_vals),
        raw_wall_s=stats("wall_s", sum_vals),
        raw_solve_s=stats("solve_s", sum_vals),
        raw_conflicts=stats("conflicts", sum_vals),
        raw_branches=stats("branches", sum_vals),
        infeasible_solve_s=stats("solve_s", infeasible),
        infeasible_build_s=stats("build_s", infeasible),
        infeasible_wall_s=stats("wall_s", infeasible),
        infeasible_process_wall_s=stats("process_wall_measured", infeasible),
        slowest_infeasible=sorted(
            [dict(pattern=r["pattern"], rep=r["rep"], solve_s=r.get("solve_s"), wall_s=r.get("wall_s"),
                  build_s=r.get("build_s"), process_wall_measured=sum_rows[(r["pattern"], tuple(r["rep"]))].get("process_wall_measured"),
                  conflicts=r.get("conflicts"), branches=r.get("branches")) for r in infeasible],
            key=lambda x: -(x["solve_s"] or 0))[:10],
        nP_range=[min(r.get("nP", 0) for r in sum_vals), max(r.get("nP", 0) for r in sum_vals)],
        nN_range=[min(r.get("nN", 0) for r in sum_vals), max(r.get("nN", 0) for r in sum_vals)],
        shared_range=[min(r.get("shared", 0) for r in sum_vals), max(r.get("shared", 0) for r in sum_vals)],
        nmodel_vars_range=[min(r.get("nmodel_vars", 0) for r in sum_vals), max(r.get("nmodel_vars", 0) for r in sum_vals)],
        nmodel_constraints_range=[min(r.get("nmodel_constraints", 0) for r in sum_vals),
                                  max(r.get("nmodel_constraints", 0) for r in sum_vals)],
    )
    if audit_path.exists():
        au = json.loads(audit_path.read_text())
        rec["audit"] = {k: au.get(k) for k in (
            "a", "patterns", "patterns_brute_equal_derived", "max_degree_entry_in_patterns",
            "max_pair_sum_in_patterns", "S_distribution", "zero_class_counts",
            "allowed_zero_classes", "zero_none_boundary", "count_checks",
            "all_patterns_pass_counts_capacity", "n_geometry_cases", "reps", "wall_s")}
        rec["audit_pass"] = bool(au.get("patterns_brute_equal_derived") and au.get("all_patterns_pass_counts_capacity")
                                 and au.get("n_geometry_cases") == len(st.patterns) * len(ST.REPS))
    rec["all_infeasible_and_audited"] = bool(rec["all_infeasible"] and rec.get("audit_pass") and rec["summary_matches_raw"])
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, action="append", required=True)
    ap.add_argument("--tag", default="c120_w1_p8")
    args = ap.parse_args()
    bounds = json.loads(ROUND9.read_text())
    runs9 = json.loads(RUNS9.read_text())
    rows9 = runs9.get("rows", runs9) if isinstance(runs9, dict) else runs9
    per_a = {}
    for a in args.a:
        b = bounds[str(a)]
        n2_upper = b["max_n2"]
        rec = summarize_a(a, args.tag, n2_upper)
        dbg = dict(pattern_bounds_path=str(ROUND9.relative_to(REPO)).replace("\\", "/"),
                   allowed_n2_nonpartial=b.get("allowed_n2_nonpartial"), max_n2=n2_upper,
                   note=b.get("note"))
        prow = [r for r in rows9 if r.get("tag") == f"partial_a{a}"]
        lrow = [r for r in rows9 if r.get("tag") == f"partialL_a{a}"]
        dbg["round9_partial"] = [{k: r.get(k) for k in ("file", "tag", "a", "n2", "status", "time_limit",
                                                         "workers", "wall_s", "solve_s")} for r in prow + lrow]
        rec["tracked_inputs"] = dbg
        per_a[str(a)] = rec
    out = dict(task="task-92 / round21 generalized compact Gamma-degree pattern elimination for a=20 and a=21",
               generated=time.strftime("%Y-%m-%d %H:%M:%S"),
               scratch_dir="scratch/a20-trade-round21",
               solver="OR-Tools CP-SAT 9.15.6755",
               common_py_sha256=sha256(HERE / "common.py"),
               tracked_common_sha256=sha256(REPO / "research/experiments/w37-a19-trade-round19-20261226/common.py"),
               regression=json.loads((OUT / "regression_tracked_a18_a19.json").read_text()) if (OUT / "regression_tracked_a18_a19.json").exists() else None,
               per_a=per_a)
    # conclusions per a
    conclusions = {}
    if "20" in per_a:
        r = per_a["20"]
        if r.get("all_infeasible_and_audited"):
            conclusions["a20_nonpartial_n2_1_14_compact"] = "350/350 INFEASIBLE (exact CP-SAT, tag c120_w1_p8)"
            conclusions["a20_nonpartial"] = ("excluded computationally conditional on H8 normalization, tracked "
                                             "a<=23=>k_p<=2 and n2<=14 bounds, derived Gamma-degree/class-count "
                                             "necessary-condition reduction, its independent audit and CP-SAT exactness")
        else:
            conclusions["a20_nonpartial"] = f"incomplete/not all INFEASIBLE: counts={r.get('final_status_counts')}"
        conclusions["a20_partial_spread_n2_0"] = ("OPEN: tracked round9 partial_a20 UNKNOWN at90s and partialL_a20 UNKNOWN "
                                                  "at180s; not rerun by this task")
        conclusions["general_all_trade_lower_computational"] = ("a>=20 remains (a<=19 excluded round19/earlier; "
                                                               "a20 partial-spread open); a20 nonpartial exclusion does not raise it")
        conclusions["nonpartial_lower_computational"] = "a>=21 conditional on above (a20 nonpartial excluded)"
    if "21" in per_a:
        r = per_a["21"]
        if r.get("all_infeasible_and_audited"):
            conclusions["a21_nonpartial_n2_1_18_compact"] = "630/630 INFEASIBLE (exact CP-SAT)"
            conclusions["a21_nonpartial"] = "excluded computationally conditional on the same inputs as a20"
            conclusions["nonpartial_lower_computational"] = ("a>=22 conditional (a20,a21 nonpartial excluded) "
                                                             "IF a20 also complete; all-trade lower remains a>=20 because "
                                                             "partial-spread a20,a21 are open")
        else:
            conclusions["a21_nonpartial"] = f"not completed: counts={r.get('final_status_counts')}"
        conclusions["a21_partial_spread_n2_0"] = ("OPEN: tracked round9 partial_a21 UNKNOWN at90s and partialL_a21 UNKNOWN "
                                                  "at180s; not rerun by this task")
    conclusions["a21_nonpartial"] = ("NOT RUN: no a21 CP-SAT case was launched in this task; generalized structure/audit "
                                     "for a21 (126 patterns x5=630) is prepared and passes arithmetic/geometry audit, "
                                     "but no solver result exists, so a21 remains OPEN")
    conclusions["still_open"] = dict(partial_spread="a20..23 (tracked round9 UNKNOWN; not addressed here)",
                                     general_nonpartial_after_this="a21..23 (a20 nonpartial excluded here; a21 not run; a22..23 untouched)",
                                     direct_full400_a20_a21="not run by this task")
    conclusions["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged"
    out["conclusion"] = conclusions
    (OUT / "results_summary.json").write_text(json.dumps(out, indent=1) + "\n")
    for a in args.a:
        (OUT / f"a{a}/results_summary.json").write_text(json.dumps(per_a[str(a)], indent=1) + "\n")
    for a in args.a:
        r = per_a[str(a)]
        print(json.dumps({k: r.get(k) for k in ("a", "completion", "n_cases_raw", "final_status_counts",
                                                "all_infeasible", "all_infeasible_and_audited", "any_found",
                                                "driver_total_wall_s", "infeasible_solve_s",
                                                "infeasible_build_s", "infeasible_process_wall_s",
                                                "summary_matches_raw", "errors")}, ensure_ascii=False, indent=1))
    print("CONCLUSION", json.dumps(conclusions, indent=1))


if __name__ == "__main__":
    main()
