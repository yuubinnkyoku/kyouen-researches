"""Are any known round-5/6 2-cover seeds splittable into two disjoint spreads?

A 100-line set with loads exactly 2 is a union of two disjoint spreads iff its
8-regular derived graph H is bipartite with a component-wise orientation
giving two classes of size 50 (each class then consists of 50 pairwise
disjoint lines covering 400=50*8 incidences, i.e. a spread).
Also computes the full profile histogram for every valid 2-cover seen.
"""
import sys
sys.dont_write_bytecode = True
import json
import os
import time
from collections import Counter

from common import (SCR, load_adj, loads, profile2, bipartition,
                    subset_sum_balance, iter_catalog_sets, sha256_lines, P)


def main():
    t0 = time.time()
    lines, through, adj = load_adj()
    cat = json.load(open(os.path.join(SCR, "..", "new2covers-round6", "catalog.json")))
    stats = {}
    hits = []
    seen = {}
    records = []
    for g, key, S in iter_catalog_sets(cat):
        st = stats.setdefault(g, {"n": 0, "valid_2cover": 0,
                                  "not_100_line_set": 0, "invalid_100_line_set": 0,
                                  "bipartite": 0, "balanced_split": 0,
                                  "shape_or_invalid_examples": []})
        st["n"] += 1
        if len(S) != 100:
            # catalog groups p5/p5_02/p3_00/p3_01/B_pseudo/C_outer store 200
            # lines = paired halves of m4-search seeds, not 100-line 2-covers
            st["not_100_line_set"] += 1
            if len(st["shape_or_invalid_examples"]) < 3:
                st["shape_or_invalid_examples"].append((key, "len", len(S), "distinct", len(set(S))))
            continue
        if len(set(S)) != 100 or not all(0 <= x < 400 for x in S):
            st["invalid_100_line_set"] += 1
            if len(st["shape_or_invalid_examples"]) < 3:
                st["shape_or_invalid_examples"].append((key, len(S), len(set(S))))
            continue
        L = loads(S, lines)
        if any(v != 2 for v in L):
            st["invalid_100_line_set"] += 1
            if len(st["shape_or_invalid_examples"]) < 3:
                st["shape_or_invalid_examples"].append((key, dict(Counter(L))))
            continue
        st["valid_2cover"] += 1
        ok, comps = bipartition(S, adj)
        if ok:
            st["bipartite"] += 1
            bal = subset_sum_balance(comps)
            if bal:
                st["balanced_split"] += 1
                hits.append({"group": g, "key": key, "solution": S,
                             "components": comps, "sha256": sha256_lines(S)})
        prof = profile2(S, adj)
        label = prof["profile_label"]
        st.setdefault("profiles", Counter())[label] += 1
        h = sha256_lines(S)
        if h not in seen:
            seen[h] = {"group": g, "key": key, "profile": label,
                       "nonadj_hist": prof["nonadjacent_common_neighbor_hist"],
                       "bipartite": ok, "components": comps}
            records.append({"group": g, "key": key, "sha256": h,
                            "profile": label, "bipartite": ok,
                            "components": comps,
                            "nonadj_hist": prof["nonadjacent_common_neighbor_hist"]})
    for g, st in stats.items():
        if "profiles" in st:
            st["profiles"] = dict(st["profiles"])
    out = {"elapsed_seconds": round(time.time() - t0, 2),
           "total_catalog_entries": sum(st["n"] for st in stats.values()),
           "total_valid_2covers": sum(st["valid_2cover"] for st in stats.values()),
           "unique_valid_2covers": len(seen),
           "unique_profiles": dict(Counter(r["profile"] for r in records)),
           "unique_bipartite": sum(1 for r in records if r["bipartite"]),
           "splittable_hits": len(hits),
           "stats_by_group": stats,
           "records": records}
    json.dump(out, open(os.path.join(SCR, "known_scan.json"), "w"), indent=1)
    print({k: out[k] for k in ("elapsed_seconds", "total_catalog_entries",
                               "total_valid_2covers", "unique_valid_2covers",
                               "unique_profiles", "unique_bipartite", "splittable_hits")})
    for g, st in stats.items():
        print(g, {k: v for k, v in st.items() if k != "shape_or_invalid_examples"})
        if st["shape_or_invalid_examples"]:
            print("   examples:", st["shape_or_invalid_examples"][:3])

    # Also every seed file in new2covers-round6/seeds* (raw candidate files).
    import glob
    seed_stats = {"files": 0, "valid_2cover": 0, "bipartite": 0, "splittable": 0,
                  "labels": Counter()}
    seed_seen = set()
    seed_hits = []
    for d in ("seeds", "seeds_pure"):
        for path in sorted(glob.glob(os.path.join(SCR, "..", "new2covers-round6", d, "*.txt"))):
            seed_stats["files"] += 1
            vals = []
            for ln in open(path):
                if ln.startswith("#"):
                    continue
                for tok in ln.replace(",", " ").split():
                    if tok.isdigit():
                        vals.append(int(tok))
            S = sorted(vals)
            if len(S) != 100 or len(set(S)) != 100 or not all(0 <= x < 400 for x in S):
                continue
            L = loads(S, lines)
            if any(v != 2 for v in L):
                continue
            seed_stats["valid_2cover"] += 1
            ok, comps = bipartition(S, adj)
            if ok:
                seed_stats["bipartite"] += 1
                if subset_sum_balance(comps):
                    seed_stats["splittable"] += 1
                    seed_hits.append({"file": os.path.relpath(path, SCR), "solution": S,
                                      "components": comps, "sha256": sha256_lines(S)})
            prof = profile2(S, adj)
            seed_stats["labels"][prof["profile_label"]] += 1
            seed_seen.add(sha256_lines(S))
    seed_stats["labels"] = dict(seed_stats["labels"])
    seed_stats["unique"] = len(seed_seen)
    out["seed_files_scan"] = seed_stats
    json.dump(out, open(os.path.join(SCR, "known_scan.json"), "w"), indent=1)
    print("SEED FILES:", seed_stats)
    if hits or seed_hits:
        json.dump({"catalog": hits, "seed_files": seed_hits},
                  open(os.path.join(SCR, "splittable_known_hits.json"), "w"), indent=1)
        print("!!! SPLITTABLE HIT !!!", len(hits), len(seed_hits))
    else:
        print("NO splittable 2-cover among all scanned catalog entries and seed files")


if __name__ == "__main__":
    main()
