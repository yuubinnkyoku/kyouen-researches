#!/usr/bin/env python3
"""Round23 aggregator for the task-102 a=22 persistent-pool CP-SAT suite.

Reads only scratch outputs written by run_pooled.py / audit_compact.py /
regress_tracked.py / pattern_model.py, cross-checks against the copied
aggregate_results.summarize_a, and writes task-102 conditional conclusions.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
OUT = HERE / "output"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402
import aggregate_results as AR  # noqa: E402
from ortools import __version__ as ORTOOLS_VERSION  # noqa: E402

A = 22
TAG_DEFAULT = "c120_w1_p16"
TRACKED_ROUND22 = REPO / "research/experiments/w37-a21-trade-round22-20261227"
TRACKED_ROUND21 = REPO / "research/experiments/w37-a20-trade-round21-20261227"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stats(vals, nd=3):
    vals = [v for v in vals if isinstance(v, (int, float))]
    if not vals:
        return None
    return dict(n=len(vals), min=round(min(vals), nd), median=round(statistics.median(vals), nd),
                max=round(max(vals), nd), sum=round(sum(vals), nd))


def read_raw(outdir, expected_keys):
    valid, invalid, extra = {}, [], []
    exp_names = {f"{pn}_{r[0]}{r[1]}.json" for pn, r in expected_keys}
    for p in sorted(outdir.glob("*.json")):
        if p.name not in exp_names:
            extra.append(p.name)
            continue
        try:
            r = json.loads(p.read_text())
        except Exception as e:
            invalid.append(f"{p.name}: {type(e).__name__}: {e}")
            continue
        if not isinstance(r, dict):
            invalid.append(f"{p.name}: not an object")
            continue
        key = (r.get("pattern"), tuple(r.get("rep", [])))
        if key not in expected_keys:
            invalid.append(f"{p.name}: metadata key {key} not expected")
            continue
        if r.get("a") != A:
            invalid.append(f"{p.name}: wrong a={r.get('a')}")
            continue
        valid[key] = r
    return valid, invalid, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=A)
    ap.add_argument("--tag", default=TAG_DEFAULT)
    ap.add_argument("--n2-upper", type=int, default=22)
    args = ap.parse_args()
    a, tag, n2_upper = args.a, args.tag, args.n2_upper
    assert a == A
    st = ST.Structure(a)
    aroot = OUT / f"a{a}"
    cpsat = aroot / "cpsat"
    outdir = cpsat / tag
    summary_path = cpsat / f"{tag}_summary.json"
    audit_path = aroot / "audit_compact.json"
    per_case_tsv = aroot / "per_case.tsv"
    tables_txt = aroot / "report_tables.txt"
    expected_order = [(pn, tuple(rep)) for pn in st.patterns for rep in ST.REPS]
    expected_keys = set(expected_order)
    valid, invalid_raw, extra_raw = read_raw(outdir, expected_keys)
    missing = [k for k in expected_order if k not in valid]
    drv_summary = None
    summary_error = None
    if summary_path.exists():
        try:
            drv_summary = json.loads(summary_path.read_text())
        except Exception as e:
            summary_error = str(e)
            invalid_raw.append(f"driver summary unreadable: {e}")
    proc_wall_by_key = {}
    if drv_summary:
        for row in drv_summary.get("cases", []):
            proc_wall_by_key[(row.get("pattern"), tuple(row.get("rep", [])))] = row.get("process_wall_measured")

    param_expect = dict(model="compact_pattern_general_v1", a=22, n2_upper=n2_upper, fixed_n2=None,
                        internal_limit_s=120.0, workers=1, seed=2026122620, add_edge=True,
                        add_class_degree_lb=True, OTHER=20, MAX_DEG=7, EDGE_SUM=8, MAX_S=10)
    param_errors = []
    for key, r in valid.items():
        name = f"{key[0]}_{key[1][0]}{key[1][1]}"
        for k, want in param_expect.items():
            if r.get(k) != want:
                param_errors.append(f"{name}: {k}={r.get(k)!r} expected {want!r}")
        if r.get("tag") != tag:
            param_errors.append(f"{name}: tag={r.get('tag')!r} expected {tag!r}")
        if not (isinstance(r.get("solve_s"), (int, float)) and 0 <= r["solve_s"] <= 180.0):
            param_errors.append(f"{name}: solve_s outside [0,180]: {r.get('solve_s')!r}")
        if not isinstance(r.get("build_s"), (int, float)) or r["build_s"] < 0:
            param_errors.append(f"{name}: bad build_s={r.get('build_s')!r}")
        if not isinstance(r.get("worker_pid"), int):
            param_errors.append(f"{name}: missing worker_pid")
        if r.get("FOUND") not in (False, None):
            param_errors.append(f"{name}: FOUND={r.get('FOUND')!r}")
        if r.get("returncode") is not None:
            param_errors.append(f"{name}: raw unexpectedly carries returncode={r.get('returncode')!r}")
    worker_counts = Counter(r.get("worker_pid") for r in valid.values())
    protocol_checks = dict(checked_cases=len(valid), expected=param_expect, errors=param_errors,
                           all_raw_match_protocol=not param_errors,
                           distinct_worker_pids=len(worker_counts),
                           worker_pid_case_counts={str(k): v for k, v in sorted(worker_counts.items(), key=lambda kv: str(kv[0]))},
                           max_cases_on_one_worker=max(worker_counts.values()) if worker_counts else 0)

    rows = []
    for key in expected_order:
        r = valid.get(key)
        if r is None:
            continue
        name = f"{key[0]}_{key[1][0]}{key[1][1]}"
        rows.append(dict(name=name, pattern=key[0], rep=list(key[1]), status=r.get("status"),
                         solve_s=r.get("solve_s"), build_s=r.get("build_s"), wall_s=r.get("wall_s"),
                         conflicts=r.get("conflicts"), branches=r.get("branches"),
                         nP=r.get("nP"), nN=r.get("nN"), shared=r.get("shared"),
                         nmodel_vars=r.get("nmodel_vars"), nmodel_constraints=r.get("nmodel_constraints"),
                         process_wall_measured=r.get("process_wall_measured"),
                         worker_pid=r.get("worker_pid"), FOUND=r.get("FOUND"),
                         timestamp=r.get("timestamp"), raw=r))
    status_counts = dict(sorted(Counter(r["status"] for r in rows).items()))
    found = [r for r in rows if r.get("FOUND")]
    non_infeasible = [r for r in rows if r["status"] != "INFEASIBLE"]
    summary_ok = (drv_summary is not None and drv_summary.get("n_cases") == len(rows) == len(expected_order)
                  and drv_summary.get("tag") == tag and drv_summary.get("a") == a
                  and not drv_summary.get("timebox_hit"))
    completion = "complete" if (len(missing) == 0 and summary_ok and not invalid_raw and not extra_raw) else "partial"
    all_infeasible = (len(rows) == len(expected_order) and len(non_infeasible) == 0)
    timing = dict(
        solve_s=stats([r["solve_s"] for r in rows], 3),
        build_s=stats([r["build_s"] for r in rows], 3),
        wall_s=stats([r["wall_s"] for r in rows], 3),
        process_wall_measured=stats([r["process_wall_measured"] for r in rows], 2),
        conflicts=stats([r["conflicts"] for r in rows], 0),
        branches=stats([r["branches"] for r in rows], 0),
    )

    # per-case TSV
    cols = ["pattern", "rep", "status", "solve_s", "build_s", "wall_s", "conflicts", "branches",
            "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "process_wall_measured",
            "worker_pid", "FOUND"]
    with open(per_case_tsv, "w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            vals = []
            for c in cols:
                v = r.get(c)
                if c == "rep":
                    v = f"{v[0]},{v[1]}"
                if v is None:
                    v = ""
                vals.append(str(v))
            f.write("\t".join(vals) + "\n")
    sym = {"INFEASIBLE": "I", "FEASIBLE": "F", "OPTIMAL": "O", "UNKNOWN": "U",
           "WORKER_ERROR": "E", "EXTERNAL_TIMEOUT": "X", "NO_RESULT": "N"}
    by_pat = defaultdict(dict)
    for r in rows:
        by_pat[r["pattern"]][tuple(r["rep"])] = r
    per_pattern = []
    for pname in st.patterns:
        p = st.patterns[pname]
        Pc, Nc = st.requirements(p)
        repsets = []
        for rep in ST.REPS:
            rr = by_pat[pname].get(rep)
            repsets.append(sym.get(rr["status"], "?") if rr else "-")
        pat_rows = [by_pat[pname][rep] for rep in ST.REPS if rep in by_pat[pname]]
        per_pattern.append(dict(pattern=pname, r0=p["r0"], r1d=p["r1d"], s1=p["s1"], s2=p["s2"],
                                S=sum(p.values()), Pc=Pc, Nc=Nc, rep_status="".join(repsets),
                                n_done=len(pat_rows),
                                n_inf=sum(1 for r in pat_rows if r["status"] == "INFEASIBLE"),
                                n_other=sum(1 for r in pat_rows if r["status"] != "INFEASIBLE"),
                                max_solve_s=max((r["solve_s"] for r in pat_rows if isinstance(r["solve_s"], (int, float))), default=None)))
    by_rep = {}
    for rep in ST.REPS:
        rr = [r for r in rows if tuple(r["rep"]) == rep]
        by_rep[f"{rep[0]},{rep[1]}"] = dict(n_done=len(rr),
                                            statuses=dict(sorted(Counter(r["status"] for r in rr).items())),
                                            solve_s=stats([r["solve_s"] for r in rr], 3),
                                            build_s=stats([r["build_s"] for r in rr], 3),
                                            process_wall_measured=stats([r["process_wall_measured"] for r in rr], 2))
    slowest = sorted([r for r in rows if isinstance(r["solve_s"], (int, float))],
                     key=lambda r: -(r["solve_s"] or 0))[:15]
    slow_cnt = dict(ge10=sum(1 for r in rows if isinstance(r["solve_s"], (int, float)) and r["solve_s"] >= 10),
                    ge30=sum(1 for r in rows if isinstance(r["solve_s"], (int, float)) and r["solve_s"] >= 30),
                    ge60=sum(1 for r in rows if isinstance(r["solve_s"], (int, float)) and r["solve_s"] >= 60),
                    lt1=sum(1 for r in rows if isinstance(r["solve_s"], (int, float)) and r["solve_s"] < 1),
                    lt5=sum(1 for r in rows if isinstance(r["solve_s"], (int, float)) and r["solve_s"] < 5))
    T = []
    T.append(f"REPORT TABLES — task-102 round23 a=22 persistent-pool compact CP-SAT suite, tag {tag}")
    T.append(f"generated {time.strftime('%Y-%m-%d %H:%M:%S')} ; completion={completion}")
    T.append(f"expected={len(expected_order)} valid_raw={len(rows)} invalid_raw={len(invalid_raw)} "
             f"extra_raw={len(extra_raw)} missing={len(missing)}")
    T.append(f"status_counts={json.dumps(status_counts)} all_infeasible={all_infeasible} any_found={bool(found)}")
    T.append(f"distinct_worker_pids={len(worker_counts)} case_counts={json.dumps({str(k): v for k, v in sorted(worker_counts.items(), key=lambda kv: str(kv[0]))})}")
    T.append("")
    T.append("== TIMING (completed raw cases; worker times measured inside each process) ==")
    for k, v in timing.items():
        T.append(f"{k}: {json.dumps(v)}")
    T.append(f"solve thresholds: {json.dumps(slow_cnt)}")
    T.append("")
    T.append("== PER REP ==")
    for k, v in by_rep.items():
        T.append(f"rep=({k}) n_done={v['n_done']} statuses={json.dumps(v['statuses'])} "
                 f"solve_s={json.dumps(v['solve_s'])} build_s={json.dumps(v['build_s'])} proc_wall={json.dumps(v['process_wall_measured'])}")
    T.append("")
    T.append("== PER PATTERN (rep order 23,24,26,27,46 ; I=INFEASIBLE U=UNKNOWN F=FEASIBLE O=OPTIMAL E=WORKER_ERROR X=EXTERNAL_TIMEOUT N=NO_RESULT -=missing) ==")
    T.append("pattern rdeg(r0,r1d,s1,s2) S rep_status n_done n_inf n_other max_solve_s")
    for p in per_pattern:
        T.append(f"{p['pattern']} ({p['r0']},{p['r1d']},{p['s1']},{p['s2']}) {p['S']} {p['rep_status']} "
                 f"{p['n_done']} {p['n_inf']} {p['n_other']} {p['max_solve_s']}")
    T.append("")
    T.append("== SLOWEST 15 BY solve_s ==")
    for r in slowest:
        T.append(f"{r['name']} {r['status']} solve={r['solve_s']} build={r['build_s']} wall={r['wall_s']} "
                 f"conflicts={r['conflicts']} branches={r['branches']} proc_wall={r['process_wall_measured']} pid={r['worker_pid']}")
    T.append("")
    T.append("== NON-INFEASIBLE COMPLETED CASES ==")
    if non_infeasible:
        for r in non_infeasible:
            T.append(f"{r['name']} status={r['status']} FOUND={r.get('FOUND')} solve={r['solve_s']} wall={r['wall_s']}")
    else:
        T.append("(none)")
    T.append("")
    T.append("== MISSING CASES ==")
    if missing:
        for pn, rep in missing:
            T.append(f"{pn}_{rep[0]}{rep[1]}")
    else:
        T.append("(none)")
    if invalid_raw:
        T.append("")
        T.append("== INVALID/INCOMPLETE RAW FILES ==")
        T.extend(invalid_raw)
    T.append("")
    T.append(f"per_case.tsv: {per_case_tsv.name} ({len(rows)} rows)")
    tables_txt.write_text("\n".join(T) + "\n", encoding="utf-8")

    # reuse copied aggregate_results.summarize_a for the complete-suite cross-check
    rec = AR.summarize_a(a, tag, n2_upper) if summary_path.exists() else None
    if rec is not None and completion == "complete":
        assert rec.get("n_cases_raw") == len(rows) == len(expected_order)
        assert rec.get("summary_matches_raw") is True, rec.get("errors")
    elif rec is None:
        rec = dict(a=a, tag=tag, completion="INCOMPLETE: summary missing")
    else:
        rec["completion"] = "INCOMPLETE: missing/invalid raw or summary"
        rec["summary_matches_raw"] = False
        rec["all_infeasible_and_audited"] = False
    rec["protocol_checks"] = protocol_checks
    rec["completion"] = completion
    rec["all_infeasible"] = bool(rec.get("all_infeasible")) and all_infeasible
    rec["any_found"] = bool(rec.get("any_found")) or bool(found)
    if found:
        rec["found"] = [dict(pattern=r["pattern"], rep=r["rep"], status=r["status"],
                             hex_A=r["raw"].get("hex_A"), hex_R=r["raw"].get("hex_R"),
                             model_x_count=r["raw"].get("model_x_count"),
                             verification=r["raw"].get("verification")) for r in found]
    rec["timing"] = timing
    rec["slowest_by_solve"] = [{k: r[k] for k in ("pattern", "rep", "status", "solve_s", "build_s", "wall_s",
                                                  "conflicts", "branches", "process_wall_measured", "worker_pid")}
                               for r in slowest]
    rec["slow_threshold_counts"] = slow_cnt
    rec["per_rep"] = by_rep
    rec["per_pattern_status"] = {p["pattern"]: p["rep_status"] for p in per_pattern}
    if drv_summary:
        rec["pool_run"] = {k: drv_summary.get(k) for k in (
            "tag", "mode", "internal_limit_s", "workers_per_case", "parallel_processes", "seed",
            "n2_upper", "n_patterns", "n_cases", "total_wall_s", "status_counts", "all_infeasible",
            "any_found", "timebox_hit", "max_wall", "execution", "process_wall_measured_definition")}
    audit = json.loads(audit_path.read_text()) if audit_path.exists() else {}
    audit_pass = bool(audit.get("a") == a and audit.get("patterns") == len(st.patterns)
                      and audit.get("patterns_brute_equal_derived")
                      and audit.get("all_patterns_pass_counts_capacity")
                      and audit.get("n_geometry_cases") == len(st.patterns) * len(ST.REPS))
    rec["audit"] = {k: audit.get(k) for k in (
        "a", "timestamp", "wall_s", "constants", "patterns", "patterns_brute_equal_derived",
        "max_degree_entry_in_patterns", "max_pair_sum_in_patterns", "S_distribution",
        "zero_none_boundary", "zero_class_counts", "allowed_zero_classes", "count_checks",
        "all_patterns_pass_counts_capacity", "reps", "n_geometry_cases")}
    rec["audit_pass"] = audit_pass
    rec["all_infeasible_and_audited"] = bool(completion == "complete" and rec["all_infeasible"]
                                              and audit_pass and rec.get("summary_matches_raw")
                                              and not param_errors)

    bounds = json.loads(AR.ROUND9.read_text())
    runs9 = json.loads(AR.RUNS9.read_text())
    rows9 = runs9.get("rows", runs9) if isinstance(runs9, dict) else runs9
    b22 = bounds["22"]
    partial9 = [r for r in rows9 if str(r.get("tag", "")).lower().find("partial") >= 0
                and r.get("a") in (20, 21, 22, 23)]
    tracked_inputs = dict(
        pattern_bounds_path=str(AR.ROUND9.relative_to(REPO)).replace("\\", "/"),
        a22_max_n2=b22.get("max_n2"),
        a22_allowed_n2_nonpartial=b22.get("allowed_n2_nonpartial"),
        a22_note=b22.get("note"),
        a22_rigorous_nonpartial_possible=b22.get("rigorous_nonpartial_possible"),
        round9_partial_rows=[{k: r.get(k) for k in ("file", "tag", "a", "n2", "status", "time_limit",
                                                    "workers", "wall_s", "solve_s")} for r in partial9],
    )
    tracked_prior = {}
    for key, adir in (("a20_round21", TRACKED_ROUND21), ("a21_round22", TRACKED_ROUND22)):
        p = adir / "output/results_summary.json"
        if p.exists():
            d = json.loads(p.read_text())
            aa = "20" if key.startswith("a20") else "21"
            r = d.get("per_a", {}).get(aa, {})
            tracked_prior[key] = dict(
                source=str(p.relative_to(REPO)).replace("\\", "/"),
                tag=(r.get("tags") or [None])[0] if isinstance(r.get("tags"), list) else r.get("tag"),
                n_cases_raw=r.get("n_cases_raw"), final_status_counts=r.get("final_status_counts"),
                all_infeasible=r.get("all_infeasible"),
                all_infeasible_and_audited=r.get("all_infeasible_and_audited"),
                any_found=r.get("any_found"), summary_matches_raw=r.get("summary_matches_raw"),
                driver_total_wall_s=r.get("driver_total_wall_s"),
                n_patterns=r.get("encoding", {}).get("patterns"),
                n2_upper=r.get("encoding", {}).get("n2_upper"))
    rec["tracked_inputs"] = tracked_inputs
    rec["tracked_prior"] = tracked_prior

    C = {}
    if completion == "complete" and rec.get("all_infeasible_and_audited"):
        C["a22_nonpartial_n2_1_22_compact"] = (
            f"1050/1050 INFEASIBLE (exact CP-SAT, tag {tag}, 210 patterns x 5 reps, persistent 16-process pool)")
        C["a22_nonpartial"] = (
            "excluded computationally conditional on: tracked H8 normalization certificate; tracked round9 "
            "a<=23 => k_p<=2 and a22 n2<=22 bounds; derived Gamma-degree/class-count necessary-condition "
            "reduction; its independent arithmetic+geometry audit PASS; OR-Tools CP-SAT exactness; and "
            "completeness of all 1050 cases (no FOUND/FEASIBLE/OPTIMAL/UNKNOWN/timeout/anomaly)")
        C["nonpartial_lower_computational"] = (
            "a>=23 conditional: a<=19 excluded tracked earlier; a=20 nonpartial 350/350 INFEASIBLE tracked "
            "round21 (tag c120_w1_p8, n2_upper=14); a=21 nonpartial 630/630 INFEASIBLE tracked round22 "
            "(tag c120_w1_p16, n2_upper=18); a=22 nonpartial 1050/1050 INFEASIBLE here (tag " + tag +
            ", n2_upper=22), all conditional on the same normalization/bounds/reduction/CP-SAT assumptions; "
            "a=23 nonpartial untouched/open")
        C["general_all_trade_lower_computational"] = (
            "a>=20 remains: a<=19 excluded tracked earlier; a=20,21,22 NONPARTIAL are excluded conditionally "
            "(tracked round21, tracked round22, this run), BUT partial-spread a=20 (n2=0), a=21 (n2=0) and "
            "a=22 (n2=0) are still OPEN (tracked round9 partial_a20/partialL_a20, partial_a21/partialL_a21, "
            "partial_a22/partialL_a22 all UNKNOWN at 90s/180s; not rerun here); a=23 nonpartial and partial "
            "untouched. Do not raise the general all-trades bound above a>=20.")
        C["a22_partial_spread_n2_0"] = (
            "OPEN: tracked round9 partial_a22 UNKNOWN at 90s and partialL_a22 UNKNOWN at 180s; NOT addressed "
            "by this task (this suite is nonpartial n2 in 1..22 only). a22 partial is not excluded.")
        C["still_open"] = dict(
            partial_spread="a20,a21,a22 (and a23) open; tracked round9 UNKNOWN, not rerun here",
            general_nonpartial_after_this="a23 nonpartial untouched (a20 excluded tracked round21; a21 excluded tracked round22; a22 excluded here conditionally)",
            direct_full400_confirmation="a22 direct full-400-line model not run; compact necessary-condition model only",
            independent_sat_engine_or_DRAT="not performed; one exact solver engine OR-Tools CP-SAT used")
        C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked); compact exclusions are computational and conditional"
        C["scope_note"] = ("a22 compact INFEASIBLE is a finite exact-solver computation on a NECESSARY-condition model. "
                           "Do not state an unconditional/all-trades lower bound a>=23.")
    else:
        C["a22_nonpartial"] = (
            f"NOT EXCLUDED / UNRESOLVED: completion={completion}, status_counts={status_counts}, "
            f"missing={len(missing)}, timebox_hit={bool(drv_summary and drv_summary.get('timebox_hit'))}; "
            "completed INFEASIBLE cases are partial evidence only")
        C["nonpartial_lower_computational"] = "unchanged: a>=22 conditional only (a20,a21 prior tracked); a22 not excluded by incomplete run"
        C["general_all_trade_lower_computational"] = "a>=20 remains; partial a20..22 open"
        C["a22_partial_spread_n2_0"] = "OPEN: tracked round9 partial_a22 UNKNOWN at 90s/180s; not addressed here"
        C["still_open"] = dict(partial_spread="a20..23 open", general_nonpartial="a22..23 open if a22 run incomplete")
        C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked)"

    core_scripts = ["common.py", "structure.py", "pattern_model.py", "run_compact_suite.py",
                    "audit_compact.py", "regress_tracked.py", "aggregate_results.py"]
    provenance = {}
    for name in core_scripts:
        sp, tp = HERE / name, TRACKED_ROUND22 / name
        provenance[name] = dict(scratch_sha256=sha256(sp), tracked_sha256=sha256(tp) if tp.exists() else None,
                                identical_to_tracked=(tp.exists() and sha256(sp) == sha256(tp)))
    helpers = {}
    for name in ("run_pooled.py", "aggregate_round23.py"):
        helpers[name] = dict(scratch_sha256=sha256(HERE / name), note="new round23 helper; not present tracked")
    regression = None
    reg_path = OUT / "regression_tracked_a18_a19.json"
    if reg_path.exists():
        regression = json.loads(reg_path.read_text())
    smoke_main_path = aroot / "probes/smoke_a22_D1111_23.json"
    smoke_pool_path = OUT / "pilot/cpsat/pilot_smoke/D1111_23.json"
    smoke = None
    enc_equiv = None
    if smoke_main_path.exists():
        sr = json.loads(smoke_main_path.read_text())
        smoke = {k: sr.get(k) for k in ("model", "a", "pattern", "rep", "status", "solve_s", "build_s",
                                        "wall_s", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints",
                                        "n2_upper", "fixed_n2", "workers", "seed", "internal_limit_s")}
    if smoke_main_path.exists() and smoke_pool_path.exists():
        pr = json.loads(smoke_pool_path.read_text())
        keys = ["model", "a", "pattern", "rep", "workers", "internal_limit_s", "seed", "status",
                "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "n2_upper", "fixed_n2",
                "OTHER", "MAX_DEG", "EDGE_SUM", "MAX_S", "add_edge", "add_class_degree_lb"]
        enc_equiv = dict(main_path=str(smoke_main_path.relative_to(HERE)).replace("\\", "/"),
                         pool_path=str(smoke_pool_path.relative_to(HERE)).replace("\\", "/"),
                         compared_keys=keys,
                         all_equal=all(sr.get(k) == pr.get(k) for k in keys),
                         differing=[k for k in keys if sr.get(k) != pr.get(k)])
    solver_text = f"OR-Tools CP-SAT (ortools {ORTOOLS_VERSION})"
    top = dict(
        task="task-102 / round23 a22 nonpartial compact Gamma-degree/class-count pattern elimination (persistent pool)",
        generated=time.strftime("%Y-%m-%d %H:%M:%S"),
        scratch_dir="scratch/a22-trade-round23",
        solver=solver_text,
        protocol=dict(a=a, tag=tag, expected_cases=len(expected_order), n_patterns=len(st.patterns),
                      reps=[list(r) for r in ST.REPS], internal_limit_s=120, workers_per_case=1,
                      parallel_processes=16, seed=2026122620, n2_upper=n2_upper, n2_fixed=None,
                      model="compact_pattern_general_v1",
                      script="run_pooled.py (persistent multiprocessing spawn pool; ortools imported once/worker; geometry cached once/worker; fresh CpModel/CpSolver per case)"),
        scripts=provenance, round23_helpers=helpers,
        common_py_sha256=provenance["common.py"]["scratch_sha256"],
        regression=regression, smoke_probe=smoke, encoding_equivalence_probe=enc_equiv,
        protocol_checks=protocol_checks, tracked_inputs_a22=tracked_inputs,
        tracked_prior=tracked_prior,
        per_a={"22": rec}, conclusion=C,
    )
    (OUT / "results_summary.json").write_text(json.dumps(top, indent=1) + "\n", encoding="utf-8")
    (aroot / "results_summary.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: rec.get(k) for k in ("a", "tag", "completion", "n_cases_expected", "n_cases_raw",
                                            "invalid_or_incomplete_raw_files", "missing_count",
                                            "final_status_counts", "all_infeasible", "all_infeasible_and_audited",
                                            "any_found", "audit_pass", "summary_matches_raw", "driver_total_wall_s",
                                            "raw_solve_s", "raw_build_s", "raw_wall_s", "raw_process_wall_s",
                                            "slow_threshold_counts", "pool_run")}, ensure_ascii=False, indent=1))
    print("PROTOCOL", json.dumps({k: protocol_checks[k] for k in ("checked_cases", "all_raw_match_protocol",
                                                                   "distinct_worker_pids", "max_cases_on_one_worker", "errors")}, ensure_ascii=False))
    print("ENC_EQUIV", json.dumps(enc_equiv, ensure_ascii=False))
    print("CONCLUSION", json.dumps(C, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
