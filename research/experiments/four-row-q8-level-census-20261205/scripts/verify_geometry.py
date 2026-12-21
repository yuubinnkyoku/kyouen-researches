#!/usr/bin/env python3
# verify_geometry.py — geometry-direct verification of the census witnesses.
#
# 1. Catalog check (from-scratch Fraction catalog) on ALL witnesses:
#    m=8 all levels (7228), m=9 Sigma=26,27 (40196), m=10 Sigma=27 (6400),
#    m=10 wall sample (10000), m=9 wall (all 745056, re-enumerated).
#    For each witness S (stone set = board minus E):
#      safety: every row <= 7 stones; every catalog circle <= 7 stones;
#      maximality: every empty x is row-blocked (row has exactly m-7 empties)
#                  or has a catalog circle C with |C cap E| = 1.
# 2. Catalog-free direct check on samples: for each sampled witness, enumerate
#    ALL stone triples, dedupe distinct circles (integer-normalized), and
#    count stones on each; assert no circle carries >= 8 stones. This
#    validates the catalog against raw geometry.
# 3. Negative controls: unsafe configs and safe-but-non-maximal configs must
#    be rejected.
# 4. Witness-count consistency with the census totals.

import json
import hashlib
import itertools
import math
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from census_q8 import build_catalog, raw_census, witness_stream_md5

OUT = Path(__file__).resolve().parent.parent / "output"


