"""Round9 randomized symplectic-image trade-switching sweep.

For random g in Sp(4,7) (random walk of symplectic transvections on the 400
isotropic lines), map both sides of both tracked indecomposable a24 trades and
test against every distinct cover in the maximal tracked m4 catalog (closed
known sources, complements added; see catalog_round9.py).

A switch is found iff for some catalog cover C and trade side pair (A,R):
   R^g subset C and A^g cap C = empty  -> C' = (C - R^g) + A^g, or
   A^g subset C and R^g cap C = empty  -> C' = (C - A^g) + R^g.
Candidate covers containing one side are obtained by intersecting per-line
Python-int bitsets over catalog cover IDs; the opposite disjointness is then
checked exactly. Every valid switch is re-validated against geometry and
looked up in the catalog.
"""
from __future__ import annotations
import argparse, json, random, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRADE1 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
TRADE2 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_second_trade.json"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"


def load_masks():
    arr = np.load(HERE / "catalog27426_masks.npy")
    masks = []
    for row in arr:
        m = 0
        for w in range(7):
            m |= int(row[w]) << (64 * w)
        masks.append(m)
    return masks


def build_incidence(masks):
    n = len(masks)
    nb = (n + 7) // 8
    bits = [bytearray(nb) for _ in range(400)]
    for i, m in enumerate(masks):
        x = m
        bi = i >> 3
        bit = 1 << (i & 7)
        while x:
            lsb = x & -x
            l = lsb.bit_length() - 1
            bits[l][bi] |= bit
            x ^= lsb
    contains = [int.from_bytes(b, "little") for b in bits]
    return contains


def loads(mask, lines):
    ld = [0] * 400
    x = mask
    cnt = 0
    while x:
        lsb = x & -x
        l = lsb.bit_length() - 1
        cnt += 1
        for p in lines[l]:
            ld[p] += 1
        x ^= lsb
    return cnt, ld


def side_ok(S, lines):
    if len(set(S)) != len(S):
        return False
    inc = Counter()
    for l in S:
        for p in lines[l]:
            inc[p] += 1
    return all(v == 1 for v in inc.values())


