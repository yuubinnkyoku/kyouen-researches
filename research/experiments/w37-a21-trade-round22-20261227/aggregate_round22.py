#!/usr/bin/env python3
"""Round22 aggregator for the task-97 a21 compact CP-SAT suite.

Reuses ``aggregate_results.summarize_a`` (byte-identical tracked round21 copy,
imported as a module, its CLI main is never run) for the complete-suite
cross-check, but writes task-97/round22 metadata and correct conditional
conclusions.  Also works on a partial suite (timebox cutoff): it reports the
exact valid raw-case count, statuses, remaining cases, timing of completed
cases, per-pattern/per-rep tables, and explicitly refuses to claim exclusion.

Outputs (all under scratch/a21-trade-round22/output):
  results_summary.json
  a21/results_summary.json
  a21/audit_compare_tracked.json
  a21/per_case.tsv
  a21/report_tables.txt
"""
from __future__ import annotations
import hashlib
import json
import re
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

A = 21
TAG_DEFAULT = "c120_w1_p16"
TRACKED = REPO / "research/experiments/w37-a20-trade-round21-20261227"
TRACKED_ROUND21_RESULTS = TRACKED / "output/results_summary.json"
PROGRESS_RE = re.compile(
    r"^\[\d+/\d+\] a=21 (\S+) (\S+) solve=(\S+) build=(\S+) conflicts=(\S+) branches=(\S+) extwall=(\S+)$")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fnum(x):
    if x is None or x == "":
        return None
    try:
        return float(x)
    except Exception:
        return None


def stats(vals, nd=3):
    vals = [v for v in vals if isinstance(v, (int, float))]
    if not vals:
        return None
    return dict(n=len(vals), min=round(min(vals), nd), median=round(statistics.median(vals), nd),
                max=round(max(vals), nd), sum=round(sum(vals), nd))


