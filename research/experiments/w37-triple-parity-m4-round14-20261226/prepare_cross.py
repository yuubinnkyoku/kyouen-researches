"""Reconstruct the full explicit m4 catalog (40992 distinct masks), validate
every mask is an exact m4 cover, and write per-point 8-bit incidence patterns
for the asymmetric x non-asymmetric cross scan."""
from __future__ import annotations

import gzip
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from solve_cpsat import geometry  # noqa: E402

RES = HERE / "results"
FILES = {
    "known27480": "research/experiments/w37-newtrades-round10-20261226/known27480_masks.txt.gz",
    "r9new1670": "research/experiments/w37-newtrades-round10-20261226/new1670_masks.txt.gz",
    "gen2new11524": "research/experiments/w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz",
    "r11new236": "research/experiments/w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz",
    "outside174": "research/experiments/w37-newtrades-round10-20261226/outside174_masks.txt.gz",
}


def load_set(rel):
    with gzip.open(ROOT / rel, "rt", encoding="utf-8") as f:
        return [l.strip().lower().removeprefix("0x") for l in f if l.strip()]


def main():
    t0 = time.time()
    lines, pt_lines = geometry()
    sets = {k: load_set(v) for k, v in FILES.items()}
    r10only = sorted(set(sets["outside174"]) - set(sets["gen2new11524"]) - set(sets["r11new236"]))
    assert len(r10only) == 82
    groups = {
        "known27480": sets["known27480"],
        "r9new1670": sets["r9new1670"],
        "gen2new11524": sets["gen2new11524"],
        "r11new236": sets["r11new236"],
        "r10only82": r10only,
    }
    all_hex = []
    for g, hs in groups.items():
        assert len(set(hs)) == len(hs)
        all_hex += hs
    assert len(set(all_hex)) == 40992, len(set(all_hex))
    all_ints = [int(h, 16) for h in all_hex]
    assert len(set(all_ints)) == 40992
    # asymmetric1962 in the exact order used by unique_1962_masks.txt / eligible_pairs indices
    asym_rows = [l.rstrip("\n").split("\t") for l in open(RES / "unique_1962_masks.txt", encoding="utf-8")]
    asym_hex = [r[2] for r in asym_rows]
    asym_ints = [int(h, 16) for h in asym_hex]
    assert len(set(asym_ints)) == 1962
    allset = set(all_ints)
    assert set(asym_ints) <= allset
    other_ints = sorted(allset - set(asym_ints))
    assert len(other_ints) == 40992 - 1962 == 39030
    N = len(asym_ints) + len(other_ints)

    def fmt(x):
        return format(x, "x")

    asym_hex_norm = [fmt(x) for x in asym_ints]
    other_hex = [fmt(x) for x in other_ints]
    ints = asym_ints + other_ints
    sel = np.zeros((N, 400), dtype=np.uint8)
    for i, mv in enumerate(ints):
        for l in range(400):
            if (mv >> l) & 1:
                sel[i, l] = 1
    assert np.all(sel.sum(axis=1) == 200)
    m = np.zeros((N, 400), dtype=np.uint8)
    for p in range(400):
        v = np.zeros(N, dtype=np.uint8)
        for k, l in enumerate(pt_lines[p]):
            v |= sel[:, l] << k
        m[:, p] = v
    POP = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint8)
    assert np.all(POP[m] == 4)
    m.tofile(RES / "cross_patterns_u8.bin")
    with open(RES / "cross_metadata.json", "w", encoding="utf-8") as f:
        json.dump({
            "N": N,
            "n_asym": len(asym_hex_norm),
            "n_other": len(other_hex),
            "groups": {g: len(hs) for g, hs in groups.items()},
            "asym_hex": asym_hex_norm,
            "other_hex": other_hex,
            "catalog_union_distinct": len(allset),
            "validation": "all 40992 masks: bit_count=200 and per-point load popcount=4 under wplane incidence",
            "other_order": "sorted ascending integer mask value; asym order = unique_1962_masks.txt order",
        }, f)
    print("prepared N", N, "asym", len(asym_hex_norm), "other", len(other_hex), "elapsed", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
