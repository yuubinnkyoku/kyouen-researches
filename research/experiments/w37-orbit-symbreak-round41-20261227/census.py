"""Load and independently validate the round41 complete known-six anchored census."""
import collections, hashlib, json, os
import numpy as np
from common import *

CENSUS_PATH = os.path.join(ROOT, "scratch/known-anchor-gen-round41/generated_orbits.tsv")
RAW_PATH = os.path.join(ROOT, "scratch/known-anchor-gen-round41/generated_raw_masks.tsv")

def load_census(verbose=False):
    rows = []
    with open(CENSUS_PATH) as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            idx, label, weight, stab, thits, hexmask = parts
            rows.append({"idx": int(idx), "label": label, "weight": int(weight), "stab": int(stab),
                         "thits": int(thits), "hex": hexmask})
    assert len(rows) == 286, len(rows)
    assert [r["idx"] for r in rows] == list(range(286))
    assert sum(r["weight"] for r in rows) == 37296
    assert all(r["weight"] * r["stab"] == H_ORDER for r in rows)
    cnt_weight = collections.Counter(r["weight"] for r in rows)
    assert dict(cnt_weight) == {144: 238, 72: 36, 36: 12}, cnt_weight
    assert collections.Counter(r["stab"] for r in rows) == {1: 238, 2: 36, 4: 12}
    orbits = {}       # key (lex-min natural) -> dict
    raw_masks = set()
    raw_by_orbit = {}
    for r in rows:
        mask = int(r["hex"], 16)
        sel = mask_to_sel0(mask)
        assert len(sel) == 96, ("rep var count", r["idx"], len(sel))
        full = validate_sel(sel)
        assert full == mask, ("rep hex is not full 100-line mask", r["idx"])
        members = orbit_of_sel0(sel)
        assert len(members) == r["weight"], ("orbit size mismatch", r["idx"], len(members), r["weight"])
        masks = [validate_sel(list(m)) for m in members]
        assert len(set(masks)) == len(masks) == r["weight"]
        key = max(members)  # lex-min indicator under natural candidate order
        assert key not in orbits, "duplicate H-orbit in census"
        orbits[key] = {"idx": r["idx"], "label": r["label"], "weight": r["weight"], "stab": r["stab"],
                       "members": members, "masks": masks, "rep_hex": r["hex"], "canonical": key,
                       "thits": r["thits"]}
        for m, mk in zip(members, masks):
            assert mk not in raw_masks, "raw mask repeated across orbits"
            raw_masks.add(mk)
        raw_by_orbit[key] = set(masks)
    assert len(orbits) == 286
    assert len(raw_masks) == 37296 == sum(len(v["masks"]) for v in orbits.values())
    # Cross-check generated_raw_masks.tsv exactly equals union of computed H-orbits
    raw_file_masks = set()
    if os.path.exists(RAW_PATH):
        with open(RAW_PATH) as f:
            for line in f:
                if not line.strip() or line.startswith("#"):
                    continue
                parts = line.rstrip("\n").split("\t")
                # expect idx and mask somewhere; take a 100-hex-char field
                hexes = [p for p in parts if len(p) == 100 and all(c in "0123456789abcdef" for c in p)]
                assert len(hexes) == 1, ("raw line format", line[:100])
                raw_file_masks.add(int(hexes[0], 16))
        assert raw_file_masks == raw_masks, ("raw masks file mismatch", len(raw_file_masks), len(raw_masks))
    # Existing 91 orbits must be subset
    known91, labels, _ = known_orbits()
    missing = 0
    for key, v in known91.items():
        ck = max(v["members"])
        if ck not in orbits:
            missing += 1
        else:
            assert set(v["masks"]).issubset(raw_masks)
    assert missing == 0, ("known91 not subset of census", missing)
    if verbose:
        print("census loaded: 286 orbits, raw", len(raw_masks), "known91 subset OK")
    return orbits, rows

if __name__ == "__main__":
    orbs, rows = load_census(verbose=True)
    print("labels", collections.Counter(v["label"] for v in orbs.values()))
    print("weights", collections.Counter(v["weight"] for v in orbs.values()))
    for key, v in list(orbs.items())[:3]:
        print(v["idx"], v["label"], v["weight"], v["rep_hex"][:24], "canonical_members_lexmax=", key)
