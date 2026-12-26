#!/usr/bin/env python3
"""Finalize task-102: primary c120_w1_p16 suite + w4/600 resolution of its one UNKNOWN.

Writes output/results_summary.json, output/a22/results_summary.json,
output/a22/per_case.tsv, output/a22/report_tables.txt and prints conclusions.
"""
from __future__ import annotations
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
PRIMARY_TAG = "c120_w1_p16"
RES_TAG = "c600_w4_p4"
TRACKED22 = REPO / "research/experiments/w37-a21-trade-round22-20261227"
TRACKED21 = REPO / "research/experiments/w37-a20-trade-round21-20261227"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stats(vals, nd=3):
    vals = [v for v in vals if isinstance(v, (int, float))]
    if not vals:
        return None
    return dict(n=len(vals), min=round(min(vals), nd), median=round(statistics.median(vals), nd),
                max=round(max(vals), nd), sum=round(sum(vals), nd))


def main():
    st = ST.Structure(A)
    aroot = OUT / f"a{A}"
    cpsat = aroot / "cpsat"
    expected = [(pn, tuple(rep)) for pn in st.patterns for rep in ST.REPS]
    exp_names = {f"{pn}_{r[0]}{r[1]}.json" for pn, r in expected}
    pdir = cpsat / PRIMARY_TAG
    rdir = cpsat / RES_TAG
    raw, invalid, extra = {}, [], []
    for p in sorted(pdir.glob("*.json")):
        if p.name not in exp_names:
            extra.append(p.name)
            continue
        try:
            r = json.loads(p.read_text())
        except Exception as e:
            invalid.append(f"{p.name}: {e}")
            continue
        k = (r.get("pattern"), tuple(r.get("rep", [])))
        if k not in set(expected) or r.get("a") != A:
            invalid.append(f"{p.name}: bad metadata")
            continue
        raw[k] = r
    missing = [k for k in expected if k not in raw]
    psum_path = cpsat / f"{PRIMARY_TAG}_summary.json"
    psum = json.loads(psum_path.read_text())
    res_path = rdir / "D1111_23.json"
    res = json.loads(res_path.read_text())
    rsum = json.loads((cpsat / f"{RES_TAG}_summary.json").read_text())
    a1dir = aroot / "retry/attempt1"
    a1_raw = json.loads((a1dir / "D1111_23.json").read_text())
    a1_sum = json.loads((a1dir / "c120_w1_p16_summary.json").read_text())
    pilot_path = OUT / "pilot/cpsat/c120_w1_p16_pilot/D1111_23.json"
    pilot_raw = json.loads(pilot_path.read_text()) if pilot_path.exists() else None
    pilot_sum = json.loads((OUT / "pilot/cpsat/c120_w1_p16_pilot_summary.json").read_text()) if (OUT / "pilot/cpsat/c120_w1_p16_pilot_summary.json").exists() else None

    # primary protocol checks (final primary dir = 1049 original + 1 retry UNKNOWN)
    perr = []
    want_primary = dict(model="compact_pattern_general_v1", a=22, n2_upper=22, fixed_n2=None,
                        internal_limit_s=120.0, workers=1, seed=2026122620, add_edge=True,
                        add_class_degree_lb=True, OTHER=20, MAX_DEG=7, EDGE_SUM=8, MAX_S=10)
    for k, r in raw.items():
        for kk, vv in want_primary.items():
            if r.get(kk) != vv:
                perr.append(f"{k}: {kk}={r.get(kk)!r}!={vv!r}")
        if r.get("tag") != PRIMARY_TAG:
            perr.append(f"{k}: tag")
        if not (isinstance(r.get("solve_s"), (int, float)) and 0 <= r["solve_s"] <= 180):
            perr.append(f"{k}: solve_s out of bounds")
        if r.get("FOUND") not in (False, None):
            perr.append(f"{k}: FOUND")
    pcounts = dict(sorted(Counter(r["status"] for r in raw.values()).items()))
    # cross-check against copied aggregate_results.summarize_a (reads summary + raw)
    rec = AR.summarize_a(A, PRIMARY_TAG, 22)
    cross_ok = bool(rec.get("summary_matches_raw") is True and rec.get("n_cases_raw") == len(expected) == len(raw)
                    and not rec.get("errors") and not rec.get("extra_json"))
    # resolution protocol checks
    want_res = dict(want_primary)
    want_res.update(internal_limit_s=600.0, workers=4)
    rerr = []
    for kk, vv in want_res.items():
        if res.get(kk) != vv:
            rerr.append(f"{kk}={res.get(kk)!r}!={vv!r}")
    if res.get("tag") != RES_TAG or res.get("pattern") != "D1111" or res.get("rep") != [2, 3] or res.get("status") != "INFEASIBLE":
        rerr.append("resolution identity/status mismatch")
    for kk in ("nP", "nN", "shared", "nmodel_vars", "nmodel_constraints"):
        if res.get(kk) != raw[("D1111", (2, 3))].get(kk):
            rerr.append(f"resolution {kk} differs from primary encoding")
    if rsum.get("n_cases") != 1 or rsum.get("status_counts") != {"INFEASIBLE": 1} or rsum.get("timebox_hit"):
        rerr.append("resolution summary mismatch")
    # combined resolution
    unresolved = []
    rows = []
    for pn, rep in expected:
        r = raw[(pn, rep)]
        by = "primary"
        sr = r
        if r["status"] != "INFEASIBLE":
            if (pn, rep) == ("D1111", (2, 3)) and res["status"] == "INFEASIBLE":
                by = f"resolution:{RES_TAG}"
                sr = res
            else:
                unresolved.append(f"{pn}_{rep[0]}{rep[1]}")
        rows.append(dict(name=f"{pn}_{rep[0]}{rep[1]}", pattern=pn, rep=list(rep),
                         primary_status=r["status"], primary_solve_s=r.get("solve_s"),
                         resolved_by=by, resolved_status=sr["status"],
                         resolved_solve_s=sr.get("solve_s"), resolved_build_s=sr.get("build_s"),
                         resolved_conflicts=sr.get("conflicts"), resolved_branches=sr.get("branches"),
                         resolved_worker_pid=sr.get("worker_pid"), resolved_tag=sr.get("tag")))
    combined_resolved = len(rows) == len(expected) and not unresolved
    # timing stats from final primary raw (1049 original + retry)
    timing = dict(
        solve_s=stats([r.get("solve_s") for r in raw.values()]),
        build_s=stats([r.get("build_s") for r in raw.values()]),
        wall_s=stats([r.get("wall_s") for r in raw.values()]),
        conflicts=stats([r.get("conflicts") for r in raw.values()], 0),
        branches=stats([r.get("branches") for r in raw.values()], 0),
    )
    slow = sorted(raw.values(), key=lambda r: -(r.get("solve_s") or 0))[:15]
    worker_counts = Counter(r.get("worker_pid") for r in raw.values())
    pids_primary = sorted({r.get("worker_pid") for r in raw.values() if r.get("worker_pid") != res.get("worker_pid")})
    by_rep = {}
    for rep in ST.REPS:
        rr = [raw[(pn, rep)] for pn in st.patterns]
        by_rep[f"{rep[0]},{rep[1]}"] = dict(n_done=len(rr),
                                            primary_statuses=dict(sorted(Counter(r["status"] for r in rr).items())),
                                            solve_s=stats([r.get("solve_s") for r in rr]),
                                            build_s=stats([r.get("build_s") for r in rr]))
    # audit / regression
    audit = json.loads((aroot / "audit_compact.json").read_text())
    audit_pass = bool(audit.get("a") == A and audit.get("patterns") == len(st.patterns) == 210
                      and audit.get("patterns_brute_equal_derived") and audit.get("all_patterns_pass_counts_capacity")
                      and audit.get("n_geometry_cases") == len(st.patterns) * len(ST.REPS) == 1050
                      and audit.get("count_checks") == 2100)
    reg = json.loads((OUT / "regression_tracked_a18_a19.json").read_text())
    reg_ok = all(r["patterns_equal"] and r["counts_equal"] and r["universes_equal"] and r["geometry_equal"]
                 and r["n_stats_equal"] == r["n_patterns"] * r["n_reps"] for r in reg["rows"])
    smoke_main = json.loads((aroot / "probes/smoke_a22_D1111_23.json").read_text())
    smoke_pool = json.loads((OUT / "pilot/cpsat/pilot_smoke/D1111_23.json").read_text())
    enc_keys = ["model", "a", "pattern", "rep", "workers", "internal_limit_s", "seed", "status",
                "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "n2_upper", "fixed_n2",
                "OTHER", "MAX_DEG", "EDGE_SUM", "MAX_S", "add_edge", "add_class_degree_lb"]
    enc_equal = all(smoke_main.get(k) == smoke_pool.get(k) for k in enc_keys) and all(smoke_main.get(k) == res.get(k) for k in enc_keys if k not in ("status", "internal_limit_s", "workers"))
    # bounds / tracked inputs
    bounds = json.loads(AR.ROUND9.read_text())
    runs9 = json.loads(AR.RUNS9.read_text())
    rows9 = runs9.get("rows", runs9) if isinstance(runs9, dict) else runs9
    b22 = bounds["22"]
    partial9 = [r for r in rows9 if str(r.get("tag", "")).lower().find("partial") >= 0 and r.get("a") in (20, 21, 22, 23)]
    prior = {}
    for key, adir, aa in (("a20_round21", TRACKED21, "20"), ("a21_round22", TRACKED22, "21")):
        d = json.loads((adir / "output/results_summary.json").read_text())
        r = d.get("per_a", {}).get(aa, {})
        prior[key] = dict(n_cases_raw=r.get("n_cases_raw"), final_status_counts=r.get("final_status_counts"),
                          all_infeasible=r.get("all_infeasible"), all_infeasible_and_audited=r.get("all_infeasible_and_audited"),
                          any_found=r.get("any_found"), n2_upper=r.get("encoding", {}).get("n2_upper"),
                          driver_total_wall_s=r.get("driver_total_wall_s"))
    # provenance
    core = ["common.py", "structure.py", "pattern_model.py", "run_compact_suite.py",
            "audit_compact.py", "regress_tracked.py", "aggregate_results.py"]
    prov = {}
    for n in core:
        sp, tp = HERE / n, TRACKED22 / n
        prov[n] = dict(scratch_sha256=sha256(sp), tracked_sha256=sha256(tp),
                       identical_to_tracked=sha256(sp) == sha256(tp))
    helpers = {n: dict(scratch_sha256=sha256(HERE / n)) for n in
               ("run_pooled.py", "aggregate_round23.py", "finalize_round23.py")}
    # report files
    cols = ["pattern", "rep", "primary_status", "primary_solve_s", "resolved_by",
            "resolved_status", "resolved_solve_s", "resolved_build_s", "resolved_conflicts",
            "resolved_branches", "resolved_worker_pid", "resolved_tag"]
    with open(aroot / "per_case.tsv", "w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for row in rows:
            vals = []
            for c in cols:
                v = row.get(c)
                if c == "rep":
                    v = f"{v[0]},{v[1]}"
                vals.append("" if v is None else str(v))
            f.write("\t".join(vals) + "\n")
    T = []
    T.append("REPORT TABLES — task-102 round23 a=22 persistent-pool compact CP-SAT")
    T.append(f"generated {time.strftime('%Y-%m-%d %H:%M:%S')}")
    T.append(f"primary tag {PRIMARY_TAG}: expected={len(expected)} raw={len(raw)} invalid={len(invalid)} extra={len(extra)} missing={len(missing)} statuses={json.dumps(pcounts)}")
    T.append(f"primary all_infeasible=False; sole non-INFEASIBLE: D1111_23 UNKNOWN (final same-protocol retry solve={raw[('D1111',(2,3))]['solve_s']}); first attempt archived solve={a1_raw['solve_s']}")
    T.append(f"resolution tag {RES_TAG}: D1111_23 status={res['status']} solve={res['solve_s']} build={res['build_s']} conflicts={res['conflicts']} branches={res['branches']} workers={res['workers']} internal_limit={res['internal_limit_s']}")
    T.append(f"combined: {len(expected)-len(unresolved)}/{len(expected)} resolved INFEASIBLE; unresolved={unresolved}")
    T.append(f"pilot same-protocol D1111_23: status={pilot_raw['status']} solve={pilot_raw['solve_s']} workers={pilot_raw['workers']} limit={pilot_raw['internal_limit_s']} (24/24 pilot INFEASIBLE)")
    T.append("")
    T.append("== TIMING (final primary raw; 1049 from first full pass + 1 retry) ==")
    for k, v in timing.items():
        T.append(f"{k}: {json.dumps(v)}")
    T.append("")
    T.append("== PER REP (primary raw) ==")
    for k, v in by_rep.items():
        T.append(f"rep=({k}) n_done={v['n_done']} statuses={json.dumps(v['primary_statuses'])} solve_s={json.dumps(v['solve_s'])} build_s={json.dumps(v['build_s'])}")
    T.append("")
    T.append("== SLOWEST 15 BY PRIMARY solve_s ==")
    for r in slow:
        T.append(f"{r['pattern']}_{r['rep'][0]}{r['rep'][1]} {r['status']} solve={r['solve_s']} build={r['build_s']} wall={r['wall_s']} conflicts={r['conflicts']} branches={r['branches']} pid={r.get('worker_pid')}")
    T.append("")
    T.append("== RESOLUTION ==")
    T.append(json.dumps({k: res.get(k) for k in ("pattern", "rep", "status", "workers", "internal_limit_s", "seed", "solve_s", "build_s", "conflicts", "branches", "nmodel_vars", "nmodel_constraints", "n2_upper", "FOUND")}))
    T.append("")
    T.append("== AUDIT / REGRESSION / ENCODING ==")
    T.append(f"audit_pass={audit_pass} patterns={audit.get('patterns')} Sdist={json.dumps(audit.get('S_distribution'))} count_checks={audit.get('count_checks')} geometry_cases={audit.get('n_geometry_cases')} zero_none={audit.get('zero_none_boundary',{}).get('n_patterns')}")
    T.append(f"regression_ok={reg_ok}")
    T.append(f"encoding_probe_equal_main_pool_resolution={enc_equal}")
    (aroot / "report_tables.txt").write_text("\n".join(T) + "\n", encoding="utf-8")

    C = {}
    if combined_resolved and audit_pass and reg_ok and not perr and not rerr and cross_ok and enc_equal:
        C["a22_nonpartial_n2_1_22_compact"] = (
            "all 1050 cases resolved INFEASIBLE: 1049/1050 primary c120_w1_p16 (w1, 120 s, seed 2026122620, n2_upper=22) "
            "plus D1111_23 sole UNKNOWN resolved INFEASIBLE by w4, 600 s, same encoding/seed/n2_upper in tag c600_w4_p4; "
            "pilot c120_w1_p16_pilot additionally proved D1111_23 INFEASIBLE at w1/120 in 99.058 s; no FOUND/FEASIBLE/OPTIMAL")
        C["a22_nonpartial"] = (
            "excluded computationally conditional on: tracked H8 normalization certificate; tracked round9 "
            "a<=23 => k_p<=2 and a22 n2<=22 bounds; derived Gamma-degree/class-count necessary-condition "
            "reduction; independent arithmetic+geometry audit PASS; OR-Tools CP-SAT exactness; primary summary/raw "
            "cross-check PASS; and the single D1111_23 UNKNOWN resolved by c600_w4_p4 INFEASIBLE (not a timeout)")
        C["nonpartial_lower_computational"] = (
            "a>=23 conditional: a<=19 excluded tracked earlier; a=20 nonpartial 350/350 INFEASIBLE tracked round21 "
            "(tag c120_w1_p8, n2_upper=14); a=21 nonpartial 630/630 INFEASIBLE tracked round22 (tag c120_w1_p16, "
            "n2_upper=18); a=22 nonpartial all 1050 resolved INFEASIBLE here (1049 at c120_w1_p16 + D1111_23 at "
            "c600_w4_p4, n2_upper=22), all conditional on the same normalization/bounds/reduction/CP-SAT assumptions; "
            "a=23 nonpartial untouched/open")
        C["general_all_trade_lower_computational"] = (
            "a>=20 remains: a<=19 excluded tracked earlier; a=20,21,22 NONPARTIAL excluded conditionally "
            "(tracked round21, tracked round22, this run), BUT partial-spread a=20, a=21, a=22 (n2=0) remain OPEN "
            "(tracked round9 partial_a20/partialL_a20, partial_a21/partialL_a21, partial_a22/partialL_a22 all UNKNOWN "
            "at 90 s/180 s; not rerun here); a=23 nonpartial and partial untouched. Do not raise the general "
            "all-trades bound above a>=20.")
        C["a22_partial_spread_n2_0"] = "OPEN: tracked round9 partial_a22 UNKNOWN at 90 s and partialL_a22 UNKNOWN at 180 s; not addressed by this suite (nonpartial n2 in 1..22 only)"
        C["still_open"] = dict(partial_spread="a20,a21,a22 (and a23) open; tracked round9 UNKNOWN, not rerun here",
                               general_nonpartial_after_this="a23 nonpartial untouched (a20 tracked round21; a21 tracked round22; a22 here conditionally excluded)",
                               direct_full400_confirmation="a22 direct full-400-line model not run; compact necessary-condition model only",
                               independent_sat_engine_or_DRAT="not performed; one exact solver engine OR-Tools CP-SAT used")
        C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked); compact exclusions are computational and conditional"
        C["scope_note"] = ("a22 compact INFEASIBLE is a finite exact-solver computation on a NECESSARY-condition model. "
                           "Do not state an unconditional/all-trades lower bound a>=23. The primary c120 suite itself "
                           "has 1049 INFEASIBLE + 1 UNKNOWN; the all-1050 claim includes the c600_w4_p4 resolution and is "
                           "not a 1050/1050 single-pass c120 result.")
    else:
        C["a22_nonpartial"] = ("NOT EXCLUDED: combined_resolved=%s audit=%s reg=%s perr=%s rerr=%s cross=%s enc=%s unresolved=%s"
                               % (combined_resolved, audit_pass, reg_ok, perr, rerr, cross_ok, enc_equal, unresolved))
    top = dict(
        task="task-102 / round23 a22 nonpartial compact pattern elimination with persistent pool + UNKNOWN resolution",
        generated=time.strftime("%Y-%m-%d %H:%M:%S"),
        scratch_dir="scratch/a22-trade-round23", solver=f"OR-Tools CP-SAT (ortools {ORTOOLS_VERSION})",
        protocol=dict(a=22, primary_tag=PRIMARY_TAG, expected_cases=1050, n_patterns=210, reps=[list(r) for r in ST.REPS],
                      primary_internal_limit_s=120, primary_workers_per_case=1, pool_processes=16,
                      seed=2026122620, n2_upper=22, n2_fixed=None, model="compact_pattern_general_v1",
                      primary_script="run_pooled.py (persistent spawn pool; ortools/geometry once per worker; fresh model/ctx/solver per case)",
                      resolution_tag=RES_TAG, resolution_internal_limit_s=600, resolution_workers=4,
                      resolution_case="D1111 rep (2,3)", pilot_tag="c120_w1_p16_pilot"),
        scripts=prov, round23_helpers=helpers,
        primary=dict(tag=PRIMARY_TAG, raw_count=len(raw), expected=1050, invalid=invalid, extra=extra, missing=len(missing),
                     final_status_counts=pcounts, summary_matches_raw=cross_ok, protocol_errors=perr,
                     distinct_worker_pids=len(worker_counts), worker_pid_case_counts={str(k): v for k, v in sorted(worker_counts.items(), key=lambda kv: str(kv[0]))},
                     first_full_pass=dict(total_wall_s=508.33, status_counts=a1_sum.get("status_counts"),
                                          summary_matches_raw=a1_sum.get("summary_matches_raw"),
                                          archived_summary=str((a1dir / "c120_w1_p16_summary.json").relative_to(HERE)).replace("\\", "/"),
                                          archived_unknown_raw=str((a1dir / "D1111_23.json").relative_to(HERE)).replace("\\", "/"),
                                          unknown_solve_s=a1_raw.get("solve_s"), unknown_wall_s=a1_raw.get("wall_s")),
                     final_summary_total_wall_s=psum.get("total_wall_s"),
                     note="Final primary tag is first 1049 INFEASIBLE raw from full pass + D1111_23 same-protocol retry UNKNOWN at 120.031 s; original first-pass raw/summary archived under retry/attempt1; second retry summary includes all 1050 rows."),
        resolution=dict(tag=RES_TAG, case=dict(pattern=res["pattern"], rep=res["rep"]), status=res["status"],
                        workers=res["workers"], internal_limit_s=res["internal_limit_s"], seed=res["seed"], n2_upper=res["n2_upper"],
                        solve_s=res["solve_s"], build_s=res["build_s"], wall_s=res["wall_s"], conflicts=res["conflicts"],
                        branches=res["branches"], FOUND=res.get("FOUND"), protocol_errors=rerr,
                        same_encoding_sizes=(res["nmodel_vars"], res["nmodel_constraints"], res["nP"], res["nN"], res["shared"]),
                        raw=str(res_path.relative_to(HERE)).replace("\\", "/")),
        pilot=dict(tag="c120_w1_p16_pilot", n_cases=24, status_counts=pilot_sum.get("status_counts") if pilot_sum else None,
                   d1111_23_status=pilot_raw.get("status"), d1111_23_solve_s=pilot_raw.get("solve_s"),
                   d1111_23_workers=pilot_raw.get("workers"), d1111_23_limit=pilot_raw.get("internal_limit_s"),
                   raw=str(pilot_path.relative_to(HERE)).replace("\\", "/")),
        combined=dict(resolved_infeasible=len(expected) - len(unresolved), expected=len(expected),
                      unresolved=unresolved, all_resolved_infeasible=combined_resolved),
        audit_pass=audit_pass, audit=audit, regression_ok=reg_ok, regression=reg,
        smoke_probe={k: smoke_main.get(k) for k in ("model", "a", "pattern", "rep", "status", "solve_s", "build_s", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints", "n2_upper", "fixed_n2", "workers", "seed", "internal_limit_s")},
        encoding_probe_equal_main_pool_resolution=enc_equal,
        tracked_bounds_a22=dict(max_n2=b22.get("max_n2"), allowed_n2_nonpartial=b22.get("allowed_n2_nonpartial"),
                                note=b22.get("note"), rigorous_nonpartial_possible=b22.get("rigorous_nonpartial_possible")),
        tracked_prior=prior,
        round9_partial_rows=[{k: r.get(k) for k in ("file", "tag", "a", "n2", "status", "time_limit", "workers", "wall_s", "solve_s")} for r in partial9],
        timing=timing, per_rep=by_rep,
        slowest_by_primary_solve=[{k: r.get(k) for k in ("pattern", "rep", "status", "solve_s", "build_s", "wall_s", "conflicts", "branches", "worker_pid")} for r in slow],
        conclusion=C,
    )
    (OUT / "results_summary.json").write_text(json.dumps(top, indent=1) + "\n", encoding="utf-8")
    rec_out = dict(rec)
    rec_out.update(combined=top["combined"], resolution=top["resolution"], pilot=top["pilot"], conclusion=C,
                   audit_pass=audit_pass, regression_ok=reg_ok, encoding_equal=enc_equal, per_rep=by_rep,
                   timing=timing, final_primary_status_counts=pcounts, primary_protocol_errors=perr,
                   resolution_protocol_errors=rerr)
    (aroot / "results_summary.json").write_text(json.dumps(rec_out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(dict(primary_statuses=pcounts, primary_summary_matches_raw=cross_ok, primary_errors=rec.get("errors"),
                          resolution=top["resolution"], pilot=top["pilot"], combined=top["combined"],
                          audit_pass=audit_pass, regression_ok=reg_ok, encoding_equal=enc_equal,
                          timing=timing, conclusion=C), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
