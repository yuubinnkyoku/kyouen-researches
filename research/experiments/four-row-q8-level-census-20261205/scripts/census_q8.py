#!/usr/bin/env python3
# census_q8.py — independent Python cross-check of the q=8 4xm level census.
#
# Independence from census_q8.js:
#   * circle catalog built via Fraction-exact circumcenters (not the integer
#     D,U,V,W normalization used by the Node script);
#   * E-sets are native Python big-int bitmasks (no lo/hi word split);
#   * m=9 |E|=9,10 and m=10 |E|=13 use a service-first enumeration
#     (deficient rows first with server-candidate filtering, then full rows
#     with kill-pruning) instead of raw profile enumeration;
#   * m=4..8 and the m=9 wall use raw enumeration as in Node (same
#     semantics, different code).
#
# Usage: census_q8.py [small|m9|m10|all]
# Output: output/python_crosscheck[_stage].json ; witness stream md5s.

import json
import hashlib
import itertools
import sys
import time
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "output"


def build_catalog(m):
    """All circles (frozensets of cell ids) with >= 8 board points,
    built from Fraction-exact circumcenters of all point triples."""
    pts = [(y, x) for y in range(4) for x in range(m)]
    n = len(pts)
    circles = {}
    for i, j, k in itertools.combinations(range(n), 3):
        (y1, x1), (y2, x2), (y3, x3) = pts[i], pts[j], pts[k]
        if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) == 0:
            continue
        ax, ay = Fraction(x1), Fraction(y1)
        bx, by = Fraction(x2), Fraction(y2)
        cx, cy = Fraction(x3), Fraction(y3)
        d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay)
              + (cx * cx + cy * cy) * (ay - by)) / d
        uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx)
              + (cx * cx + cy * cy) * (bx - ax)) / d
        r2 = (ax - ux) ** 2 + (ay - uy) ** 2
        key = (ux, uy, r2)
        if key not in circles:
            on = frozenset(y * m + x for (y, x) in pts
                          if (Fraction(x) - ux) ** 2 + (Fraction(y) - uy) ** 2 == r2)
            circles[key] = on
    return [on for on in circles.values() if len(on) >= 8]


def cols_of(mask):
    out = []
    bits = mask
    while bits:
        c = (bits & -bits).bit_length() - 1
        out.append(c)
        bits &= bits - 1
    return out


def compositions(total, parts, minpart):
    def rec(row, left, prof):
        if row == parts - 1:
            if left >= minpart:
                yield prof + [left]
            return
        for e in range(minpart, left - minpart * (parts - 1 - row) + 1):
            yield from rec(row + 1, left - e, prof + [e])
    if total < minpart * parts:
        return
    yield from rec(0, total, [])


def raw_census(m, levels, witness_cap=2_000_000):
    """Raw profile enumeration (same semantics as Node censusRaw)."""
    cat = build_catalog(m)
    cmasks = [sum(1 << c for c in on) for on in cat]
    cc = [[] for _ in range(4 * m)]
    for ci, on in enumerate(cat):
        for cell in on:
            cc[cell].append(ci)
    min_row_e = max(0, m - 7)
    combos = {}

    def combos_of(k):
        if k not in combos:
            combos[k] = [sum(1 << c for c in cb)
                         for cb in itertools.combinations(range(m), k)]
        return combos[k]

    results = {}
    witnesses = {}
    for total in levels:
        by_profile = {}
        wit = []
        tot = 0
        for profile in compositions(total, 4, min_row_e):
            c0, c1, c2, c3 = (combos_of(p) for p in profile)
            def_rows = [r for r in range(4) if profile[r] > m - 7]
            cnt = 0

            def check(m0, m1, m2, m3):
                E = m0 | (m1 << m) | (m2 << (2 * m)) | (m3 << (3 * m))
                for cm_ in cmasks:
                    if not (E & cm_):
                        return False
                for r in def_rows:
                    cm = (m0, m1, m2, m3)[r]
                    bits = cm
                    while bits:
                        col = (bits & -bits).bit_length() - 1
                        bits &= bits - 1
                        x = r * m + col
                        served = False
                        for ci in cc[x]:
                            if (E & cmasks[ci]).bit_count() == 1:
                                served = True
                                break
                        if not served:
                            return False
                return True

            for m0 in c0:
                for m1 in c1:
                    for m2 in c2:
                        for m3 in c3:
                            if not check(m0, m1, m2, m3):
                                continue
                            cnt += 1
                            if len(wit) < witness_cap:
                                e = [r_ * m + col_ for r_, mm
                                     in enumerate((m0, m1, m2, m3))
                                     for col_ in cols_of(mm)]
                                wit.append(e)
            by_profile[",".join(map(str, profile))] = cnt
            tot += cnt
        results[f"|E|={total}"] = {"total": tot, "byProfile": by_profile}
        witnesses[f"|E|={total}"] = wit
    return results, witnesses


