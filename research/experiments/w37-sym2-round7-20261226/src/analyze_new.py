#!/usr/bin/env python3
"""Characterize B_pseudo-invariant covers in a solver .sol log, separating the
first-1428 masks of tracked pseudo_full_240.log from newly observed masks."""
from __future__ import annotations
import argparse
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
    ap = argparse.ArgumentParser()
    ap.add_argument("sol")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--max-profile", type=int, default=0, help="profile only first N new (0=all)")
    args = ap.parse_args()
    t0 = time.time()
    g = Geo("B_pseudo", m=2)
    nv = len(g.variables)
    old = set(parse_sol_file(OLD, nv))
    assert len(old) == 1428
    # tolerate a final partially flushed line while the producer is still running
    raw_lines = Path(args.sol).read_text(errors="replace").splitlines()
    bits = []
    partial = 0
    for line in raw_lines:
        if line.startswith("sol "):
            b = line.split(None, 1)[1].strip()
            if len(b) == nv and set(b) <= {"0", "1"}:
                bits.append(b)
            else:
                partial += 1
    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    old_seen = set()
    new_records = []
    label_counts = Counter()
    hist_counts = Counter()
    ov_new = Counter()
    ov_old = Counter()
    new_sets = {}
    for idx, b in enumerate(bits):
        if b in old:
            old_seen.add(b)
            S = g.expand(b)
            ov_old[len(set(S) & Y0)] += 1
            continue
        S = g.expand(b)
        v = g.verify(S)
        assert v["ok"], (idx, v)  # includes direct g-invariance
        ov = len(set(S) & Y0)
        ov_new[ov] += 1
        sha = sha_sorted(S)
        assert sha not in new_sets, ("duplicate new cover", idx, sha)
        new_sets[sha] = b
        rec = dict(index=idx, sha256=sha, overlap_Y0=ov, load_profile=v["load_profile"])
        if args.max_profile == 0 or len(new_records) < args.max_profile:
            p = g.profile(S)
            rec.update(profile_label=p["profile_label"], histogram=p["compact"],
                       adjacent_hist=p["adjacent_common_neighbor_hist"],
                       degree_hist=p["degree_histogram"])
            label_counts[p["profile_label"]] += 1
            hist_counts[tuple(sorted(p["compact"].items(), key=lambda kv: int(kv[0])))] += 1
            rec["solution"] = S
        new_records.append(rec)
        if len(new_records) % 200 == 0:
            print("  new processed", len(new_records), "idx", idx, "elapsed", round(time.time() - t0, 1), flush=True)
    out = dict(sol=args.sol, tag=args.tag, n_solutions_parsed=len(bits), partial_lines=partial,
               old_1428_seen=len(old_seen), old_1428_missing=sorted(old - old_seen),
               n_new_beyond_old1428=len(new_records),
               new_profile_label_counts=dict(label_counts),
               new_hist_counts={json.dumps({int(k): v for k, v in h}, sort_keys=True): c for h, c in hist_counts.items()},
               new_overlap_Y0_hist={str(k): v for k, v in sorted(ov_new.items())},
               old_seen_overlap_Y0_hist={str(k): v for k, v in sorted(ov_old.items())},
               elapsed_s=round(time.time() - t0, 3))
    if args.max_profile == 0 or args.max_profile >= len(new_records):
        out["new_records"] = new_records
    else:
        out["new_records_truncated"] = new_records[:args.max_profile]
    (HERE / "out" / ("analyze_%s.json" % args.tag)).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k not in ("new_records", "new_records_truncated", "old_1428_missing")}, indent=1))
    if len(new_records) <= 20 and args.max_profile:
        print(json.dumps(out.get("new_records_truncated", []), indent=1))


if __name__ == "__main__":
    main()
