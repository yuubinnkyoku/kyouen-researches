#!/usr/bin/env python3
"""Independent raw/summary/audit/provenance checks for round24 a=23 suite.

Deliberately does NOT import finalize_round24.py or aggregate_results.py.
Pattern enumeration is brute-force from the raw inequalities; raw JSONs are
read directly and cross-checked against the pool summary.  Writes
output/independent_checks.json; exit code 0 iff every check passes.
"""
from __future__ import annotations
import hashlib
import itertools
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
OUT = HERE / "output"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

A = 23
PRIMARY_TAG = "c120_w1_p16"
N2_UPPER = 26
SEED = 2026122620
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
TRACKED23 = REPO / "research/experiments/w37-a22-trade-round23-20261227"
EXPECTED_SDIST = {4: 1, 5: 4, 6: 10, 7: 20, 8: 35, 9: 56, 10: 84, 11: 120}
CORE = ["common.py", "structure.py", "pattern_model.py", "run_compact_suite.py",
        "audit_compact.py", "regress_tracked.py", "aggregate_results.py", "run_pooled.py"]


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def brute_patterns(a):
    edge = a - 14
    maxS = a - 12
    out = set()
    for r0 in range(1, a + 1):
        for r1d in range(1, a + 1):
            if r0 + r1d > edge:
                continue
            for s1 in range(1, a + 1):
                for s2 in range(1, a + 1):
                    if s1 + s2 > edge:
                        continue
                    if 4 <= r0 + r1d + s1 + s2 <= maxS:
                        out.add((r0, r1d, s1, s2))
    return out


