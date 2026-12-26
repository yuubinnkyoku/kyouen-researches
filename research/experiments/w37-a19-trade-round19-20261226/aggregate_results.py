#!/usr/bin/env python3
"""Merge every persisted a=19 direct attempt and compact per-case JSON.

Direct: reads each output/direct/<tag>/ per-case JSON plus the driver summary
for that tag (summary is authoritative for EXTERNAL_TIMEOUT rows that have no
JSON).  Compact: reads every output/cpsat/<tag>/<pattern>_<rep>.json.
Writes output/results_summary.json.
"""
from __future__ import annotations
import hashlib, json, statistics, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
DIRECT = OUT / "direct"
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
DIRECT_TAG_ORDER = ["quick45_w1", "long240_w4_p2", "rep180_w8_p1_n1", "rep180_w8_p2", "rep180_w8_p2_n2", "rep180_w8_p2_rest", "long480_w8_p2"]
MODEL = "direct_normalized_full400_a19_v1"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_direct_tag(tag):
    """Return (attempts, metadata) for one direct tag; attempts keyed by case."""
    d = DIRECT / tag
    if not d.is_dir():
        return [], None
    summary_path = DIRECT / f"{tag}_summary.json"
    partial_path = DIRECT / f"{tag}_partial_summary.json"
    summary = None
    if summary_path.exists():
        summary = json.loads(summary_path.read_text())
    elif partial_path.exists():
        summary = json.loads(partial_path.read_text())
    rows = {}
    attempts = []
    if summary:
        for r in summary.get("cases", []):
            key = (int(r["n2"]), tuple(r["rep"]))
            att = {k: r.get(k) for k in ("status", "wall", "process_wall_measured", "conflicts",
                                        "branches", "workers", "timeout", "seed", "fix_fiber_zero", "FOUND")}
            att["tag"] = tag
            rows[key] = att
            attempts.append(att)
    # add any per-case JSONs missing from summary (e.g. interrupted orchestrator)
    for p in sorted(d.glob("n*_r*.json")):
        if p.name.endswith("_FOUND.json"):
            continue
        try:
            rec = json.loads(p.read_text())
        except Exception:
            continue
        if rec.get("model") != MODEL:
            continue
        key = (int(rec["n2"]), tuple(rec["rep"]))
        if key in rows:
            continue
        att = {k: rec.get(k) for k in ("status", "wall", "conflicts", "branches", "workers",
                                       "timeout", "seed", "fix_fiber_zero", "FOUND")}
        att["process_wall_measured"] = rec.get("process_wall_measured")
        att["tag"] = tag
        att["source_note"] = "per-case JSON only (orchestrator did not reach summary write)"
        rows[key] = att
        attempts.append(att)
    meta = None
    if summary:
        meta = {k: summary.get(k) for k in ("tag", "timeout_s", "workers_per_case", "parallel_processes",
                                           "seed", "fix_fiber_zero", "n_cases", "total_wall_s",
                                           "status_counts", "all_infeasible", "any_found", "interrupted",
                                           "interruption_note")}
        meta["summary_file"] = summary_path.name if summary_path.exists() else partial_path.name
        meta["cases_in_summary"] = len(summary.get("cases", []))
    return attempts, meta


