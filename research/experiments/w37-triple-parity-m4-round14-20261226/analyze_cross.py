"""Summarize cross (asymmetric x all-other-explicit) screen + solver outcomes."""
from __future__ import annotations

import collections
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RES = HERE / "results"


def load_set(rel):
    with gzip.open(ROOT / rel, "rt", encoding="utf-8") as f:
        return [l.strip().lower().removeprefix("0x") for l in f if l.strip()]


FILES = {
    "known27480": "research/experiments/w37-newtrades-round10-20261226/known27480_masks.txt.gz",
    "r9new1670": "research/experiments/w37-newtrades-round10-20261226/new1670_masks.txt.gz",
    "gen2new11524": "research/experiments/w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz",
    "r11new236": "research/experiments/w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz",
    "outside174": "research/experiments/w37-newtrades-round10-20261226/outside174_masks.txt.gz",
}


def main():
    meta = json.load(open(RES / "cross_metadata.json"))
    sets = {k: load_set(v) for k, v in FILES.items()}
    r10only = sorted(set(sets["outside174"]) - set(sets["gen2new11524"]) - set(sets["r11new236"]))
    groups = {
        "known27480": sets["known27480"],
        "r9new1670": sets["r9new1670"],
        "gen2new11524": sets["gen2new11524"],
        "r11new236": sets["r11new236"],
        "r10only82": r10only,
    }
    mask_group = {}
    for g, hs in groups.items():
        for h in hs:
            mask_group[format(int(h, 16), "x")] = g
    cs = json.load(open(RES / "cross_screen_summary.json"))
    recs = [json.loads(l) for l in open(RES / "cross_cpsat.jsonl", encoding="utf-8") if l.strip()]
    assert len(recs) == cs["eligible"] == 460
    # asym source labels from unique_1962_masks.txt
    src = {}
    for line in open(RES / "unique_1962_masks.txt", encoding="utf-8"):
        i, s, h = line.rstrip("\n").split("\t")
        src[int(i)] = s
    pattern_counts = collections.Counter()
    b_groups = collections.Counter()
    a_sources = collections.Counter()
    a_set, b_set = set(), set()
    statuses = collections.Counter()
    lp = collections.Counter()
    for rec in recs:
        r = rec["r_p"]
        c = collections.Counter(r)
        pattern_counts[(c[1], c[2], c[3])] += 1
        bg = mask_group.get(format(int(rec["B_hex"], 16), "x"), "UNMAPPED")
        b_groups[bg] += 1
        a_sources[src[rec["i"]]] += 1
        a_set.add(rec["i"])
        b_set.add(rec["o"])
        statuses[rec["status"]] += 1
        lp[rec["highs_lp_status"]] += 1
    # crosscheck every stored r vector equals recomputation from masks? metadata + r file trusted after C; recheck count lengths and values
    for rec in recs:
        r = rec["r_p"]
        assert len(r) == 400 and set(r) <= {1, 2, 3}
        assert format(int(rec["A_hex"], 16), "x") == meta["asym_hex"][rec["i"]]
        assert rec["B_hex"] == meta["other_hex"][rec["o"]]
    out = {
        "screen": cs,
        "cpsat_status_counts": dict(statuses),
        "highs_lp_status_counts": {str(k): v for k, v in lp.items()},
        "cpsat_max_elapsed_s": max(r["elapsed_s"] for r in recs),
        "distinct_asymmetric_A_involved": len(a_set),
        "distinct_other_B_involved": len(b_set),
        "A_sources_breakdown_pairs": dict(a_sources),
        "B_group_breakdown_pairs": dict(b_groups),
        "r_count_patterns_(n1,n2,n3)_pairs": {str(k): v for k, v in sorted(pattern_counts.items(), key=lambda kv: -kv[1])},
        "positives": sum(v for k, v in statuses.items() if k in ("OPTIMAL", "FEASIBLE")),
        "B_is_all_other_explicit": sum(v for k, v in b_groups.items() if k != "UNMAPPED") == len(recs),
    }
    json.dump(out, open(RES / "cross_analysis.json", "w", encoding="utf-8"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
