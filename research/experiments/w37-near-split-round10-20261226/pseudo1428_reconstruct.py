#!/usr/bin/env python3
"""Reconstruct the 1428 B_pseudo-invariant line-side 2-cover masks from the
tracked pseudo_full_240.log and save a compact json for fast orbit scans."""
from __future__ import annotations
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\scratch\neardefect-round10")
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205")); sys.path.insert(0, str(ROOT / "research/experiments/w37-anchored2-round9-20261226"))
import common  # noqa: E402
common.ROOT = ROOT
common.Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
common.HINT_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
common.LEAD_DIR = ROOT / "scratch/lead-anchored2"
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402

PSEUDO = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
OLD = ROOT / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log"


def main():
    t0 = time.time()
    geo = common.Geo()
    text = OLD.read_text(errors="replace")
    bits = [line.split(None, 1)[1].strip() for line in text.splitlines() if line.strip().startswith("sol ")]
    mod, info, (pts, lines, variables, side) = Q.model_for("B_pseudo", PSEUDO, q=7, m=2, verbose=False, side="lines")
    assert side == "lines" and info["order"] == 4
    print("model lines", len(lines), "variables", len(variables), "solutions", len(bits), flush=True)
    # Compare quotient line ordering to our wplane ordering (as sets).
    qsets = [tuple(sorted(L)) for L in lines]
    wsets = geo.lines
    same_order = qsets == wsets
    same_sets = set(qsets) == set(wsets)
    print("ordering identical:", same_order, "same set:", same_sets, flush=True)
    # expansion in quotient's own ordering, then map to wplane line index by point set.
    windex = {s: i for i, s in enumerate(wsets)}
    lmap = [windex[tuple(sorted(L))] for L in lines]
    masks = []
    prof_labels = Counter()
    ov_hist = Counter()
    all_ok = True
    for idx, b in enumerate(bits):
        assert len(b) == len(variables)
        chosen = [k for k, c in enumerate(b) if c == "1"]
        S = sorted(lmap[li] for k in chosen for li in variables[k])
        v = geo.verify(S)
        if not v["ok"]:
            all_ok = False
            print("BAD", idx, v)
            continue
        masks.append(sum(1 << li for li in S))
        pr = geo.profile(S)
        prof_labels[pr["profile_label"]] += 1
        ov_hist[geo.overlap_y0(S)] += 1
        if idx == 0:
            print("first mask hex", geo.mask_hex(S), "profile", pr["compact"], "ov", geo.overlap_y0(S), flush=True)
    uniq = set(masks)
    print("n", len(masks), "unique", len(uniq), "all_ok", all_ok, "labels", dict(prof_labels),
          "ov", dict(sorted(ov_hist.items())), "elapsed", round(time.time() - t0, 1), flush=True)
    out = HERE / "pseudo1428_masks.json"
    out.write_text(json.dumps(dict(
        source=str(OLD.relative_to(ROOT)),
        n=len(masks), unique=len(uniq), all_verified=all_ok,
        ordering_identical=same_order, profile_label_counts=dict(prof_labels),
        overlapY0_hist={str(k): v for k, v in sorted(ov_hist.items())},
        mask_hex=sorted(format(m, "0100x") for m in masks),
    ), indent=1) + "\n")
    print("wrote", out, flush=True)


if __name__ == "__main__":
    main()



