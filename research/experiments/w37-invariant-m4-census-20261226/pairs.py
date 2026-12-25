#!/usr/bin/env python3
"""Pairwise intersection / union load analysis for g-invariant m4 covers.

For every pair of distinct covers A,B in a group (the set is closed under
complement whenever enumeration is complete; missing complements of an
incomplete run are added explicitly) compute the point load vector of
A cap B. Because every point lies on 4 lines of A and 4 of B:
  load(A cup B) = 8 - load(A cap B),
  load(A \\ B)  = 4 - load(A cap B),  load(B \\ A) likewise,
  load(A^c cap B^c) = load(A cap B).
So a constant-r intersection is exactly a constant-load subset combination:
r=2 gives a 100-line 2-cover and splits both A and B into two 2-covers;
r=1 gives 50-line 1-covers and 150-line 3-covers; r=3 gives 150-line 3-covers
and 50-line 1-covers; r=0 is a disjoint pair (union is all 400 lines, load 8,
and A\\B=A,B\\A=B, so no new cover).
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import census_lib as L

OUT = L.HERE / "output"
CAND = OUT / "candidates"
_S = {}


def point_line_masks(geom_lines):
    P = [0] * 400
    for li, Lg in enumerate(geom_lines):
        for p in Lg:
            P[p] |= 1 << li
    assert all(x.bit_count() == 8 for x in P)
    return tuple(P)


def scan_block(i_range):
    masks = _S["masks"]
    P = _S["P"]
    P0 = P[0]
    n = len(masks)
    counts = {0: 0, 1: 0, 2: 0, 3: 0}
    nonconst = 0
    constants = []
    for i in i_range:
        mi = masks[i]
        for j in range(i + 1, n):
            m = mi & masks[j]
            if m == 0:
                counts[0] += 1
                constants.append((i, j, 0, m))
                continue
            r = (m & P0).bit_count()
            k = 1
            while k < 400 and (m & P[k]).bit_count() == r:
                k += 1
            if k == 400:
                if r in counts:
                    counts[r] += 1
                    constants.append((i, j, r, m))
                else:
                    raise AssertionError("constant r=4 for distinct covers")
            else:
                nonconst += 1
    return counts, nonconst, constants


def _init_pair(masks, P):
    _S["masks"] = masks
    _S["P"] = P


def scan_masks(masks, workers=1, label=""):
    """Return dict counts, nonconstant, constants for sorted unique masks."""
    n = len(masks)
    P = point_line_masks(L.geometry()[1])
    t0 = time.time()
    if workers <= 1 or n < 1500:
        _init_pair(masks, P)
        allc = {0: 0, 1: 0, 2: 0, 3: 0}
        nonconst = 0
        constants = []
        chunk = max(1, n // 20)
        for start in range(0, n - 1, chunk):
            c, nc, cons = scan_block(range(start, min(start + chunk, n - 1)))
            for r in allc:
                allc[r] += c[r]
            nonconst += nc
            constants.extend(cons)
            if label and (start // chunk) % 5 == 4:
                print("    pair scan %s: i=%d/%d nonconst=%d const=%s elapsed=%.1fs"
                      % (label, min(start + chunk, n - 1), n, nonconst, allc,
                         time.time() - t0), flush=True)
    else:
        # split i in contiguous blocks; each worker gets all masks once
        nblocks = max(workers * 3, 8)
        bounds = [round(k * (n - 1) / nblocks) for k in range(nblocks + 1)]
        blocks = [(bounds[k], bounds[k + 1]) for k in range(nblocks) if bounds[k + 1] > bounds[k]]
        allc = {0: 0, 1: 0, 2: 0, 3: 0}
        nonconst = 0
        constants = []
        with ProcessPoolExecutor(max_workers=workers,
                                 mp_context=mp.get_context("spawn"),
                                 initializer=_init_pair, initargs=(masks, P)) as ex:
            futs = [ex.submit(scan_block, range(a, b)) for a, b in blocks]
            done = 0
            for fut in as_completed(futs):
                c, nc, cons = fut.result()
                done += 1
                for r in allc:
                    allc[r] += c[r]
                nonconst += nc
                constants.extend(cons)
                if done % 5 == 0 or done == len(blocks):
                    print("    pair scan %s: %d/%d blocks nonconst=%d const=%s elapsed=%.1fs"
                          % (label, done, len(blocks), nonconst, allc, time.time() - t0), flush=True)
    assert sum(allc.values()) + nonconst == n * (n - 1) // 2
    constants.sort(key=lambda x: (x[2], x[0], x[1]))
    return dict(n_covers=n, n_pairs=n * (n - 1) // 2,
                nonconstant_pairs=nonconst,
                constant_intersection_counts={str(r): allc[r] for r in range(4)},
                constant_pairs=[dict(i=i, j=j, r=r, mask_hex="%0100x" % m,
                                     size=50 * r) for i, j, r, m in constants],
                wall_s=round(time.time() - t0, 2))


def read_covers(cell):
    rows = []
    for line in (OUT / ("%s_c_covers.tsv" % cell)).read_text().splitlines()[1:]:
        p = line.split("\t")
        rows.append(int(p[1], 16))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--global-scan", action="store_true")
    ap.add_argument("--global-max", type=int, default=6000)
    ap.add_argument("--out", default=str(OUT / "pair_analysis.json"))
    args = ap.parse_args()
    CAND.mkdir(parents=True, exist_ok=True)
    result = dict(groups={}, global_scan=None)
    all_masks = {}
    total = 0
    for cell in args.cells.split(","):
        t0 = time.time()
        enum = read_covers(cell)
        masks = set(enum)
        extra = 0
        for m in list(enum):
            d = L.ALL_LINE_MASK ^ m
            if d not in masks:
                masks.add(d)
                extra += 1
        masks = sorted(masks)
        res = scan_masks(masks, workers=args.workers, label=cell)
        res["enumerated_C"] = len(enum)
        res["extra_complements_added"] = extra
        res["closed_under_complement"] = all((L.ALL_LINE_MASK ^ m) in set(masks) for m in masks)
        res["wall_s_total"] = round(time.time() - t0, 2)
        cands = []
        for c in res["constant_pairs"]:
            r = c["r"]
            if r in (1, 2, 3):
                # save the constant-load r-cover candidate for r=1,2,3
                mask = int(c["mask_hex"], 16)
                lines = L.mask_to_lines(mask)
                chk, _ = L.verify_m4_lines(lines, L.geometry()[1], 50 * r)
                # verify load r directly (verify_m4_lines expects load4)
                loads = L.loads_of(lines, L.geometry()[1])
                ok = (len(lines) == len(set(lines)) == 50 * r and set(loads) == {r})
                assert ok
                cand = dict(kind="pair_intersection_%dcover" % r, cell=cell,
                            pair=[c["i"], c["j"]], r=r, size=len(lines),
                            loads={str(k): int(v) for k, v in
                                   zip(*__import__("numpy").unique(loads, return_counts=True))},
                            mask_hex=c["mask_hex"], sha256=L.lines_sha256(lines),
                            lines=lines, verified=True)
                path = CAND / ("pair_r%d_%s_%s.json" % (r, cell, cand["sha256"][:16]))
                path.write_text(json.dumps(cand, indent=1) + "\n")
                cands.append(dict(r=r, size=len(lines), sha256=cand["sha256"],
                                  artifact="output/candidates/" + path.name))
                print("!!! CONSTANT-LOAD PAIR %s r=%d size=%d sha=%s"
                      % (cell, r, len(lines), cand["sha256"][:16]), flush=True)
        res["constant_load_candidates_1_2_3"] = cands
        result["groups"][cell] = res
        total += len(masks)
        all_masks.setdefault(cell, masks)
        print("[%s] n_covers=%d pairs=%d nonconstant=%d constant_counts=%s "
              "wall=%.1fs" % (cell, res["n_covers"], res["n_pairs"],
                              res["nonconstant_pairs"],
                              res["constant_intersection_counts"], res["wall_s_total"]),
              flush=True)
        Path(args.out).write_text(json.dumps(result, indent=1) + "\n")
    if args.global_scan and total <= args.global_max:
        # union of all covers from all groups, deduplicated
        union = sorted(set().union(*[set(v) for v in all_masks.values()]))
        dup = {("%0100x" % m): [c for c in args.cells.split(",") if m in set(all_masks[c])]
               for m in union if sum(1 for c in args.cells.split(",") if m in set(all_masks[c])) > 1}
        res = scan_masks(union, workers=args.workers, label="GLOBAL")
        res["n_duplicate_masks_across_groups"] = len(dup)
        res["duplicate_masks_across_groups"] = dup
        result["global_scan"] = res
        print("[GLOBAL] n_unique=%d pairs=%d nonconstant=%d constant_counts=%s wall=%.1fs"
              % (res["n_covers"], res["n_pairs"], res["nonconstant_pairs"],
                 res["constant_intersection_counts"], res["wall_s"]), flush=True)
    elif args.global_scan:
        result["global_scan"] = dict(skipped=True, total_with_complements=total,
                                     reason="total unique covers above --global-max")
        print("[GLOBAL] skipped: total=%d > max=%d" % (total, args.global_max), flush=True)
    Path(args.out).write_text(json.dumps(result, indent=1) + "\n")
    print("wrote", args.out, flush=True)


if __name__ == "__main__":
    main()
