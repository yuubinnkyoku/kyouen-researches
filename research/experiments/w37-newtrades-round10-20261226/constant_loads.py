"""Round10 task-42 stage C: exact constant point-load tests.

For two m4 covers A,B (each point load4), an intersection load constant r implies
|A cap B| = 50 r, r in {0,1,2,3,4}. We test every pair in the new1670 vs known27480
and new vs new scans at s in {50,100,150}; s=0 pairs are complement pairs (r=0
trivially). s=200 identical pairs are excluded by i<j / disjoint catalog sets.

Derived objects for a constant-r intersection, r=1,2,3:
  both = A cap B (load r), neither = complement(A cup B) (load r),
  A-only=B-only (each load 4-r), XOR=A triangle B (load 8-2r),
  complement(XOR)=both cup neither (load 2r).
Every constant r=1,2,3 hit yields explicit 100-line 2-cover candidate(s):
  r=1: complement(XOR),  r=2: both and neither,  r=3: XOR.

Also scans new m4 covers (and known catalog for completeness) against the tracked
2-cover Y0: overlap s => constant intersection r only possible s=50/r=1
(s=100 would mean Y0 subset A and r=2); s=50 yields A triangle Y0 (size200, load4)
candidate m4 covers. All hits independently verified by point loads.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = (1 << 400) - 1
SATCL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"


def load_list(path):
    out = []
    with gzip.open(path, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(int(s, 16))
    return out


def load_geo():
    geo = json.load(open(ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 and len(set(L)) == 8 for L in lines)
    return lines


def load_counts(mask, lines):
    c = [0] * 400
    x = mask
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        x ^= lsb
        for p in lines[i]:
            c[p] += 1
    return c


def is_const(mask, r, lines8, cnt):
    """True iff all 400 point loads of line mask equal r. Uses rollback counter."""
    x = mask
    processed = []
    ok = True
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        x ^= lsb
        processed.append(i)
        for p in lines8[i]:
            v = cnt[p] + 1
            cnt[p] = v
            if v > r:
                ok = False
        if not ok:
            break
    if ok:
        # sum of loads = 8*|mask| = 400*r by caller's size condition, all <=r => all ==r
        pass
    else:
        # rollback all increments (including remainder of overflowing line, which
        # was still incremented in the loop above)
        pass
    # reset counts for processed lines
    for j in processed:
        for p in lines8[j]:
            cnt[p] -= 1
    return ok


def verify_mask(mask, lines, expect_size, expect_load_set):
    idx = []
    x = mask
    while x:
        lsb = x & -x
        idx.append(lsb.bit_length() - 1)
        x ^= lsb
    c = [0] * 400
    for i in idx:
        for p in lines[i]:
            c[p] += 1
    hist = Counter(c)
    return {"size": len(idx), "expect_size": expect_size, "load_hist": {str(k): v for k, v in sorted(hist.items())},
            "valid": len(idx) == expect_size and set(hist) == set(expect_load_set) and all(v == expect_load_set for v in hist.values())}


def record_hit(kind, i, j, s, m1, m2, lines, lines8, mode, catalog, results):
    inter = m1 & m2
    union = m1 | m2
    xor = m1 ^ m2
    neither = FULL ^ union
    assert inter.bit_count() == s and xor.bit_count() == 400 - 2 * s
    assert neither.bit_count() == 400 - union.bit_count()
    r = s // 50
    assert r == (m1.bit_count() and 1) * r  # noop
    vc = load_counts(m1, lines)
    assert all(v == 4 for v in vc)
    vc = load_counts(m2, lines)
    if mode == "m4-m4":
        assert all(v == 4 for v in vc)
    else:
        assert all(v == 2 for v in vc)
    ic = load_counts(inter, lines)
    assert set(ic) == {r}, ("intersection not constant", set(ic))
    nc = load_counts(neither, lines)
    assert set(nc) == {r}, ("neither not constant", set(nc))
    xc = load_counts(xor, lines)
    assert set(xc) == {8 - 2 * r}, ("xor not constant", set(xc))
    uc = load_counts(union, lines)
    assert set(uc) == {8 - r}, ("union not constant", set(uc))
    hit = {"kind": kind, "mode": mode, "i": i, "j": j, "s": s, "const_intersection_load": r,
           "masks": {"intersection": f"{inter:x}", "xor": f"{xor:x}", "union": f"{union:x}", "neither": f"{neither:x}"},
           "derived_sizes": {"intersection": inter.bit_count(), "xor": xor.bit_count(), "union": union.bit_count(), "neither": neither.bit_count()},
           "load_hist_intersection": {str(k): v for k, v in sorted(Counter(ic).items())},
           "load_hist_xor": {str(k): v for k, v in sorted(Counter(xc).items())},
           "load_hist_union": {str(k): v for k, v in sorted(Counter(uc).items())},
           "load_hist_neither": {str(k): v for k, v in sorted(Counter(nc).items())},
           "m1_hex": f"{m1:x}", "m2_hex": f"{m2:x}"}
    # 2-cover candidates
    cands = []
    if mode == "m4-m4":
        if r == 1:
            cands.append(("complement_xor", FULL ^ xor, "r1: both+neither"))
            hit["spreads"] = {"intersection": f"{inter:x}", "neither": f"{neither:x}"}
            hit["spread_verification"] = {"intersection": verify_mask(inter, lines, 50, [1]), "neither": verify_mask(neither, lines, 50, [1])}
        elif r == 2:
            cands.append(("intersection", inter, "r2: both"))
            cands.append(("neither", neither, "r2: neither"))
            cands.append(("complement_xor_m4", FULL ^ xor, "r2: complement xor is m4"))
        elif r == 3:
            cands.append(("xor", xor, "r3: A-only+B-only"))
            hit["spread_verification"] = {"neither": verify_mask(neither, lines, 50, [1])}
    else:  # m4 vs Y0 m2
        if r == 1:
            cands.append(("xor_m4", xor, "m4 xor Y0 with spread intersection"))
            cands.append(("complement_xor_m4", FULL ^ xor, "complement of xor m4"))
            hit["spread_verification"] = {"intersection": verify_mask(inter, lines, 50, [1]), "neither": verify_mask(neither, lines, 100, [2])}
    hit["candidates"] = []
    for cname, cmask, desc in cands:
        if "m4" in cname:
            vm = verify_mask(cmask, lines, 200, [4])
            assert vm["valid"], vm
            incat = cmask in catalog
            hit["candidates"].append({"type": cname, "desc": desc, "mask_hex": f"{cmask:x}", "verify": vm, "in_known_or_new_catalog": incat})
            if not incat:
                results["outside_catalog_m4"].setdefault(cmask, {"mask_hex": f"{cmask:x}", "found_from": [kind, i, j, s, cname]})
        else:
            vm = verify_mask(cmask, lines, 100, [2])
            assert vm["valid"], vm
            # compare to tracked m4 catalogs irrelevant; record 2cover certificate
            results["new_2covers"].setdefault(cmask, {"mask_hex": f"{cmask:x}", "found_from": [kind, i, j, s, cname], "verify": vm})
    results["hits"].append(hit)


def main():
    t0 = time.time()
    known = load_list(HERE / "known27480_masks.txt.gz")
    new = load_list(HERE / "new1670_masks.txt.gz")
    known_set = set(known)
    new_set = set(new)
    catalog = known_set | new_set
    lines = load_geo()
    lines8 = [tuple(L) for L in lines]
    print("loaded", len(known), len(new), flush=True)
    results = {"hits": [], "new_2covers": {}, "outside_catalog_m4": {}}
    cnt = [0] * 400
    # --- new-new pairs ---
    stats_nn = {"s0": 0, "s50": 0, "s100": 0, "s150": 0}
    for i in range(len(new)):
        mi = new[i]
        for j in range(i + 1, len(new)):
            mj = new[j]
            s = (mi & mj).bit_count()
            if s in (50, 100, 150):
                stats_nn[f"s{s}"] += 1
                r = s // 50
                if is_const(mi & mj, r, lines8, cnt):
                    record_hit("new-new", i, j, s, mi, mj, lines, lines8, "m4-m4", catalog, results)
            elif s == 0:
                stats_nn["s0"] += 1
                assert (mi ^ mj) == FULL
    print("nn constant scan done", stats_nn, "wall", round(time.time() - t0, 2), "hits", len(results["hits"]), flush=True)
    # --- Y0 diagnostics: new-Y0 and known-Y0 ---
    y0_lines = [int(l) for l in json.load(open(SATCL))["solution"]]
    y0 = 0
    for l in y0_lines:
        y0 |= 1 << l
    assert y0.bit_count() == 100
    y0c = load_counts(y0, lines)
    assert all(v == 2 for v in y0c) and len(set(y0c)) == 1
    results["Y0"] = {"mask_hex": f"{y0:x}", "size": 100, "loads_all": 2, "source": str(SATCL)}
    for label, masks in (("new-Y0", new), ("known-Y0", known)):
        ov = Counter()
        hits_y0 = []
        for i, m in enumerate(masks):
            s = (m & y0).bit_count()
            ov[s] += 1
            if s == 50:
                if is_const(m & y0, 1, lines8, cnt):
                    record_hit(label, i, -1, 50, m, y0, lines, lines8, "m4-m2", catalog, results)
                    hits_y0.append(i)
        results[label] = {"overlap_hist": {str(k): v for k, v in sorted(ov.items())}, "min": min(ov), "max": max(ov),
                          "count_s50_constant_hits_indices": hits_y0}
        print(label, "overlap range", min(ov), max(ov), "s50 count", ov.get(50, 0), "constant hits", len(hits_y0), "wall", round(time.time() - t0, 2), flush=True)
    # --- new-known pairs ---
    stats_nk = {"s50": 0, "s100": 0, "s150": 0}
    for i in range(len(new)):
        mi = new[i]
        hflag = False
        for j, k in enumerate(known):
            s = (mi & k).bit_count()
            if s in (50, 100, 150):
                stats_nk[f"s{s}"] += 1
                r = s // 50
                if is_const(mi & k, r, lines8, cnt):
                    record_hit("new-known", i, j, s, mi, k, lines, lines8, "m4-m4", catalog, results)
                    hflag = True
        if (i + 1) % 100 == 0:
            print("nk constant progress", i + 1, "wall", round(time.time() - t0, 2), "hits", len(results["hits"]), flush=True)
    print("nk constant scan done", stats_nk, "wall", round(time.time() - t0, 2), "hits", len(results["hits"]), flush=True)
    results["stats"] = {"nn": stats_nn, "nk": stats_nk}
    results["seconds"] = round(time.time() - t0, 2)
    results["new_2cover_count"] = len(results["new_2covers"])
    results["outside_catalog_m4_count"] = len(results["outside_catalog_m4"])
    json.dump(results, open(HERE / "constant_load_results.json", "w"), indent=1)
    for key, fn in (("new_2covers", "new_2covers_masks.txt.gz"), ("outside_catalog_m4", "outside_catalog_m4_masks.txt.gz")):
        if results[key]:
            with gzip.open(HERE / fn, "wt") as f:
                for m in sorted(results[key]):
                    f.write(f"{m:x}\n")
    print("SUMMARY hits", len(results["hits"]), "new2covers", results["new_2cover_count"], "outside m4", results["outside_catalog_m4_count"], flush=True)
    for h in results["hits"]:
        print("HIT", h["kind"], h["i"], h["j"], "s", h["s"], "r", h["const_intersection_load"], [(c["type"], c.get("mask_hex", "")[:16], c.get("in_known_or_new_catalog")) for c in h["candidates"]], flush=True)
    print("wall", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
