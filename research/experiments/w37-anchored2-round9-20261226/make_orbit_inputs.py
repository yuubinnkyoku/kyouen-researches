#!/usr/bin/env python3
"""Build binary inputs for orbit_scan.c from currently known anchored covers."""
from __future__ import annotations
import json
import sys
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def bits_to_words(mask_int):
    w = np.zeros(7, dtype=np.uint64)
    for li in range(400):
        if (mask_int >> li) & 1:
            w[li >> 6] |= np.uint64(1) << np.uint64(li & 63)
    return w


def main():
    geo = common.Geo()
    P = json.loads((HERE / "out/pseudo1428_masks.json").read_text())
    known = np.stack([bits_to_words(int(h, 16)) for h in P["mask_hex"]])
    assert known.shape == (1428, 7)
    known.tofile(HERE / "out/known1428.bin")
    B = json.loads((HERE / "out/blocked_covers.json").read_text())
    masks = sorted(set(B["mask_R"]) | set(B["mask_A"]))
    cand = np.zeros((len(masks), 100), dtype=np.uint16)
    meta = []
    for i, h in enumerate(masks):
        m = int(h, 16)
        lines = [li for li in range(400) if (m >> li) & 1]
        assert len(lines) == 100
        cand[i] = np.array(lines, dtype=np.uint16)
        pr = geo.profile(lines)
        meta.append(dict(idx=i, mask_hex=h, profile=pr["compact_str"], label=pr["profile_label"],
                         overlapY0=geo.overlap_y0(lines),
                         anchored_R=geo.anchor_ok(lines, "R"), anchored_A=geo.anchor_ok(lines, "A"),
                         load_profile=geo.verify(lines)["load_profile"]))
    cand.tofile(HERE / "out/candidates_anchored.bin")
    (HERE / "out/orbit_candidates_meta.json").write_text(json.dumps(dict(
        n=len(masks), candidates=meta,
        note="candidates = union of all unique anchored covers in blocked_covers.json (ours + root witnesses)"), indent=1) + "\n")
    from collections import Counter
    print("candidates", len(masks), "labels", dict(Counter(x["label"] for x in meta)),
          "anchored R", sum(x["anchored_R"] for x in meta), "A", sum(x["anchored_A"] for x in meta),
          "ov", dict(sorted(Counter(x["overlapY0"] for x in meta).items())), flush=True)


if __name__ == "__main__":
    main()
