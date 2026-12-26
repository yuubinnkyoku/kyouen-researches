#!/usr/bin/env python3
"""Fast independent validator/profiler for B_pseudo-invariant 2-cover .sol files.

Reads quotient_search .sol bitstrings (tolerating a partially flushed final
line of a still-running producer), expands them through the rebuilt quotient
model, validates every distinct cover directly (100 distinct lines, all 400
point loads == 2, lp-invariance), computes the induced-graph common-neighbour
profile, deduplicates against the tracked old1428 masks and reports novelty.

Writes JSON summary to scratch/bfixed-round17/out/analysis_<tag>.json and
novel mask hexes to scratch/bfixed-round17/logs/novel_<tag>_hex.txt.
"""
from __future__ import annotations
import argparse
import hashlib
import heapq
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Geo, KNOWN_PROFILES, Y0_PATH, sha_sorted  # noqa: E402

MASK_JSON = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pseudo1428_masks.json"
OLD_LOG = ROOT / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log"


def parse_bits(path):
    """Tolerant parser: returns full well-formed 204-bit sol lines, partial count."""
    data = Path(path).read_bytes()
    bits = []
    partial = 0
    for raw in data.split(b"\n"):
        raw = raw.rstrip(b"\r")
        if not raw.startswith(b"sol "):
            continue
        b = raw[4:].strip()
        if len(b) == 204 and not (set(b) - {48, 49}):
            bits.append(b.decode())
        else:
            partial += 1
    return bits, partial


def compact_hist(cnt):
    return {int(k): int(v) for k, v in enumerate(cnt) if v}


