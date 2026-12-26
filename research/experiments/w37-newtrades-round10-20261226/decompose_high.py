"""Round10 task-42 stage B: decompose every difference C1 xor C2 for pairs with
|C1 intersect C2| >= 150 into connected components of the bipartite line-
intersection graph. Each component is a verified trade (equal point incidence,
disjoint equal-size sides). Also enumerate every component-subset switch from C1
to detect intermediate m4 covers outside known27480 U new1670.
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = (1 << 400) - 1
LOW_BREAK = 24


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
    # independent wplane reconstruction used by round9 prep
    sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
    import orbit_search
    wl = [tuple(sorted(L)) for L in orbit_search.wplane.build(7)["iso_lines"]]
    assert [tuple(sorted(L)) for L in lines] == wl
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        assert len(L) == 8 and len(set(L)) == 8
        for p in L:
            assert 0 <= p < 400
            pt_lines[p].append(l)
    assert all(len(v) == 8 for v in pt_lines)
    return lines, pt_lines


def masks_of(idx):
    pm = nm = 0
    for l in idx:
        # caller decides side
        pass
    return pm, nm


def inc_counts(idx, lines):
    c = [0] * 400
    for l in idx:
        for p in lines[l]:
            c[p] += 1
    return c


def decompose(m1, m2, lines, pt_lines):
    p_mask = m1 & (FULL ^ m2)
    n_mask = m2 & (FULL ^ m1)
    a = p_mask.bit_count()
    assert n_mask.bit_count() == a
    assert p_mask & n_mask == 0
    P = [i for i in range(400) if (p_mask >> i) & 1]
    N = [i for i in range(400) if (n_mask >> i) & 1]
    # bipartite adjacency via shared points
    adjP = {l: set() for l in P}
    adjN = {l: set() for l in N}
    for p in range(400):
        inP = [l for l in pt_lines[p] if (p_mask >> l) & 1]
        inN = [l for l in pt_lines[p] if (n_mask >> l) & 1]
        if inP and inN:
            for l in inP:
                for r in inN:
                    # two distinct projective lines meet in at most one point
                    adjP[l].add(r)
                    adjN[r].add(l)
    seenP = set()
    seenN = set()
    comps = []
    for start in P:
        if start in seenP:
            continue
        stack = [("P", start)]
        cp, cn = [], []
        while stack:
            side, u = stack.pop()
            if side == "P":
                if u in seenP:
                    continue
                seenP.add(u)
                cp.append(u)
                stack += [("N", v) for v in adjP[u] if v not in seenN]
            else:
                if u in seenN:
                    continue
                seenN.add(u)
                cn.append(u)
                stack += [("P", v) for v in adjN[u] if v not in seenP]
        assert len(cp) == len(cn), (len(cp), len(cn))
        pm = nm = 0
        for l in cp:
            pm |= 1 << l
        for l in cn:
            nm |= 1 << l
        comps.append((pm, nm, len(cp), len(cn)))
    assert seenP == set(P) and seenN == set(N)
    # verify each component incidence equality and disjointness
    for pm, nm, ca, cb in comps:
        assert ca == cb and pm.bit_count() == ca and nm.bit_count() == cb
        assert pm & nm == 0
        ip = inc_counts([i for i in range(400) if (pm >> i) & 1], lines)
        inn = inc_counts([i for i in range(400) if (nm >> i) & 1], lines)
        assert ip == inn, "component not a trade"
        # any shared point between sides is allowed only within same component;
        # the global difference is a trade as both covers have loads 4
    ip = inc_counts(P, lines)
    inn = inc_counts(N, lines)
    assert ip == inn
    assert all(ip[p] in (0, 1, 2, 3, 4) for p in range(400))
    return a, comps, p_mask, n_mask


def comp_key(pm, nm):
    return (pm, nm) if pm < nm else (nm, pm)


def main():
    t0 = time.time()
    known = load_list(HERE / "known27480_masks.txt.gz")
    new = load_list(HERE / "new1670_masks.txt.gz")
    known_set = set(known)
    new_set = set(new)
    catalog = known_set | new_set
    assert len(catalog) == 29150
    lines, pt_lines = load_geo()
    print("geometry verified vs wplane; wall", round(time.time() - t0, 2), flush=True)
    # tracked base a24 trades canonical keys
    T = ROOT / "research/experiments/w37-trades25-20261226/output"
    base_keys = {}
    for name, fn in [("a24_first", "a24_normalized_hint.json"), ("a24_second", "a24_second_trade.json")]:
        d = json.load(open(T / fn))
        am = 0
        rm = 0
        for l in d["A"]:
            am |= 1 << int(l)
        for l in d["R"]:
            rm |= 1 << int(l)
        base_keys[name] = comp_key(am, rm)
    # Also a25/a28 tracked for reference
    ref_other = []
    for name, fn in [("a25", "a25_normalized_hint.json"), ("a28", "a28_trade.json")]:
        d = json.load(open(T / fn))
        # inspect keys lazily
        ref_other.append((name, d))
    records = []
    for fn, kind in [("high_pairs_nn.jsonl.gz", "new-new"), ("high_pairs_nk.jsonl.gz", "new-known")]:
        with gzip.open(HERE / fn, "rt") as f:
            for line in f:
                i, j, s, xh = json.loads(line)
                assert xh == f"{(new[i] ^ (known[j] if kind == 'new-known' else new[j])):x}"
                records.append((kind, i, j, s, int(xh, 16)))
    print("records", len(records), Counter((r[0], r[3]) for r in records), flush=True)
    all_trades = {}  # key -> dict(size, count, first, kinds set, orientations)
    partitions = Counter()
    pair_details = []
    outside = {}
    outside_events = []
    low_components = []
    for recno, (kind, i, j, s, x) in enumerate(records):
        m1 = new[i]
        m2 = known[j] if kind == "new-known" else new[j]
        assert (m1 ^ m2) == x and (m1 & m2).bit_count() == s and x.bit_count() == 400 - 2 * s
        a, comps, pmask, nmask = decompose(m1, m2, lines, pt_lines)
        assert a == 200 - s
        sizes = sorted([c[2] for c in comps], reverse=True)
        partitions[tuple(sizes)] += 1
        ckeys = [comp_key(pm, nm) for pm, nm, ca, cb in comps]
        cinfo = []
        for (pm, nm, ca, cb), key in zip(comps, ckeys):
            if key not in all_trades:
                tag = "new"
                if len(key) == 2 and ca == 24:
                    for bname, bkey in base_keys.items():
                        if key == bkey:
                            tag = bname
                all_trades[key] = {"size": ca, "count": 0, "first_kind": kind, "first_i": i, "first_j": j,
                                   "tag": tag, "p_mask_hex": f"{key[0]:x}", "n_mask_hex": f"{key[1]:x}"}
            all_trades[key]["count"] += 1
            cinfo.append({"size": ca, "key_index": len(all_trades) - 1})
            if ca < LOW_BREAK:
                low_components.append({"kind": kind, "i": i, "j": j, "s": s, "size": ca,
                                       "p_hex": f"{pm:x}", "n_hex": f"{nm:x}", "xor_hex": f"{x:x}"})
        # enumerate all component-subset neighbours of C1
        k = len(comps)
        intermediates = []
        for sub in range(1, (1 << k) - 1):
            m = m1
            for t in range(k):
                if (sub >> t) & 1:
                    m ^= comps[t][0] | comps[t][1]
            if m == m1 or m == m2:
                continue
            assert m.bit_count() == 200
            in_cat = m in catalog
            intermediates.append({"submask": sub, "in_catalog": in_cat})
            if not in_cat:
                if m not in outside:
                    # verify loads directly
                    idx = [u for u in range(400) if (m >> u) & 1]
                    cc = inc_counts(idx, lines)
                    assert len(idx) == 200 and all(v == 4 for v in cc)
                    outside[m] = {"mask_hex": f"{m:x}", "found_from_kind": kind, "i": i, "j": j,
                                  "pair_s": s, "component_sizes": sizes, "submask": sub}
                    outside_events.append({"kind": kind, "i": i, "j": j, "s": s, "mask_hex": f"{m:x}", "partitions": sizes})
        # store compact details only for interesting partitions or all
        pair_details.append({"kind": kind, "i": i, "j": j, "s": s, "a": a, "partitions": sizes,
                             "trades": [{"size": ca, "tag": all_trades[comp_key(pm, nm)]["tag"]} for pm, nm, ca, cb in comps],
                             "n_intermediates": len(intermediates),
                             "n_intermediates_outside": sum(1 for t in intermediates if not t["in_catalog"])})
        if (recno + 1) % 1000 == 0:
            print("decomp", recno + 1, "trades", len(all_trades), "outside", len(outside), "wall", round(time.time() - t0, 2), flush=True)
    print("decomposition done records", len(records), "distinct component trades", len(all_trades), "outside covers", len(outside), "wall", round(time.time() - t0, 2), flush=True)
    print("partitions:", flush=True)
    for k, v in sorted(partitions.items(), key=lambda kv: (-sum(kv[0]), kv[0])):
        print("  ", k, v, flush=True)
    # trade size histogram and tags
    size_hist = Counter(t["size"] for t in all_trades.values())
    print("distinct trade sizes:", dict(sorted(size_hist.items())), flush=True)
    print("tag histogram (distinct keys):", Counter(t["tag"] for t in all_trades.values()), flush=True)
    # tag by occurrences too
    occ_tags = Counter()
    for t in all_trades.values():
        occ_tags[t["tag"]] += t["count"]
    print("tag histogram (component occurrences):", occ_tags, flush=True)
    tag_by_size = defaultdict(Counter)
    for t in all_trades.values():
        tag_by_size[t["size"]][t["tag"]] += 1
    for sz in sorted(tag_by_size):
        print("  size", sz, dict(tag_by_size[sz]), flush=True)
    if low_components:
        print("!!! LOW COMPONENTS <24:", len(low_components), flush=True)
        json.dump(low_components, open(HERE / "low_component_trades.json", "w"), indent=1)
    # save all distinct trades sorted size then p/n hex
    trades_list = [{"trade_id": n, **t} for n, t in enumerate(all_trades.values())]
    with gzip.open(HERE / "distinct_trades.jsonl.gz", "wt") as f:
        for t in trades_list:
            f.write(json.dumps(t) + "\n")
    summary = {
        "records": len(records),
        "distinct_component_trades": len(all_trades),
        "trade_size_histogram_distinct": {str(k): v for k, v in sorted(size_hist.items())},
        "trade_tag_histogram_distinct": dict(Counter(t["tag"] for t in all_trades.values())),
        "trade_tag_histogram_occurrences": dict(occ_tags),
        "partitions": {"+".join(map(str, k)): v for k, v in sorted(partitions.items(), key=lambda kv: (-sum(kv[0]), kv[0]))},
        "base_a24_trade_keys": {k: [f"{v[0]:x}", f"{v[1]:x}"] for k, v in base_keys.items()},
        "low_components_below24": len(low_components),
        "outside_catalog_intermediate_covers": len(outside),
        "outside_events": len(outside_events),
        "records_with_outside_intermediate": sum(1 for p in pair_details if p["n_intermediates_outside"]),
        "seconds": round(time.time() - t0, 2),
    }
    json.dump(summary, open(HERE / "decompose_summary.json", "w"), indent=1)
    json.dump(pair_details, gzip.open(HERE / "pair_decomposition_details.json.gz", "wt"))
    json.dump(list(outside.values()), open(HERE / "new_intermediate_covers.json", "w"), indent=1)
    json.dump(outside_events, open(HERE / "new_intermediate_events.json", "w"), indent=1)
    if outside:
        with gzip.open(HERE / "new_intermediate_masks.txt.gz", "wt") as f:
            for m in sorted(outside):
                f.write(f"{m:x}\n")
        print("!!! NEW COVERS VIA INTERMEDIATE SWITCHING:", len(outside), flush=True)
        for m, info in list(outside.items())[:10]:
            print("   ", info["mask_hex"], info["found_from_kind"], info["i"], info["j"], info["pair_s"], info["component_sizes"], flush=True)
    print("wall", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
