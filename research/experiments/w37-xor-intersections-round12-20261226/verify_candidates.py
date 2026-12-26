"""Round12 verification of all high-overlap m4 pairs from scan_pairs.exe.

For each unordered pair (A,B) of 200-line m4 covers with |A cap B| >= 150,
compute the exact intersection point-load distribution on all 400 points.
Theory: if c_p = |A_p cap B_p| == 3 for every point p then
  |A cap B| = 150, A\\B and B\\A each 50 lines with all point loads 1,
  H = A xor B has 100 lines with all point loads 2  => a valid 2-cover.
Every s=150 pair is checked for exactly this condition. Any hit is fully
re-verified, profiled against the three known 2-cover profiles, and tested
for direct membership in the reconstructed known1428 covers.

Outputs (scratch only):
  output/candidate_results.json   summary + positive records
  output/positives.jsonl          one record per new 2-cover candidate (if any)
"""
from __future__ import annotations
import gzip, json, struct, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
CLASSES = ["known", "r9new", "gen2", "r11new", "r10out_extra"]
RAW = ["known", "r9new", "r10new1670", "gen2", "r11new", "r10out174",
       "r10tradeout", "r10extra12", "y0recomb"]
KNOWN_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}
POINT_MASKS = None
ADJ = None


def load_geometry():
    global POINT_MASKS, ADJ
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    through = [list(x) for x in geo["lines_through"]]
    POINT_MASKS = [sum(1 << li for li in through[p]) for p in range(400)]
    assert all(len(through[p]) == 8 for p in range(400))
    # Closed line-collinearity mask including self (57 bits), as profile_new.py.
    adj = [0] * 400
    for i in range(400):
        si = set(lines[i])
        m = 0
        for j in range(400):
            if si & set(lines[j]):
                m |= 1 << j
        assert m.bit_count() == 57
        adj[i] = m
    ADJ = adj


def load_universe():
    raw = open(OUT / "masks.bin", "rb").read()
    n = struct.unpack_from("<I", raw, 0)[0]
    masks = [int.from_bytes(raw[4 + 56 * i:4 + 56 * (i + 1)], "little") for i in range(n)]
    meta = json.load(open(OUT / "pools.json"))
    pools = {}
    for k, info in meta["raw_pools"].items():
        arr = set()
        with gzip.open(ROOT / "research/experiments" / info["path"], "rt") as f:
            for line in f:
                s = line.strip()
                if s:
                    arr.add(int(s.split()[-1], 16))
        pools[k] = arr
    cls = []
    rawbits = []
    for m in masks:
        if m in pools["known"]:
            c = "known"
        elif m in pools["r9new"]:
            c = "r9new"
        elif m in pools["gen2"]:
            c = "gen2"
        elif m in pools["r11new"]:
            c = "r11new"
        else:
            c = "r10out_extra"
            assert m in pools["r10out174"]
        cls.append(c)
        b = 0
        for j, k in enumerate(RAW):
            if m in pools[k]:
                b |= 1 << j
        rawbits.append(b)
    return masks, cls, rawbits, meta


def load_pairs():
    raw = open(OUT / "pairs_sge150.bin", "rb").read()
    cnt = struct.unpack_from("<Q", raw, 0)[0]
    assert len(raw) == 8 + 12 * cnt
    ii = [0] * cnt
    jj = [0] * cnt
    ss = [0] * cnt
    for k in range(cnt):
        i, j, s, _ = struct.unpack_from("<IIHH", raw, 8 + 12 * k)
        ii[k] = i
        jj[k] = j
        ss[k] = s
    return ii, jj, ss


def loads_of(mask):
    return [(mask & pm).bit_count() for pm in POINT_MASKS]


def raw_pair_counts(rawbits, ii, jj, indices):
    """For each unordered raw-pool pair (P,Q), count pairs {A,B} with
    (A in P and B in Q) or (A in Q and B in P). If both A,B are in both P,Q,
    still one pair."""
    out = Counter()
    for k in indices:
        S1 = {RAW[a] for a in range(len(RAW)) if (rawbits[ii[k]] >> a) & 1}
        S2 = {RAW[a] for a in range(len(RAW)) if (rawbits[jj[k]] >> a) & 1}
        hit = set()
        for p in S1:
            for q in S2:
                hit.add(tuple(sorted((p, q))))
        for p in S2:
            for q in S1:
                hit.add(tuple(sorted((p, q))))
        for key in hit:
            out[key] += 1
    return out


