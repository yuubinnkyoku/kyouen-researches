#!/usr/bin/env python3
"""Aggregate all scan/audit numbers into results_summary.json (no heavy recomputation)."""
from __future__ import annotations
import gzip, json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rc(name):
    return json.loads((HERE / name).read_text())


def main():
    pools = json.load(gzip.open(HERE / "pools.json.gz", "rt", encoding="utf-8"))
    a = rc("pairs_summary_stats.json")
    groups = {
        "A-A": rc("scan_A-B_all.json")["A-B"],
        "A-B": rc("scan_A-B_all.json")["A-B"],
        "A-E": rc("scan_A-E_stats.json"),
        "B-E": rc("scan_B-E_stats.json"),
        "E-E": rc("scan_E-E_stats.json"),
        "B-B": rc("scan_B-B_stats.json"),
    }
    # A-A lives in pairs_summary_stats.json (k_hist / psize hist); align schema
    groups["A-A"] = dict(group="A-A", npairs=a["n_pairs"], elapsed_s=a["elapsed_s"], all_balanced=a["all_balanced"],
                         k_hist=a["k_hist"], psize_min=min(int(x) for x in a["psize_hist"]),
                         psize_max=max(int(x) for x in a["psize_hist"]), psize_hist=a["psize_hist"],
                         multi_pairs=0, k_ge2_partitions={}, note="from analyze_pairs.py (A-A)")
    del groups["A-A"]["group"]
    groups["A-A"] = dict(group="A-A", **groups["A-A"])
    ordered = ["A-A", "A-B", "A-E", "B-E", "E-E", "B-B"]
    total_pairs = sum(groups[g]["npairs"] for g in ordered)
    total_k1 = sum(groups[g]["k_hist"].get("1", 0) for g in ordered)
    total_multi = sum(groups[g]["multi_pairs"] for g in ordered)
    nA, nB, nE = len(pools["A"]), len(pools["B"]), len(pools["E"])
    assert total_pairs == sum(groups[g]["npairs"] for g in ordered) == (nA + nB + nE) * (nA + nB + nE - 1) // 2
    assert total_k1 == total_pairs and total_multi == 0
    for g in ordered:
        assert set(groups[g]["k_hist"]) == {"1"}, (g, groups[g]["k_hist"])
        assert groups[g]["all_balanced"] is True
        mf = HERE / f"multi_{g}.jsonl.gz"
        with gzip.open(mf, "rt", encoding="utf-8") as f:
            assert f.read() == "", (g, "multi file not empty")
    audit = rc("audit_connectivity.json")
    assert audit["mismatches"] == 0 and audit["all_single_balanced_component"] is True
    # profiles
    from collections import Counter
    A_lab = Counter(r["profile_label"] for r in pools["A"])
    B_lab = Counter(r["profile_label"] for r in pools["B"])
    E_lab = Counter(r["profile_label"] for r in pools["E"])
    out = dict(
        task="task-56", round=13, title="m2 component hybrids among 186 repaired 2-covers",
        headline="NEGATIVE: all 1,313,010 unordered pairs among the 1621 independently verified 2-covers have a single connected balanced P-N difference; 0 internal hybrids, 0 novel candidates, no Aut run needed.",
        pools=dict(
            A=dict(description="186 round12 local-search repaired covers (validated_covers.json)", n=nA, profile_labels=dict(A_lab)),
            B=dict(description="1428 fixed B_pseudo-invariant covers reconstructed from tracked pseudo_full_240.log", n=nB, profile_labels=dict(B_lab)),
            E=dict(description="7 extras: Y0 + 4 tracked CP-SAT/root repaired witnesses + 2 tracked r12 trade-closure covers", n=nE,
                   profile_labels=dict(E_lab), members=[dict(source=r["source"], profile_label=r["profile_label"], overlap_Y0=r["overlap_Y0"]) for r in pools["E"]]),
            total_distinct=nA + nB + nE,
            overlaps="A∩B=0, A∩E=0, B∩E=0 (all 1621 masks distinct)",
            all_revalidated="1621/1621 verified from wplane.build(7) geometry: 100 distinct line ids, each of 400 points on exactly 2 selected lines",
        ),
        step1_pairs=dict(
            decomposition="P=D1\\D2, N=D2\\D1, bipartite edges when two lines share a point; 400-bit adjacency bitset BFS",
            total_unordered_pairs=total_pairs, covered_by_scan=total_pairs, groups=groups,
            total_pairs_with_k_eq_1=total_k1, total_pairs_with_k_ge_2=0,
            all_components_balanced=True,
            smallest_difference_pairs="B-B has 440 pairs with |P|=24 (size-24 trade differences), 1100 with |P|=28; all still k=1. B-E has 4 pairs with |P|=24; all k=1.",
            A_vs_186_specifically=dict(pairs=17205, k_hist={"1": 17205}, multi_pairs=0, psize_range=[46, 93],
                                       note="For every pair k=1; internal subsets of the 1 component are empty/full only -> 2^1-2=0 internal hybrids."),
        ),
        step2_hybrids=dict(
            pairs_enumerated=0, internal_hybrids=0, novel_masks=0, novel_validated=0,
            reason="k=1 for every pair; the only P/N choices give endpoints D1 or D2, both excluded. No masks deduped as novel because none generated.",
            endpoints_excluded="all 186 A + 1428 B + 7 E endpoints including fixed known1428; no internal candidates exist",
        ),
        step3_analysis=dict(novel_candidates=0, new_profiles=0, overlapY0_of_novel="none", aut_runs=0, asymmetric_found=0,
                            note="No novel candidate exists to classify. Adapted IR source was not run (lead stop); no Aut claim made for any hybrid."),
        independent_audit=dict(
            method="NetworkX connected_components on bipartite P-N graph built directly from point-line incidences (no 400-bit line adjacency), compared to bitset BFS component counts/sizes plus balance",
            samples_total=audit["samples_total"], by_group=audit["by_group"], mismatches=audit["mismatches"],
            all_single_balanced_component=audit["all_single_balanced_component"],
            pn_edge_count_range=audit["edge_count_range"], elapsed_s=audit["elapsed_s"],
            coverage="200 random A-A, 200 random B-B, ALL 1826 B-B with |P|<=33, ALL B-E/A-E/E-E",
        ),
        verdict=dict(asymmetric_new_2cover_found=False, new_orbit_candidate_found=False, new_profile_found=False,
                     scope="Finite exhaustive negative for pairwise component hybrids over the explicit 1621-cover pool (all 1,313,010 pairs). Not a general nonexistence theorem for arbitrary 2-covers or arbitrary hybrid operations; fixed-Y0 extension remains open."),
        files=dict(scripts=["hyb_common.py", "analyze_pairs.py", "load_pools.py", "scan_pairs.py", "audit_connectivity.py", "summarize_results.py", "reconstruct_known1428.py"],
                   raw=["pairs_summary.jsonl.gz", "pairs_summary_stats.json", "pools.json.gz", "pseudo1428_masks.json",
                        "scan_*_stats.json", "multi_*.jsonl.gz (empty)", "audit_connectivity.json"],
                   logs=["analyze_pairs.log", "load_pools.log", "reconstruct_known1428.log", "scan_A-B.log", "scan_supp.log", "audit_connectivity.log"]),
    )
    (HERE / "results_summary.json").write_text(json.dumps(out, indent=1) + "\n")
    print("wrote results_summary.json; total_pairs=", total_pairs, "k1=", total_k1, "multi=", total_multi,
          "audit=", audit["samples_total"], "mismatches=", audit["mismatches"])


if __name__ == "__main__":
    main()
