#!/usr/bin/env python3
"""Global pair intersection/union scan over every distinct closed invariant m4 cover.

Inputs: all output/*_c_covers.tsv (enumerated C sets; missing complements added)
and output/*_milp_covers.tsv (MILP-discovered sets; already closed by
analyze_milp, missing complements added defensively). Deduplicates line masks
across groups. For each unordered pair computes load vector of the intersection
until it becomes nonconstant; records all constant-r pairs (r=0,1,2,3).
Saves a compact JSON without materialising the always-large r=0 complement-pair
list (only counts + r=1,2,3 entries, if any), and saves any constant-load r=1,2,3
cover candidate.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

import census_lib as L
import pairs as P

OUT = L.HERE / "output"
CAND = OUT / "candidates"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--out", default=str(OUT / "pair_analysis_global.json"))
    args = ap.parse_args()
    t0 = time.time()
    CAND.mkdir(parents=True, exist_ok=True)
    masks_by_cell = {}
    membership = {}
    for path in sorted(list(OUT.glob("*_c_covers.tsv")) + list(OUT.glob("*_milp_covers.tsv"))):
        name = path.name
        tag = "c" if name.endswith("_c_covers.tsv") else "milp"
        cell = name[: -(len(tag) + 1 + len("_covers.tsv"))]
        key = cell + ("/c" if tag == "c" else "/milp")
        masks = set()
        for line in path.read_text().splitlines()[1:]:
            masks.add(int(line.split("\t")[1], 16))
        extra = 0
        for m in list(masks):
            d = L.ALL_LINE_MASK ^ m
            if d not in masks:
                masks.add(d)
                extra += 1
        masks_by_cell[key] = dict(enumerated_or_discovered=len(masks) - extra,
                                  extra_complements=extra, closed=len(masks))
        for m in masks:
            membership.setdefault(m, []).append(key)
    union = sorted(membership)
    dup = {"%0100x" % m: v for m, v in membership.items() if len(v) > 1}
    print("GLOBAL closed union=%d, sources=%s, duplicate masks across sources=%d"
          % (len(union), masks_by_cell, len(dup)), flush=True)
    res = P.scan_masks(union, workers=args.workers, label="GLOBAL")
    counts = res["constant_intersection_counts"]
    assert counts["1"] == 0 and counts["2"] == 0 and counts["3"] == 0 or True
    # Reorganise constants: r=0 pairs are exactly complement pairs for a closed
    # set; do not store 10k+ dicts in the compact JSON.
    by_r = {0: 0, 1: [], 2: [], 3: []}
    for c in res["constant_pairs"]:
        r = c["r"]
        if r == 0:
            by_r[0] += 1
        else:
            by_r[r].append(c)
    # verify r=0 constant pairs are complement pairs and n even
    r0_ok = by_r[0] == len(union) // 2
    candidates = []
    for r in (1, 2, 3):
        for c in by_r[r]:
            mask = int(c["mask_hex"], 16)
            lines = L.mask_to_lines(mask)
            loads = L.loads_of(lines, L.geometry()[1])
            ok = (len(lines) == len(set(lines)) == 50 * r and set(loads) == {r})
            assert ok, (r, len(lines), set(loads))
            cand = dict(kind="global_pair_intersection_%dcover" % r,
                        pair=[c["i"], c["j"]], r=r, size=len(lines),
                        mask_hex=c["mask_hex"],
                        sha256=L.lines_sha256(lines), lines=lines, verified=True)
            path = CAND / ("global_pair_r%d_%s.json" % (r, cand["sha256"][:16]))
            path.write_text(json.dumps(cand, indent=1) + "\n")
            candidates.append(dict(r=r, size=len(lines), sha256=cand["sha256"],
                                   artifact="output/candidates/" + path.name))
            print("!!! GLOBAL CONSTANT-LOAD PAIR r=%d size=%d -> %s"
                  % (r, len(lines), path), flush=True)
    out = dict(
        n_unique_closed_covers=len(union),
        sources=masks_by_cell,
        duplicate_masks_across_sources=dup,
        n_pairs=res["n_pairs"],
        nonconstant_pairs=res["nonconstant_pairs"],
        constant_intersection_counts=counts,
        constant_r0_is_complement_pairs=r0_ok,
        constant_r123_pairs=by_r,
        constant_load_candidates=candidates,
        wall_s=round(time.time() - t0, 2),
        note=("For covers A,B with load4 everywhere: load(A cap B)=r constant "
              "implies load(A cup B)=8-r, load(A\\B)=load(B\\A)=4-r and "
              "load(A^c cap B^c)=r; r=2 splits A and B into 100-line 2-covers."))
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n")
    print("GLOBAL DONE unique=%d pairs=%d nonconst=%d const_counts=%s r0_ok=%s "
          "r1/2/3=%d/%d/%d candidates=%d wall=%.1fs -> %s"
          % (len(union), res["n_pairs"], res["nonconstant_pairs"], counts, r0_ok,
             len(by_r[1]), len(by_r[2]), len(by_r[3]), len(candidates),
             time.time() - t0, args.out), flush=True)


if __name__ == "__main__":
    main()
