#!/usr/bin/env python3
"""Finalize task-109 round24: a=23 nonpartial compact suite + resolution of UNKNOWNs.

Generic version of tracked round23 finalize_round23.py (a=22/D1111-specific),
extended to consume any number of separate resolution tag directories under
output/a23/cpsat/<tag>/ (each with <tag>_summary.json).  Writes
output/results_summary.json, output/a23/results_summary.json, output/a23/per_case.tsv,
output/a23/report_tables.txt and prints conclusions.  Read-only outside scratch.
"""
from __future__ import annotations
import hashlib
import json
import statistics
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
OUT = HERE / "output"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import structure as ST  # noqa: E402
import aggregate_results as AR  # noqa: E402
from common import verify  # noqa: E402
from ortools import __version__ as ORTOOLS_VERSION  # noqa: E402

A = 23
PRIMARY_TAG = "c120_w1_p16"
N2_UPPER = 26
SEED = 2026122620
TRACKED23 = REPO / "research/experiments/w37-a22-trade-round23-20261227"
TRACKED22 = REPO / "research/experiments/w37-a21-trade-round22-20261227"
TRACKED21 = REPO / "research/experiments/w37-a20-trade-round21-20261227"

EXPECTED_A23 = {
    "patterns": 330,
    "S_distribution": {"4": 1, "5": 4, "6": 10, "7": 20, "8": 35, "9": 56, "10": 84, "11": 120},
    "count_checks": 3300,
    "n_geometry_cases": 1650,
    "max_degree_entry_in_patterns": 8,
    "max_pair_sum_in_patterns": 9,
    "zero_none_patterns": 120,
}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stats(vals, nd=3):
    vals = [v for v in vals if isinstance(v, (int, float))]
    if not vals:
        return None
    return dict(n=len(vals), min=round(min(vals), nd), median=round(statistics.median(vals), nd),
                max=round(max(vals), nd), sum=round(sum(vals), nd))


def load_raw_dir(d):
    """Load per-case raw JSONs; returns (raw_by_key, invalid, extra, nonjson)."""
    raw, invalid, extra = {}, [], []
    for p in sorted(d.glob("*.json")):
        try:
            r = json.loads(p.read_text())
        except Exception as e:
            invalid.append(f"{p.name}: {e}")
            continue
        if not isinstance(r, dict) or "pattern" not in r or "rep" not in r:
            invalid.append(f"{p.name}: no pattern/rep")
            continue
        k = (r.get("pattern"), tuple(r.get("rep", [])))
        if k in raw:
            invalid.append(f"{p.name}: duplicate key {k}")
            continue
        raw[k] = r
    return raw, invalid, extra