def validate_switch(C, Aimg, Rimg, orient, lines, mask_to_id):
    """C cover; orient=='R_in_C' means Rimg subset C and Aimg disjoint C."""
    if orient == "R_in_C":
        remove, add = Rimg, Aimg
    else:
        remove, add = Aimg, Rimg
    rm = sum(1 << l for l in remove)
    am = sum(1 << l for l in add)
    assert (C & rm) == rm and (C & am) == 0
    Cnew = (C & ~rm) | am
    assert Cnew != C and Cnew.bit_count() == 200
    cnt, ld = loads(Cnew, lines)
    cover_ok = cnt == 200 and all(v == 4 for v in ld)
    cntC, ldC = loads(C, lines)
    orig_cover_ok = cntC == 200 and all(v == 4 for v in ldC)
    sideA_ok, sideR_ok = side_ok(add, lines), side_ok(remove, lines)
    # equal point incidences of both image sides (trade property)
    incA = Counter(); incR = Counter()
    for l in add:
        incA.update(lines[l])
    for l in remove:
        incR.update(lines[l])
    trade_ok = incA == incR
    return dict(orient=orient, remove=remove, add=add, Cnew_hex=hex(Cnew),
                Cnew_lines=sorted(i for i in range(400) if (Cnew >> i) & 1),
                Cnew_count=Cnew.bit_count(), new_load4_all=cover_ok,
                C_load4_all=orig_cover_ok, add_side_partial_spread=sideA_ok,
                remove_side_partial_spread=sideR_ok, image_sides_trade_equal=trade_ok,
                Cnew_in_catalog=(Cnew in mask_to_id), Cnew_catalog_id=mask_to_id.get(Cnew))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=10000)
    ap.add_argument("--walk", type=int, default=16)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--tag", default="run")
    ap.add_argument("--identity-check", action="store_true")
    ap.add_argument("--progress", type=int, default=50000)
    args = ap.parse_args()

    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    d1 = json.load(open(TRADE1)); d2 = json.load(open(TRADE2))
    A1, R1, A2, R2 = d1["A"], d1["R"], d2["A"], d2["R"]
    rowA1 = (A1, R1); rowA2 = (A2, R2)
    masks = load_masks()
    n = len(masks)
    mask_to_id = {m: i for i, m in enumerate(masks)}
    ALL = (1 << n) - 1
    contains = build_incidence(masks)
    print(f"catalog={n} incidence built in {time.time()-t0:.2f}s", flush=True)
    P = np.load(HERE / "transvections_2400x400.npy").tolist()
    print(f"perms loaded {time.time()-t0:.2f}s", flush=True)

    hits = []
    stats = {k: 0 for k in ("contain_R1", "contain_A1", "contain_R2", "contain_A2",
                            "g_contain_R1", "g_contain_A1", "g_contain_R2", "g_contain_A2",
                            "valid_switches")}
    max_cand = {k: 0 for k in ("R1", "A1", "R2", "A2")}

    def process(img4, desc):
        # img4: (A1,R1,A2,R2) images under same g
        a1, r1, a2, r2 = img4
        nonlocal hits
        for key, inside, outside in (("R1", r1, a1), ("A1", a1, r1), ("R2", r2, a2), ("A2", a2, r2)):
            c = ALL
            for l in inside:
                c &= contains[l]
                if not c:
                    break
            if not c:
                continue
            bc = c.bit_count()
            stats["contain_" + key] += bc
            stats["g_contain_" + key] += 1
            if bc > max_cand[key]:
                max_cand[key] = bc
            cm = c
            while cm:
                lsb = cm & -cm
                idx = lsb.bit_length() - 1
                cm ^= lsb
                C = masks[idx]
                if C & sum(1 << l for l in outside):
                    continue
                trade = key[1]
                Aimp, Rimp = (a1, r1) if trade == "1" else (a2, r2)
                orient = "R_in_C" if key[0] == "R" else "A_in_C"
                v = validate_switch(C, Aimp, Rimp, orient, lines, mask_to_id)
                v.update(g=desc, trade=trade, catalog_cover_id=idx, catalog_cover_hex=hex(C),
                         catalog_cover_lines=sorted(i for i in range(400) if (C >> i) & 1))
                hits.append(v)
                stats["valid_switches"] += 1
                print("VALID_SWITCH", json.dumps({k: v[k] for k in ("g", "trade", "orient", "catalog_cover_id", "Cnew_count", "new_load4_all", "Cnew_in_catalog", "Cnew_catalog_id")}), flush=True)
                (HERE / f"hits_{args.tag}.json").write_text(json.dumps(hits, indent=1))

    if args.identity_check:
        print("identity applicability check on maximal catalog:", flush=True)
        process((A1, R1, A2, R2), {"type": "identity"})
        print("identity done, stats:", {k: stats[k] for k in stats if k.startswith(("contain", "valid"))}, flush=True)

    rng = random.Random(args.seed)
    getbits = rng.getrandbits
    W = args.walk
    for s in range(args.samples):
        a1, r1, a2, r2 = A1[:], R1[:], A2[:], R2[:]
        seq = [getbits(16) % 2400 for _ in range(W)]
        for ti in seq:
            row = P[ti]
            a1 = [row[x] for x in a1]
            r1 = [row[x] for x in r1]
            a2 = [row[x] for x in a2]
            r2 = [row[x] for x in r2]
        process((a1, r1, a2, r2), {"type": "walk", "seed": args.seed, "walk": W, "tseq": seq})
        if args.progress and (s + 1) % args.progress == 0:
            el = time.time() - t0
            print(f"progress {s+1}/{args.samples} elapsed={el:.1f}s rate={(s+1)/el:.0f}/s stats={stats}", flush=True)
    el = time.time() - t0
    out = dict(samples=args.samples, walk=W, seed=args.seed, catalog_size=n,
               elapsed_s=el, rate_per_s=args.samples / el,
               stats=stats, max_candidates=max_cand, n_hits=len(hits),
               hits=[{k: v for k, v in h.items() if k not in ("Cnew_lines", "catalog_cover_lines")} for h in hits])
    (HERE / f"result_{args.tag}.json").write_text(json.dumps(out, indent=1))
    print("DONE", json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
