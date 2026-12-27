#!/usr/bin/env python3
"""Assemble results/summary.json from the raw artifacts (no solver runs)."""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import json, hashlib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "results"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ex = json.load(open(RES / "exchange_results.json"))
    r42 = [json.loads(l) for l in open(RES / "residual_a42_sat_all350.jsonl")]
    r49 = json.load(open(RES / "residual_a49_sat.json"))
    kn = json.load(open(RES / "known_containment_scan.json"))
    cps = [json.loads(l) for l in open(RES / "residual_sample_cpsat.jsonl")]
    sat_s = [json.loads(l) for l in open(RES / "residual_sample_sat.jsonl")]
    hk2 = json.load(open(HERE / "trial_highs_k2.json"))
    ck2 = json.load(open(HERE / "trial_cpsat_k2.json"))
    out = {
        "task": "task-151 / round32 spread-exchange a42 and a49",
        "verdict": {
            "theorem_verified": True,
            "new_2cover_found": False,
            "new_2cover_reason": "No known/tracked-orbit 2cover contains either side of any exchange trade (both orientations), and no 2cover at all contains any fixed-S0 a42 or a49 R-side under exact CaDiCaL UNSAT; hence no single-exchange switch or anchored residual completion produces a 2cover for the tested sides.",
        },
        "exchange": {
            "global_pairs": ex["global_pairs"],
            "global_intersection8_trades": ex["global_intersection8_trades"],
            "global_intersection1_trades": ex["global_intersection1_trades"],
            "S0_index8": {k: v for k, v in ex["S0_index8"].items() if k != "S0"},
            "a42_fixedS0_structure": {k: v for k, v in ex["a42_fixedS0_structure"].items() if k != "D_examples"},
            "a42_partners_verified": ex["a42_partners_verified"],
            "a42_partner_checks_all_ok": ex["a42_partner_checks_all_ok"],
            "a49_fixedS0_structure": ex["a49_fixedS0_structure"],
            "a49_example_index0_index25": ex["a49_example_index0_index25"],
            "a49_example_matches_lead_lists": ex["a49_example_matches_lead_lists"],
            "analytic_family_matches": {k: {kk: vv for kk, vv in v.items() if kk != "A_line_indices"} for k, v in ex["analytic_family_matches"].items()},
            "timings": {"global": ex["global_timing"], "a42_fixedS0": ex["a42_fixedS0_timing"], "a49_fixedS0": ex["a49_fixedS0_timing"], "total": ex["total_wall"]},
        },
        "known_containment_scan": {
            "sources": kn["sources"],
            "orientation": "both R and A as contained side with the other side disjoint",
            "hits_total": kn["hits_total"],
            "hits_valid": kn["hits_valid"],
            "a42": {k: v for k, v in kn["a42"].items() if k not in ("rows", "hits", "overlap_hist_R_lit_max_overall_only", "overlap_hist_A_lit")},
            "a42_contain_R_lit_dist": dict(Counter(r["contain_R_lit"] for r in kn["a42"]["rows"])),
            "a42_contain_A_lit_dist": dict(Counter(r["contain_A_lit"] for r in kn["a42"]["rows"])),
            "a49": {k: v for k, v in kn["a49"].items() if k not in ("rows", "hits", "overlap_hist_R_lit_max_overall_only", "overlap_hist_A_lit")},
            "a49_contain_R_lit_dist": dict(Counter(r["contain_R_lit"] for r in kn["a49"]["rows"])),
            "a49_contain_A_lit_dist": dict(Counter(r["contain_A_lit"] for r in kn["a49"]["rows"])),
            "a49_pair0_25_hits": len(kn["a49_pair0_25"]["hits"]),
        },
        "residual_a42": {
            "distinct_R_tested": len(r42),
            "fixes": "R42=S0\\D, D ranging over all 350 distinct intersection-8 D; 875 partners collapse to 350 R",
            "solver": "PySAT 1.9.dev27 CaDiCaL195, lean CNF (pairwise at-most + at-least clauses per point; redundant totalizer omitted)",
            "status_hist": dict(Counter(r["status"] for r in r42)),
            "wall_seconds_min_mean_max": [min(r["wall"] for r in r42), sum(r["wall"] for r in r42) / len(r42), max(r["wall"] for r in r42)],
            "clauses_per_instance": sorted(set(r["clauses"] for r in r42)),
            "n_solutions": sum(1 for r in r42 if "solution" in r),
            "all_unsat": all(r["status"] == "UNSAT" for r in r42),
        },
        "residual_a49": {
            "distinct_R_tested": len(r49["rows"]),
            "fixes": "R49=S0-{line}, all 50 lines of S0=index8",
            "solver": "same CaDiCaL195 lean CNF",
            "status_hist": r49["a49_all50_sat_status_hist"],
            "wall_seconds_min_mean_max": [min(r["wall"] for r in r49["rows"]), sum(r["wall"] for r in r49["rows"]) / len(r49["rows"]), max(r["wall"] for r in r49["rows"])],
            "clauses_per_instance": sorted(set(r["clauses"] for r in r49["rows"])),
            "all_unsat": all(r["status"] == "UNSAT" for r in r49["rows"]),
            "lead_pair_U0_V25_R49": {"status": r49["example_U0_V25"]["status"], "wall": r49["example_U0_V25"]["wall"], "clauses": r49["example_U0_V25"]["clauses"]},
            "process_total_wall": r49["wall"],
        },
        "residual_cross_checks": {
            "cpsat_sample": {str(r["partner_k"]): {"status": r["status"], "wall": r["wall"], "workers": r["workers"], "time_limit": r["time_limit"]} for r in cps},
            "sat_sample": {str(r["partner_k"]): {"status": r["status"], "wall": r["wall"]} for r in sat_s},
            "cpsat_k2": {"status": ck2["status"], "wall": ck2["wall"], "workers": ck2["workers"]},
            "highs_k2": {"status": hk2["status"], "wall": hk2["wall"], "message": hk2["message"]},
        },
        "artifact_sha256": {p.name: sha(p) for p in sorted(RES.glob("*")) if p.is_file()},
    }
    (RES / "summary.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k not in ("artifact_sha256",)}, indent=1)[:4000])


if __name__ == "__main__":
    main()