def main():
    t0 = time.time()
    errors = []
    warnings = []

    def chk(cond, msg):
        if not cond:
            errors.append(msg)
        return bool(cond)

    # 1. independent brute pattern enumeration for a=23
    pats = brute_patterns(A)
    sdist = Counter(sum(t) for t in pats)
    names = [f"D{t[0]}{t[1]}{t[2]}{t[3]}" for t in sorted(pats)]
    chk(len(pats) == 330, f"brute pattern count {len(pats)} != 330")
    chk(dict(sdist) == EXPECTED_SDIST, f"brute Sdist {dict(sdist)} != {EXPECTED_SDIST}")
    chk(max(max(t) for t in pats) == 8, "brute max entry != 8")
    chk(all(t[0] + t[1] <= 9 and t[2] + t[3] <= 9 for t in pats), "brute pair sums exceed 9")
    chk(sum(1 for t in pats if sum(t) == 11) == 120, "brute S=11 boundary count != 120")
    expected_keys = [(n, r) for n in names for r in REPS]
    expected_names = {f"{n}_{r[0]}{r[1]}.json" for n, r in expected_keys}
    chk(len(expected_keys) == 1650, "expected case count != 1650")

    # 2. audit JSON strong checks
    audit = json.loads((OUT / "a23/audit_compact.json").read_text())
    chk(audit.get("a") == 23, "audit a != 23")
    chk(audit.get("patterns") == 330 == len(pats), "audit patterns != 330")
    chk(audit.get("patterns_brute_equal_derived") is True, "audit brute!=derived")
    chk(audit.get("S_distribution") == {str(k): v for k, v in EXPECTED_SDIST.items()}, "audit Sdist mismatch")
    chk(audit.get("max_degree_entry_in_patterns") == 8, "audit max entry != 8")
    chk(audit.get("max_pair_sum_in_patterns") == 9, "audit max pair sum != 9")
    chk(audit.get("count_checks") == 3300, "audit count_checks != 3300")
    chk(audit.get("all_patterns_pass_counts_capacity") is True, "audit counts/capacity fail")
    chk(audit.get("n_geometry_cases") == 1650, "audit geometry cases != 1650")
    chk(audit.get("zero_none_boundary", {}).get("n_patterns") == 120, "audit zero-none != 120")
    chk(audit.get("constants", {}).get("OTHER") == 21 and audit.get("constants", {}).get("MAX_DEG") == 8
        and audit.get("constants", {}).get("EDGE_SUM") == 9 and audit.get("constants", {}).get("MAX_S") == 11
        and audit.get("constants", {}).get("MIN_S") == 4, "audit constants mismatch")
    zc = audit.get("zero_class_counts", {})
    chk(zc == {"N:none": 120, "N:r1": 120, "N:r2": 120, "P:a0": 120, "P:a1": 120, "P:none": 120},
        f"audit zero_class_counts unexpected {zc}")
    reps_audit = {tuple(r["rep"]): r for r in audit.get("reps", [])}
    chk(set(reps_audit) == set(REPS), "audit reps mismatch")
    for rp in REPS:
        rr = reps_audit.get(rp, {})
        chk(rr.get("n_patterns") == 330 and rr.get("min_Puniv") == 98 and rr.get("max_Puniv") == 392
            and rr.get("min_Nuniv") == 98 and rr.get("max_Nuniv") == 392
            and rr.get("min_shared") == 49 and rr.get("max_shared") == 392,
            f"audit rep stats unexpected for {rp}: {rr}")

    # 3. regression JSON
    reg = json.loads((OUT / "regression_tracked_a18_a19.json").read_text())
    rrows = {r["a"]: r for r in reg.get("rows", [])}
    chk(set(rrows) == {18, 19}, "regression rows missing")
    if set(rrows) == {18, 19}:
        chk(rrows[18]["n_stats_equal"] == 75 and rrows[18]["n_patterns"] == 15 and rrows[18]["n_reps"] == 5
            and all(rrows[18][k] is True for k in ("patterns_equal", "counts_equal", "universes_equal", "geometry_equal")),
            "regression a18 mismatch")
        chk(rrows[19]["n_stats_equal"] == 175 and rrows[19]["n_patterns"] == 35 and rrows[19]["n_reps"] == 5
            and all(rrows[19][k] is True for k in ("patterns_equal", "counts_equal", "universes_equal", "geometry_equal")),
            "regression a19 mismatch")
    chk(reg.get("common_py_sha256") == sha256(HERE / "common.py"), "regression common sha mismatch")
    chk(all(v == sha256(HERE / "common.py") for v in reg.get("tracked_common_sha256", {}).values()),
        "tracked common sha mismatch")

    # 4. provenance: copied core scripts byte-identical to tracked round23
    prov = {}
    for n in CORE:
        s, t = sha256(HERE / n), sha256(TRACKED23 / n)
        prov[n] = dict(scratch_sha256=s, tracked_sha256=t, identical=(s == t))
        chk(s == t, f"core script {n} differs from tracked round23")

    # 5. primary raw + summary
    cpsat = OUT / "a23/cpsat"
    pdir = cpsat / PRIMARY_TAG
    raw, invalid = {}, []
    for p in sorted(pdir.glob("*.json")):
        try:
            r = json.loads(p.read_text())
        except Exception as e:
            invalid.append(f"{p.name}: {e}")
            continue
        k = (r.get("pattern"), tuple(r.get("rep", [])))
        if k in raw:
            invalid.append(f"{p.name}: duplicate {k}")
            continue
        raw[k] = r
        if p.name != f"{k[0]}_{k[1][0]}{k[1][1]}.json":
            invalid.append(f"{p.name}: filename key mismatch {k}")
    extra = sorted(p.name for p in pdir.glob("*.json") if p.name not in expected_names)
    missing = sorted(f"{n}_{r[0]}{r[1]}" for n, r in expected_keys if (n, r) not in raw)
    unexpected_keys = sorted(str(k) for k in raw if k not in set(expected_keys))
    chk(not invalid, f"primary invalid raw: {invalid[:5]}")
    chk(not extra, f"primary extra files: {extra[:5]}")
    chk(not missing, f"primary missing raw: {missing[:10]} (n={len(missing)})")
    chk(not unexpected_keys, f"primary unexpected keys: {unexpected_keys[:5]}")
    chk(len(raw) == 1650, f"primary raw count {len(raw)} != 1650")

    want = dict(model="compact_pattern_general_v1", a=23, n2_upper=26, fixed_n2=None,
                internal_limit_s=120.0, workers=1, seed=SEED, add_edge=True,
                add_class_degree_lb=True, OTHER=21, MAX_DEG=8, EDGE_SUM=9, MAX_S=11)
    bad_meta = []
    found = []
    noninf = []
    for k, r in raw.items():
        for kk, vv in want.items():
            if r.get(kk) != vv:
                bad_meta.append(f"{k}: {kk}={r.get(kk)!r}")
        if r.get("tag") != PRIMARY_TAG:
            bad_meta.append(f"{k}: tag={r.get('tag')!r}")
        for kk in ("nP", "nN"):
            if not (isinstance(r.get(kk), int) and 98 <= r[kk] <= 392):
                bad_meta.append(f"{k}: {kk} out of range {r.get(kk)!r}")
        if not (isinstance(r.get("shared"), int) and 49 <= r["shared"] <= 392):
            bad_meta.append(f"{k}: shared out of range {r.get('shared')!r}")
        for kk, lo, hi in (("nmodel_vars", 1, 100000), ("nmodel_constraints", 1, 1000000)):
            if not (isinstance(r.get(kk), int) and lo <= r[kk] <= hi):
                bad_meta.append(f"{k}: {kk} out of range {r.get(kk)!r}")
        for kk in ("solve_s", "build_s", "wall_s"):
            if not (isinstance(r.get(kk), (int, float)) and 0 <= r[kk] <= 180):
                bad_meta.append(f"{k}: {kk} out of bounds {r.get(kk)!r}")
        if not (isinstance(r.get("wall_s"), (int, float)) and isinstance(r.get("solve_s"), (int, float))
                and r["wall_s"] + 0.02 >= r["solve_s"]):
            bad_meta.append(f"{k}: wall_s < solve_s")
        for kk in ("conflicts", "branches"):
            if not (isinstance(r.get(kk), int) and r[kk] >= 0):
                bad_meta.append(f"{k}: {kk} invalid {r.get(kk)!r}")
        if not (isinstance(r.get("worker_pid"), int) and r["worker_pid"] > 0):
            bad_meta.append(f"{k}: worker_pid invalid")
        if r.get("FOUND") not in (False, None, True):
            bad_meta.append(f"{k}: FOUND invalid {r.get('FOUND')!r}")
        if r.get("status") not in ("INFEASIBLE", "UNKNOWN", "FEASIBLE", "OPTIMAL", "WORKER_ERROR"):
            bad_meta.append(f"{k}: status invalid {r.get('status')!r}")
        if r.get("status") == "INFEASIBLE" and r.get("FOUND"):
            bad_meta.append(f"{k}: INF but FOUND")
        if r.get("FOUND") or r.get("status") in ("FEASIBLE", "OPTIMAL", "WORKER_ERROR"):
            found.append(k)
        if r.get("status") != "INFEASIBLE":
            noninf.append(dict(name=f"{k[0]}_{k[1][0]}{k[1][1]}", status=r.get("status"),
                               solve_s=r.get("solve_s"), build_s=r.get("build_s"),
                               wall_s=r.get("wall_s"), conflicts=r.get("conflicts"),
                               branches=r.get("branches"), worker_pid=r.get("worker_pid")))
    chk(not bad_meta, f"primary metadata problems: {bad_meta[:10]} (n={len(bad_meta)})")

    # summary consistency
    ps = json.loads((cpsat / f"{PRIMARY_TAG}_summary.json").read_text())
    schk = []
    for kk, vv in dict(a=23, tag=PRIMARY_TAG, mode="full", internal_limit_s=120.0, workers_per_case=1,
                       parallel_processes=16, seed=SEED, n2_upper=26, n2=None, OTHER=21, MAX_DEG=8,
                       EDGE_SUM=9, MAX_S=11, n_patterns=330, no_edge=False, no_class_degree_lb=False,
                       n_cases=1650, n_cases_scheduled=1650).items():
        if ps.get(kk) != vv:
            schk.append(f"summary {kk}={ps.get(kk)!r}!={vv!r}")
    scounts = dict(sorted(Counter(r["status"] for r in raw.values()).items()))
    if ps.get("status_counts") != scounts:
        schk.append(f"summary status_counts {ps.get('status_counts')}!={scounts}")
    if ps.get("all_infeasible") is not (len(raw) == 1650 and all(r["status"] == "INFEASIBLE" for r in raw.values())):
        schk.append("summary all_infeasible flag mismatch")
    if ps.get("any_found") is not any(bool(r.get("FOUND")) for r in raw.values()):
        schk.append("summary any_found flag mismatch")
    if ps.get("timebox_hit") is not False:
        schk.append("summary timebox_hit not false")
    rows = ps.get("cases", [])
    if len(rows) != 1650:
        schk.append(f"summary rows {len(rows)} != 1650")
    seen_rows = set()
    for sr in rows:
        k = (sr.get("pattern"), tuple(sr.get("rep", [])))
        seen_rows.add(k)
        r = raw.get(k)
        if r is None:
            schk.append(f"summary row without raw {k}")
            continue
        for kk in ("status", "wall_s", "solve_s", "build_s", "conflicts", "branches", "nP", "nN", "shared",
                   "nmodel_vars", "nmodel_constraints", "process_wall_measured", "FOUND", "tag", "a", "worker_pid"):
            if sr.get(kk) != r.get(kk):
                schk.append(f"summary/raw {kk} mismatch {k}: {sr.get(kk)!r} vs {r.get(kk)!r}")
        if not isinstance(sr.get("process_wall_measured"), (int, float)):
            schk.append(f"summary row process_wall nonnumeric {k}")
    if seen_rows != set(expected_keys):
        schk.append("summary row key set != expected")
    if not isinstance(ps.get("total_wall_s"), (int, float)) or ps["total_wall_s"] <= 0:
        schk.append("summary total_wall_s invalid")
    chk(not schk, f"primary summary problems: {schk[:10]} (n={len(schk)})")
    pids = Counter(r.get("worker_pid") for r in raw.values())
    chk(len(pids) >= 16 and all(v > 0 for v in pids.values()) or len(pids) < 16,
        "worker pid count odd")
    if len(pids) != 16:
        warnings.append(f"distinct primary worker_pids = {len(pids)} (not 16)")

    # verify any found certificates independently (normally none)
    geom = None
    found_records = []
    for tag, rr in [(PRIMARY_TAG, raw)]:
        for k, r in rr.items():
            if r.get("FOUND") or r.get("status") in ("FEASIBLE", "OPTIMAL"):
                if geom is None:
                    from common import verify
                    geom = __import__("structure").load_geometry()
                cert = verify(r.get("A", []), r.get("R", []), geom[1], geom[3]) if r.get("A") is not None else None
                found_records.append(dict(tag=tag, pattern=k[0], rep=list(k[1]), status=r.get("status"),
                                          FOUND=r.get("FOUND"), verification=cert))
    chk(not found_records, f"primary FOUND/FEASIBLE records: {[(x['pattern'], x['rep'], x['status']) for x in found_records]}")
    chk(not any(r["status"] == "WORKER_ERROR" for r in raw.values()), "primary WORKER_ERROR present")

    # 6. resolution tag directories (all dirs under cpsat except primary/pilot*)
    resolutions = []
    res_ok = True
    res_problems = []
    for d in sorted(cpsat.iterdir()):
        if not d.is_dir() or d.name == PRIMARY_TAG or d.name.startswith("pilot"):
            continue
        sp = cpsat / f"{d.name}_summary.json"
        if not sp.exists():
            res_problems.append(f"{d.name}: summary missing")
            res_ok = False
            resolutions.append(dict(tag=d.name, summary_missing=True))
            continue
        rs = json.loads(sp.read_text())
        rr, rinv = {}, []
        rextra = sorted(p.name for p in d.glob("*.json") if p.name not in expected_names)
        for p in sorted(d.glob("*.json")):
            try:
                r = json.loads(p.read_text())
            except Exception as e:
                rinv.append(f"{p.name}: {e}")
                continue
            k = (r.get("pattern"), tuple(r.get("rep", [])))
            if k in rr:
                rinv.append(f"{p.name}: duplicate {k}")
                continue
            rr[k] = r
            if p.name != f"{k[0]}_{k[1][0]}{k[1][1]}.json":
                rinv.append(f"{p.name}: filename mismatch")
        rprob = []
        if rinv:
            rprob.extend(rinv)
        if rextra:
            rprob.append(f"extra files {rextra}")
        want_res = dict(model="compact_pattern_general_v1", a=23, n2_upper=26, fixed_n2=None, seed=SEED,
                        add_edge=True, add_class_degree_lb=True, OTHER=21, MAX_DEG=8, EDGE_SUM=9, MAX_S=11)
        for k, r in rr.items():
            if k not in set(expected_keys):
                rprob.append(f"{k}: unexpected key")
            for kk, vv in want_res.items():
                if r.get(kk) != vv:
                    rprob.append(f"{k}: {kk}={r.get(kk)!r}!={vv!r}")
            if r.get("tag") != d.name:
                rprob.append(f"{k}: tag != dir name")
            if r.get("workers") != rs.get("workers_per_case"):
                rprob.append(f"{k}: workers != summary")
            if r.get("internal_limit_s") != rs.get("internal_limit_s"):
                rprob.append(f"{k}: limit != summary")
            if not (isinstance(r.get("solve_s"), (int, float)) and 0 <= r["solve_s"] <= max(180.0, (rs.get("internal_limit_s") or 0) + 60)):
                rprob.append(f"{k}: solve_s out of bounds {r.get('solve_s')!r}")
            if not (isinstance(r.get("wall_s"), (int, float)) and r["wall_s"] + 0.02 >= r.get("solve_s", 0)):
                rprob.append(f"{k}: wall_s < solve_s")
            if r.get("status") not in ("INFEASIBLE", "UNKNOWN", "FEASIBLE", "OPTIMAL", "WORKER_ERROR"):
                rprob.append(f"{k}: status invalid {r.get('status')!r}")
            if r.get("FOUND") or r.get("status") in ("FEASIBLE", "OPTIMAL", "WORKER_ERROR"):
                if geom is None:
                    from common import verify
                    geom = __import__("structure").load_geometry()
                cert = verify(r.get("A", []), r.get("R", []), geom[1], geom[3]) if r.get("A") is not None else None
                found_records.append(dict(tag=d.name, pattern=k[0], rep=list(k[1]), status=r.get("status"),
                                          FOUND=r.get("FOUND"), verification=cert))
        rcounts = dict(sorted(Counter(r["status"] for r in rr.values()).items()))
        if rs.get("status_counts") != rcounts:
            rprob.append(f"summary status_counts mismatch {rs.get('status_counts')} vs {rcounts}")
        if rs.get("n_cases") != len(rr) or len(rs.get("cases", [])) != len(rr):
            rprob.append(f"summary n_cases/rows mismatch {rs.get('n_cases')}/{len(rs.get('cases', []))} vs {len(rr)}")
        if rs.get("workers_per_case") not in (1, 2, 4, 8, 16) or rs.get("internal_limit_s") is None:
            rprob.append(f"unexpected resolution protocol workers={rs.get('workers_per_case')} limit={rs.get('internal_limit_s')}")
        if rs.get("a") != 23 or rs.get("tag") != d.name or rs.get("seed") != SEED or rs.get("n2_upper") != 26:
            rprob.append("summary protocol mismatch")
        if rs.get("timebox_hit"):
            warnings.append(f"resolution {d.name}: timebox_hit true")
        targets = sorted(f"{k[0]}_{k[1][0]}{k[1][1]}" for k in rr)
        t_primary_inf = sorted(f"{k[0]}_{k[1][0]}{k[1][1]}" for k in rr if raw.get(k, {}).get("status") == "INFEASIBLE")
        if t_primary_inf:
            rprob.append(f"targets already primary INFEASIBLE: {t_primary_inf}")
        if rprob:
            res_ok = False
            res_problems.extend(f"{d.name}: {e}" for e in rprob[:8])
        resolutions.append(dict(tag=d.name, summary_missing=False, workers=rs.get("workers_per_case"),
                                internal_limit_s=rs.get("internal_limit_s"),
                                parallel_processes=rs.get("parallel_processes"), seed=rs.get("seed"),
                                n2_upper=rs.get("n2_upper"), n_cases=rs.get("n_cases"),
                                total_wall_s=rs.get("total_wall_s"), status_counts=rcounts,
                                timebox_hit=rs.get("timebox_hit"), targets=targets,
                                targets_that_were_primary_infeasible=t_primary_inf,
                                raw={k: {kk: rr[k].get(kk) for kk in ("status", "solve_s", "build_s", "wall_s",
                                                                       "conflicts", "branches", "workers",
                                                                       "internal_limit_s", "worker_pid", "FOUND")}
                                     for k in rr}))
    chk(not any(r.get("summary_missing") for r in resolutions), "resolution summary missing")
    chk(not res_problems, f"resolution problems: {res_problems[:10]} (n={len(res_problems)})")
    chk(len(found_records) == 0, f"FOUND/FEASIBLE records anywhere: {[(x['tag'], x['pattern'], x['rep'], x['status']) for x in found_records]}")

    # 7. combined resolution independent recomputation
    by_tag = {r["tag"]: r["raw"] for r in resolutions if not r.get("summary_missing")}
    unresolved, resolved_by_tag = [], Counter()
    for k in expected_keys:
        r = raw.get(k, {})
        if r.get("status") == "INFEASIBLE":
            resolved_by_tag["primary"] += 1
            continue
        hit = None
        for t in resolutions:
            if t.get("summary_missing"):
                continue
            rr = by_tag[t["tag"]].get(k)
            if rr is not None and rr.get("status") == "INFEASIBLE":
                hit = t["tag"]
                break
        if hit is None:
            unresolved.append(f"{k[0]}_{k[1][0]}{k[1][1]}")
        else:
            resolved_by_tag[f"resolution:{hit}"] += 1
    all_resolved_inf = len(raw) == 1650 and not unresolved and len(expected_keys) == 1650
    chk(all_resolved_inf, f"not all resolved INFEASIBLE: unresolved={unresolved[:20]} (n={len(unresolved)})")

    # every primary non-INFEASIBLE must have at least one resolution attempt
    missing_attempts = []
    for n in noninf:
        pn, rp = n["name"].rsplit("_", 1)
        # robust key lookup by matching expected names
        key = next((k for k in expected_keys if f"{k[0]}_{k[1][0]}{k[1][1]}" == n["name"]), None)
        if key is None or not any(by_tag.get(t["tag"], {}).get(key) is not None for t in resolutions if not t.get("summary_missing")):
            missing_attempts.append(n["name"])
    chk(not missing_attempts, f"primary non-INF cases without resolution attempts: {missing_attempts}")

    audit_pass = (not errors)
    ok = bool(audit_pass and res_ok and all_resolved_inf and not found_records)
    result = dict(
        check="independent raw/summary/audit/provenance/combined-resolution checks (round24 a=23)",
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S"), wall_s=round(time.time() - t0, 2),
        ok=ok, protocol_ok=(not errors), resolution_protocol_ok=res_ok,
        all_resolved_infeasible=all_resolved_inf, found_records=found_records,
        brute=dict(patterns=len(pats), S_distribution={str(k): sdist[k] for k in sorted(sdist)},
                   max_entry=max(max(t) for t in pats), max_pair_sum=9,
                   S11_boundary=sum(1 for t in pats if sum(t) == 11), expected_cases=len(expected_keys)),
        audit=dict(a=23, patterns=audit.get("patterns"), S_distribution=audit.get("S_distribution"),
                   count_checks=audit.get("count_checks"), n_geometry_cases=audit.get("n_geometry_cases"),
                   zero_none=audit.get("zero_none_boundary", {}).get("n_patterns"),
                   zero_class_counts=zc, wall_s=audit.get("wall_s")),
        regression=dict(ok=(not any("regression" in e or "common sha" in e for e in errors)),
                        rows=[dict(a=r["a"], n_patterns=r["n_patterns"], n_reps=r["n_reps"],
                                   n_stats_equal=r["n_stats_equal"]) for r in reg.get("rows", [])]),
        provenance=prov, all_core_scripts_identical_to_tracked=all(v["identical"] for v in prov.values()),
        primary=dict(raw_count=len(raw), expected=1650, status_counts=scounts, non_infeasible=noninf,
                     distinct_worker_pids=len(pids), worker_pid_case_counts={str(k): v for k, v in sorted(pids.items(), key=lambda kv: str(kv[0]))},
                     total_wall_s=ps.get("total_wall_s"), summary_matches_raw=(not schk),
                     have_found=(len(found_records) > 0)),
        resolutions=[{k: v for k, v in t.items() if k != "raw"} for t in resolutions],
        combined=dict(resolved_by_tag=dict(resolved_by_tag), unresolved=unresolved,
                      all_resolved_infeasible=all_resolved_inf),
        errors=errors, warnings=warnings,
        summary=dict(patterns=len(pats), sdist={str(k): v for k, v in sorted(sdist.items())},
                     expected_cases=len(expected_keys), primary_raw=len(raw), primary_statuses=scounts,
                     non_infeasible_primary=len(noninf), resolution_tags=[t["tag"] for t in resolutions if not t.get("summary_missing")],
                     resolved_by_tag=dict(resolved_by_tag), unresolved=len(unresolved),
                     all_resolved_inf=all_resolved_inf, found=len(found_records)),
    )
    (OUT / "independent_checks.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("ok", "protocol_ok", "resolution_protocol_ok", "all_resolved_infeasible",
                                             "found_records", "summary", "errors", "warnings", "wall_s")},
                     ensure_ascii=False, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
