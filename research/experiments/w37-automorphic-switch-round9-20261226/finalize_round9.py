"""Emit compact canonical new-cover witness list (gzip JSONL) from final sweep outputs."""
from __future__ import annotations
import gzip, hashlib, json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = (1 << 400) - 1


def main():
    summary = json.load(open(HERE / "summary_final.json"))
    profile = json.load(open(HERE / "profile_new_final.json"))
    canon_events = {int(c["Cnew_hex"], 16): c for c in summary["canonical_new"]}
    prof = {int(p["Cnew_hex"], 16): p for p in profile["profiles"]}
    labels = json.load(open(HERE / "catalog_labels.json"))
    import numpy as np
    arr = np.load(HERE / "catalog27426_masks.npy")
    cover_hex_to_labels = {}
    for row, lab in zip(arr, labels):
        m = 0
        for w in range(7):
            m |= int(row[w]) << (64 * w)
        cover_hex_to_labels[hex(m)] = lab
    assert len(canon_events) == 1670 and len(prof) == 1670

    def skey(p):
        return tuple(sorted((int(k), v) for k, v in p["skew_hist"].items()))

    sig_to_class = {skey(c): c["class_id"] for c in profile["classes"]}
    seen = set()
    records = []
    for m in sorted(prof):
        if m in seen:
            continue
        c = FULL ^ m
        assert c in prof and c != m, hex(m)
        seen.add(m); seen.add(c)
        canon = min(m, c)
        other = max(m, c)
        ev = canon_events[canon] if canon in canon_events else canon_events[other]
        # witness event produces whichever member it lists (could be 'other')
        cb = int(ev["Cnew_hex"], 16)
        assert cb in (canon, other)
        pr = prof[cb]
        lines = [i for i in range(400) if (cb >> i) & 1]
        cp = prof[FULL ^ cb]
        rec = {
            "pair_id": len(records),
            "canonical_hex": hex(cb),
            "complement_hex": hex(FULL ^ cb),
            "canonical_selection": "min(mask, complement) numeric; witness member is canonical_hex",
            "canonical_is_min_numeric": cb == min(cb, FULL ^ cb),
            "sha256_400bit": "sha256:" + hashlib.sha256(cb.to_bytes(50, "little")).hexdigest(),
            "lines": lines,
            "point_load_hist": {"4": 400},
            "line_graph": {
                "vertices": 200, "edges": 2400, "degree": 24, "triangles": 1600,
                "adjacent_common_neighbors_hist": pr["adj_hist"],
                "skew_common_neighbors_hist": pr["skew_hist"],
                "skew_profile_class_id": sig_to_class[skey(pr)],
            },
            "overlap_Y0": pr["overlap_Y0"],
            "complement_overlap_Y0": cp["overlap_Y0"],
            "hist_profile_class_id": sig_to_class[skey(pr)],
            "in_maximal_tracked_catalog_27480": False,
            "witness_event": {
                "trade": ev["trade"],
                "orient": ev["orient"],
                "source_catalog_cover_hex": ev["catalog_cover_hex"],
                "source_groups": cover_hex_to_labels.get(ev["catalog_cover_hex"]),
                "g": ev["g"],
            },
        }
        records.append(rec)
    assert len(seen) == 1670 and len(records) == 835
    with gzip.open(HERE / "new_covers_canonical835.jsonl.gz", "wt", encoding="utf-8", compresslevel=9) as f:
        for r in records:
            f.write(json.dumps(r, separators=(",", ":")) + "\n")
    # all masks, one hex per line (canonical first then complement, 1670 lines)
    out_masks = []
    for r in records:
        out_masks += [r["canonical_hex"], r["complement_hex"]]
    with gzip.open(HERE / "new_covers_all1670_masks.txt.gz", "wt", encoding="ascii") as f:
        f.write("\n".join(out_masks) + "\n")
    manifest = dict(events=1714, distinct_new_masks=1670, complement_pairs=835,
                    hist_profiles=76, overlapY0_range=[min(p["overlap_Y0"] for p in profile["profiles"]),
                                                       max(p["overlap_Y0"] for p in profile["profiles"])],
                    profile_class_counts={str(c["class_id"]): c["count"] for c in profile["classes"]},
                    canonical_file="new_covers_canonical835.jsonl.gz",
                    all_masks_file="new_covers_all1670_masks.txt.gz")
    (HERE / "final_manifest.json").write_text(json.dumps(manifest, indent=1))
    print(json.dumps({k: v for k, v in manifest.items() if k != "profile_class_counts"}, indent=1))
    print("class counts:", manifest["profile_class_counts"])


if __name__ == "__main__":
    main()
