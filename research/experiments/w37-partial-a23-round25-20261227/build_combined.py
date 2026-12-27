#!/usr/bin/env python3
"""Combine round25 a23 summary, audit evidence and prior-chain context into results_summary.json."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def load(name):
    return json.loads((HERE / name).read_text())


def main():
    s23 = load("results_summary_a23.json")
    audit = load("audit_report.json")
    assert audit["ok"] and s23["run_complete"]
    assert s23["target_a"] == 23 and s23["NN"] == 15
    out = {
        "task": "task-113 / round25 partial-a23 — homogeneous exact crosser backtracking for partial-spread trades a=23 (TARGET23, NN15)",
        "scope": "NEW gitignored scratch/partial-a23-round25 only; no tracked edits; no commits",
        "status": ("COMPLETE: a=23 is exhaustively excluded under the round22 normalization by one homogeneous fully-fixed "
                   "16-thread run over all 16807 tuples; found0 capped0"),
        "binary": {
            "name": "pback_general.exe",
            "source": "pback_general.cpp",
            "binary_sha256": sha("pback_general.exe"),
            "source_sha256": sha("pback_general.cpp"),
            "compiler": "g++ (GCC) 15.2.0, flags -O3 -march=native -fopenmp -Wall -Wextra",
            "round24_reference_source": "pback_general_round24_ref.cpp",
            "round24_reference_source_sha256": sha("pback_general_round24_ref.cpp"),
            "diff_vs_round24_reference": "diff_vs_round24_pback_general.txt",
            "modes": {"a20": "TARGET=20 NN=12 regression", "a21": "TARGET=21 NN=13 regression",
                      "a22": "TARGET=22 NN=14 regression", "a23": "TARGET=23 NN=15 main (new in round25)",
                      "a24/control24": "TARGET=24 NN=16 positive control"},
            "changes_vs_round24": ["header comment updated to round25", "geometry path changed to scratch/partial-a23-round25/geom.txt",
                                   "mode dispatch adds a23 -> TARGET=23 NN=15", "unknown-mode error text lists a23"],
            "fixes_present": {
                "exactCoverN_local_remainder_pointer": "Rec::dfs(int depth,const BS* rem) recurses with &rem2 (local remainder)",
                "dmask_zero": "dmask.zero() before dfsD",
                "foundP_line0": "foundP[k]=0 / foundP[k+d]=0; foundN[idx++]=crossers then outN; idx==TARGET asserted",
                "crosser_loop_includes_line56": "for e=50..56 inclusive; nTuples==16807 asserted",
                "arrays": "MAXT=24 for sel/foundP/foundN/leavesByK/dsel/chosen; TARGET<=MAXT; NN==TARGET-8 asserted",
                "exactCoverN_Z1_size_assert": "assert(Z1.popcount()==8*NN) at exactCoverN entry",
            },
        },
        "normalization": {
            "WLOG": "P0=line0; N contains lines 1,13,19 crossing line0 at points 0,1,2; remaining 5 crossers one of 7 lines through each of points 3..7",
            "crosser_tuples": 16807,
            "tuple_order": "idx = mixed radix base 7 of (p3,p4,p5,p6,p7) selecting lines (22+p3,29+p4,36+p5,43+p6,50+p7)",
            "audit": audit["geometry"],
        },
        "decomposition_general_a": {
            "a": "TARGET a in {20,21,22,23,24}; main target a=23",
            "NN": "a-8 = 15 for a=23",
            "C": "P-lines meeting Z0 (56 off-line0 points of the 8 crossers); C covers Z0 exactly once, pairwise skew; k=|C|",
            "NC": "points(C) \\ Z0, size 8k-56",
            "D": "remaining P-lines with r=0, d=a-1-k=22-k lines in C12 (skew line0 and all crossers), pairwise skew and disjoint from NC; |R|=8d",
            "Z1": "NC union R, size 8(a-8)=8*NN=120 for a=23",
            "N_extra": "NN=a-8=15 C12 lines outside D, pairwise skew, exact partition of Z1; exactCoverN early necessary checks nc>=NN and every Z1 point covered by a candidate, then MRV exact-cover recursion on local remainder",
            "pruning": "C DFS stops at k>=a-1 because P has only a-1 non-line0 lines; leaves with k=22=TARGET-1 use d=0 direct exactCoverN; only k<22 enumerate D",
        },
        "targets": {"a23": s23},
        "run_totals": {
            "a23_nodes": s23["total_nodes"], "a23_total_leaves": s23["total_leaves"],
            "a23_Dleaves": s23["Dleaves_final"], "a23_exactCoverN_invocations": s23["exactCoverN_invocations_total"],
            "a23_exactCalls": s23["exactCalls"], "a23_exactNodes": s23["exactNodes"],
            "tuples_capped": s23["tuples_capped"], "found": s23["found_count"],
            "all_rows_invariants_ok": s23["all_rows_invariants_ok"],
        },
        "controls": {
            "fresh_a24_positive_control": audit["control_a24"],
            "a20_regression_against_round23_final_certificate": audit["regression_a20"],
            "a21_regression_against_round24_final_certificate": audit["regression_a21"],
            "a22_regression_against_round24_final_certificate": audit["regression_a22"],
            "a23_determinism_single_thread_vs_16_thread_full_rows": audit["determinism_a23"],
            "cross_target_structural_consistency": audit["cross_target"],
            "found_file_inventory": audit["found_files"],
        },
        "audit": {
            "ok": audit["ok"],
            "script": "audit_round25.py",
            "report": "audit_report.json",
            "report_sha256": sha("audit_report.json"),
            "checks": "geometry/16807 tuples; fresh a24 control common.verify + equality to round23/round24 certificates and rows; a20 13 sampled rows against round23; a21/a22 13 sampled rows each against round24; a23 raw vs final; stdout log vs summary; a23 single-thread vs 16-thread determinism; cross-target leaf structure; only control24 FOUND file",
        },
        "prior_chain_conditional_context": {
            "note": "Prior tracked results below are cited, not reproved or rerun in round25; round25 only freshly computes partial-spread a=23 plus controls/regressions.",
            "partial_spread_trades": {
                "a15_to_a19": "tracked research/experiments/w37-trade-round9-20261226 (CP-SAT partial a15..19 INFEASIBLE; stricter regimes a15..19)",
                "a20": "K3482 / tracked w37-partial-exhaustive-round23-20261227 (exhaustive computational, all 16807 tuples)",
                "a21_a22": "K3484 / tracked w37-partial-general-round24-20261227 (homogeneous fully-fixed exact backtracking, all 16807 tuples each, found0)",
                "a23": "round25 this task: homogeneous fully-fixed pback_general.exe, all 16807 tuples, found0 capped0",
            },
            "nonpartial_trades": {
                "a20": "K3476 / tracked w37-a20-trade-round21-20261227 (compact CP-SAT 350/350 INFEASIBLE)",
                "a21": "K3478 / tracked w37-a21-trade-round22-20261227 (630/630 INFEASIBLE)",
                "a22": "K3480 / tracked w37-a22-trade-round23-20261227 (1050/1050 resolved INFEASIBLE)",
                "a23": "K3483 / tracked w37-a23-trade-round24-20261227 (1650/1650 resolved INFEASIBLE)",
                "smaller_a": "prior tracked exclusions (e.g. K3473 a19 conditional, earlier rounds; not reproved here)",
            },
            "explicit_a24_trades": [
                "K3390: explicit a=24 partial-spread trades in tracked research/experiments/w37-trades25-20261226/output/ (two examples discovered in prior rounds; not new in round25)",
                "tracked round23 a=24 normalized hint; round24 and round25 fresh positive control at tuple 7890 re-finds and independently verifies a valid a=24 partial-spread trade (control only, not a new result)",
            ],
            "implication": "Combining the prior tracked computational exclusions with round25's exhaustive exclusion of partial-spread a=23: every trade size a<24 is excluded conditional computationally (partial-spread a<=23 and nonpartial a<=23; a<=14 additionally ruled out by tracked rigorous combinatorial arguments). Since explicit a=24 trades exist, the minimum incidence-trade size is a=24 conditional computationally. This is a conditional computational conclusion, not a rigorous combinatorial proof; the strict combinatorial lower bound a>=15 is unchanged. Sizes a>=25 are not classified here. No claim about 2-covers, asymmetric 2-covers or fixed-Y0 extension/non-existence is made.",
        },
        "scope_and_limits": {
            "a23": "No normalized partial-spread trade with a=23 exists: all 16807 normalized tuples completed by one homogeneous fully-fixed binary, found0 capped0 missing0; computational exact negative conditional on the round22 WLOG normalization, GQ decomposition, sound early pruning and implementation correctness.",
            "exact_engine": "Report exactCalls/exactNodes from run_totals: if exactCalls=0 every exactCoverN invocation was rejected by sound early necessary checks; the recursion was not part of the main negative's trust surface and is positively exercised by the a24 control (exactCalls1 exactNodes16 FOUND).",
            "not_claimed": "No new a24 trade, no classification at a>=25, no non-partial partial a23 open item (closed in round25 for partial-spread only), no DRAT/LRAT/Lean proof log and no independent second implementation; scratch-only deliverable.",
        },
        "artifacts": {
            n: sha(n) for n in [
                "progress_a23.tsv", "progress_final.tsv", "results_summary_a23.json", "run_a23.log", "run_a23.err.log",
                "run_a23.pid", "run_start.json", "compile_stderr.log", "finalize_a23.log", "audit_run.log",
                "control24_progress.tsv", "control24_progress.tsv.FOUND.json", "control24.log",
                "regress_a20_prefix12.tsv", "regress_a20_prefix12.log", "regress_a20_hint.tsv", "regress_a20_hint.log",
                "regress_a21_prefix12.tsv", "regress_a21_prefix12.log", "regress_a21_hint.tsv", "regress_a21_hint.log",
                "regress_a22_prefix12.tsv", "regress_a22_prefix12.log", "regress_a22_hint.tsv", "regress_a22_hint.log",
                "regress_a23_single_prefix12.tsv", "regress_a23_single_prefix12.log",
                "regress_a23_single_hint.tsv", "regress_a23_single_hint.log",
                "bench_a23_idx0.tsv", "bench_a23_idx0.log", "bench_a23_idx7890.tsv", "bench_a23_idx7890.log",
                "pback_general.cpp", "pback_general.exe", "pback_general_round24_ref.cpp",
                "diff_vs_round24_pback_general.txt", "geom.txt", "common.py", "verify_found.py",
                "finalize_results.py", "analyze_run.py", "audit_round25.py", "audit_report.json", "build_combined.py",
                "README.md", "REPORT.md",
            ] if (HERE / n).exists()
        },
    }
    (HERE / "results_summary.json").write_text(json.dumps(out, indent=1) + "\n", newline="\n")
    print("wrote results_summary.json", (HERE / "results_summary.json").stat().st_size, "bytes")
    print("artifact hashes recorded", len(out["artifacts"]))


if __name__ == "__main__":
    main()