def main():
    direct_tags = []
    for tag in DIRECT_TAG_ORDER:
        if (DIRECT / tag).is_dir():
            direct_tags.append(tag)
    for d in sorted(DIRECT.iterdir()):
        if d.is_dir() and d.name not in direct_tags:
            direct_tags.append(d.name)
    by_case = defaultdict(list)
    attempt_meta = []
    for tag in direct_tags:
        _, meta = read_direct_tag(tag)
        summary = None
        sp = DIRECT / f"{tag}_summary.json"
        pp = DIRECT / f"{tag}_partial_summary.json"
        if sp.exists():
            summary = json.loads(sp.read_text())
        elif pp.exists():
            summary = json.loads(pp.read_text())
        seen = set()
        entries = []
        if summary:
            for r in summary.get("cases", []):
                key = (int(r["n2"]), tuple(r["rep"]))
                att = {k: r.get(k) for k in ("status", "wall", "process_wall_measured", "conflicts",
                                            "branches", "workers", "timeout", "seed", "fix_fiber_zero", "FOUND")}
                att["tag"] = tag
                entries.append((key, att))
                seen.add(key)
        for p in sorted((DIRECT / tag).glob("n*_r*.json")):
            if p.name.endswith("_FOUND.json"):
                continue
            try:
                rec = json.loads(p.read_text())
            except Exception:
                continue
            if rec.get("model") != MODEL:
                continue
            key = (int(rec["n2"]), tuple(rec["rep"]))
            if key in seen:
                continue
            att = {k: rec.get(k) for k in ("status", "wall", "conflicts", "branches", "workers",
                                           "timeout", "seed", "fix_fiber_zero", "FOUND")}
            att["process_wall_measured"] = rec.get("process_wall_measured")
            att["tag"] = tag
            att["source_note"] = "per-case JSON only (orchestrator did not reach summary write)"
            entries.append((key, att))
            seen.add(key)
        for key, att in entries:
            by_case[key].append(att)
        if meta is not None or entries:
            n_json = len([p for p in (DIRECT / tag).glob("n*_r*.json") if not p.name.endswith("_FOUND.json")])
            notes_map = {
                "long240_w4_p2": "interrupted orchestrator after n1_r24 solved; only persisted rows included; n1_r23 and n1_r26 child logs had no result",
                "rep180_w8_p2_n2": "n2=2 reps only: r23 UNKNOWN at 180.18s; r24/r26/r27 INFEASIBLE; r46 (4,6) child stopped at wrap after 119.63s external wall with NO_RESULT persisted in this summary (counted UNKNOWN, not INF)",
            }
            note = notes_map.get(tag)
            if note is None and (meta or {}).get("interrupted") or (meta is None and tag not in ("quick45_w1",)):
                note = "interrupted orchestrator; persisted rows only"
            attempt_meta.append({
                "tag": tag,
                "summary": meta,
                "persisted_case_json": n_json,
                "attempted_cases": len(entries),
                "status_counts": dict(Counter(a["status"] for _, a in entries)),
                "any_found": any(a.get("FOUND") for _, a in entries),
                "note": note,
            })
    rows = []
    for n2 in range(1, 12):
        for rep in REPS:
            hist = by_case.get((n2, rep), [])
            solved = [h for h in hist if h["status"] == "INFEASIBLE"]
            found = [h for h in hist if h.get("FOUND")]
            if found:
                final = "FOUND"
            elif solved:
                final = "INFEASIBLE"
            elif hist:
                final = "UNKNOWN"
            else:
                final = "NOT_RUN"
            src = solved[0] if solved else (hist[-1] if hist else None)
            rows.append({
                "n2": n2, "rep": list(rep), "final_status": final,
                "solved_in": src["tag"] if src else None,
                "wall_s": src["wall"] if src else None,
                "process_wall_s": src.get("process_wall_measured") if src else None,
                "conflicts": src["conflicts"] if src else None,
                "branches": src["branches"] if src else None,
                "workers": src["workers"] if src else None,
                "timeout_s": src["timeout"] if src else None,
                "attempts": hist,
            })
    # compact results: every per-case json under output/cpsat/<tag>
    crows = []
    ctags = []
    for d in sorted((OUT / "cpsat").iterdir()):
        if not d.is_dir():
            continue
        js = sorted(d.glob("*.json"))
        if not js:
            continue
        ctags.append({"tag": d.name, "per_case_json": len(js),
                      "summary_exists": (OUT / "cpsat" / f"{d.name}_summary.json").exists()})
        for p in js:
            r = json.loads(p.read_text())
            if not isinstance(r, dict) or r.get("model") != "compact_pattern_a19_v1":
                continue
            crows.append({k: r.get(k) for k in ("pattern", "rep", "status", "wall_s", "solve_s", "build_s",
                                                "conflicts", "branches", "nP", "nN", "shared",
                                                "nmodel_vars", "nmodel_constraints", "process_wall_measured",
                                                "FOUND", "model_x_count", "tag", "hex_A", "hex_R")})
    ccounts = dict(Counter(r["status"] for r in crows))
    cf = [r for r in crows if r.get("FOUND")]
    solved_direct = [r for r in rows if r["final_status"] == "INFEASIBLE"]
    unknown_direct = [(r["n2"], r["rep"]) for r in rows if r["final_status"] not in ("INFEASIBLE", "FOUND")]
    dcounts = dict(Counter(r["final_status"] for r in rows))
    all_direct_55_inf = len(rows) == 55 and all(r["final_status"] == "INFEASIBLE" for r in rows)
    compact_complete = len(crows) == 175 and all(r["status"] == "INFEASIBLE" for r in crows) and not cf
    found_any = bool(any(r["final_status"] == "FOUND" for r in rows) or cf)
    excluded = (not found_any) and (all_direct_55_inf or compact_complete)
    # tracked inputs
    pb = json.loads(Path("research/experiments/w37-trade-round9-20261226/output/pattern_bounds.json").read_text())
    rs = json.loads(Path("research/experiments/w37-trade-round9-20261226/output/runs_summary.json").read_text())
    pb19 = pb["19"]
    partial_rows = [r for r in rs["rows"] if r.get("partial") and r.get("a") == 19]
    partial_row = partial_rows[-1] if partial_rows else None
    # persistence/earlier tracked a18 referential
    summary = {
        "task": "task-87 a19 normalized direct CP-SAT + compact pattern cross-check, round19 (scratch only; no tracked edits/commits)",
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "scope": "W(3,7) a=19 nonpartial incidence trades; direct normalized full-400-line CP-SAT (55 cases = n2 1..11 x 5 H8 R-pair reps) and independent compact Gamma-degree/pattern CP-SAT (35 patterns x 5 reps = 175 cases).",
        "tracked_inputs_checked": {
            "pattern_bounds_a19": {
                "path": "research/experiments/w37-trade-round9-20261226/output/pattern_bounds.json",
                "allowed_n2_nonpartial": pb19["allowed_n2_nonpartial"], "max_n2": pb19["max_n2"],
                "n3": 0, "n4": 0, "k2_bound": "a<=23 => k_p<=2",
                "note": pb19["note"],
            },
            "round9_partial_a19": {
                "path": "research/experiments/w37-trade-round9-20261226/output/runs_summary.json",
                "row": partial_row,
                "note": "tracked partial-spread a=19 (n2=0) already INFEASIBLE in round9; not re-run here",
            },
            "normalization_H8": {
                "path_tracked_round17_rerun": "research/experiments/w37-a17-trade-round17-20261226/output/symmetry_orbits.json",
                "reps": REPS,
                "note": "H8 certificate inherited unchanged from tracked round16/round17; not re-run by this worker. Reps (2,3),(2,4),(2,6),(2,7),(4,6) are the five R-pair orbits in the fibre p0=0,A-pair=(line0,line1); these are the pairs abbreviated 23/24/26/27/46 in tracked round17 filenames/README.",
            },
            "common_py": {
                "sha256": sha256(HERE / "common.py"),
                "tracked_round18_copy_sha256": sha256(Path("research/experiments/w37-a18-trade-round18-20261226/common.py")),
                "note": "byte-identical copy of tracked round18 common.py (itself tracked round16/17 verifier copy).",
            },
        },
        "direct_model": {
            "script": "scratch/a19-trade-round19/run_one_a19.py",
            "encoding": "P,N Bool over 400 canonical lines; sum P=sum N=19; P_l+N_l<=1; P0=P1=1 and N_r0=N_r1=1 for each of five H8 R-pair reps; kp,kn IntVar(0,2) equal incidence sums and kp=kn; z Bool with kp<=1+z, kp>=2z (z iff k_p=2); sum z=n2. No extra constraint in any reported attempt (fix_fiber_zero=false everywhere). 2000 vars, 2407 constraints per case.",
            "attempts": attempt_meta,
            "n_cases_expected": 55,
            "final_status_counts": dcounts,
            "n_infeasible": len(solved_direct), "n_unknown": len(unknown_direct),
            "all_55_infeasible": all_direct_55_inf,
            "any_found": any(r["final_status"] == "FOUND" for r in rows),
            "unknown": unknown_direct,
            "wall_stats_s_infeasible": {
                "min": min(r["wall_s"] for r in solved_direct),
                "max": max(r["wall_s"] for r in solved_direct),
                "median": statistics.median(r["wall_s"] for r in solved_direct),
                "sum": round(sum(r["wall_s"] for r in solved_direct), 2),
            } if solved_direct else None,
            "cases": rows,
        },
        "compact_model": {
            "scripts": ["scratch/a19-trade-round19/structure19.py", "scratch/a19-trade-round19/pattern_model19.py",
                        "scratch/a19-trade-round19/run_compact_suite19.py", "scratch/a19-trade-round19/audit_compact19.py"],
            "encoding": "35 Gamma-degree patterns (r0,r1d,s1,s2) in {1,2,3,4}^4 with r0+r1d<=5, s1+s2<=5, 4<=S<=7; OTHER=17 selected lines per side; exact class counts P a0=r0-1,a1=r1d-1,r1=6+s1,r2=6+s2,none=7-S; N a0=6+r0,a1=6+r1d,r1=s1-1,r2=s2-1,none=7-S; fixed-line degrees exact; selected-line Gamma degree<=4; adjacent selected same-side line degree sum<=5; equal incidence and k<=2 at all400 points; x_p iff k_p=2; n2=sum x_p <=11 (tracked round9 bound), n2 NOT fixed.",
            "tags": ctags,
            "n_cases": len(crows),
            "final_status_counts": ccounts,
            "all_175_infeasible": compact_complete,
            "any_found": bool(cf),
            "solve_s_stats": {
                "min": min(r["solve_s"] for r in crows), "max": max(r["solve_s"] for r in crows),
                "median": statistics.median(r["solve_s"] for r in crows),
                "sum": round(sum(r["solve_s"] for r in crows), 2),
            } if crows else None,
            "wall_s_stats": {
                "min": min(r["wall_s"] for r in crows), "max": max(r["wall_s"] for r in crows),
                "median": statistics.median(r["wall_s"] for r in crows),
                "sum": round(sum(r["wall_s"] for r in crows), 2),
            } if crows else None,
            "cases": crows,
        },
        "conclusion": {
            "a19_partial_spread_n2_0": "INFEASIBLE already tracked round9 (partial_a19, %.3f s wall)" % partial_row["wall_s"] if partial_row else "tracked partial row missing",
            "a19_nonpartial_n2_1_11_direct": ("55/55 INFEASIBLE" if all_direct_55_inf else f"partial: {len(solved_direct)}/55 INFEASIBLE, {len(unknown_direct)} UNKNOWN; no FOUND"),
            "a19_nonpartial_n2_1_11_compact": ("175/175 INFEASIBLE" if compact_complete else f"{ccounts}; no FOUND" if not cf else "FOUND compact candidate - cross-check required"),
            "a19_trade": ("none computationally conditional on H8 normalization, tracked k<=2/n2<=11 bounds, compact derivation/audit and exact CP-SAT statuses; no DRAT proof checked" if excluded else ("FOUND/needs cross-check" if found_any else "not excluded within resources; partial negative only")),
            "general_lower_bound_computational": "a>=20 conditional on the above (a=18 already eliminated round18; a=19 excluded here)" if excluded else "a>=19 (unchanged; a=19 not excluded within resources)",
            "rigorous_combinatorial_lower_bound": "a>=15 (unchanged; not established here)",
            "still_open_conditional_on_exclusion": {"general": "a=20..23", "partial_spread": "a=20..23"},
            "note": "Finite computation; direct coverage incomplete unless all55 INFEASIBLE. Compact model is a separate necessary-condition formulation; its completeness depends on the derived Gamma-degree/class-count reduction and structure audit. No DRAT/LRAT proof checking.",
        },
    }
    (OUT / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("DIRECT", dcounts, "unknown", unknown_direct)
    print("COMPACT", ccounts, "total", len(crows), "complete", compact_complete)
    print("EXCLUDED", excluded)
    print("CONCLUSION", json.dumps(summary["conclusion"], ensure_ascii=False))
    for m in attempt_meta:
        print("ATTEMPT", json.dumps({k: m[k] for k in ("tag", "attempted_cases", "persisted_case_json", "status_counts", "any_found", "note")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