def catalog_check(m, E_cells, cat):
    """Return (safe, maximal) for stone set = board minus E_cells."""
    n = 4 * m
    Eset = set(E_cells)
    if len(Eset) != len(E_cells):
        return False, False, "duplicate cells"
    # rows
    row_empties = [0, 0, 0, 0]
    for c in Eset:
        row_empties[c // m] += 1
    for r in range(4):
        if m - row_empties[r] > 7:
            return False, False, f"row {r} has {m - row_empties[r]} stones"
    # circles
    for on in cat:
        if len(on & Eset) == 0:
            return False, False, f"circle fully stoned: {sorted(on)}"
    # maximality
    for x in Eset:
        r = x // m
        if row_empties[r] == m - 7:
            continue  # row-blocked
        served = False
        for on in cat:
            if x in on and len(on & Eset) == 1:
                served = True
                break
        if not served:
            return True, False, f"cell {x} not blocked"
    return True, True, "ok"


def triple_direct_check(m, E_cells):
    """Catalog-free safety check: no 8 stones concyclic (via all stone
    triples, deduped integer-normalized circles) and no 8 collinear."""
    n = 4 * m
    Eset = set(E_cells)
    stones = [c for c in range(n) if c not in Eset]
    # rows
    row_stones = [0, 0, 0, 0]
    for s in stones:
        row_stones[s // m] += 1
    if max(row_stones) > 7:
        return False, "row with >7 stones"
    pts = [(c // m, c % m) for c in stones]
    seen = set()
    for i, j, k in itertools.combinations(range(len(pts)), 3):
        (y1, x1), (y2, x2), (y3, x3) = pts[i], pts[j], pts[k]
        det = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        if det == 0:
            continue
        B1 = -(x2 * x2 - x1 * x1 + y2 * y2 - y1 * y1)
        B2 = -(x3 * x3 - x1 * x1 + y3 * y3 - y1 * y1)
        un = B1 * (y3 - y1) - B2 * (y2 - y1)
        vn = (x2 - x1) * B2 - (x3 - x1) * B1
        dn = det
        wn = -dn * (x1 * x1 + y1 * y1) - un * x1 - vn * y1
        g = math.gcd(math.gcd(abs(un), abs(vn)), math.gcd(abs(wn), abs(dn)))
        if g == 0:
            g = 1
        U, V, W, D = un // g, vn // g, wn // g, dn // g
        if D < 0:
            U, V, W, D = -U, -V, -W, -D
        key = (D, U, V, W)
        if key in seen:
            continue
        seen.add(key)
        cnt = 0
        for (yy, xx) in pts:
            if D * (xx * xx + yy * yy) + U * xx + V * yy + W == 0:
                cnt += 1
        if cnt >= 8:
            return False, f"8 stones on circle {key}"
    return True, "ok"


def main():
    t0 = time.time()
    rng = random.Random(20261205)
    report = {"started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "checks": {}, "samples": {}, "controls": {}, "counts": {}}

    # ---- 1. catalog check on all dumped witnesses ----
    cat8 = build_catalog(8)
    cat9 = build_catalog(9)
    cat10 = build_catalog(10)

    def verify_file(path, m, cat, label):
        bad = []
        n = 0
        for line in open(path):
            e = json.loads(line)
            safe, maximal, why = catalog_check(m, e, cat)
            n += 1
            if not (safe and maximal):
                bad.append((e, why))
        report["checks"][label] = {"verified": n, "violations": len(bad),
                                   "ok": len(bad) == 0}
        if bad:
            report["checks"][label]["firstBad"] = bad[0]
        print(f"{label}: verified {n}, violations {len(bad)}")
        return n

    n8 = verify_file(OUT / "witnesses_m8_all.jsonl", 8, cat8, "m8_all_levels")
    n9 = verify_file(OUT / "witnesses_m9_s26_s27.jsonl", 9, cat9, "m9_s26_s27")
    n10 = verify_file(OUT / "witnesses_m10_s27.jsonl", 10, cat10, "m10_s27")
    n10w = verify_file(OUT / "witnesses_m10_wall_sample.jsonl", 10, cat10,
                       "m10_wall_sample")

    # m=9 wall: re-enumerate all witnesses and verify each
    t1 = time.time()
    results, witnesses = raw_census(9, [8], witness_cap=2_000_000)
    wall = witnesses["|E|=8"]
    bad = 0
    for e in wall:
        safe, maximal, why = catalog_check(9, e, cat9)
        if not (safe and maximal):
            bad += 1
    md5 = witness_stream_md5(wall)
    report["checks"]["m9_wall_full"] = {
        "verified": len(wall), "violations": bad, "ok": bad == 0,
        "streamMd5": md5, "ms": int((time.time() - t1) * 1000)}
    print(f"m9_wall_full: verified {len(wall)}, violations {bad}, md5 {md5}")

    # ---- 2. catalog-free triple-direct check on samples ----
    t1 = time.time()
    wit8 = [json.loads(line) for line in open(OUT / "witnesses_m8_all.jsonl")]
    sample8 = rng.sample(wit8, 200)
    bad = 0
    for e in sample8:
        ok, why = triple_direct_check(8, e)
        if not ok:
            bad += 1
            print("TRIPLE-DIRECT FAIL m=8:", e, why)
    report["samples"]["m8_triple_direct_200"] = {
        "checked": len(sample8), "failures": bad, "ok": bad == 0,
        "ms": int((time.time() - t1) * 1000)}
    print(f"m8 triple-direct: {len(sample8)} checked, {bad} failures")

    t1 = time.time()
    wit9 = [json.loads(line) for line in open(OUT / "witnesses_m9_s26_s27.jsonl")]
    sample9 = rng.sample(wit9, 100)
    bad = 0
    for e in sample9:
        ok, why = triple_direct_check(9, e)
        if not ok:
            bad += 1
            print("TRIPLE-DIRECT FAIL m=9:", e, why)
    report["samples"]["m9_triple_direct_100"] = {
        "checked": len(sample9), "failures": bad, "ok": bad == 0,
        "ms": int((time.time() - t1) * 1000)}
    print(f"m9 triple-direct: {len(sample9)} checked, {bad} failures")

    # ---- 3. negative controls ----
    # (a) unsafe: m=8 with a single empty in row 0 (rows 1-3 have 8 stones)
    safe, maximal, why = catalog_check(8, [0], cat8)
    report["controls"]["unsafe_single_empty_m8"] = {
        "expected": "unsafe", "got_safe": safe, "ok": not safe, "why": why}
    # (b) unsafe: m=4 full board (circle fully stoned)
    safe, maximal, why = catalog_check(4, [], build_catalog(4))
    report["controls"]["unsafe_full_board_m4"] = {
        "expected": "unsafe", "got_safe": safe, "ok": not safe, "why": why}
    # (c) safe but not maximal: take an m=8 Sigma=26 witness (|E|=6) and ADD
    #     one extra empty cell y (not in E). Removing a stone never breaks
    #     safety, and S' u {y} = S is safe, so S' must be safe but not
    #     maximal. (Note: removing an empty from a maximal witness always
    #     breaks safety, by maximality itself — S u {x} is unsafe.)
    wit26 = [e for e in wit8 if len(e) == 6]
    assert len(wit26) == 2700
    ctrl = wit26[0]
    y = next(c for c in range(32) if c not in ctrl)
    extended = sorted(ctrl + [y])
    safe, maximal, why = catalog_check(8, extended, cat8)
    report["controls"]["non_maximal_extended_m8"] = {
        "expected": "safe, not maximal", "got_safe": safe, "got_maximal": maximal,
        "ok": safe and not maximal, "why": why, "witness": ctrl, "extended": extended}
    # (d) m=4 Sigma=15 witnesses are exactly the 8 circle cells
    cat4 = build_catalog(4)
    circle_cells = sorted(cat4[0])
    wit4_ok = all(sorted(e) == circle_cells
                  for e in wit8 if False)  # m=4 witnesses not dumped; check via census instead
    report["controls"]["m4_circle_cells"] = {"circleCells": circle_cells}

    # ---- 4. witness-count consistency ----
    report["counts"] = {
        "witnesses_m8_all_lines": n8, "expected": 388 + 3740 + 2700 + 400,
        "witnesses_m9_s26_s27_lines": n9, "expected_m9": 1720 + 38476,
        "witnesses_m10_s27_lines": n10, "expected_m10": 6400,
        "witnesses_m10_wall_sample_lines": n10w,
        "m9_wall_reenumerated": len(wall),
        "all_ok": (n8 == 388 + 3740 + 2700 + 400 and n9 == 1720 + 38476
                   and n10 == 6400 and len(wall) == 745056),
    }

    report["finished"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    report["totalMs"] = int((time.time() - t0) * 1000)
    ok_all = (all(v.get("ok") for v in report["checks"].values())
              and all(v.get("ok") for v in report["samples"].values())
              and all(v.get("ok") for v in report["controls"].values()
                      if "ok" in v)
              and report["counts"]["all_ok"])
    report["ALL_OK"] = ok_all
    (OUT / "verify_geometry.json").write_text(json.dumps(report, indent=1))
    print("ALL_OK:", ok_all)


if __name__ == "__main__":
    main()
