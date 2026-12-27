"""Compare the clean-room enumeration with the tracked pack, and build results.json."""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
SCR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SCR, "..", ".."))


def load(name):
    return json.load(open(os.path.join(SCR, name)))


def main():
    E = load("out_enumeration.json")
    T = json.load(open(os.path.join(ROOT, "research", "experiments",
                                    "w37-spread-pack-round6-20261226", "exactcover_all.json")))
    ind = [tuple(s) for s in E["enumeration"]["spreads"]]
    tr = [tuple(sorted(s)) for s in T["spreads"]]
    diff = set(ind) ^ set(tr)
    ind_hash = hashlib.sha256(",".join(map(str, sorted(l for S in sorted(ind) for l in S))).encode()).hexdigest()
    comp = {
        "independent_n": len(ind), "tracked_n": len(tr),
        "sets_equal": set(ind) == set(tr),
        "sorted_lists_equal": sorted(ind) == sorted(tr),
        "symmetric_difference_size": len(diff),
        "independent_nodes": E["enumeration"]["nodes"],
        "tracked_nodes": T["nodes"],
        "nodes_equal": E["enumeration"]["nodes"] == T["nodes"],
        "independent_hit_cap": E["enumeration"]["hit_cap"],
        "tracked_hit_cap": T["hit_cap"],
        "independent_seconds": E["enumeration"]["seconds"],
        "independent_hash_tracked_style": ind_hash,
        "independent_hash_equals_tracked_recorded": ind_hash == T["sha256_sorted_spreads"],
        "independent_enumeration_all_loads_1": E["enumeration"]["all_loads_1"],
        "independent_fixed_pair_0_57": {
            "count": E["fixed_pair_0_57"]["count"],
            "nodes": E["fixed_pair_0_57"]["nodes"],
            "hit_cap": E["fixed_pair_0_57"]["hit_cap"],
            "sets_equal_tracked_indices_0_to_20":
                [tuple(sorted(s)) for s in E["fixed_pair_0_57"]["sets"]]
                == sorted(tr[i] for i in range(21)),
        },
    }
    assert comp["sets_equal"] and comp["nodes_equal"] and comp["independent_hash_equals_tracked_recorded"]
    json.dump(comp, open(os.path.join(SCR, "out_comparison.json"), "w"), indent=1)
    print(json.dumps(comp, indent=1))

    # supplemental audit of tracked logs/results (inspected, not re-solved)
    ks = json.load(open(os.path.join(ROOT, "research", "experiments",
                                     "w37-spread-pack-round6-20261226", "known_scan.json")))
    cp = json.load(open(os.path.join(ROOT, "research", "experiments",
                                     "w37-spread-pack-round6-20261226", "cpsat_results.json")))
    r28 = json.load(open(os.path.join(ROOT, "research", "experiments",
                                      "w37-spread-pairs-round28-20261227", "results_summary.json")))
    supp = {
        "known_scan": {
            "total_catalog_entries": ks["total_catalog_entries"],
            "sum_group_n": sum(v["n"] for v in ks["stats_by_group"].values()),
            "sum_valid_2covers": sum(v["valid_2cover"] for v in ks["stats_by_group"].values()),
            "unique_valid_2covers": ks["unique_valid_2covers"],
            "unique_bipartite": ks["unique_bipartite"],
            "unique_profiles": ks["unique_profiles"],
            "group_n": {k: v["n"] for k, v in ks["stats_by_group"].items()},
        },
        "cpsat_results_recorded": {
            k: {kk: cp[k][kk] for kk in ("status", "wall_seconds", "num_branches",
                                         "num_conflicts", "time_limit_s", "workers",
                                         "symmetry_x00")}
            for k in cp
        },
        "cpsat_logs_tail_statuses": {
            "k2_full.log": "k2_full_no_symmetry: k=2 status=INFEASIBLE wall=24.04s",
            "k2_sym.log": "k2_x00: k=2 status=INFEASIBLE wall=11.05s",
            "k4.log": "k4_x00: k=4 status=INFEASIBLE wall=13.163s",
        },
        "k3525_round28_summary_tracked": {
            "total_covers": r28["census"]["total_covers"],
            "bipartite_covers": r28["census"]["bipartite_covers"],
            "decomposable_covers": r28["census"]["decomposable_covers"],
            "total_internal_spreads_S": r28["census"]["total_internal_spreads_S"],
            "conclusion": r28["conclusion"],
        },
        "note": "These tracked files were read and arithmetic/status consistency checked only; this task did not re-run CP-SAT or the known10080 census.",
    }
    json.dump(supp, open(os.path.join(SCR, "out_supplemental.json"), "w"), indent=1)
    print("wrote out_supplemental.json")


if __name__ == "__main__":
    main()
