#!/usr/bin/env python3
"""Combine per-target round24 summaries and audit evidence into results_summary.json."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def load(name):
    return json.loads((HERE / name).read_text())


def main():
    s21, s22 = load("results_summary_a21.json"), load("results_summary_a22.json")
    audit = load("audit_report.json")
    assert audit["ok"] and s21["run_complete"] and s22["run_complete"]
    out = {
        "task": "task-108 / round24 partial-general — generalize exact partial-spread crosser backtracking to a=21 and a=22",
        "scope": "NEW gitignored scratch/partial-general-round24 only; no tracked edits; no commits",
        "status": "COMPLETE: a=21 and a=22 both exhaustively excluded under the round22 normalization, each by one homogeneous fully-fixed 16-thread run over all 16807 tuples; found0 capped0 exactCalls0",
        "binary": {
            "name": "pback_general.exe",
            "source": "pback_general.cpp",
            "binary_sha256": sha("pback_general.exe"),
            "source_sha256": sha("pback_general.cpp"),
            "modes": {"a20": "TARGET=20 NN=12 regression", "a21": "TARGET=21 NN=13 main", "a22": "TARGET=22 NN=14 main", "a24/control24": "TARGET=24 NN=16 positive control"},
            "both_fixes_present": {
                "exactCoverN_local_remainder_pointer": "Rec::dfs(int depth,const BS* rem) recurses with &rem2",
                "dmask_zero": "dmask.zero() before dfsD",
                "foundP_line0": "foundP[k]=0 / foundP[k+d]=0",
                "arrays": "MAXT=24 for sel/foundP/foundN/leavesByK/dsel/chosen; TARGET<=24; NN=TARGET-8 asserted",
            },
        },
        "normalization": {
            "WLOG": "P0=line0; N contains lines 1,13,19 crossing line0 at points 0,1,2; remaining 5 crossers one of 7 lines through each of points 3..7",
            "crosser_tuples": 16807,
            "tuple_order": "idx = mixed radix base 7 of (p3,p4,p5,p6,p7) selecting lines (22+p3,29+p4,36+p5,43+p6,50+p7)",
            "audit": audit["geometry"],
        },
        "decomposition_general_a": {
            "a": "TARGET = a in {20,21,22,24}",
            "NN": "a-8",
            "C": "P-lines meeting Z0 (56 off-line0 points of the 8 crossers); C covers Z0 exactly once, pairwise skew; k=|C|",
            "NC": "points(C) \\ Z0, size 8k-56",
            "D": "remaining P-lines with r=0, d=a-1-k lines in C12 (skew line0 and all crossers), pairwise skew and disjoint from NC; |R|=8d",
            "Z1": "NC union R, size 8(a-8)=8*NN points",
            "N_extra": "NN=a-8 C12 lines outside D, pairwise skew, exact partition of Z1; exactCoverN early necessary checks nc>=NN and every Z1 point covered by a candidate, then MRV exact-cover recursion",
            "pruning": "C DFS stops at k>=a-1 because P has only a-1 non-line0 lines; leaves with k=TARGET-1 use d=0 direct exactCoverN; only k<TARGET-1 enumerate D",
        },
        "targets": {"a21": s21, "a22": s22},
        "combined_run_totals": {
            "a21_nodes": s21["total_nodes"], "a22_nodes": s22["total_nodes"],
            "nodes_both": s21["total_nodes"] + s22["total_nodes"],
            "a21_total_leaves": s21["total_leaves"], "a22_total_leaves": s22["total_leaves"],
            "a21_Dleaves": s21["Dleaves_final"], "a22_Dleaves": s22["Dleaves_final"],
            "a21_exactCalls": s21["exactCalls"], "a22_exactCalls": s22["exactCalls"],
            "a21_exactNodes": s21["exactNodes"], "a22_exactNodes": s22["exactNodes"],
            "tuples_capped_both": s21["tuples_capped"] + s22["tuples_capped"],
            "found_both": s21["found_count"] + s22["found_count"],
            "a21_exactCoverN_invocations": s21["exactCoverN_invocations_total"],
            "a22_exactCoverN_invocations": s22["exactCoverN_invocations_total"],
            "all_rows_invariants_ok": s21["all_rows_invariants_ok"] and s22["all_rows_invariants_ok"],
        },
        "controls": {
            "fresh_a24_positive_control": audit["control_a24"],
            "a20_regression_against_round23_final_certificate": audit["regression_a20"],
            "determinism_single_thread_vs_full_multithread": {"a21": audit["determinism_a21"], "a22": audit["determinism_a22"]},
            "cross_target_structural_consistency": audit["cross_target"],
            "found_file_inventory": audit["found_files"],
        },
        "audit": {
            "ok": audit["ok"],
            "script": "audit_round24.py",
            "report": "audit_report.json",
            "report_sha256": sha("audit_report.json"),
            "checks": "geometry/16807 tuples; fresh a24 control common.verify + equal to round23 certificate; a20 13 sampled rows exact match; raw vs final; stdout log vs summary; single vs 16-thread determinism; cross-target leaf structure; only control24 FOUND file",
        },
        "scope_and_limits": {
            "a21": "No normalized partial-spread trade with a=21 exists: all 16807 tuples complete, found0 capped0; computational exact negative conditional on round22 WLOG normalization.",
            "a22": "No normalized partial-spread trade with a=22 exists: all 16807 tuples complete, found0 capped0; computational exact negative conditional on round22 WLOG normalization.",
            "conditional_lower_bound": "Combined with round23's a=20 exclusion and prior tracked exclusions for smaller sizes (not reproved here), no partial-spread trade of size <=22 exists under the same normalization; since the verified a=24 hint exists, the smallest possible partial-spread trade size below 24 is a=23, and partial a=23 is the only open size below 24 in this chain. a<=19 and a=23 are outside this task's computation.",
            "not_claimed": "No claim about partial a=23, non-partial trades, other geometries, or general signed-kernel support; no DRAT/LRAT proof log; scratch-only deliverable.",
        },
        "artifacts": {
            n: sha(n) for n in [
                "progress_a21.tsv", "progress_final.tsv", "results_summary_a21.json", "run_a21.log",
                "progress_a22.tsv", "progress_a22_final.tsv", "results_summary_a22.json", "run_a22.log",
                "control24_progress.tsv", "control24_progress.tsv.FOUND.json", "control24.log",
                "regress_a20_prefix12.tsv", "regress_a20_hint.tsv",
                "regress_a21_single_prefix12.tsv", "regress_a21_single_hint.tsv",
                "regress_a22_single_prefix12.tsv", "regress_a22_single_hint.tsv",
                "pback_general.cpp", "pback_general.exe", "README.md", "REPORT.md",
            ] if (HERE / n).exists()
        },
    }
    (HERE / "results_summary.json").write_text(json.dumps(out, indent=1) + "\n", newline="\n")
    print("wrote results_summary.json", (HERE / "results_summary.json").stat().st_size, "bytes")
    print("keys", list(out))


if __name__ == "__main__":
    main()