def profile_2cover(H):
    """Exact common.py profile of a line-side 100-line 2-cover."""
    ids = [i for i in range(400) if (H >> i) & 1]
    assert len(ids) == 100
    degs = Counter()
    h_adj = Counter()
    h_non = Counter()
    for x, u in enumerate(ids):
        # common.py adj[u] excludes u itself. nu = selected lines meeting u.
        nu = (ADJ[u] & H) & ~(1 << u)
        degs[nu.bit_count()] += 1
        for v in ids[x + 1:]:
            # common.py: c = (nu & adj[v] & maskS).bit_count(); adj[v] excludes v.
            # Our ADJ is the closed neighbourhood (includes self), so remove v.
            # nu already excludes u (and contains v when adjacent); u is in ADJ[v]
            # but not in nu. Hence both endpoints are excluded, matching common.py.
            c = (nu & ADJ[v] & H & ~(1 << v)).bit_count()
            if (nu >> v) & 1:
                h_adj[c] += 1
            else:
                h_non[c] += 1
    compact = {int(k): int(v) for k, v in sorted(h_non.items()) if v}
    label = "NEW_profile"
    for name, prof in KNOWN_PROFILES.items():
        if compact == prof:
            label = name
            break
    return {
        "skew_common_neighbor_hist": {str(k): v for k, v in sorted(h_non.items())},
        "compact": {str(k): v for k, v in compact.items()},
        "adjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_adj.items())},
        "degree_histogram": {str(k): v for k, v in sorted(degs.items())},
        "adjacent_pair_count": sum(h_adj.values()),
        "nonadjacent_pair_count": sum(h_non.values()),
        "profile_label_vs_known3": label,
    }


