"""Independent audit of the tracked 1176-spread pack in exactcover_all.json.

Uses the clean-room geometry in geom30.py only.  Checks:
  * metadata / hashes of the tracked JSON;
  * every spread: 50 distinct line indices in 0..399, pairwise point-disjoint,
    point loads exactly {1:400};
  * all spreads distinct; count and sorted-flattened sha256;
  * all C(1176,2) pairwise line-intersection sizes and histogram;
  * every unordered skew line pair's local number of containing spreads
    (uniformity check; independent of transitivity proof);
  * fixed skew pair {0,57} local containing spread list;
  * cross-check round29 cliques_lines / results vs tracked pack.
"""
import hashlib
import json
import os
import sys
import time

sys.dont_write_bytecode = True
SCR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SCR, "..", ".."))
sys.path.insert(0, SCR)
from geom30 import build

PACK = os.path.join(ROOT, "research", "experiments",
                    "w37-spread-pack-round6-20261226", "exactcover_all.json")
R29 = os.path.join(ROOT, "research", "experiments",
                   "w37-spread-cliques-round29-20261227")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    t0 = time.time()
    out = {}
    geo = build()
    lines = [set(L) for L in geo["lines"]]
    NL = len(lines)
    file_hash = sha256_file(PACK)
    d = json.load(open(PACK))
    spreads = d["spreads"]
    n = len(spreads)
    out["pack_file"] = {
        "path": "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json",
        "file_sha256": file_hash,
        "size_bytes": os.path.getsize(PACK),
        "report_sha256_sorted_spreads": d.get("sha256_sorted_spreads"),
        "round29_recorded_pack_sha256": "1a9720d0bc308764aa87daf88102d92608e9e1d356a4dcb408d77776dd1f11d9",
    }
    out["pack_metadata"] = {
        k: d.get(k) for k in ("mode", "node_cap", "hit_cap", "nodes", "seconds",
                              "n_spreads_found", "all_verified_spreads",
                              "all_sizes_50", "pairs_checked",
                              "pairwise_intersection_size_histogram",
                              "disjoint_pair_count", "disjoint_pairs",
                              "enumeration_complete", "sha256_sorted_spreads")
    }
    out["pack_metadata"]["recorded_n_spreads_found_equals_len"] = (d.get("n_spreads_found") == n)

    # ---- per-spread geometry validation ----
    masks = []
    sets = []
    valid = 0
    load_hist_all = []
    for S in spreads:
        assert isinstance(S, list) and len(S) == 50 and len(set(S)) == 50
        assert all(isinstance(x, int) and 0 <= x < NL for x in S)
        assert S == sorted(S)
        loads = [0] * NL
        # pairwise point-disjoint check and load accumulation
        union_pts = set()
        ok = True
        for li in S:
            pts = lines[li]
            assert len(pts) == 8
            if union_pts & pts:
                ok = False
            union_pts |= pts
            for p in pts:
                loads[p] += 1
        assert ok
        assert len(union_pts) == 400
        lh = {}
        for v in loads:
            lh[str(v)] = lh.get(str(v), 0) + 1
        assert lh == {"1": 400}
        load_hist_all.append(tuple(lh.items()))
        m = 0
        for li in S:
            m |= 1 << li
        masks.append(m)
        sets.append(frozenset(S))
        valid += 1
    distinct = len(set(sets))
    # tracked common.sha256_lines(x) hashes ",".join(map(str, sorted(x))), and
    # exactcover.py passes the concatenation over sorted spreads: i.e. the
    # GLOBALLY sorted multiset of all 58,800 line occurrences.
    per_spread_flat = ",".join(str(l) for S in sorted(spreads, key=tuple) for l in S)
    per_spread_sha = hashlib.sha256(per_spread_flat.encode()).hexdigest()
    globally_sorted_flattened = ",".join(map(str, sorted(l for S in sorted(spreads, key=tuple) for l in S)))
    recompute_sha = hashlib.sha256(globally_sorted_flattened.encode()).hexdigest()
    out["per_spread_checks"] = {
        "n_records": n, "valid_spreads": valid, "all_50_distinct_indices": True,
        "all_pairwise_point_disjoint_and_cover_400_once": True,
        "load_histogram_set": sorted(set(load_hist_all)),
        "distinct_as_sets": distinct,
        "json_spreads_already_sorted": spreads == sorted(spreads),
        "recomputed_sha256_sorted_flattened": recompute_sha,
        "recomputed_sha256_concatenated_sorted_spreads": per_spread_sha,
        "hash_note": "tracked sha256_lines() sorts its flattened input globally; REPORT wording means that hash",
        "sha256_matches_recorded": recompute_sha == d.get("sha256_sorted_spreads"),
        "sha256_matches_report_be36": recompute_sha == "be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc",
    }

    # ---- all pairwise line-intersection sizes ----
    hist = {}
    disjoint = []
    per_spread_inter = [dict() for _ in range(n)]
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            x = (mi & masks[j]).bit_count()
            hist[str(x)] = hist.get(str(x), 0) + 1
            if x == 0:
                disjoint.append((i, j))
            per_spread_inter[i][x] = per_spread_inter[i].get(x, 0) + 1
            per_spread_inter[j][x] = per_spread_inter[j].get(x, 0) + 1
    pairs = n * (n - 1) // 2
    profiles = {tuple(sorted(d_.items())) for d_ in per_spread_inter}
    out["pairwise_checks"] = {
        "n_spreads": n, "pairs_checked": pairs, "expected_pairs": 690900,
        "intersection_size_histogram": hist,
        "reported_histogram": d.get("pairwise_intersection_size_histogram"),
        "histogram_matches_recorded": hist == d.get("pairwise_intersection_size_histogram"),
        "histogram_matches_report": hist == {"1": 176400, "8": 514500},
        "histogram_total_equals_pairs": sum(hist.values()) == pairs,
        "disjoint_pair_count_recomputed": len(disjoint),
        "disjoint_pairs_examples": disjoint[:10],
        "per_spread_partner_histograms": sorted([dict(t) for t in profiles], key=lambda z: sorted(z.items())),
        "all_spreads_have_300_at_1_and_875_at_8": all(d_ == {1: 300, 8: 875} for d_ in per_spread_inter),
        "max_intersection_size": max(int(k) for k in hist),
        "min_intersection_size": min(int(k) for k in hist),
    }

    # ---- local counts for every unordered skew line pair ----
    # 1. all geometric skew pairs from clean-room geometry
    all_skew = set()
    for u in range(NL):
        for v in range(u + 1, NL):
            if not (lines[u] & lines[v]):
                all_skew.add(u * NL + v)
    skew_per_line = [0] * NL
    for u in range(NL):
        for v in range(NL):
            if u != v and not (lines[u] & lines[v]):
                skew_per_line[u] += 1
    # 2. count containing spreads for each co-occurring pair
    counts = {}
    for S in spreads:
        S = sorted(S)
        for a in range(50):
            u = S[a]
            for b in range(a + 1, 50):
                key = u * NL + S[b]
                counts[key] = counts.get(key, 0) + 1
    assert all(key in all_skew for key in counts), "a non-skew pair co-occurs in a spread"
    count_hist = {}
    for v in counts.values():
        count_hist[str(v)] = count_hist.get(str(v), 0) + 1
    missing = all_skew - set(counts)
    line_freq = [0] * NL
    for S in spreads:
        for li in S:
            line_freq[li] += 1
    lf_hist = {}
    for v in line_freq:
        lf_hist[str(v)] = lf_hist.get(str(v), 0) + 1
    out["local_skew_pair_census"] = {
        "lines": NL,
        "geometric_skew_per_line_set": sorted(set(skew_per_line)),
        "unordered_skew_pairs": len(all_skew),
        "expected_unordered_skew_pairs_400_times_343_over_2": 400 * 343 // 2,
        "polynomial_spreads_times_1225": n * 1225,
        "total_pair_incidences_in_spreads": sum(counts.values()),
        "local_count_histogram_over_all_skew_pairs": count_hist,
        "all_skew_pairs_have_local_count_21": count_hist == {"21": 68600} and not missing,
        "skew_pairs_with_zero_spreads_missing_from_counts": len(missing),
        "min_local_count": min(counts.values()), "max_local_count": max(counts.values()),
        "sum_local_counts_equals_n_times_1225": sum(counts.values()) == n * 1225,
        "double_count_68600_times_21_over_1225": 68600 * 21 // 1225,
        "line_frequency_histogram": lf_hist,
        "each_line_in_147_spreads": lf_hist == {"147": 400},
    }
    # fixed pair list
    fixed = [i for i, S in enumerate(spreads) if 0 in S and 57 in S]
    out["fixed_pair_0_57"] = {
        "skew_in_clean_room_geometry": not (lines[0] & lines[57]),
        "tracked_indices_containing_both": fixed,
        "count": len(fixed),
    }
    # cross-check round29
    cliques = json.load(open(os.path.join(R29, "cliques_lines.json")))
    r29 = json.load(open(os.path.join(R29, "results.json")))
    ck_sets = [tuple(sorted(c["lines"])) for c in cliques]
    r29_tracked_indices = sorted(c["tracked_pack_index"] for c in cliques)
    r29_map_ok = all(tuple(sorted(spreads[c["tracked_pack_index"]])) == tuple(sorted(c["lines"]))
                     for c in cliques)
    out["round29_cross_check"] = {
        "cliques": len(cliques),
        "tracked_pack_indices_recorded": r29_tracked_indices,
        "recorded_is_0_to_20": r29_tracked_indices == list(range(21)),
        "each_recorded_index_lines_equal_tracked_spread": r29_map_ok,
        "clique_sets_equal_tracked_spreads_0_to_20": sorted(ck_sets) == sorted(tuple(sorted(spreads[i])) for i in range(21)),
        "all_cliques_contain_0_and_57": all(0 in c["lines"] and 57 in c["lines"] for c in cliques),
        "fixed_pair_indices_equal_cliques_tracked_indices": sorted(fixed) == r29_tracked_indices,
        "results_exact_cover_recorded": r29["exact_cover"],
        "results_double_count_recorded": r29["double_count_consistency"],
    }
    out["elapsed_seconds"] = round(time.time() - t0, 3)
    json.dump(out, open(os.path.join(SCR, "out_tracked_audit.json"), "w"), indent=1)
    # concise stdout summary
    print(json.dumps({k: v for k, v in out.items() if k not in ("pack_file",)}, indent=1))


if __name__ == "__main__":
    main()
