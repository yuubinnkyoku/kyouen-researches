"""Self-test the 2-cover profile implementation used for any XOR candidate.

Applies profile_2cover() to every one of the 1428 reconstructed known pseudo-
involution covers and checks the aggregate label counts against the independent
common.py profile counts stored by reconstruct_known1428.py. Also checks the
profile invariants of a 100-line 2-cover (degree 8, 400 adjacent pairs with
adjacent common-neighbour histogram {0:400}, 4550 skew pairs).
Writes output/profile_selftest.json only.
"""
from __future__ import annotations
import json, time
from collections import Counter
from pathlib import Path
import verify_candidates as V

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def main():
    t0 = time.time()
    V.load_geometry()
    kj = json.load(open(OUT / "known1428_masks.json"))
    masks = [int(x, 16) for x in kj["mask_hex"]]
    labels = Counter()
    compact_counts = Counter()
    for m in masks:
        pr = V.profile_2cover(m)
        labels[pr["profile_label_vs_known3"]] += 1
        assert pr["degree_histogram"] == {"8": 100}, pr["degree_histogram"]
        assert pr["adjacent_common_neighbor_hist"] == {"0": 400}, pr["adjacent_common_neighbor_hist"]
        assert pr["adjacent_pair_count"] == 400 and pr["nonadjacent_pair_count"] == 4550
        compact_counts[(pr["profile_label_vs_known3"], json.dumps(pr["compact"], sort_keys=True))] += 1
    expected = kj["profile_label_counts"]
    out = {
        "known1428_n": len(masks),
        "our_label_counts": dict(sorted(labels.items())),
        "independent_common_py_label_counts": expected,
        "labels_match_independent_reconstruction": dict(sorted(labels.items())) == expected,
        "profile_compact_counts": {f"{k[0]} {k[1]}": v for k, v in sorted(compact_counts.items())},
        "known_profiles": {k: {str(a): b for a, b in v.items()} for k, v in V.KNOWN_PROFILES.items()},
        "invariants": "all 1428: degree histogram {'8':100}; adjacent pairs 400 with common-neighbour histogram {'0':400}; skew pairs 4550",
        "elapsed_s": round(time.time() - t0, 2),
    }
    json.dump(out, open(OUT / "profile_selftest.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
    assert out["labels_match_independent_reconstruction"]


if __name__ == "__main__":
    main()