def label(compact):
    for name, prof in KNOWN_PROFILES.items():
        if {int(k): int(v) for k, v in prof.items()} == compact:
            return name
    return "NEW_profile"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sols", nargs="+")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--max-profile-new", type=int, default=0)
    args = ap.parse_args()
    t0 = time.time()
    g = Geo("B_pseudo", m=2)
    lines, pts, lp, variables = g.lines, g.pts, g.lp, g.variables
    nl, npnt = len(lines), len(pts)
    assert nl == 400 and npnt == 400 and len(variables) == 204
    # incidence matrix points x lines
    B = np.zeros((npnt, nl), dtype=np.uint8)
    for li, L in enumerate(lines):
        for p in L:
            B[p, li] = 1
    # adjacency matrix of line intersection graph (within W(3,7))
    A = np.zeros((nl, nl), dtype=np.uint8)
    for i in range(nl):
        m = g.adj[i]
        while m:
            lb = m & -m
            j = lb.bit_length() - 1
            A[i, j] = 1
            m ^= lb
    assert np.array_equal(A, A.T) and np.all(A.diagonal() == 0)
    assert np.all(B.sum(axis=0) == 8) and np.all(B.sum(axis=1) == 8)
    # expansion helper: each variable is an invariant line orbit
    varlines = [tuple(v) for v in variables]
    old_bits_list, _ = parse_bits(OLD_LOG)
    old_bits = set(old_bits_list)
    assert len(old_bits) == 1428
    old_json = json.loads(MASK_JSON.read_text())
    old_hex = set(old_json["mask_hex"])
    assert len(old_hex) == 1428
    old_masks = {int(h, 16) for h in old_hex}
    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    Y0_mask = sum(1 << i for i in Y0)

    seen_masks = {}          # mask -> first source tag/index
    seen_bits = {}           # bitstring -> mask (sanity one-to-one)
    novel = []               # dicts for validated new covers
    novel_bits = []
    per_run = {}
    dup_within = Counter()
    bad = []
    def bits_to_mask(b):
        m = 0
        for k, ch in enumerate(b):
            if ch == "1":
                for li in varlines[k]:
                    m |= 1 << li
        return m

    old_expanded = {bits_to_mask(b) for b in old_bits}
    old_seen_bits = 0
    label_counts = Counter()
    hist_counts = Counter()
    overlap_new = Counter()
    overlap_old = Counter()
    cube_counts = Counter()  # x0,x1,x2 distribution among novel
    tval = time.time()
    for spec in args.sols:
        tag, path = spec.split("=", 1) if "=" in spec else (Path(spec).stem, spec)
        bits, partial = parse_bits(path)
        r = dict(file=str(path), parsed=len(bits), partial_lines=partial,
                 distinct_bits=len(set(bits)))
        local = set()
        r_old = 0
        r_new = 0
        for idx, b in enumerate(bits):
            if b in local:
                dup_within[tag] += 1
                continue
            local.add(b)
            m = bits_to_mask(b)
            if b in old_bits:
                old_seen_bits += 1
                r_old += 1
            if m in seen_masks:
                continue
            seen_masks[m] = (tag, idx)
            is_old = m in old_masks
            if is_old:
                if b not in old_bits:
                    # tracked mask set equals expanded old bitstrings
                    bad.append((tag, idx, "mask known but bitstring not old"))
            # expand mask to sorted line list
            S = [i for i in range(nl) if (m >> i) & 1]
            # verify directly
            ok = len(S) == 100 and len(set(S)) == 100
            loads_ok = bool(np.all(B[:, S].astype(np.int16).sum(axis=1) == 2))
            ok = ok and loads_ok
            invmask = 0
            for li in S:
                invmask |= 1 << lp[li]
            if invmask != m:
                ok = False
            if not ok:
                bad.append((tag, idx, "direct verify failed", len(S), loads_ok, invmask == m))
                continue
            if is_old:
                overlap_old[(m & Y0_mask).bit_count()] += 1
                continue
            # profile on induced 100-line graph
            A100 = A[np.ix_(S, S)].astype(np.int16)
            C = A100 @ A100.T
            deg = A100.sum(axis=1)
            iu = np.triu_indices(100, 1)
            isadj = A100[iu] == 1
            h_adj = np.bincount(C[iu][isadj], minlength=10)
            h_non = np.bincount(C[iu][~isadj], minlength=10)
            # note C[i,j] counts all common neighbours inside S, including
            # i/j themselves? A has zero diagonal, so for i!=j no self term.
            compact = compact_hist(h_non)
            lab = label(compact)
            label_counts[lab] += 1
            hist_counts[json.dumps({str(k): v for k, v in sorted(compact.items())}, sort_keys=True)] += 1
            ov = (m & Y0_mask).bit_count()
            overlap_new[ov] += 1
            # x0,x1,x2 are the first three variable bits (orbit indicators).
            cube = b[:3]
            cube_counts[cube] += 1
            rec = dict(tag=tag, index=idx, solution=format(m, "0100x"),
                       lines=S, overlap_Y0=ov, profile_label=lab,
                       compact={str(k): v for k, v in compact.items()},
                       adjacent_hist={str(k): int(v) for k, v in enumerate(h_adj) if v},
                       degree_hist={str(k): int(v) for k, v in enumerate(np.bincount(deg)) if v},
                       sha256=sha_sorted(S))
            novel.append(rec)
            novel_bits.append(b)
            r_new += 1
        r["old_bits_in_run"] = r_old
        r["new_distinct"] = r_new
        per_run[tag] = r
        print("run", tag, "parsed", len(bits), "old", r_old, "newdistinct", r_new,
              "elapsed", round(time.time() - tval, 1), flush=True)
        tval = time.time()
    # independent consistency: expanded old bitstrings must equal tracked mask set
    old_match = old_expanded == old_masks
    summary = dict(
        tag=args.tag,
        n_distinct_masks_total=len(seen_masks),
        n_old1428_distinct=sum(1 for m in seen_masks if m in old_masks),
        n_novel_distinct=len(novel),
        per_run=per_run,
        duplicate_bits_within_run=dict(dup_within),
        old1428_tracked_masks_covered=len(old_masks & set(seen_masks)),
        old1428_bits_covered=old_seen_bits,
        old_expanded_equals_tracked_json=old_match,
        novel_profile_label_counts=dict(label_counts),
        novel_hist_counts=dict(hist_counts),
        novel_overlap_Y0_hist={str(k): v for k, v in sorted(overlap_new.items())},
        old_overlap_Y0_hist={str(k): v for k, v in sorted(overlap_old.items())},
        novel_cube_prefix_counts={str(k): v for k, v in sorted(cube_counts.items())},
        bad=bad,
        elapsed_s=round(time.time() - t0, 3),
    )
    HERE.joinpath("out").mkdir(exist_ok=True)
    (HERE / "out" / ("analysis_%s.json" % args.tag)).write_text(json.dumps(summary, indent=1) + "\n")
    (HERE / "logs" / ("novel_%s_hex.txt" % args.tag)).write_text(
        "".join(r["solution"] + "\n" for r in novel))
    # detailed records (can be large): gzip-free jsonl, one per novel
    with (HERE / "logs" / ("novel_%s.jsonl" % args.tag)).open("w") as f:
        for r, b in zip(novel, novel_bits):
            rr = dict(r)
            rr["bits"] = b
            f.write(json.dumps(rr, separators=(",", ":")) + "\n")
    print(json.dumps(summary, indent=1), flush=True)
    if novel:
        print("sample novel:", json.dumps({k: v for k, v in novel[0].items() if k != "lines"}), flush=True)


if __name__ == "__main__":
    main()