def main():
    st = ST.Structure(A)
    aroot = OUT / f"a{A}"
    cpsat = aroot / "cpsat"
    expected = [(pn, tuple(rep)) for pn in st.patterns for rep in ST.REPS]
    exp_names = {f"{pn}_{r[0]}{r[1]}.json" for pn, r in expected}
    expected_set = set(expected)
    pdir = cpsat / PRIMARY_TAG
    assert pdir.is_dir(), f"missing primary dir {pdir}"
    raw, invalid, _ = load_raw_dir(pdir)
    extra = sorted(p.name for p in pdir.glob("*.json") if p.name not in exp_names)
    missing = [k for k in expected if k not in raw]
    bad_keys = [k for k in raw if k not in expected_set]
    for k in bad_keys:
        invalid.append(f"unexpected key {k}")

    psum_path = cpsat / f"{PRIMARY_TAG}_summary.json"
    psum = json.loads(psum_path.read_text())
    # primary protocol checks (w1, 120 s, seed 2026122620, n2_upper=26)
    want_primary = dict(model="compact_pattern_general_v1", a=23, n2_upper=26, fixed_n2=None,
                        internal_limit_s=120.0, workers=1, seed=SEED, add_edge=True,
                        add_class_degree_lb=True, OTHER=21, MAX_DEG=8, EDGE_SUM=9, MAX_S=11)
    perr = []
    for k, r in raw.items():
        for kk, vv in want_primary.items():
            if r.get(kk) != vv:
                perr.append(f"{k}: {kk}={r.get(kk)!r}!={vv!r}")
        if r.get("tag") != PRIMARY_TAG:
            perr.append(f"{k}: tag={r.get('tag')!r}")
        if not (isinstance(r.get("solve_s"), (int, float)) and 0 <= r["solve_s"] <= 180):
            perr.append(f"{k}: solve_s out of bounds {r.get('solve_s')!r}")
        if r.get("FOUND") not in (False, None, True):
            perr.append(f"{k}: FOUND={r.get('FOUND')!r}")
        if r.get("status") not in ("INFEASIBLE", "UNKNOWN", "FEASIBLE", "OPTIMAL", "WORKER_ERROR"):
            perr.append(f"{k}: status={r.get('status')!r}")
        if r.get("status") == "INFEASIBLE" and r.get("FOUND"):
            perr.append(f"{k}: INFEASIBLE but FOUND")
    pcounts = dict(sorted(Counter(r["status"] for r in raw.values()).items()))
    # cross-check against copied aggregate_results.summarize_a (reads summary + raw)
    rec = AR.summarize_a(A, PRIMARY_TAG, N2_UPPER)
    cross_ok = bool(rec.get("summary_matches_raw") is True and rec.get("n_cases_raw") == len(expected) == len(raw)
                    and not rec.get("errors") and not rec.get("extra_json")
                    and rec.get("summary_n_cases") == len(expected) == len(psum.get("cases", []))
                    and rec.get("audit_pass") is True)

    # discover separate resolution tag dirs (everything under cpsat except primary/pilot*)
    res_tags = []
    for d in sorted(cpsat.iterdir()):
        if not d.is_dir() or d.name == PRIMARY_TAG or d.name.startswith("pilot"):
            continue
        sp = cpsat / f"{d.name}_summary.json"
        if not sp.exists():
            # ignore incomplete dirs without summary but record
            res_tags.append(dict(tag=d.name, summary_missing=True, raw_count=len(list(d.glob("*.json")))))
            continue
        rs = json.loads(sp.read_text())
        rr, rinv, _ = load_raw_dir(d)
        rextra = sorted(p.name for p in d.glob("*.json") if p.name not in exp_names)
        rerr = []
        for k, r in rr.items():
            if k not in expected_set:
                rerr.append(f"{k}: unexpected key")
            for kk, vv in dict(model="compact_pattern_general_v1", a=23, n2_upper=26, fixed_n2=None,
                               seed=SEED, add_edge=True, add_class_degree_lb=True,
                               OTHER=21, MAX_DEG=8, EDGE_SUM=9, MAX_S=11).items():
                if r.get(kk) != vv:
                    rerr.append(f"{k}: {kk}={r.get(kk)!r}!={vv!r}")
            if r.get("tag") != d.name:
                rerr.append(f"{k}: tag={r.get('tag')!r} != dir {d.name}")
            if r.get("workers") != rs.get("workers_per_case"):
                rerr.append(f"{k}: workers {r.get('workers')!r} != summary {rs.get('workers_per_case')!r}")
            if r.get("internal_limit_s") != rs.get("internal_limit_s"):
                rerr.append(f"{k}: limit {r.get('internal_limit_s')!r} != summary {rs.get('internal_limit_s')!r}")
        rcounts = dict(sorted(Counter(r["status"] for r in rr.values()).items()))
        if rs.get("status_counts") != rcounts:
            rerr.append(f"summary status_counts {rs.get('status_counts')} != raw {rcounts}")
        if rs.get("n_cases") != len(rr) != len(rs.get("cases", [])):
            rerr.append(f"summary n_cases {rs.get('n_cases')} vs raw {len(rr)} vs rows {len(rs.get('cases', []))}")
        if rextra:
            rerr.append(f"extra json {rextra}")
        if rinv:
            rerr.extend(rinv)
        targets = sorted(f"{pn}_{r[0]}{r[1]}" for pn, r in rr)
        not_primary_unknown = sorted(f"{pn}_{r[0]}{r[1]}" for (pn, r) in rr
                                     if raw.get((pn, r), {}).get("status") == "INFEASIBLE")
        res_tags.append(dict(tag=d.name, summary_missing=False, workers=rs.get("workers_per_case"),
                             internal_limit_s=rs.get("internal_limit_s"),
                             parallel_processes=rs.get("parallel_processes"),
                             seed=rs.get("seed"), n2_upper=rs.get("n2_upper"),
                             n_cases=rs.get("n_cases"), total_wall_s=rs.get("total_wall_s"),
                             status_counts=rcounts, timebox_hit=rs.get("timebox_hit"),
                             targets=targets, targets_that_were_primary_infeasible=not_primary_unknown,
                             protocol_errors=rerr, raw={k: rr[k] for k in sorted(rr, key=lambda k: (list(st.patterns).index(k[0]), ST.REPS.index(k[1])))}))

    res_raw_by_tag = {t["tag"]: t.get("raw", {}) for t in res_tags if not t.get("summary_missing")}
    rerr_all = [f"{t['tag']}: {e}" for t in res_tags for e in t.get("protocol_errors", [])]

    # found certificates anywhere (should be none for an all-INF conclusion)
    geom = None
    found_records = []
    for tag, rr in [(PRIMARY_TAG, raw)] + [(t["tag"], t.get("raw", {})) for t in res_tags if not t.get("summary_missing")]:
        for k, r in rr.items():
            if r.get("FOUND") or r.get("status") in ("FEASIBLE", "OPTIMAL"):
                if geom is None:
                    geom = ST.load_geometry()
                lines, through = geom[1], geom[3]
                cert = None
                if r.get("A") is not None and r.get("R") is not None:
                    cert = verify(r["A"], r["R"], lines, through)
                found_records.append(dict(tag=tag, pattern=k[0], rep=list(k[1]), status=r.get("status"),
                                          FOUND=r.get("FOUND"), solve_s=r.get("solve_s"),
                                          verification=cert))

    # combined resolution: primary INFEASIBLE, else first resolution tag with INFEASIBLE
    unresolved = []
    rows = []
    for pn, rep in expected:
        r = raw[(pn, rep)]
        name = f"{pn}_{rep[0]}{rep[1]}"
        attempts = []
        for t in res_tags:
            if t.get("summary_missing"):
                continue
            rr = t["raw"].get((pn, rep))
            if rr is not None:
                attempts.append(dict(tag=t["tag"], status=rr.get("status"), solve_s=rr.get("solve_s"),
                                     build_s=rr.get("build_s"), wall_s=rr.get("wall_s"),
                                     conflicts=rr.get("conflicts"), branches=rr.get("branches"),
                                     workers=rr.get("workers"), internal_limit_s=rr.get("internal_limit_s"),
                                     worker_pid=rr.get("worker_pid"), FOUND=rr.get("FOUND")))
        by = "primary"
        sr = r
        if r["status"] != "INFEASIBLE":
            hit = next((a for a in attempts if a["status"] == "INFEASIBLE"), None)
            if hit is not None:
                by = f"resolution:{hit['tag']}"
                sr = res_raw_by_tag[hit["tag"]][(pn, rep)]
            else:
                by = "unresolved"
                sr = None
                unresolved.append(name)
        rows.append(dict(name=name, pattern=pn, rep=list(rep),
                         primary_status=r["status"], primary_solve_s=r.get("solve_s"),
                         primary_build_s=r.get("build_s"), primary_wall_s=r.get("wall_s"),
                         primary_conflicts=r.get("conflicts"), primary_branches=r.get("branches"),
                         primary_worker_pid=r.get("worker_pid"),
                         resolved_by=by,
                         resolved_status=(sr["status"] if sr is not None else "UNRESOLVED"),
                         resolved_solve_s=(sr.get("solve_s") if sr is not None else None),
                         resolved_build_s=(sr.get("build_s") if sr is not None else None),
                         resolved_conflicts=(sr.get("conflicts") if sr is not None else None),
                         resolved_branches=(sr.get("branches") if sr is not None else None),
                         resolved_worker_pid=(sr.get("worker_pid") if sr is not None else None),
                         resolved_tag=(sr.get("tag") if sr is not None else None),
                         resolution_attempts=";".join(f"{a['tag']}:{a['status']}:{a['solve_s']}" for a in attempts)))
    combined_resolved = len(rows) == len(expected) and not unresolved and not any(
        r["resolved_status"] != "INFEASIBLE" for r in rows)
    all_found_none = len(found_records) == 0

    # timing stats from primary raw (first/full primary pass, including any UNKNOWN)
    timing = dict(
        solve_s=stats([r.get("solve_s") for r in raw.values()]),
        build_s=stats([r.get("build_s") for r in raw.values()]),
        wall_s=stats([r.get("wall_s") for r in raw.values()]),
        process_wall_s=stats([r.get("process_wall_measured") for r in psum.get("cases", [])]),
        conflicts=stats([r.get("conflicts") for r in raw.values()], 0),
        branches=stats([r.get("branches") for r in raw.values()], 0),
    )
    primary_inf = [r for r in raw.values() if r["status"] == "INFEASIBLE"]
    timing_inf = dict(
        solve_s=stats([r.get("solve_s") for r in primary_inf]),
        build_s=stats([r.get("build_s") for r in primary_inf]),
        wall_s=stats([r.get("wall_s") for r in primary_inf]),
        conflicts=stats([r.get("conflicts") for r in primary_inf], 0),
        branches=stats([r.get("branches") for r in primary_inf], 0),
    )
    slow = sorted(raw.values(), key=lambda r: -(r.get("solve_s") or 0))[:20]
    worker_counts = Counter(r.get("worker_pid") for r in raw.values())
    by_rep = {}
    for rep in ST.REPS:
        rr = [raw[(pn, rep)] for pn in st.patterns]
        by_rep[f"{rep[0]},{rep[1]}"] = dict(n_done=len(rr),
                                            primary_statuses=dict(sorted(Counter(r["status"] for r in rr).items())),
                                            solve_s=stats([r.get("solve_s") for r in rr]),
                                            build_s=stats([r.get("build_s") for r in rr]))
    by_pattern = {}
    for pn in st.patterns:
        rr = [raw[(pn, rep)] for rep in ST.REPS]
        by_pattern[pn] = dict(statuses=dict(sorted(Counter(r["status"] for r in rr).items())),
                              max_solve_s=round(max((r.get("solve_s") or 0) for r in rr), 3))

    # audit / regression
    audit = json.loads((aroot / "audit_compact.json").read_text())
    audit_pass = bool(
        audit.get("a") == A and audit.get("patterns") == len(st.patterns) == EXPECTED_A23["patterns"]
        and audit.get("patterns_brute_equal_derived") and audit.get("all_patterns_pass_counts_capacity")
        and audit.get("n_geometry_cases") == len(expected) == EXPECTED_A23["n_geometry_cases"]
        and audit.get("count_checks") == EXPECTED_A23["count_checks"]
        and audit.get("S_distribution") == EXPECTED_A23["S_distribution"]
        and audit.get("max_degree_entry_in_patterns") == EXPECTED_A23["max_degree_entry_in_patterns"]
        and audit.get("max_pair_sum_in_patterns") == EXPECTED_A23["max_pair_sum_in_patterns"]
        and audit.get("zero_none_boundary", {}).get("n_patterns") == EXPECTED_A23["zero_none_patterns"]
        and audit.get("constants") == dict(OTHER=21, MAX_DEG=8, EDGE_SUM=9, MIN_S=4, MAX_S=11,
                                           OTHER_formula="a-2", MAX_DEG_formula="a-15",
                                           EDGE_SUM_formula="a-14", MAX_S_formula="a-12"))
    reg = json.loads((OUT / "regression_tracked_a18_a19.json").read_text())
    reg_rows = {r["a"]: r for r in reg["rows"]}
    reg_ok = bool(
        set(reg_rows) == {18, 19}
        and reg_rows[18]["n_stats_equal"] == 75 and reg_rows[19]["n_stats_equal"] == 175
        and all(r["patterns_equal"] and r["counts_equal"] and r["universes_equal"] and r["geometry_equal"]
                and r["n_stats_equal"] == r["n_patterns"] * r["n_reps"] for r in reg["rows"])
        and reg.get("common_py_sha256") == sha256(HERE / "common.py")
        and all(v == sha256(HERE / "common.py") for v in reg.get("tracked_common_sha256", {}).values()))

    indep = None
    indep_path = OUT / "independent_checks.json"
    if indep_path.exists():
        indep = json.loads(indep_path.read_text())

    # encoding probes (serialization smoke + pooled pilot smoke, excluded from official suite)
    smoke_main_path = aroot / "probes/smoke_a23_D1111_23.json"
    smoke_pool_path = OUT / "pilot/a23/cpsat/pilot_smoke/D1111_23.json"
    smoke_main = json.loads(smoke_main_path.read_text()) if smoke_main_path.exists() else None
    smoke_pool = json.loads(smoke_pool_path.read_text()) if smoke_pool_path.exists() else None
    enc_keys = ["model", "a", "pattern", "rep", "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints",
                "n2_upper", "fixed_n2", "OTHER", "MAX_DEG", "EDGE_SUM", "MAX_S", "add_edge",
                "add_class_degree_lb", "Pc", "Nc"]
    enc_equal = bool(smoke_main and smoke_pool
                     and all(smoke_main.get(k) == smoke_pool.get(k) for k in enc_keys)
                     and "D1111" in st.patterns)
    enc_vs_res = {}
    for t in res_tags:
        if t.get("summary_missing"):
            continue
        rr = t["raw"].get(("D1111", (2, 3)))
        if rr is not None and smoke_main is not None:
            enc_vs_res[t["tag"]] = all(smoke_main.get(k) == rr.get(k) for k in enc_keys)
    if ("D1111", (2, 3)) in raw and smoke_main is not None:
        enc_vs_primary = all(smoke_main.get(k) == raw[("D1111", (2, 3))].get(k) for k in enc_keys)
    else:
        enc_vs_primary = None

    # bounds / tracked inputs
    bounds = json.loads(AR.ROUND9.read_text())
    runs9 = json.loads(AR.RUNS9.read_text())
    rows9 = runs9.get("rows", runs9) if isinstance(runs9, dict) else runs9
    b23 = bounds["23"]
    partial9 = [r for r in rows9 if str(r.get("tag", "")).lower().find("partial") >= 0 and r.get("a") in (20, 21, 22, 23)]
    d21 = json.loads((TRACKED21 / "output/results_summary.json").read_text())
    d22 = json.loads((TRACKED22 / "output/results_summary.json").read_text())
    d23 = json.loads((TRACKED23 / "output/results_summary.json").read_text())
    r21 = d21["per_a"]["20"]
    r22 = d22["per_a"]["21"]
    prior = dict(
        a20_round21=dict(n_cases_raw=r21.get("n_cases_raw"), final_status_counts=r21.get("final_status_counts"),
                         all_infeasible=r21.get("all_infeasible"), any_found=r21.get("any_found"),
                         n2_upper=r21.get("encoding", {}).get("n2_upper"),
                         driver_total_wall_s=r21.get("driver_total_wall_s")),
        a21_round22=dict(n_cases_raw=r22.get("n_cases_raw"), final_status_counts=r22.get("final_status_counts"),
                         all_infeasible=r22.get("all_infeasible"), any_found=r22.get("any_found"),
                         n2_upper=r22.get("encoding", {}).get("n2_upper"),
                         driver_total_wall_s=r22.get("driver_total_wall_s")),
        a22_round23=dict(raw_count=d23.get("primary", {}).get("raw_count"),
                         final_primary_status_counts=d23.get("primary", {}).get("final_status_counts"),
                         combined=d23.get("combined"), n2_upper=d23.get("protocol", {}).get("n2_upper"),
                         first_full_pass_wall_s=d23.get("primary", {}).get("first_full_pass", {}).get("total_wall_s"),
                         resolution_status=d23.get("resolution", {}).get("status"),
                         resolution_solve_s=d23.get("resolution", {}).get("solve_s"),
                         conclusion_nonpartial_lower=d23.get("conclusion", {}).get("nonpartial_lower_computational")),
    )

    # provenance
    core = ["common.py", "structure.py", "pattern_model.py", "run_compact_suite.py",
            "audit_compact.py", "regress_tracked.py", "aggregate_results.py", "run_pooled.py"]
    prov = {}
    for n in core:
        sp, tp = HERE / n, TRACKED23 / n
        prov[n] = dict(scratch_sha256=sha256(sp), tracked_sha256=sha256(tp),
                       identical_to_tracked=sha256(sp) == sha256(tp))
    helpers = {n: dict(scratch_sha256=sha256(HERE / n)) for n in
               ("finalize_round24.py", "independent_checks_round24.py") if (HERE / n).exists()}
    prov_all_core_identical = all(v["identical_to_tracked"] for v in prov.values())

    # per-case TSV and report tables
    cols = ["pattern", "rep", "primary_status", "primary_solve_s", "primary_build_s", "primary_wall_s",
            "primary_conflicts", "primary_branches", "primary_worker_pid", "resolved_by", "resolved_status",
            "resolved_solve_s", "resolved_build_s", "resolved_conflicts", "resolved_branches",
            "resolved_worker_pid", "resolved_tag", "resolution_attempts"]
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

    resolved_rows = [r for r in rows if r["resolved_status"] == "INFEASIBLE" and r["resolved_by"] != "primary"]
    T = []
    T.append("REPORT TABLES — task-109 round24 a=23 persistent-pool compact CP-SAT")
    T.append(f"generated {time.strftime('%Y-%m-%d %H:%M:%S')}")
    T.append(f"primary tag {PRIMARY_TAG}: expected={len(expected)} raw={len(raw)} invalid={len(invalid)} extra={len(extra)} missing={len(missing)} statuses={json.dumps(pcounts)}")
    T.append(f"primary all_infeasible={psum.get('all_infeasible')} any_found={psum.get('any_found')} timebox_hit={psum.get('timebox_hit')} total_wall_s={psum.get('total_wall_s')}")
    for t in res_tags:
        if t.get("summary_missing"):
            T.append(f"resolution tag {t['tag']}: SUMMARY MISSING raw_count={t.get('raw_count')}")
        else:
            T.append(f"resolution tag {t['tag']}: workers={t['workers']} limit={t['internal_limit_s']} parallel={t['parallel_processes']} "
                     f"seed={t['seed']} n2_upper={t['n2_upper']} n={t['n_cases']} statuses={json.dumps(t['status_counts'])} "
                     f"wall={t['total_wall_s']} timebox_hit={t['timebox_hit']} targets={','.join(t['targets'])} protocol_errors={len(t['protocol_errors'])}")
    T.append(f"combined: {len(expected)-len(unresolved)}/{len(expected)} resolved INFEASIBLE; unresolved={unresolved}")
    T.append("")
    T.append("== TIMING (primary raw, all cases) ==")
    for k, v in timing.items():
        T.append(f"{k}: {json.dumps(v)}")
    T.append("")
    T.append("== TIMING (primary INFEASIBLE only) ==")
    for k, v in timing_inf.items():
        T.append(f"{k}: {json.dumps(v)}")
    T.append("")
    T.append("== PER REP (primary raw) ==")
    for k, v in by_rep.items():
        T.append(f"rep=({k}) n_done={v['n_done']} statuses={json.dumps(v['primary_statuses'])} solve_s={json.dumps(v['solve_s'])} build_s={json.dumps(v['build_s'])}")
    T.append("")
    T.append("== SLOWEST 20 BY PRIMARY solve_s ==")
    for r in slow:
        T.append(f"{r['pattern']}_{r['rep'][0]}{r['rep'][1]} {r['status']} solve={r['solve_s']} build={r['build_s']} wall={r['wall_s']} conflicts={r['conflicts']} branches={r['branches']} pid={r.get('worker_pid')}")
    T.append("")
    T.append("== RESOLUTIONS ==")
    for rr in resolved_rows:
        T.append(f"{rr['name']} primary={rr['primary_status']} solve={rr['primary_solve_s']} -> resolved_by={rr['resolved_by']} status={rr['resolved_status']} solve={rr['resolved_solve_s']} build={rr['resolved_build_s']} conflicts={rr['resolved_conflicts']} branches={rr['resolved_branches']} pid={rr['resolved_worker_pid']} attempts={rr['resolution_attempts']}")
    T.append("")
    T.append("== AUDIT / REGRESSION / ENCODING ==")
    T.append(f"audit_pass={audit_pass} patterns={audit.get('patterns')} Sdist={json.dumps(audit.get('S_distribution'))} count_checks={audit.get('count_checks')} geometry_cases={audit.get('n_geometry_cases')} zero_none={audit.get('zero_none_boundary',{}).get('n_patterns')}")
    T.append(f"regression_ok={reg_ok} common_sha={reg.get('common_py_sha256')}")
    T.append(f"encoding_probe_equal_main_pool={enc_equal} enc_vs_primary={enc_vs_primary} enc_vs_res={json.dumps(enc_vs_res)}")
    T.append(f"independent_checks_ok={indep.get('ok') if isinstance(indep, dict) else None} all_core_scripts_identical_to_tracked={prov_all_core_identical}")
    if isinstance(indep, dict):
        T.append(f"independent_checks_summary={json.dumps(indep.get('summary', {}))}")
    (aroot / "report_tables.txt").write_text("\n".join(T) + "\n", encoding="utf-8")

    # conclusions (conditional, honest)
    C = {}
    conditions = ("tracked H8 normalization certificate; tracked round9 a<=23 => k_p<=2 and a23 n2<=26 bounds; "
                  "derived Gamma-degree/class-count necessary-condition reduction; independent arithmetic+geometry "
                  "audit PASS; OR-Tools CP-SAT exactness; primary summary/raw cross-check PASS; and resolution of "
                  "every primary UNKNOWN by a separate exact INFEASIBLE run")
    all_ok = bool(combined_resolved and audit_pass and reg_ok and not perr and not rerr_all and cross_ok
                  and enc_equal and all_found_none and isinstance(indep, dict) and indep.get("ok") is True
                  and prov_all_core_identical and not missing and not invalid and not extra)
    if all_ok:
        primary_inf_n = pcounts.get("INFEASIBLE", 0)
        primary_unk_n = pcounts.get("UNKNOWN", 0)
        res_desc = "; ".join(
            f"{t['tag']} ({t['workers']} workers, {t['internal_limit_s']:.0f} s, targets {','.join(t['targets'])}, statuses {json.dumps(t['status_counts'])})"
            for t in res_tags if not t.get("summary_missing"))
        C["a23_nonpartial_n2_1_26_compact"] = (
            f"all {len(expected)}/{len(expected)} cases resolved INFEASIBLE: {primary_inf_n}/{len(expected)} primary "
            f"{PRIMARY_TAG} (w1, 120 s, seed {SEED}, n2_upper={N2_UPPER}, pool 16)" +
            (f" plus {primary_unk_n} primary UNKNOWN(s) resolved INFEASIBLE by separate resolution runs: {res_desc}" if primary_unk_n else "; primary had no UNKNOWN") +
            "; no FOUND/FEASIBLE/OPTIMAL/workflow errors")
        C["a23_nonpartial"] = "a=23 nonpartial trades (n2=1..26) excluded computationally, conditional on " + conditions
        C["nonpartial_lower_computational"] = (
            "a>=24 conditional: a<=19 excluded tracked earlier; a=20 nonpartial 350/350 INFEASIBLE tracked round21 "
            "(tag c120_w1_p8, n2_upper=14); a=21 nonpartial 630/630 INFEASIBLE tracked round22 (tag c120_w1_p16, "
            "n2_upper=18); a=22 nonpartial all 1050 resolved INFEASIBLE tracked round23 (1049 c120_w1_p16 + "
            "D1111_23 c600_w4_p4, n2_upper=22); a=23 nonpartial all 1650 resolved INFEASIBLE here "
            f"(n2_upper=26, primary {PRIMARY_TAG} + separate resolutions). All conditional on the same normalization/"
            "bounds/reduction/CP-SAT assumptions. Tracked a=24 trade examples exist (not re-verified here), so this "
            "conditional nonpartial lower bound is a>=24.")
        C["general_all_trade_lower_computational"] = (
            "NOT raised to a>=24 by this suite. This task covers ONLY nonpartial a=23 (n2 in 1..26). Partial-spread "
            "a=21, a=22 and a=23 remain OPEN (tracked round9 partial_a21/partialL_a21, partial_a22/partialL_a22, "
            "partial_a23/partialL_a23 all UNKNOWN at 90 s/180 s; not rerun here); a=20 partial is likewise not "
            "addressed here. Tracked round23 general all-trades computational lower bound a>=20 therefore is not "
            "raised to 24 by these a23 nonpartial results; do not state an unconditional/all-trades a>=24 bound.")
        C["a23_partial_spread_n2_0"] = "OPEN: tracked round9 partial_a23 UNKNOWN at 90 s and partialL_a23 UNKNOWN at 180 s; not addressed by this suite (nonpartial n2 in 1..26 only)"
        C["still_open"] = dict(
            partial_spread="a21,a22,a23 open (tracked round9 UNKNOWN); a20 partial also not addressed here",
            nonpartial_after_this="a>=24 nonpartial not addressed by this task (a24 examples tracked); all nonpartial sizes below 24 are conditionally excluded across rounds21-24",
            direct_full400_confirmation="a23 direct full-400-line model not run; compact necessary-condition model only",
            independent_sat_engine_or_DRAT="not performed; one exact solver engine OR-Tools CP-SAT used")
        C["rigorous_combinatorial_lower_bound"] = "a>=15 unchanged (tracked); compact exclusions are computational and conditional"
        C["scope_note"] = ("a23 compact INFEASIBLE is a finite exact-solver computation on a NECESSARY-condition model. "
                           "Do not state an unconditional/all-trades lower bound a>=24. The general all-trades lower "
                           "bound depends on partial-spread cases, which remain open for a21/a22/a23.")
    else:
        C["a23_nonpartial"] = ("NOT EXCLUDED / NOT FULLY RESOLVED: combined_resolved=%s audit=%s reg=%s perr=%s rerr=%s "
                               "cross=%s enc=%s no_found=%s independent=%s prov=%s missing=%s invalid=%s extra=%s unresolved=%s"
                               % (combined_resolved, audit_pass, reg_ok, perr[:5], rerr_all[:5], cross_ok, enc_equal,
                                  all_found_none, (indep.get("ok") if isinstance(indep, dict) else None),
                                  prov_all_core_identical, len(missing), len(invalid), len(extra), unresolved))
        C["a23_partial_spread_n2_0"] = "OPEN: not addressed by this suite"
        C["general_all_trade_lower_computational"] = "NOT raised to a>=24 by this suite; partial-spread cases remain open and this run is not a complete a23 nonpartial exclusion"
        C["scope_note"] = "See primary/resolution statuses; do not draw an exclusion or lower-bound conclusion from an incomplete run."

    top = dict(
        task="task-109 / round24 a23 nonpartial compact pattern elimination with persistent pool + UNKNOWN resolution",
        generated=time.strftime("%Y-%m-%d %H:%M:%S"),
        scratch_dir="scratch/a23-trade-round24", solver=f"OR-Tools CP-SAT (ortools {ORTOOLS_VERSION})",
        protocol=dict(a=23, primary_tag=PRIMARY_TAG, expected_cases=len(expected), n_patterns=len(st.patterns),
                      reps=[list(r) for r in ST.REPS], primary_internal_limit_s=120, primary_workers_per_case=1,
                      pool_processes=16, seed=SEED, n2_upper=N2_UPPER, n2_fixed=None,
                      model="compact_pattern_general_v1",
                      primary_script="run_pooled.py (persistent spawn pool; ortools/geometry once per worker; fresh model/ctx/solver per case)",
                      resolution_tags=[{k: t.get(k) for k in ("tag", "workers", "internal_limit_s", "parallel_processes", "seed", "n2_upper", "n_cases", "total_wall_s", "status_counts", "timebox_hit", "targets")} for t in res_tags if not t.get("summary_missing")],
                      pilot_tags=["pilot_smoke"]),
        scripts=prov, round24_helpers=helpers, all_core_scripts_identical_to_tracked=prov_all_core_identical,
        primary=dict(tag=PRIMARY_TAG, raw_count=len(raw), expected=len(expected), invalid=invalid, extra=extra,
                     missing=len(missing), final_status_counts=pcounts, summary_matches_raw=cross_ok,
                     protocol_errors=perr, all_infeasible=psum.get("all_infeasible"), any_found=psum.get("any_found"),
                     timebox_hit=psum.get("timebox_hit"), total_wall_s=psum.get("total_wall_s"),
                     distinct_worker_pids=len(worker_counts),
                     worker_pid_case_counts={str(k): v for k, v in sorted(worker_counts.items(), key=lambda kv: str(kv[0]))}),
        resolutions=[{k: v for k, v in t.items() if k != "raw"} for t in res_tags],
        found_records=found_records,
        combined=dict(resolved_infeasible=len(expected) - len(unresolved), expected=len(expected),
                      unresolved=unresolved, all_resolved_infeasible=combined_resolved,
                      resolved_nonprimary=len(resolved_rows), any_found=not all_found_none),
        audit_pass=audit_pass, audit=audit, regression_ok=reg_ok, regression=reg,
        independent_checks=indep,
        smoke_probe_main=({k: smoke_main.get(k) for k in ("model", "a", "pattern", "rep", "status", "solve_s", "build_s",
                                                          "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints",
                                                          "n2_upper", "fixed_n2", "workers", "seed", "internal_limit_s")}
                          if smoke_main else None),
        smoke_probe_pool=({k: smoke_pool.get(k) for k in ("model", "a", "pattern", "rep", "status", "solve_s", "build_s",
                                                          "nP", "nN", "shared", "nmodel_vars", "nmodel_constraints",
                                                          "n2_upper", "fixed_n2", "workers", "seed", "internal_limit_s")}
                          if smoke_pool else None),
        encoding_probe_equal_main_pool_resolution=enc_equal, encoding_equal_vs_primary=enc_vs_primary,
        encoding_equal_vs_resolutions=enc_vs_res,
        tracked_bounds_a23=dict(max_n2=b23.get("max_n2"), allowed_n2_nonpartial=b23.get("allowed_n2_nonpartial"),
                                note=b23.get("note"), rigorous_nonpartial_possible=b23.get("rigorous_nonpartial_possible")),
        tracked_prior=prior,
        round9_partial_rows=[{k: r.get(k) for k in ("file", "tag", "a", "n2", "status", "time_limit", "workers", "wall_s", "solve_s")} for r in partial9],
        timing=timing, timing_primary_infeasible=timing_inf, per_rep=by_rep, per_pattern=by_pattern,
        slowest_by_primary_solve=[{k: r.get(k) for k in ("pattern", "rep", "status", "solve_s", "build_s", "wall_s", "conflicts", "branches", "worker_pid")} for r in slow],
        conclusion=C,
    )
    (OUT / "results_summary.json").write_text(json.dumps(top, indent=1) + "\n", encoding="utf-8")
    rec_out = dict(rec)
    rec_out.update(combined=top["combined"], resolutions=[{k: v for k, v in t.items() if k != "raw"} for t in res_tags],
                   conclusion=C, audit_pass=audit_pass, regression_ok=reg_ok, encoding_equal=enc_equal,
                   per_rep=by_rep, timing=timing, timing_primary_infeasible=timing_inf,
                   final_primary_status_counts=pcounts, primary_protocol_errors=perr,
                   resolution_protocol_errors=rerr_all, independent_checks=indep)
    (aroot / "results_summary.json").write_text(json.dumps(rec_out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(dict(primary_statuses=pcounts, primary_summary_matches_raw=cross_ok, primary_errors=rec.get("errors"),
                          resolutions=[{k: v for k, v in t.items() if k != "raw"} for t in res_tags],
                          combined=top["combined"], audit_pass=audit_pass, regression_ok=reg_ok,
                          encoding_equal=enc_equal, independent_ok=(indep.get("ok") if isinstance(indep, dict) else None),
                          all_core_scripts_identical_to_tracked=prov_all_core_identical,
                          timing=timing, conclusion=C), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
