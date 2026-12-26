#!/usr/bin/env python3
"""Validate every distinct E0 hit mask, compute exact skew-CN profile and
direct membership in the explicit known families.

Usage: python classify.py out.json HIT.tsv [HIT.tsv ...]
All HIT TSV rows are normalized into out.json alongside per-mask evidence.
"""
from __future__ import annotations
import gzip
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
DATA = BASE / "data"
OUT = BASE / "out"

PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def main():
    outpath = Path(sys.argv[1])
    files = [Path(p) for p in sys.argv[2:]]
    geom = [tuple(map(int, ln.split())) for ln in (DATA / "geom.txt").read_text().splitlines() if ln.strip()]
    assert len(geom) == 400 and all(len(L) == 8 for L in geom)
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(geom):
        for p in L:
            pt_lines[p].append(l)
    known = set((DATA / "known10080_hex.txt").read_text().split())
    old = set((DATA / "known1428_hex.txt").read_text().split())
    y0 = int((DATA / "y0_hex.txt").read_text().strip(), 16)
    assert len(known) == 10080 and len(old) == 1428 and old <= known

    rows = []
    raw_by_run = Counter()
    for f in files:
        run = f.stem
        for ln in f.read_text(errors="replace").splitlines():
            if not ln.startswith("HIT\t"):
                continue
            p = ln.split("\t")
            mode = p[1]
            hx = p[-1].strip()
            if mode == "rtabu":
                assert len(p) == 8, ln
                rec = dict(run=run, mode=mode, task=int(p[2]), slot=int(p[3]), step=int(p[4]),
                           task_elapsed=float(p[5]), slot_elapsed=float(p[6]), hex=hx)
            elif mode == "tabu":
                assert len(p) == 7, ln
                rec = dict(run=run, mode=mode, task=int(p[2]), slot=0, step=int(p[4]),
                           task_elapsed=float(p[5]), slot_elapsed=float(p[5]), hex=hx)
            elif mode == "sa":
                assert len(p) == 7, ln
                rec = dict(run=run, mode=mode, task=int(p[2]), slot=int(p[3]), step=int(p[4]),
                           task_elapsed=float(p[5]), slot_elapsed=float(p[5]), hex=hx)
            else:
                raise ValueError(ln)
            rows.append(rec)
            raw_by_run[run] += 1
    bymask = defaultdict(list)
    for r in rows:
        bymask[r["hex"]].append(r)

    def profile(S):
        pos = [-1] * 400
        for i, l in enumerate(S):
            pos[l] = i
        adj = [0] * 100
        for p in range(400):
            mem = [pos[l] for l in pt_lines[p] if pos[l] >= 0]
            assert len(mem) == 2
            a, b = mem
            adj[a] |= 1 << b
            adj[b] |= 1 << a
        hist = Counter()
        for i in range(100):
            ai = adj[i]
            for j in range(i + 1, 100):
                if not ((ai >> j) & 1):
                    hist[(ai & adj[j]).bit_count()] += 1
        deg = Counter(a.bit_count() for a in adj)
        edges = sum(a.bit_count() for a in adj) // 2
        return dict(sorted(hist.items())), dict(deg), edges

    t0 = time.time()
    recs = []
    for hx, rs in sorted(bymask.items(), key=lambda kv: kv[0]):
        mask = int(hx, 16)
        valid = mask.bit_count() == 100 and len(hx) == 100
        loads = [0] * 400
        S = []
        if valid:
            x = mask
            while x:
                lsb = x & -x
                l = lsb.bit_length() - 1
                x ^= lsb
                S.append(l)
                for p in geom[l]:
                    loads[p] += 1
            valid = all(v == 2 for v in loads)
        assert valid, hx
        hist, deg, edges = profile(S)
        assert edges == 400 and deg == {8: 100}, (hx, edges, deg)
        lab = next((k for k, v in PROFILES.items() if hist == v), None)
        recs.append(dict(
            mask_hex=hx, valid_2cover=True, profile_label=lab, hist=hist,
            new_profile_candidate=(lab is None),
            overlapY0=(mask & y0).bit_count(),
            direct_known10080=(hx in known), direct_known1428=(hx in old),
            n_rows=len(rs),
            runs=dict(sorted(Counter(r["run"] for r in rs).items())),
            modes=dict(sorted(Counter(r["mode"] for r in rs).items())),
            first_source=dict(rs[0]),
            min_step=min(r["step"] for r in rs),
            min_slot_elapsed=min(r["slot_elapsed"] for r in rs),
            max_slot_elapsed=max(r["slot_elapsed"] for r in rs),
        ))
    summary = dict(
        files=[str(f.name) for f in files], raw_hit_rows=len(rows), distinct_masks=len(recs),
        raw_by_run=dict(sorted(raw_by_run.items())),
        distinct_by_run={},
        profiles=dict(Counter(r["profile_label"] for r in recs)),
        new_profile_candidates=[r["mask_hex"] for r in recs if r["new_profile_candidate"]],
        direct_known10080=[r["mask_hex"] for r in recs if r["direct_known10080"]],
        direct_known1428=[r["mask_hex"] for r in recs if r["direct_known1428"]],
        overlapY0_hist=dict(sorted(Counter(r["overlapY0"] for r in recs).items())),
        all_valid=True, elapsed_s=round(time.time() - t0, 2),
    )
    # distinct masks per run
    run_masks = defaultdict(set)
    for r in rows:
        run_masks[r["run"]].add(r["hex"])
    summary["distinct_by_run"] = {k: len(v) for k, v in sorted(run_masks.items())}
    OUT.mkdir(exist_ok=True)
    outpath.write_text(json.dumps(dict(summary=summary, masks=recs), indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
