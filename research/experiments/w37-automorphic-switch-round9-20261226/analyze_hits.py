"""Summarize raw VALID_SWITCH events from one or more sweep hit files."""
from __future__ import annotations
import argparse, json, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_hits(tag):
    p = HERE / f"hits_{tag}.json"
    if not p.exists():
        return []
    for attempt in range(20):
        try:
            return json.loads(p.read_text())
        except json.JSONDecodeError:
            import time
            time.sleep(0.2)
    raise RuntimeError("cannot read hits " + tag)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tags", nargs="+", default=["bench100k"])
    ap.add_argument("--out", default="summary_hits.json")
    args = ap.parse_args()
    hits = []
    for tag in args.tags:
        h = load_hits(tag)
        print(tag, len(h), "events")
        hits += h
    # Current maximal tracked catalog (27480 masks) and source labels.
    import numpy as np
    arr = np.load(HERE / "catalog27426_masks.npy")
    labels = json.load(open(HERE / "catalog_labels.json"))
    cat_by_hex = {}
    for row, lab in zip(arr, labels):
        m = 0
        for w in range(7):
            m |= int(row[w]) << (64 * w)
        cat_by_hex[hex(m)] = lab
    print("catalog masks currently loaded:", len(cat_by_hex))
    events = len(hits)
    valid = [h for h in hits if h["new_load4_all"] and h["Cnew_count"] == 200]
    bad_side = [h for h in valid if not (h["image_sides_trade_equal"] and h["add_side_partial_spread"] and h["remove_side_partial_spread"])]
    in_cat = [h for h in valid if h["Cnew_hex"] in cat_by_hex]
    new = [h for h in valid if h["Cnew_hex"] not in cat_by_hex]
    print("events", events, "valid load4", len(valid), "bad image side flags", len(bad_side), "in catalog", len(in_cat), "NEW (not in maximal tracked catalog)", len(new))
    # (Reclassified against current catalog, independent of flags stored at event time.)
    src = Counter()
    for h in new:
        lab = cat_by_hex.get(h["catalog_cover_hex"])
        for group in (lab if lab else ["UNMATCHED"]):
            src[group] += 1
    # each catalog cover can have multiple group labels (overlap only p5/B with tracked invariant)
    src_primary = Counter()
    for h in new:
        lab = cat_by_hex.get(h["catalog_cover_hex"], ["UNMATCHED"])
        primary = next((g for g in lab if g in ("known48", "p5_closed", "p3_00_closed", "p3_01_closed", "B_closed", "C_closed", "zero", "tracked_invariant_closed")), "UNMATCHED")
        src_primary[primary] += 1
    print("new events by switched-cover primary source:", dict(src_primary))
    by_mask = defaultdict(list)
    for i, h in enumerate(new):
        by_mask[int(h["Cnew_hex"], 16)].append((i, h))
    print("distinct new masks among events:", len(by_mask))
    # complement pairing among new masks
    full = (1 << 400) - 1
    n = len(by_mask)
    comp_in = sum(1 for m in by_mask if (full ^ m) in by_mask)
    print("new masks whose complement is also among new masks:", comp_in)
    # break down events by trade/orientation
    for k in ("trade", "orient"):
        c = Counter((h[k], h["Cnew_hex"] in {hex(m) for m in by_mask}) for h in new)
        print(k, dict(c))
    # valid events by catalog source id ranges / ids
    ids = Counter(h["catalog_cover_id"] for h in new)
    print("distinct catalog covers switched:", len(ids))
    print("events per source catalog id top20:", ids.most_common(20))
    # multiplicity of new masks (events producing same new mask)
    mult = Counter(len(v) for v in by_mask.values())
    print("new-mask event multiplicity histogram:", dict(sorted(mult.items())))
    # For each new mask choose canonical first event
    canon = []
    for m, lst in sorted(by_mask.items(), key=lambda kv: kv[1][0][0]):
        i, h = lst[0]
        lab = cat_by_hex.get(h["catalog_cover_hex"], ["UNMATCHED"])
        canon.append({k: h[k] for k in ("g", "trade", "orient", "catalog_cover_id", "catalog_cover_hex", "Cnew_hex", "new_load4_all", "image_sides_trade_equal", "add_side_partial_spread", "remove_side_partial_spread")})
        canon[-1]["multiplicity"] = len(lst)
        canon[-1]["catalog_source_groups"] = lab
    out = dict(events=events, valid=len(valid), in_catalog=len(in_cat), new_events=len(new),
               bad_image_side_flags=len(bad_side), catalog_size=len(cat_by_hex),
               new_events_by_switched_cover_primary_source=dict(src_primary),
               distinct_new_masks=len(by_mask), complements_among_new=comp_in,
               switched_catalog_cover_ids=[ids.most_common()],
               distinct_switched_catalog_covers=len(ids),
               new_masks=[dict(Cnew_hex=hex(m), multiplicity=len(v)) for m, v in sorted(by_mask.items(), key=lambda kv: kv[1][0][0])],
               canonical_new=canon)
    # do not serialize huge switched ids list key as tuple pairs for compactness
    out["switched_catalog_cover_ids"] = ids.most_common()
    (HERE / args.out).write_text(json.dumps(out, indent=1))
    print("wrote", args.out)


if __name__ == "__main__":
    main()
