#!/usr/bin/env python3
"""dup_horizon_census.py -- worklist-structural dup-key horizon census for
the classes around the current lane frontier (1230z/1250z session kit).

Reads the pinned n11 probe worklist and answers, machine-checkably:
  C1  full-worklist dup census reproduction (unique keys / dup groups /
      involved rows) == the 2026-12-07 census numbers.
  C2  class 4137 (rows 2276-2331): the complete dup-pair set.
  C3  class 4725 (rows 2332-2387): the complete dup-pair set.
  C4  class 5596 (rows 2388-2443, the NEXT lane after 4725): the complete
      dup-pair set (expected empty -- a negative fact for the 176th lane
      staging).
  C5  class 5842 (rows 7014-7072, lane not staged): the complete
      dup-pair set with per-pair status.
  C6  the class sequence of the worklist rows around the lane frontier
      (row -> serving_class run-length encoding, rows 2276-2500).

Usage: dup_horizon_census.py <probe-worklist.csv> <output.json>
Prints DUPHORIZON_OK checks=<n> BAD=0 on success.
"""
import os
import sys
import json
from collections import defaultdict

def main():
    wl_path, out_path = sys.argv[1], sys.argv[2]
    checks = 0
    bad = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    rows = []
    with open(wl_path) as f:
        header = f.readline().strip().split(",")
        ok(header[:6] == ["probe_order", "s5_index", "lo", "hi", "legal",
                          "serving_class"], "C0 header")
        for line in f:
            line = line.strip()
            if line:
                rows.append(line.split(","))

    by_key = defaultdict(list)
    for x in rows:
        by_key[(x[2], x[3])].append(x)

    # C1: full census reproduction (2026-12-07 census: 59,962 unique keys,
    # 3,597 dup groups (3,398 pairs + 199 triples), 7,393 involved rows)
    n_unique = len(by_key)
    dup_groups = [v for v in by_key.values() if len(v) > 1]
    n_groups = len(dup_groups)
    n_pairs = sum(1 for v in dup_groups if len(v) == 2)
    n_triples = sum(1 for v in dup_groups if len(v) == 3)
    n_involved = sum(len(v) for v in dup_groups)
    ok(n_unique == 59962, f"C1 unique keys {n_unique} != 59962")
    ok(n_groups == 3597, f"C1 dup groups {n_groups} != 3597")
    ok(n_pairs == 3398, f"C1 pairs {n_pairs} != 3398")
    ok(n_triples == 199, f"C1 triples {n_triples} != 199")
    ok(n_involved == 7393, f"C1 involved rows {n_involved} != 7393")

    def dups_of(row):
        return sorted([y for y in by_key[(row[2], row[3])] if y[0] != row[0]],
                      key=lambda y: int(y[0]))

    def class_dups(pred):
        out = []
        for x in rows:
            if pred(x):
                ps = dups_of(x)
                if ps:
                    out.append((x, ps))
        return out

    def in_range(a, b):
        return lambda x: a <= int(x[0]) <= b

    def in_class(c):
        return lambda x: x[5] == str(c)

    # C2: class 4137 complete dup-pair set
    c2 = class_dups(in_range(2276, 2331))
    c2_pairs = {(x[0], ps[0][0]) for x, ps in c2 for _ in [0]}
    ok({p[0] for p in c2_pairs} == {"2317", "2328"},
       f"C2 class-4137 dup rows {[p[0] for p in c2_pairs]} != {{2317,2328}}")
    ok(all(len(ps) == 1 for x, ps in c2), "C2 class-4137 dups are pairs")
    ok({ps[0][5] for x, ps in c2} == {"5830", "5842"}, "C2 partner classes")

    # C3: class 4725 complete dup-pair set
    c3 = class_dups(in_range(2332, 2387))
    c3_pairs = {(x[0], ps[0][0]) for x, ps in c3 for _ in [0]}
    ok({p[0] for p in c3_pairs} == {"2377", "2380"},
       f"C3 class-4725 dup rows {[p[0] for p in c3_pairs]} != {{2377,2380}}")
    ok(all(len(ps) == 1 for x, ps in c3), "C3 class-4725 dups are pairs")
    ok({ps[0][5] for x, ps in c3} == {"5830", "5842"}, "C3 partner classes")

    # C4: class 5596 (next lane) complete dup-pair set -- expected EMPTY
    c4 = class_dups(in_range(2388, 2443))
    ok(len(c4) == 0, f"C4 class-5596 dup pairs {len(c4)} != 0")
    n_5596 = sum(1 for x in rows if 2388 <= int(x[0]) <= 2443)
    ok(n_5596 == 56, f"C4 class-5596 row count {n_5596} != 56")
    ok(all(x[5] == "5596" for x in rows if 2388 <= int(x[0]) <= 2443),
       "C4 rows 2388-2443 all class 5596")

    # C5: class 5842 complete dup-pair set + statuses
    c5 = class_dups(in_class(5842))
    c5_map = {x[0]: [p[0] for p in ps] for x, ps in c5}
    ok(set(c5_map) == {"7026", "7027", "7038"},
       f"C5 class-5842 dup rows {sorted(c5_map)} != [7026,7027,7038]")
    ok(c5_map.get("7026") == ["2328"], "C5 r7026 partner r2328")
    ok(c5_map.get("7027") == ["351"], "C5 r7027 partner r351")
    ok(c5_map.get("7038") == ["2380"], "C5 r7038 partner r2380")
    n_5842 = sum(1 for x in rows if x[5] == "5842")
    ok(n_5842 == 59, f"C5 class-5842 row count {n_5842} != 59")
    ok(all(x[5] == "5842" for x in rows if 7014 <= int(x[0]) <= 7072),
       "C5 class-5842 rows are 7014-7072")
    # partner key/legal identity, both directions
    row_by_id = {x[0]: x for x in rows}
    for a, b in [("7026", "2328"), ("7027", "351"), ("7038", "2380")]:
        ra, rb = row_by_id[a], row_by_id[b]
        ok(ra[1] == rb[1] and ra[2] == rb[2] and ra[3] == rb[3] and ra[4] == rb[4],
           f"C5 key identity r{a}==r{b}")

    # C6: run-length encoding of serving_class for rows 2276-2500
    rle = []
    cur = None
    for x in rows:
        n = int(x[0])
        if n < 2276 or n > 2500:
            continue
        if cur is None or cur[2] != x[5]:
            if cur: rle.append(cur)
            cur = [n, n, x[5]]
        else:
            cur[1] = n
    if cur: rle.append(cur)
    expect_rle = [[2276, 2331, "4137"], [2332, 2387, "4725"],
                  [2388, 2443, "5596"], [2444, 2500, "6239"]]
    ok([r[2] for r in rle][:4] == ["4137", "4725", "5596", "6239"],
       f"C6 frontier class sequence {[r[2] for r in rle][:4]}")
    ok(rle[0][:2] == [2276, 2331] and rle[1][:2] == [2332, 2387]
       and rle[2][:2] == [2388, 2443] and rle[3][:2] == [2444, 2499]
       and rle[3][2] == "6239" and rle[4][:2] == [2500, 2500]
       and rle[4][2] == "7791",
       "C6 frontier row ranges")

    result = {
        "worklist": os.path.basename(wl_path),
        "n_rows": len(rows),
        "c1_full_census": {
            "unique_keys": n_unique, "dup_groups": n_groups,
            "pairs": n_pairs, "triples": n_triples, "involved_rows": n_involved,
        },
        "c2_class4137_dups": [
            {"row": x[0], "key": f"{x[2]}:{x[3]}", "legal": x[4],
             "partners": [{"row": p[0], "class": p[5]} for p in ps]}
            for x, ps in c2],
        "c3_class4725_dups": [
            {"row": x[0], "key": f"{x[2]}:{x[3]}", "legal": x[4],
             "partners": [{"row": p[0], "class": p[5]} for p in ps]}
            for x, ps in c3],
        "c4_class5596_next_lane": {"rows": "2388-2443", "n_rows": n_5596,
                                    "dup_pairs": 0},
        "c5_class5842_dups": [
            {"row": x[0], "key": f"{x[2]}:{x[3]}", "legal": x[4],
             "partners": [{"row": p[0], "class": p[5]} for p in ps]}
            for x, ps in c5],
        "c6_frontier_rle": rle,
        "checks": checks, "bad": len(bad),
    }
    with open(out_path, "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
        f.write("\n")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"DUPHORIZON_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"DUPHORIZON_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
