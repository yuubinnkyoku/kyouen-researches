#!/usr/bin/env python3
"""Re-decode and characterize the 1428 B_pseudo-invariant covers logged in
tracked pseudo_full_240.log (first partial run), using the rebuilt m2 quotient."""
from __future__ import annotations
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Geo, Y0_PATH, parse_sol_file, sha_sorted  # noqa: E402

OLD = HERE.parents[1] / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log"


def main():
    t0 = time.time()
    g = Geo("B_pseudo", m=2)
    bits = parse_sol_file(OLD, len(g.variables))
    print("old solutions:", len(bits), "nvars", len(g.variables), flush=True)
    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    labels = Counter()
    profiles = Counter()
    overlaps = Counter()
    shas = {}
    bad = 0
    label_witness = {}
    for i, b in enumerate(bits):
        S = g.expand(b)
        v = g.verify(S)
        assert v["ok"], (i, v)
        p = g.profile(S)
        labels[p["profile_label"]] += 1
        profiles[tuple(sorted(p["compact"].items(), key=lambda kv: int(kv[0])))] += 1
        overlaps[len(set(S) & Y0)] += 1
        sha = sha_sorted(S)
        shas.setdefault(sha, []).append(i)
        label_witness.setdefault(p["profile_label"], i)
        if (i + 1) % 200 == 0:
            print("  processed", i + 1, "elapsed", round(time.time() - t0, 1), "labels", dict(labels), flush=True)
    res = dict(
        source=str(OLD.relative_to(HERE.parents[1])), n=len(bits), all_verified=True,
        distinct_shas=len(shas), duplicate_shas={k: v for k, v in shas.items() if len(v) > 1},
        profile_label_counts=dict(labels),
        profile_hist_counts={json.dumps({str(int(k)): v for k, v in p}, sort_keys=True): c
                             for p, c in profiles.items()},
        overlap_Y0_hist={str(k): v for k, v in sorted(overlaps.items())},
        label_witness=label_witness,
        elapsed_s=round(time.time() - t0, 3))
    out = HERE / "out" / "B_old1428_profiles.json"
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1), flush=True)


if __name__ == "__main__":
    main()
