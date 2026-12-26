#!/usr/bin/env python3
"""Combine classification results, exact Aut counts, and worker status into summary.json."""
from __future__ import annotations
import json, time
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
res = [json.loads(x) for x in (HERE / "results.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
aut = [json.loads(x) for x in (HERE / "aut_line_bip_final.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
authex = [x.strip() for x in (HERE / "aut_tasks_hex.txt").read_text(encoding="ascii").splitlines() if x.strip()]
assert len(res) == len(aut) == len(authex), (len(res), len(aut), len(authex))
assert len({r["hex"] for r in res}) == len(res)
models = []
for i, (r, a) in enumerate(zip(res, aut)):
    assert r["hex"] == authex[i] and a["idx"] == i
    assert r["valid"] and r["worker_lines_consistent"]
    assert not (r["explicit_member_A"] or r["explicit_member_B"] or r["explicit_member_E"])
    src = r["sources"][0]
    models.append({
        "idx": i, "hex": r["hex"], "lines": r["lines"], "valid": r["valid"],
        "profile": r["profile"], "profile_label": r["profile_label"],
        "overlap_Y0": r["overlap_Y0"], "solver": src["solver"], "tag": src["tag"],
        "seed": src["seed"], "perm": src["perm"], "rndphase": src["rndphase"], "shuffle": src["shuffle"],
        "solve_elapsed_s": src["solve_elapsed"], "total_elapsed_s": src["total_elapsed"],
        "walk_hit_step": r["walk"]["hit_step"], "walk_budget": r["walk"]["budget"],
        "walk_elapsed_ms": r["walk"]["elapsed_ms"], "walk_terminal_in_known1428": r["walk"]["terminal_in_known1428"],
        "walk_terminal_valid2cover": r["walk"]["terminal_valid2cover"],
        "aut_line_graph": a["line"]["count"], "aut_line_graph_complete": a["line"]["complete"],
        "aut_colored_bipartite": a["bip"]["count"], "aut_colored_bipartite_complete": a["bip"]["complete"],
        "aut_nodes_line": a["line"]["nodes"], "aut_nodes_bip": a["bip"]["nodes"],
        "existing_known_orbit_evidence": r["existing_known_orbit_evidence"],
        "candidate_new_orbit": r["candidate_new_orbit"],
    })
pids = json.loads((HERE / "pids.json").read_text(encoding="utf-8-sig"))
stopped = {}
sp = HERE / "stopped.json"
if sp.exists():
    stopped = {str(x["pid"]): x for x in json.loads(sp.read_text(encoding="utf-8"))}
workers = []
for p in pids:
    tag = p["tag"]
    mf = HERE / "models" / f"{tag}.models.jsonl"
    recs = [json.loads(x) for x in mf.read_text(encoding="utf-8").splitlines() if x.strip()] if mf.exists() else []
    lf = HERE / "models" / f"{tag}.log"
    logtxt = lf.read_text(encoding="utf-8", errors="replace") if lf.exists() else ""
    build_fail = "BUILD_FAIL" in logtxt
    st = stopped.get(str(p["pid"]), {})
    workers.append({"tag": tag, "pid": p["pid"], "solver": p["solver"], "seed": p["seed"], "perm": p["perm"],
                    "rndphase": p["rndphase"], "shuffle": p["shuffle"], "models_found": len(recs),
                    "solve_elapsed_s": [r["solve_elapsed"] for r in recs], "status": ("build_fail_nonincremental" if build_fail else ("produced_model" if recs else "stopped_no_model")),
                    "process_alive_at_stop": st.get("alive"), "stop_time": st.get("stopped_at")})
summary = {
    "task": "task-61 round14 SAT enumeration outside explicit1621 with Aut/orbit classification",
    "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    "scratch_only": True,
    "enumeration": {
        "workers_launched": len(pids), "workers_build_failed_nonincremental": sum(w["status"] == "build_fail_nonincremental" for w in workers),
        "workers_effective": sum(w["status"] != "build_fail_nonincremental" for w in workers),
        "workers_with_model": sum(w["models_found"] > 0 for w in workers),
        "total_unique_models_outside_explicit1621": len(models),
        "models_by_solver": dict(Counter(m["solver"] for m in models)),
        "models_by_profile": dict(Counter(str(m["profile_label"]) for m in models)),
        "solve_elapsed_min_s": min(m["solve_elapsed_s"] for m in models), "solve_elapsed_max_s": max(m["solve_elapsed_s"] for m in models),
        "total_elapsed_min_s": min(m["total_elapsed_s"] for m in models), "total_elapsed_max_s": max(m["total_elapsed_s"] for m in models),
        "walk_budget_steps": 20000000, "walk_hits": sum(m["walk_hit_step"] > 0 for m in models),
        "walk_hit_step_min": min(m["walk_hit_step"] for m in models), "walk_hit_step_max": max(m["walk_hit_step"] for m in models),
        "walk_hit_steps": [m["walk_hit_step"] for m in models],
        "all_terminal_masks_in_known1428": all(m["walk_terminal_in_known1428"] and m["walk_terminal_valid2cover"] for m in models),
        "aut_line_graph_orders": [m["aut_line_graph"] for m in models], "aut_line_all_complete": all(m["aut_line_graph_complete"] for m in models),
        "aut_colored_bipartite_orders": [m["aut_colored_bipartite"] for m in models], "aut_bip_all_complete": all(m["aut_colored_bipartite_complete"] for m in models),
        "candidate_new_orbit_count": sum(m["candidate_new_orbit"] for m in models),
        "trivial_aut_models": sum(m["aut_line_graph"] == 1 or m["aut_colored_bipartite"] == 1 for m in models),
        "all_existing_known_orbit_evidence": all(m["existing_known_orbit_evidence"] is not None for m in models),
        "conclusion": "All found models are H_A-profile members of the existing known1428 orbit (walk hit + terminal literal known1428); Aut order4 on both graphs; no new orbit, no asymmetric2cover, no fixed-Y0 solution. Bounded finite enumeration, not exhaustive.",
    },
    "models": models, "workers": workers,
}
(HERE / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
print(f"unique models {len(models)}; by solver {summary['enumeration']['models_by_solver']}; profiles {summary['enumeration']['models_by_profile']}")
for m in models:
    print(f"idx{m['idx']} tag={m['tag']} solver={m['solver']} seed={m['seed']} solve={m['solve_elapsed_s']} total={m['total_elapsed_s']} profile={m['profile_label']} walk_hit={m['walk_hit_step']} aut_line={m['aut_line_graph']} aut_bip={m['aut_colored_bipartite']} hex=0x{m['hex']}")
print("workers:")
for w in workers:
    print(w["tag"], w["solver"], "models", w["models_found"], "status", w["status"], "alive_at_stop", w["process_alive_at_stop"])