def service_first(m, def_sizes, full_count):
    """Service-first enumeration for one deficient-row pattern.
    def_sizes: list of (row, empties) for deficient rows;
    full_count: empties per full row (= m-7).
    Returns (total, witnesses). Semantics identical to raw enumeration."""
    cat = build_catalog(m)
    cmasks = [sum(1 << c for c in on) for on in cat]
    circ_row_mask = []
    for on in cat:
        rm = [0, 0, 0, 0]
        for cell in on:
            rm[cell // m] |= 1 << (cell % m)
        circ_row_mask.append(rm)
    cc = [[] for _ in range(4 * m)]
    for ci, on in enumerate(cat):
        for cell in on:
            cc[cell].append(ci)
    full_rows = [r for r in range(4) if r not in [d for d, _ in def_sizes]]
    full_combos = [sum(1 << c for c in cb)
                   for cb in itertools.combinations(range(m), full_count)]
    total = 0
    witnesses = []

    def enum_def(idx, chosen):
        if idx == len(def_sizes):
            yield list(chosen)
            return
        r, k = def_sizes[idx]
        for cb in itertools.combinations(range(m), k):
            mask = sum(1 << c for c in cb)
            chosen.append((r, mask))
            yield from enum_def(idx + 1, chosen)
            chosen.pop()

    for chosen in enum_def(0, []):
        # candidate servers per deficient cell: circle ci contains x and,
        # for every deficient row r2, (ci's row-r2 cells) & E_r2 is exactly
        # {x} if x lies in row r2, else empty.
        cand = []
        ok = True
        for r, mask in chosen:
            for col in cols_of(mask):
                x = r * m + col
                lst = []
                for ci in cc[x]:
                    good = True
                    for r2, mask2 in chosen:
                        inter = circ_row_mask[ci][r2] & mask2
                        if r2 == r:
                            if inter != (1 << col):
                                good = False
                                break
                        else:
                            if inter != 0:
                                good = False
                                break
                    if good:
                        lst.append(ci)
                if not lst:
                    ok = False
                    break
                cand.append(lst)
            if not ok:
                break
        if not ok:
            continue
        E_def = 0
        for r, mask in chosen:
            E_def |= mask << (r * m)

        def dfs(fi, live, E):
            nonlocal total
            if fi == len(full_rows):
                for cm_ in cmasks:
                    if not (E & cm_):
                        return
                total += 1
                if len(witnesses) < 100000:
                    witnesses.append([cell for cell in range(4 * m)
                                       if (E >> cell) & 1])
                return
            r = full_rows[fi]
            for mask in full_combos:
                new_live = []
                okk = True
                for cix in range(len(cand)):
                    lv = live[cix]
                    for b, ci in enumerate(cand[cix]):
                        if not (lv >> b) & 1:
                            continue
                        if circ_row_mask[ci][r] & mask:
                            lv &= ~(1 << b)
                    if lv == 0:
                        okk = False
                        break
                    new_live.append(lv)
                if not okk:
                    continue
                dfs(fi + 1, new_live, E | (mask << (r * m)))

        dfs(0, [(1 << len(lst)) - 1 for lst in cand], E_def)
    return total, witnesses


def witness_stream_md5(witnesses):
    h = hashlib.md5()
    for e in witnesses:
        h.update((json.dumps(e, separators=(",", ":")) + "\n").encode())
    return h.hexdigest()


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    out = {"meta": {"script": "census_q8.py", "stage": stage,
                    "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
           "boards": {}}

    if stage in ("small", "all"):
        for m in range(4, 8):
            t1 = time.time()
            results, _ = raw_census(m, list(range(0, m - 1)), witness_cap=100000)
            level_table = {str(4 * m - int(k[4:])): v["total"] for k, v in results.items()}
            out["boards"][f"m={m}"] = {
                "catalogCircles": len(build_catalog(m)),
                "levels": level_table,
                "byProfile": {k: v["byProfile"] for k, v in results.items()},
                "ms": int((time.time() - t1) * 1000)}

        t1 = time.time()
        results, witnesses = raw_census(8, list(range(0, 9)), witness_cap=100000)
        level_table = {str(32 - int(k[4:])): v["total"] for k, v in results.items()}
        wit_all = (witnesses["|E|=4"] + witnesses["|E|=5"] +
                   witnesses["|E|=6"] + witnesses["|E|=7"])
        out["boards"]["m=8"] = {
            "catalogCircles": len(build_catalog(8)),
            "levels": level_table,
            "byProfile": {k: v["byProfile"] for k, v in results.items()},
            "witnessStreamMd5": witness_stream_md5(wit_all),
            "witnessCount": len(wit_all),
            "ms": int((time.time() - t1) * 1000)}

    if stage in ("m9", "all"):
        t1 = time.time()
        results, witnesses = raw_census(9, [8], witness_cap=2_000_000)
        b9 = {"catalogCircles": len(build_catalog(9)),
              "levels": {"28": results["|E|=8"]["total"]},
              "byProfile": {k: v["byProfile"] for k, v in results.items()},
              "wallWitnessStreamMd5": witness_stream_md5(witnesses["|E|=8"]),
              "wallWitnessCount": len(witnesses["|E|=8"]),
              "msWall": int((time.time() - t1) * 1000)}
        t2 = time.time()
        e9 = 0
        for d in range(4):
            tot, _ = service_first(9, [(d, 3)], 2)
            e9 += tot
        t3 = time.time()
        e10_4222 = 0
        e10_3322 = 0
        for d in range(4):
            tot, _ = service_first(9, [(d, 4)], 2)
            e10_4222 += tot
        for d1, d2 in itertools.combinations(range(4), 2):
            tot, _ = service_first(9, [(d1, 3), (d2, 3)], 2)
            e10_3322 += tot
        b9["levels"]["27"] = e9
        b9["levels"]["26"] = e10_4222 + e10_3322
        b9["serviceFirst"] = {"e9_total": e9,
                              "e10_profile_4222_total": e10_4222,
                              "e10_profile_3322_total": e10_3322,
                              "msE9": int((t3 - t2) * 1000),
                              "msE10": int((time.time() - t3) * 1000)}
        out["boards"]["m=9"] = b9

    if stage in ("m10", "all"):
        t1 = time.time()
        e13 = 0
        by_d = []
        for d in range(4):
            tot, _ = service_first(10, [(d, 4)], 3)
            e13 += tot
            by_d.append(tot)
        out["boards"]["m=10"] = {
            "catalogCircles": len(build_catalog(10)),
            "levels": {"27": e13},
            "serviceFirst": {"e13_total": e13, "byDeficientRow": by_d,
                             "ms": int((time.time() - t1) * 1000)}}

    expected = {
        "m=4": {"15": 8}, "m=5": {"18": 36, "19": 2}, "m=6": {"21": 144, "22": 28},
        "m=7": {"24": 256, "25": 192, "26": 8},
        "m=8": {"25": 400, "26": 2700, "27": 3740, "28": 388},
        "m=9": {"26": 1720, "27": 38476, "28": 745056},
        "m=10": {"27": 6400},
    }
    checks = []
    for bk, exp in expected.items():
        if bk not in out["boards"]:
            continue
        got = out["boards"][bk].get("levels", {})
        for sk, expv in exp.items():
            g = got.get(sk, 0)
            checks.append({"board": bk, "sigma": sk, "expected": expv,
                           "got": g, "match": g == expv})
    out["expectedChecks"] = checks
    out["meta"]["finished"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    out["meta"]["totalMs"] = int((time.time() - t0) * 1000)
    suffix = "" if stage == "all" else "_" + stage
    (OUT / f"python_crosscheck{suffix}.json").write_text(json.dumps(out, indent=1))
    for bk, b in out["boards"].items():
        print(bk, "levels:", json.dumps(b.get("levels", {})))
    print("expectedChecks all match:", all(c["match"] for c in checks))


if __name__ == "__main__":
    main()