def main():
    t0 = time.time()
    load_geometry()
    masks, cls, rawbits, meta = load_universe()
    print(f"universe {len(masks)} loaded in {time.time()-t0:.1f}s", flush=True)
    ii, jj, ss = load_pairs()
    print(f"pairs s>=150: {len(ss)}", flush=True)
    # sanity: no input duplicates and indices contain no self pairs
    assert len(set(masks)) == len(masks)
    assert all(ii[k] < jj[k] for k in range(len(ss)))

    # High-overlap histogram by partition-class pair and size.
    by_cls_size = {s: Counter() for s in range(150, 201)}
    for k in range(len(ss)):
        s = ss[k]
        key = tuple(sorted((cls[ii[k]], cls[jj[k]]), key=CLASSES.index))
        by_cls_size[s][key] += 1
    s150_idx = [k for k in range(len(ss)) if ss[k] == 150]

    # Verify every s=150 pair.
    sig_counts = Counter()
    class_sig_counts = defaultdict(Counter)
    positives = []
    nonconst_examples = {}
    for k in s150_idx:
        i, j = ii[k], jj[k]
        A, B = masks[i], masks[j]
        M = A & B
        assert M.bit_count() == 150
        loads = loads_of(M)
        assert sum(loads) == 1200
        hist = tuple(sorted(Counter(loads).items()))
        sig_counts[hist] += 1
        ckey = tuple(sorted((cls[i], cls[j]), key=CLASSES.index))
        class_sig_counts[ckey][hist] += 1
        if len(hist) == 1 and hist[0][0] == 3:
            H = A ^ B
            L = loads_of(H)
            X = A ^ M  # A\B
            Y = B ^ M  # B\A
            LX = loads_of(X)
            LY = loads_of(Y)
            ok = (H.bit_count() == 100 and all(x == 2 for x in L)
                  and X.bit_count() == 50 and all(x == 1 for x in LX)
                  and Y.bit_count() == 50 and all(x == 1 for x in LY))
            rec = {
                "i": i, "j": j, "class_A": cls[i], "class_B": cls[j],
                "A_hex": format(A, "0100x"), "B_hex": format(B, "0100x"),
                "intersection_hex": format(M, "0100x"),
                "H_xor_hex": format(H, "0100x"),
                "A_minus_B_hex": format(X, "0100x"),
                "B_minus_A_hex": format(Y, "0100x"),
                "intersection_size": 150,
                "intersection_load_hist": {str(3): 400},
                "H_size": H.bit_count(),
                "H_load_hist": dict(sorted(Counter(L).items())),
                "A_minus_B_size": X.bit_count(),
                "A_minus_B_load_hist": dict(sorted(Counter(LX).items())),
                "B_minus_A_size": Y.bit_count(),
                "B_minus_A_load_hist": dict(sorted(Counter(LY).items())),
                "verified_2cover": bool(ok),
            }
            pr = profile_2cover(H)
            rec["profile"] = pr
            y0 = json.load(open(Y0_PATH))
            assert y0["side"] == "line" and y0["size"] == 100
            Y0mask = sum(1 << int(l) for l in y0["solution"])
            rec["overlap_Y0"] = (H & Y0mask).bit_count()
            rec["H_in_universe_m4"] = H in set(masks)
            k1428_path = OUT / "known1428_masks.json"
            if k1428_path.exists():
                k1428 = {int(x, 16) for x in json.load(open(k1428_path))["mask_hex"]}
                rec["direct_in_known1428"] = H in k1428
                rec["known1428_size"] = len(k1428)
            else:
                rec["direct_in_known1428"] = None
            positives.append(rec)
        elif hist not in nonconst_examples:
            nonconst_examples[hist] = (i, j)

    raw150 = raw_pair_counts(rawbits, ii, jj, s150_idx)
    rawany = raw_pair_counts(rawbits, ii, jj, range(len(ss)))

    result = {
        "universe_n": len(masks),
        "partition_classes": meta["partition_classes"],
        "pairs_ge150_total": len(ss),
        "pairs_s150_total": len(s150_idx),
        "constant3_pairs": len(positives),
        "verified_new_2covers_from_xor": sum(1 for p in positives if p["verified_2cover"]),
        "positives": positives,
        "s150_load_signature_counts": {
            "; ".join(f"{a}:{b}" for a, b in h): c
            for h, c in sorted(sig_counts.items(), key=lambda kv: (-kv[1], kv[0]))
        },
        "s150_distinct_load_signatures": len(sig_counts),
        "s150_nonconstant_signature_examples": {
            "; ".join(f"{a}:{b}" for a, b in h): list(ex)
            for h, ex in nonconst_examples.items()
        },
        "s150_class_pair_counts": {
            f"{a} x {b}": sum(class_sig_counts[tuple(sorted((a, b), key=CLASSES.index))].values())
            for ia, a in enumerate(CLASSES) for b in CLASSES[ia:]
        },
        "s150_by_class_pair_and_signature": {
            f"{a} x {b}": {
                "total": sum(class_sig_counts[tuple(sorted((a, b), key=CLASSES.index))].values()),
                "signatures": {
                    "; ".join(f"{x}:{y}" for x, y in h): c
                    for h, c in sorted(class_sig_counts[tuple(sorted((a, b), key=CLASSES.index))].items(),
                                       key=lambda kv: (-kv[1], kv[0]))
                },
            }
            for ia, a in enumerate(CLASSES) for b in CLASSES[ia:]
            if sum(class_sig_counts[tuple(sorted((a, b), key=CLASSES.index))].values())
        },
        "s150_raw_pool_pair_counts": {" x ".join(k): v for k, v in sorted(raw150.items())},
        "sge150_raw_pool_pair_counts": {" x ".join(k): v for k, v in sorted(rawany.items())},
        "by_size_by_class_pair": {
            str(s): {" x ".join(k): v for k, v in sorted(by_cls_size[s].items())}
            for s in range(150, 201) if by_cls_size[s]
        },
        "elapsed_s": round(time.time() - t0, 2),
    }
    json.dump(result, open(OUT / "candidate_results.json", "w"), indent=1)
    with open(OUT / "positives.jsonl", "w") as f:
        for rec in positives:
            f.write(json.dumps(rec) + "\n")
    print(f"constant3 pairs = {len(positives)}; verified new 2covers = {result['verified_new_2covers_from_xor']}")
    print(f"s150 distinct load signatures = {len(sig_counts)}")
    for h, c in sorted(sig_counts.items(), key=lambda kv: -kv[1])[:20]:
        print(f"  {c:6d}  {h}")
    print("s150 class pairs:", result["s150_class_pair_counts"])
    print(f"elapsed {result['elapsed_s']}s")


if __name__ == "__main__":
    main()