def read_valid_cases(outdir, expected_keys):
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
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=21)
    ap.add_argument("--tag", default=TAG_DEFAULT)
    ap.add_argument("--n2-upper", type=int, default=18)
    args = ap.parse_args()
    a, tag, n2_upper = args.a, args.tag, args.n2_upper
    assert a == 21, "this round22 aggregator is for a=21 only"
    st = ST.Structure(a)
    aroot = OUT / f"a{a}"
    cpsat = aroot / "cpsat"
    outdir = cpsat / tag
    logs = aroot / "logs"
    summary_path = cpsat / f"{tag}_summary.json"
    boxed_path = aroot / f"boxed_{tag}_summary.json"
    audit_path = aroot / "audit_compact.json"
    per_case_tsv = aroot / "per_case.tsv"
    tables_txt = aroot / "report_tables.txt"
    compare_path = aroot / "audit_compare_tracked.json"
    expected_order = [(pn, tuple(rep)) for pn in st.patterns for rep in ST.REPS]
    expected_keys = set(expected_order)
    valid, invalid_raw, extra_raw = read_valid_cases(outdir, expected_keys)
    missing = [k for k in expected_order if k not in valid]
    boxed = json.loads(boxed_path.read_text()) if boxed_path.exists() else None
    drv_summary = None
    if summary_path.exists():
        try:
            drv_summary = json.loads(summary_path.read_text())
        except Exception as e:
            invalid_raw.append(f"driver summary unreadable: {e}")
    # extwall from driver log (useful when killed before summary was written)
    extwall_log = {}
    dlog = aroot / f"driver_{tag}.log"
    if dlog.exists():
        for ln in dlog.read_text(encoding="utf-8", errors="replace").splitlines():
            m = PROGRESS_RE.match(ln.strip())
            if m:
                extwall_log[m.group(1)] = fnum(m.group(7))
    proc_wall_by_key = {}
    if drv_summary:
        for row in drv_summary.get("cases", []):
            proc_wall_by_key[(row.get("pattern"), tuple(row.get("rep", [])))] = row.get("process_wall_measured")

    # per-case raw-record protocol checks (worker-written metadata)
    param_expect = dict(model="compact_pattern_general_v1", a=21, n2_upper=18, fixed_n2=None,
                        internal_limit_s=120.0, workers=1, seed=2026122620, add_edge=True,
                        add_class_degree_lb=True, OTHER=19, MAX_DEG=6, EDGE_SUM=7, MAX_S=9)
    param_errors = []
    for key, r in valid.items():
        name = f"{key[0]}_{key[1][0]}{key[1][1]}"
        for k, want in param_expect.items():
            if r.get(k) != want:
                param_errors.append(f"{name}: {k}={r.get(k)!r} expected {want!r}")
        # external kill guard in the driver is timeout+60=180s; a solve may exceed
        # the 120s internal limit by a small solver-check overhead.  Flag only a
        # solve beyond the external guard.
        if not (isinstance(r.get("solve_s"), (int, float)) and 0 <= r["solve_s"] <= 180.0):
            param_errors.append(f"{name}: solve_s outside [0,180]: {r.get('solve_s')!r}")
    protocol_checks = dict(checked_cases=len(valid), expected=param_expect, errors=param_errors,
                           all_raw_match_protocol=not param_errors)

    # per-case records in expected order (valid only)
    rows = []
    for key in expected_order:
        r = valid.get(key)
        if r is None:
            continue
        name = f"{key[0]}_{key[1][0]}{key[1][1]}"
        pw = proc_wall_by_key.get(key, extwall_log.get(name))
        rows.append(dict(name=name, pattern=key[0], rep=list(key[1]), status=r.get("status"),
                         solve_s=r.get("solve_s"), build_s=r.get("build_s"), wall_s=r.get("wall_s"),
                         conflicts=r.get("conflicts"), branches=r.get("branches"),
                         nP=r.get("nP"), nN=r.get("nN"), shared=r.get("shared"),
                         nmodel_vars=r.get("nmodel_vars"), nmodel_constraints=r.get("nmodel_constraints"),
                         process_wall_measured=pw, FOUND=r.get("FOUND"),
                         timestamp=r.get("timestamp"), raw=r))
    status_counts = dict(sorted(Counter(r["status"] for r in rows).items()))
    found = [r for r in rows if r.get("FOUND")]
    non_infeasible = [r for r in rows if r["status"] != "INFEASIBLE"]
    completion = "complete" if (len(missing) == 0 and drv_summary is not None and boxed is not None
                                and boxed.get("all_cases_complete")) else "partial"
    all_infeasible = (len(rows) == len(expected_order) and len(non_infeasible) == 0)
    timing = dict(
        solve_s=stats([r["solve_s"] for r in rows], 3),
        build_s=stats([r["build_s"] for r in rows], 3),
        wall_s=stats([r["wall_s"] for r in rows], 3),
        process_wall_measured=stats([r["process_wall_measured"] for r in rows], 2),
        conflicts=stats([r["conflicts"] for r in rows], 0),
        branches=stats([r["branches"] for r in rows], 0),
    )

    # ---------- per-case TSV and report tables ----------
    cols = ["pattern", "rep", "status", "solve_s", "build_s", "wall_s", "conflicts", "branches",
            "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "process_wall_measured", "FOUND"]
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
           "EXTERNAL_TIMEOUT": "X", "NO_RESULT": "N"}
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
                                n_done=len(pat_rows), n_inf=sum(1 for r in pat_rows if r["status"] == "INFEASIBLE"),
                                n_other=sum(1 for r in pat_rows if r["status"] != "INFEASIBLE"),
                                max_solve_s=max((r["solve_s"] for r in pat_rows if isinstance(r["solve_s"], (int, float))), default=None)))
    by_rep = {}
    for rep in ST.REPS:
        rr = [r for r in rows if tuple(r["rep"]) == rep]
        by_rep[f"{rep[0]},{rep[1]}"] = dict(n_done=len(rr),
                                            statuses=dict(sorted(Counter(r["status"] for r in rr).items())),
                                            solve_s=stats([r["solve_s"] for r in rr], 3),
                                            process_wall_measured=stats([r["process_wall_measured"] for r in rr], 2))
    slowest = sorted([r for r in rows if isinstance(r["solve_s"], (int, float))],
                     key=lambda r: -(r["solve_s"] or 0))[:15]
    T = []
    T.append(f"REPORT TABLES — task-97 round22 a=21 compact CP-SAT suite, tag {tag}")
    T.append(f"generated {time.strftime('%Y-%m-%d %H:%M:%S')} ; completion={completion}")
    T.append(f"expected={len(expected_order)} valid_raw={len(rows)} invalid_raw={len(invalid_raw)} "
             f"extra_raw={len(extra_raw)} missing={len(missing)}")
    T.append(f"status_counts={json.dumps(status_counts)} all_infeasible={all_infeasible} "
             f"any_found={bool(found)}")
    T.append("")
    T.append("== TIMING (completed raw cases; worker times measured inside each process) ==")
    for k, v in timing.items():
        T.append(f"{k}: {json.dumps(v)}")
    T.append("")
    T.append("== PER REP ==")
    for k, v in by_rep.items():
        T.append(f"rep=({k}) n_done={v['n_done']} statuses={json.dumps(v['statuses'])} "
                 f"solve_s={json.dumps(v['solve_s'])} proc_wall={json.dumps(v['process_wall_measured'])}")
    T.append("")
    T.append("== PER PATTERN (rep order 23,24,26,27,46 ; I=INFEASIBLE U=UNKNOWN F=FEASIBLE O=OPTIMAL X=EXTERNAL_TIMEOUT N=NO_RESULT -=missing) ==")
    T.append("pattern rdeg(r0,r1d,s1,s2) S rep_status n_done n_inf n_other max_solve_s")
    for p in per_pattern:
        T.append(f"{p['pattern']} ({p['r0']},{p['r1d']},{p['s1']},{p['s2']}) {p['S']} {p['rep_status']} "
                 f"{p['n_done']} {p['n_inf']} {p['n_other']} {p['max_solve_s']}")
    T.append("")
    T.append("== SLOWEST 15 BY solve_s ==")
    for r in slowest:
        T.append(f"{r['name']} {r['status']} solve={r['solve_s']} build={r['build_s']} wall={r['wall_s']} "
                 f"conflicts={r['conflicts']} branches={r['branches']} proc_wall={r['process_wall_measured']}")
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

    # ---------- complete-suite path: reuse tracked aggregate_results.summarize_a ----------
    rec = None
    if completion == "complete":
        rec = AR.summarize_a(a, tag, n2_upper)
        # Cross-check our own raw reading agrees with summarize_a.
        assert rec.get("n_cases_raw") == len(rows) == len(expected_order)
        assert rec.get("summary_matches_raw") is True, rec.get("errors")
    else:
        rec = dict(
            a=a, tag=tag,
            completion=("PARTIAL: boxed suite stopped before all cases finished; no driver summary; not all cases excluded"
                        if boxed and boxed.get("killed_by_timebox") else
                        "INCOMPLETE: missing cases or missing driver summary"),
            n_cases_expected=len(expected_order), n_cases_raw_valid=len(rows),
            n_cases_raw_files_on_disk=len(list(outdir.glob("*.json"))),
            invalid_or_incomplete_raw_files=invalid_raw, extra_files=extra_raw,
            summary_present=drv_summary is not None,
            summary_matches_raw=False,
            final_status_counts=status_counts,
            n_infeasible=status_counts.get("INFEASIBLE", 0),
            n_feasible_or_optimal=status_counts.get("FEASIBLE", 0) + status_counts.get("OPTIMAL", 0),
            n_non_infeasible_completed=len(non_infeasible),
            any_found=bool(found),
            found=[dict(pattern=r["pattern"], rep=r["rep"], status=r["status"], A=r["raw"].get("A"),
                        R=r["raw"].get("R"), hex_A=r["raw"].get("hex_A"), hex_R=r["raw"].get("hex_R"),
                        model_x_count=r["raw"].get("model_x_count"), verification=r["raw"].get("verification"))
                   for r in found],
            non_infeasible=[dict(pattern=r["pattern"], rep=r["rep"], status=r["status"], solve_s=r["solve_s"],
                                 wall_s=r["wall_s"], process_wall_measured=r["process_wall_measured"])
                            for r in non_infeasible],
            missing_count=len(missing),
            missing_cases=[dict(pattern=pn, rep=list(rep)) for pn, rep in missing],
            all_infeasible=False,
            all_infeasible_and_audited=False,
            timing=timing,
            per_rep=by_rep,
            slowest_by_solve=[{k: r[k] for k in ("pattern", "rep", "status", "solve_s", "build_s", "wall_s",
                                                  "conflicts", "branches", "process_wall_measured")}
                              for r in slowest],
            raw_solve_s=timing["solve_s"], raw_build_s=timing["build_s"], raw_wall_s=timing["wall_s"],
            raw_process_wall_s=timing["process_wall_measured"], raw_conflicts=timing["conflicts"],
            raw_branches=timing["branches"], protocol_checks=protocol_checks,
        )
    rec["protocol_checks"] = protocol_checks
    if boxed:
        rec["boxed_run"] = {k: boxed.get(k) for k in (
            "driver_pid", "driver_returncode", "start_time", "end_time", "elapsed_s",
            "killed_by_timebox", "kill_reason", "in_final_wave_grace", "grace_used_s",
            "raw_case_json_count", "raw_status_counts", "remaining_count", "driver_summary_present",
            "all_cases_complete", "solve_s_summary", "process_wall_measured_summary",
            "driver_log", "monitor_log")}
    # audit cross-check against tracked a21 audit
    audit = json.loads(audit_path.read_text()) if audit_path.exists() else {}
    ref_path = aroot / "tracked_ref_audit_compact.json"
    compare = dict(
        fresh_audit_sha256=sha256(audit_path) if audit_path.exists() else None,
        tracked_ref_audit_sha256=sha256(ref_path) if ref_path.exists() else None,
        tracked_ref_path="research/experiments/w37-a20-trade-round21-20261227/output/a21/audit_compact.json",
        tracked_ref_sha256_matches_copied=(sha256(ref_path) == sha256(TRACKED / "output/a21/audit_compact.json"))
        if ref_path.exists() and (TRACKED / "output/a21/audit_compact.json").exists() else None,
    )
    if ref_path.exists() and audit:
        ref = json.loads(ref_path.read_text())
        compare["differing_keys_vs_tracked_ref"] = [k for k in sorted(set(audit) | set(ref)) if audit.get(k) != ref.get(k)]
        compare["fresh_wall_s"] = audit.get("wall_s")
        compare["tracked_ref_wall_s"] = ref.get("wall_s")
        compare["all_other_fields_equal"] = set(compare["differing_keys_vs_tracked_ref"]) <= {"timestamp", "wall_s"}
        compare["fresh_n_geometry_cases"] = audit.get("n_geometry_cases")
        compare["fresh_patterns"] = audit.get("patterns")
    compare_path.write_text(json.dumps(compare, indent=1) + "\n", encoding="utf-8")
    audit_pass = bool(audit.get("patterns_brute_equal_derived") and audit.get("all_patterns_pass_counts_capacity")
                      and audit.get("n_geometry_cases") == len(st.patterns) * len(ST.REPS)
                      and audit.get("a") == a and audit.get("patterns") == len(st.patterns))
    rec["audit"] = {k: audit.get(k) for k in (
        "a", "patterns", "patterns_brute_equal_derived", "max_degree_entry_in_patterns",
        "max_pair_sum_in_patterns", "S_distribution", "zero_class_counts", "allowed_zero_classes",
        "zero_none_boundary", "count_checks", "all_patterns_pass_counts_capacity", "n_geometry_cases",
        "reps", "wall_s", "timestamp")}
    rec["audit_pass"] = audit_pass
    if completion == "complete":
        rec["all_infeasible_and_audited"] = bool(rec["all_infeasible"] and audit_pass and rec["summary_matches_raw"]
                                                 and not param_errors)

    # ---------- tracked inputs ----------
    bounds = json.loads(AR.ROUND9.read_text())
    runs9 = json.loads(AR.RUNS9.read_text())
    rows9 = runs9.get("rows", runs9) if isinstance(runs9, dict) else runs9
    b21 = bounds["21"]
    prow = [r for r in rows9 if r.get("tag") in ("partial_a21", "partialL_a21")]
    tracked_inputs = dict(
        pattern_bounds_path=str(AR.ROUND9.relative_to(REPO)).replace("\\", "/"),
        a21_allowed_n2_nonpartial=b21.get("allowed_n2_nonpartial"),
        a21_max_n2=b21.get("max_n2"),
        a21_note=b21.get("note"),
        a21_rigorous_nonpartial_possible=b21.get("rigorous_nonpartial_possible"),
        round9_partial_a21=[{k: r.get(k) for k in ("file", "tag", "a", "n2", "status", "time_limit",
                                                   "workers", "wall_s", "solve_s")} for r in prow],
    )
    tracked_a20 = None
    if TRACKED_ROUND21_RESULTS.exists():
        tr = json.loads(TRACKED_ROUND21_RESULTS.read_text())
        r20 = tr.get("per_a", {}).get("20", {})
        tracked_a20 = dict(
            source=str(TRACKED_ROUND21_RESULTS.relative_to(REPO)).replace("\\", "/"),
            tag="c120_w1_p8",
            n_cases_raw=r20.get("n_cases_raw"),
            final_status_counts=r20.get("final_status_counts"),
            all_infeasible=r20.get("all_infeasible"),
            all_infeasible_and_audited=r20.get("all_infeasible_and_audited"),
            any_found=r20.get("any_found"),
            summary_matches_raw=r20.get("summary_matches_raw"),
            driver_total_wall_s=r20.get("driver_total_wall_s"),
            n_patterns=r20.get("encoding", {}).get("patterns"),
            n2_upper=r20.get("encoding", {}).get("n2_upper"),
            tracked_conclusion=tr.get("conclusion", {}).get("a20_nonpartial"),
        )
    rec["tracked_inputs"] = tracked_inputs

    # ---------- conclusions (strictly conditional, no overclaim) ----------
    C = {}
    if completion == "complete" and rec.get("all_infeasible_and_audited") and rec.get("all_infeasible"):
        C["a21_nonpartial_n2_1_18_compact"] = f"630/630 INFEASIBLE (exact CP-SAT, tag {tag}, 126 patterns x 5 reps)"
        C["a21_nonpartial"] = ("excluded computationally conditional on: tracked H8 normalization certificate; "
                               "tracked round9 a<=23 => k_p<=2 and a21 n2<=18 bounds; derived Gamma-degree/"
                               "class-count necessary-condition reduction; its independent arithmetic+geometry "
                               "audit PASS; OR-Tools CP-SAT exactness; and the completeness of all 630 cases "
                               "(no FOUND/FEASIBLE/OPTIMAL/UNKNOWN/timeout/anomaly)")
        C["nonpartial_lower_computational"] = ("a>=22 conditional: a=20 nonpartial 350/350 INFEASIBLE in tracked "
                                               "round21 (tag c120_w1_p8) and a=21 nonpartial 630/630 INFEASIBLE "
                                               "in this task-97 round22 run (tag " + tag + "), both conditional on "
                                               "the same reduction/CP-SAT assumptions; a=22,23 nonpartial untouched")
        C["general_all_trade_lower_computational"] = ("a>=20 remains: a<=19 excluded in tracked round19/earlier; "
                                                      "a20 and a21 NONPARTIAL are excluded conditionally (tracked round21 "
                                                      "and this run), BUT partial-spread a=20 (n2=0) and partial-spread "
                                                      "a=21 (n2=0) are still OPEN (tracked round9 UNKNOWN at 90s/180s; "
                                                      "not rerun here); a=22,23 nonpartial and partial untouched")
        C["a21_partial_spread_n2_0"] = ("OPEN: tracked round9 partial_a21 UNKNOWN at 90s and partialL_a21 UNKNOWN "
                                        "at 180s; NOT addressed by this task (this suite is nonpartial n2 in 1..18 only)")
        C["a20_partial_spread_n2_0"] = ("OPEN: tracked round9 partial_a20 UNKNOWN at 90s and partialL_a20 UNKNOWN "
                                        "at 180s; tracked round21 did not rerun it")
        C["still_open"] = dict(
            partial_spread="a20,a21 (and a22..23) open; tracked round9 UNKNOWN, not rerun here",
            general_nonpartial_after_this="a22..23 nonpartial untouched (a20 excluded tracked round21; a21 excluded here)",
            direct_full400_confirmation="a21 direct full-400-line model not run by this task; compact necessary-condition model only",
            independent_sat_engine_or_DRAT="not performed; one exact solver engine OR-Tools CP-SAT used")
        C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked); compact exclusions are computational and conditional"
        C["scope_note"] = ("a21 compact INFEASIBLE is a finite exact-solver computation on a NECESSARY-condition model. "
                           "Do not state an unconditional/all-trades lower bound a>=22.")
    else:
        if completion == "partial":
            C["a21_nonpartial_n2_1_18_compact"] = (
                f"PARTIAL: {len(rows)}/{len(expected_order)} valid raw cases; status_counts={status_counts}; "
                f"missing={len(missing)}; killed_by_timebox={bool(boxed and boxed.get('killed_by_timebox'))}; "
                f"no exclusion claim")
            C["a21_nonpartial"] = ("NOT EXCLUDED / UNRESOLVED by this run: suite incomplete at timebox cutoff, so a21 "
                                   "nonpartial remains OPEN. Completed INFEASIBLE cases are only partial evidence.")
            C["nonpartial_lower_computational"] = ("unchanged: a>=21 conditional only (a=20 nonpartial excluded in "
                                                   "tracked round21); this run did not complete all630 a21 cases")
            C["general_all_trade_lower_computational"] = "a>=20 remains; a21 nonpartial not excluded by incomplete run"
            C["a21_partial_spread_n2_0"] = "OPEN: tracked round9 partial_a21 UNKNOWN at 90s/180s; not addressed here"
            C["still_open"] = dict(partial_spread="a20,a21.. open", general_nonpartial="a21..23 open (a21 suite incomplete)",
                                   missing_cases=len(missing))
            C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked)"
        else:
            C["a21_nonpartial"] = "complete suite but NOT all INFEASIBLE or audit/cross-check failed; see counts/rec; no exclusion claim"
            C["general_all_trade_lower_computational"] = "a>=20 remains; inspect non-infeasible cases"
            if found:
                C["FOUND"] = "FOUND true in raw records — validate independently before any claim"
            C["still_open"] = dict(note="inspect found/non-infeasible cases")
            C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked)"

    core_scripts = ["common.py", "structure.py", "pattern_model.py", "run_compact_suite.py",
                    "audit_compact.py", "regress_tracked.py", "aggregate_results.py"]
    provenance = {}
    for name in core_scripts:
        sp = HERE / name
        tp = TRACKED / name
        provenance[name] = dict(scratch_sha256=sha256(sp), tracked_sha256=sha256(tp) if tp.exists() else None,
                                identical_to_tracked=(tp.exists() and sha256(sp) == sha256(tp)))
    helpers = {}
    for name in ("run_boxed.py", "aggregate_round22.py"):
        helpers[name] = dict(scratch_sha256=sha256(HERE / name), note="new round22 helper; not present tracked")
    regression = None
    reg_path = OUT / "regression_tracked_a18_a19.json"
    if reg_path.exists():
        regression = json.loads(reg_path.read_text())
    smoke_path = aroot / "probes/smoke_a21_D1111_23.json"
    smoke = None
    if smoke_path.exists():
        sr = json.loads(smoke_path.read_text())
        smoke = {k: sr.get(k) for k in ("model", "a", "pattern", "rep", "status", "solve_s", "build_s",
                                        "wall_s", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints",
                                        "n2_upper", "fixed_n2", "workers", "seed", "internal_limit_s")}
    solver_text = f"OR-Tools CP-SAT (ortools {ORTOOLS_VERSION})"
    top = dict(
        task="task-97 / round22 a21 nonpartial compact Gamma-degree/class-count pattern elimination",
        generated=time.strftime("%Y-%m-%d %H:%M:%S"),
        scratch_dir="scratch/a21-trade-round22",
        solver=solver_text,
        protocol=dict(a=a, tag=tag, expected_cases=len(expected_order), n_patterns=len(st.patterns),
                      reps=[list(r) for r in ST.REPS], internal_limit_s=120, workers_per_case=1,
                      parallel_processes=16, seed=2026122620, n2_upper=n2_upper, n2_fixed=None,
                      model="compact_pattern_general_v1", timebox_s=1500, grace_final_wave_s=220,
                      script="run_boxed.py -> run_compact_suite.py -> pattern_model.py (one subprocess per case)"),
        scripts=provenance, round22_helpers=helpers,
        common_py_sha256=provenance["common.py"]["scratch_sha256"],
        tracked_common_sha256=sha256(REPO / "research/experiments/w37-a19-trade-round19-20261226/common.py"),
        regression=regression, smoke_probe=smoke,
        audit_compare_tracked=compare,
        tracked_inputs_a21=tracked_inputs, tracked_a20_round21=tracked_a20,
        protocol_checks=protocol_checks,
        per_a={"21": rec}, conclusion=C,
    )
    (OUT / "results_summary.json").write_text(json.dumps(top, indent=1) + "\n", encoding="utf-8")
    (aroot / "results_summary.json").write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: rec.get(k) for k in ("a", "tag", "completion", "n_cases_expected", "n_cases_raw_valid",
                                            "n_cases_raw", "invalid_or_incomplete_raw_files", "missing_count",
                                            "final_status_counts", "all_infeasible", "all_infeasible_and_audited",
                                            "any_found", "audit_pass", "summary_matches_raw", "driver_total_wall_s",
                                            "raw_solve_s", "raw_build_s", "raw_wall_s", "raw_process_wall_s",
                                            "boxed_run")}, ensure_ascii=False, indent=1))
    print("CONCLUSION", json.dumps(C, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
