#!/usr/bin/env python3
"""xcheck_duphorizon.py -- INDEPENDENT third-party xcheck of the
class-5842/5596 dup-horizon census kit
(research/experiments/n11-class5842-5596-dup-horizon-census-1250z-20261214,
commit e50c0849, published by the parallel 1230z session).

Written by the cross-lane xcheck session (1230z third-party). Deliberately
independent of dup_horizon_census.py: recomputes the full worklist dup
census with separate code, checks C1-C6 against the kit's published JSON,
and additionally cross-verifies ALL dup groups against the 92nd host's
duplicate-key map (independent published source, commit 27f37f90).

Usage: xcheck_duphorizon.py <pinned-worklist.csv> <kit-dir> <r445end-map.csv>
"""
import hashlib
import json
import os
import sys
from collections import defaultdict

WORKLIST_SHA256 = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"


def main():
    wl_path, kit, map_path = sys.argv[1], sys.argv[2], sys.argv[3]
    checks = 0
    bad = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    # ---- Y0: pinned worklist ----
    with open(wl_path, "rb") as f:
        wlb = f.read()
    ok(hashlib.sha256(wlb).hexdigest() == WORKLIST_SHA256, "Y0 pinned worklist sha256")
    lines = wlb.decode("utf-8").strip().split("\n")
    header = lines[0].split(",")
    ok(header[:6] == ["probe_order", "s5_index", "lo", "hi", "legal", "serving_class"],
       "Y0 worklist header")
    rows = [l.split(",") for l in lines[1:]]
    ok(len(rows) == 63758, f"Y0 total rows {len(rows)} == 63758")

    # ---- Y1: full dup census (independent computation) ----
    by_key = defaultdict(list)
    for x in rows:
        by_key[(x[2], x[3])].append(x[0])  # row ids only
    ok(len(by_key) == 59962, f"Y1 unique keys {len(by_key)} == 59962")
    groups = {k: v for k, v in by_key.items() if len(v) > 1}
    ok(len(groups) == 3597, f"Y1 dup groups {len(groups)} == 3597")
    sizes = defaultdict(int)
    for v in groups.values():
        sizes[len(v)] += 1
    ok(sizes[2] == 3398, f"Y1 pairs {sizes[2]} == 3398")
    ok(sizes[3] == 199, f"Y1 triples {sizes[3]} == 199")
    ok(len(sizes) == 2 and set(sizes) == {2, 3}, f"Y1 no group larger than a triple (sizes={dict(sizes)})")
    involved = sum(len(v) for v in groups.values())
    ok(involved == 7393, f"Y1 involved rows {involved} == 7393")

    # ---- Y2: per-class dup structure (independent) ----
    def class_rows(a, b):
        return [x for x in rows if a <= int(x[0]) <= b]

    def dups_in(rowset):
        """rows in rowset whose key is shared with any other row (anywhere)."""
        out = []
        for x in rowset:
            others = sorted([r for r in by_key[(x[2], x[3])] if r != x[0]], key=int)
            if others:
                out.append((x, others))
        return out

    c4137 = dups_in(class_rows(2276, 2331))
    ok(len(c4137) == 2, f"Y2 class-4137 dup rows {len(c4137)} == 2")
    d4137 = {x[0]: (x[2] + ":" + x[3], x[4], others) for x, others in c4137}
    ok(set(d4137) == {"2317", "2328"}, f"Y2 class-4137 dup rows are 2317/2328 (got {sorted(d4137)})")
    ok(d4137.get("2317", ("",))[0] == "4035788216077389824:0" and d4137["2317"][2] == ["350"],
       "Y2 r2317==r350 pair")
    ok(d4137.get("2328", ("",))[0] == "3459327463775010816:68719476736" and d4137["2328"][2] == ["7026"],
       "Y2 r2328==r7026 pair")

    c4725 = dups_in(class_rows(2332, 2387))
    ok(len(c4725) == 2, f"Y2 class-4725 dup rows {len(c4725)} == 2")
    d4725 = {x[0]: (x[2] + ":" + x[3], others) for x, others in c4725}
    ok(set(d4725) == {"2377", "2380"}, f"Y2 class-4725 dup rows are 2377/2380 (got {sorted(d4725)})")
    ok(d4725.get("2377", ("",))[0] == "4035788216094162944:0" and d4725["2377"][1] == ["363"],
       "Y2 r2377==r363 pair")
    ok(d4725.get("2380", ("",))[0] == "1729382256911319040:67108992" and d4725["2380"][1] == ["7038"],
       "Y2 r2380==r7038 pair")

    c5596 = dups_in(class_rows(2388, 2443))
    ok(len(c5596) == 0, f"Y2 class-5596 (NEXT lane, rows 2388-2443) dup rows {len(c5596)} == 0")

    c5842 = dups_in(class_rows(7014, 7072))
    ok(len(c5842) == 3, f"Y2 class-5842 dup rows {len(c5842)} == 3")
    d5842 = {x[0]: (x[2] + ":" + x[3], x[4], others) for x, others in c5842}
    ok(set(d5842) == {"7026", "7027", "7038"}, f"Y2 class-5842 dup rows are 7026/7027/7038 (got {sorted(d5842)})")
    ok(d5842.get("7026", ("",))[0] == "3459327463775010816:68719476736" and d5842["7026"][2] == ["2328"],
       "Y2 r7026==r2328 pair")
    ok(d5842.get("7027", ("",))[0] == "1729945206864740352:128" and d5842["7027"][1] == "92"
       and d5842["7027"][2] == ["351"], "Y2 r7027==r351 pair (legal 92)")
    ok(d5842.get("7038", ("",))[0] == "1729382256911319040:67108992" and d5842["7038"][2] == ["2380"],
       "Y2 r7038==r2380 pair")

    # serving-class sanity for the frontier rows
    sc = {int(x[0]): x[5] for x in rows}
    ok(all(sc[i] == "4137" for i in range(2276, 2332)), "Y2 rows 2276-2331 serving class 4137")
    ok(all(sc[i] == "4725" for i in range(2332, 2388)), "Y2 rows 2332-2387 serving class 4725")
    ok(all(sc[i] == "5596" for i in range(2388, 2444)), "Y2 rows 2388-2443 serving class 5596")
    ok(all(sc[i] == "6239" for i in range(2444, 2500)), "Y2 rows 2444-2499 serving class 6239")
    ok(sc[2500] == "7791", "Y2 row 2500 serving class 7791")

    # ---- Y3: agreement with the published census JSON ----
    with open(os.path.join(kit, "output/dup-horizon-census.json")) as f:
        pub = json.load(f)
    ok(pub["bad"] == 0 and pub["checks"] == 26, "Y3 published JSON bad=0 checks=26")
    c1 = pub["c1_full_census"]
    ok(c1["unique_keys"] == 59962 and c1["dup_groups"] == 3597
       and c1["pairs"] == 3398 and c1["triples"] == 199
       and c1["involved_rows"] == 7393, "Y3 published C1 == independent C1")
    ok(pub["n_rows"] == 63758, "Y3 published n_rows == 63758")
    ok(pub["worklist"].endswith("202992f5.csv"), "Y3 published JSON worklist pin basename")
    # C2/C3/C5 pair sets
    pub_c2 = {(d["row"], d["key"], d["partners"][0]["row"]) for d in pub["c2_class4137_dups"]}
    ok(pub_c2 == {("2317", "4035788216077389824:0", "350"), ("2328", "3459327463775010816:68719476736", "7026")},
       f"Y3 published C2 pairs == independent (got {pub_c2})")
    pub_c3 = {(d["row"], d["key"], d["partners"][0]["row"]) for d in pub["c3_class4725_dups"]}
    ok(pub_c3 == {("2377", "4035788216094162944:0", "363"), ("2380", "1729382256911319040:67108992", "7038")},
       f"Y3 published C3 pairs == independent (got {pub_c3})")
    pub_c5 = {(d["row"], d["key"], d["partners"][0]["row"]) for d in pub["c5_class5842_dups"]}
    ok(pub_c5 == {("7026", "3459327463775010816:68719476736", "2328"),
                  ("7027", "1729945206864740352:128", "351"),
                  ("7038", "1729382256911319040:67108992", "2380")},
       f"Y3 published C5 pairs == independent (got {pub_c5})")
    c4 = pub["c4_class5596_next_lane"]
    ok(c4["dup_pairs"] == 0 and c4["rows"] == "2388-2443" and c4["n_rows"] == 56,
       "Y3 published C4 dup-zero rows 2388-2443 (56 rows)")
    ok(pub["c6_frontier_rle"] == [[2276, 2331, "4137"], [2332, 2387, "4725"],
                                  [2388, 2443, "5596"], [2444, 2499, "6239"],
                                  [2500, 2500, "7791"]], "Y3 published C6 frontier RLE")

    # ---- Y4: cross-verification against the 92nd-host duplicate-key map ----
    with open(map_path) as f:
        mlines = f.read().strip().split("\n")
    ok(mlines[0] == "lo,hi,row_count,rows,in_chain_r445end,in_chain_verdict,in_chain_nodes",
       "Y4 map header")
    map_groups = {}
    for l in mlines[1:]:
        p = l.split(",")
        key = (p[0], p[1])
        map_groups[key] = (int(p[2]), p[3])
    ok(len(map_groups) == 3597, f"Y4 map has 3597 dup keys (got {len(map_groups)})")
    # every independently-computed group must appear in the map with identical membership
    mism = []
    for (lo, hi), members in groups.items():
        mk = (lo, hi)
        if mk not in map_groups:
            mism.append(f"missing in map: {lo}:{hi}")
            continue
        cnt, rowsfield = map_groups[mk]
        map_rows = {}
        for part in rowsfield.split(";"):
            rid, cls = part.split(":")
            map_rows[rid] = cls
        if cnt != len(members) or set(map_rows) != set(members):
            mism.append(f"membership mismatch {lo}:{hi}: mine={sorted(members)} map={rowsfield}")
    ok(not mism, f"Y4 all 3597 independent dup groups match the 92nd-host map ({len(mism)} mismatches; first: {mism[:3]})")
    # and vice versa: no map key absent from my groups
    extra = [k for k in map_groups if k not in groups]
    ok(not extra, f"Y4 no map-only dup keys (extra: {extra[:3]})")
    # spot-verify the map's serving-class labels against the worklist
    rowclass = {x[0]: x[5] for x in rows}
    badlabels = []
    for (lo, hi), (cnt, rowsfield) in map_groups.items():
        for part in rowsfield.split(";"):
            rid, cls = part.split(":")
            if rowclass.get(rid) != cls:
                badlabels.append(f"{rid}: map says {cls}, worklist says {rowclass.get(rid)}")
    ok(not badlabels, f"Y4 map serving-class labels all match the pinned worklist (bad: {badlabels[:3]})")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"XCHECK_DUPHORIZON_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"XCHECK_DUPHORIZON_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
