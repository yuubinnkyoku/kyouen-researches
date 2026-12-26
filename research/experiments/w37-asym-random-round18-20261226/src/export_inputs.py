#!/usr/bin/env python3
"""Export read-only geometry/mask inputs for round18 random multistart.

Outputs under scratch/asym-random-round18/data:
  geom.txt               400 lines x 8 point indices, tracked wplane ordering
  known10080_hex.txt     10080 B_pseudo-fixed covers (round17 normalizer closure)
  known1428_hex.txt      old tracked 1428 subset (pseudo1428_masks.json)
  y0_hex.txt             tracked Y0 2-cover mask
  mask_meta.json         checksums / validation tallies
Nothing tracked is modified.
"""
from __future__ import annotations
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = HERE.parent
DATA = BASE / "data"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))


def main():
    t0 = time.time()
    import wplane
    geo = wplane.build(7)
    pts, raw = geo["pts"], geo["iso_lines"]
    lines = [tuple(sorted(int(p) for p in L)) for L in raw]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    assert len(set(lines)) == 400 and len(pts) == 400
    ptdeg = Counter(p for L in lines for p in L)
    assert all(ptdeg[p] == 8 for p in range(400))
    (DATA / "geom.txt").write_text("".join(" ".join(map(str, L)) + "\n" for L in lines))
    print("geom written; build t=%.1f" % (time.time() - t0), flush=True)

    # old tracked 1428 masks
    oldj = json.loads((ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pseudo1428_masks.json").read_text())
    old = sorted(set(oldj["mask_hex"]))
    assert len(old) == 1428
    (DATA / "known1428_hex.txt").write_text("".join(h + "\n" for h in old))

    # round17 closed B-fixed family 10080 (old1428 contained)
    cj = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    known = sorted(set(cj["mask_hex"]))
    assert len(known) == 10080 and set(old) <= set(known)
    (DATA / "known10080_hex.txt").write_text("".join(h + "\n" for h in known))
    print("masks loaded old1428 subset10080; t=%.1f" % (time.time() - t0), flush=True)

    # Y0 mask from tracked dual_q7_m2.json
    y0lines = json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"]
    assert len(set(y0lines)) == 100 and all(0 <= l < 400 for l in y0lines)
    y0mask = sum(1 << int(l) for l in y0lines)
    y0hex = format(y0mask, "0100x")
    (DATA / "y0_hex.txt").write_text(y0hex + "\n")

    # validate every known mask under wplane line ordering: 100 distinct lines, all loads 2
    bad = 0
    minov = 100
    maxov = -1
    for h in known:
        m = int(h, 16)
        if m.bit_count() != 100:
            bad += 1
            continue
        loads = [0] * 400
        x = m
        ok = True
        while x:
            lsb = x & -x
            l = lsb.bit_length() - 1
            x ^= lsb
            for p in lines[l]:
                loads[p] += 1
        if any(v != 2 for v in loads):
            bad += 1
        ov = (m & y0mask).bit_count()
        minov = min(minov, ov)
        maxov = max(maxov, ov)
    assert bad == 0, bad
    print("all 10080 known masks valid 2covers under geom ordering; Y0 overlap range", minov, maxov, flush=True)
    meta = dict(
        geom_sha256=hashlib.sha256((DATA / "geom.txt").read_bytes()).hexdigest(),
        known10080_sha256=hashlib.sha256((DATA / "known10080_hex.txt").read_bytes()).hexdigest(),
        known1428_sha256=hashlib.sha256((DATA / "known1428_hex.txt").read_bytes()).hexdigest(),
        y0_hex=y0hex, n_geom_lines=400, n_known10080=10080, n_known1428=1428,
        old1428_subset_10080=True, all_known_valid_under_geom=True, bad=bad,
        y0_overlap_known10080_min=minov, y0_overlap_known10080_max=maxov,
        mask_convention="format(int, '0100x'): bit l = line l; wplane line ordering",
        elapsed_s=round(time.time() - t0, 2),
    )
    (DATA / "mask_meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta, indent=1), flush=True)


if __name__ == "__main__":
    main()
