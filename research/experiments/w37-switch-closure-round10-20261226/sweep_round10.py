"""Round10 randomized symplectic-image trade-switching sweep against the
AUGMENTED source catalog = maximal known 27,480 masks UNION round9 new 1,670
masks = 29,150 masks (complement closed).

For each random g in Sp(4,7) (length-W walk of uniform symplectic
transvections on the 400 isotropic lines) map both sides of both tracked a=24
trades afresh, and test every augmented source cover C:
   R^g subset C and A^g cap C = empty  -> C' = (C - R^g) + A^g, or
   A^g subset C and R^g cap C = empty  -> C' = (C - A^g) + R^g.
Containment uses exact big-int per-line incidence bitsets over cover ids.
Events with C' outside the augmented catalog are second-generation new m4
covers; events with C' already in the augmented catalog are rediscoveries
(closure stability / returns).

Fast mode: hits are appended as JSONL; no per-hit rewrite. All events are
independently re-verified later by analyze_round10.py. g sequences are stored
in every event.
"""
from __future__ import annotations
import argparse, json, random, sys, time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRADE1 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
TRADE2 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_second_trade.json"
FULL = (1 << 400) - 1
N_KNOWN = 27480
N_R9 = 1670
N_AUG = N_KNOWN + N_R9


def load_masks(name):
    arr = np.load(HERE / name)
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
    return [int.from_bytes(b, "little") for b in bits]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=10000)
    ap.add_argument("--walk", type=int, default=16)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--tag", default="run")
    ap.add_argument("--progress", type=int, default=5000)
    ap.add_argument("--identity-check", action="store_true")
    ap.add_argument("--extra-masks", action="append", default=[],
                    help="optional .txt mask files (hex per line) appended to the source catalog")
    args = ap.parse_args()

    t0 = time.time()
    d1 = json.load(open(TRADE1)); d2 = json.load(open(TRADE2))
    A1, R1, A2, R2 = d1["A"], d1["R"], d2["A"], d2["R"]
    masks = load_masks("augmented29150_masks.npy")
    assert len(masks) == N_AUG
    # IMPORTANT: augmented29150_masks.npy is sorted by numeric mask value, so
    # round9 and known rows are interleaved; region must be tested by value.
    known_masks = set(load_masks("known27480_masks.npy"))
    assert len(known_masks) == N_KNOWN
    r9_masks = set(load_masks("new1670_masks.npy"))
    assert len(r9_masks) == N_R9 and not (known_masks & r9_masks)
    assert known_masks | r9_masks == set(masks)

    def region_of(mask):
        if mask in known_masks:
            return "known"
        if mask in r9_masks:
            return "round9"
        return "extra"
    for p in args.extra_masks:
        with open(p) as f:
            extra = [int(line.strip(), 16) for line in f if line.strip()]
        present = set(masks)
        add = [m for m in extra if m not in present]
        masks.extend(add)
        print(f"extra masks from {p}: {len(extra)} read, {len(add)} appended", flush=True)
    n = len(masks)
    mask_to_id = {m: i for i, m in enumerate(masks)}
    assert len(mask_to_id) == n
    ALL = (1 << n) - 1
    contains = build_incidence(masks)
    P = np.load(HERE / "transvections_2400x400.npy").tolist()
    print(f"sources={n} (known={N_KNOWN}, round9={N_R9}, extra={n - N_AUG}) incidence+perms ready in {time.time()-t0:.2f}s", flush=True)

    hit_path = HERE / f"hits_{args.tag}.jsonl"
    # fresh run: overwrite any same-tag output
    hit_path.write_text("")
    stats = {k: 0 for k in ("contain_R1", "contain_A1", "contain_R2", "contain_A2",
                            "g_contain_R1", "g_contain_A1", "g_contain_R2", "g_contain_A2",
                            "valid_switches", "in_aug", "new_outside_aug")}
    max_cand = {k: 0 for k in ("R1", "A1", "R2", "A2")}
    by_key = Counter(); by_trade = Counter(); by_orient = Counter(); by_cnew_region = Counter()
    by_src_region = Counter(); by_src_region_key = Counter()
    src_known = set(); src_r9 = set(); src_extra = set()
    new_unique = set(); new_counts = Counter(); aug_rediscovered = set()
    events = 0
    hf = open(hit_path, "a", encoding="utf-8", newline="\n")

    def process(img4, desc, s):
        nonlocal events
        a1, r1, a2, r2 = img4
        a1m = 0
        for l in a1: a1m |= 1 << l
        r1m = 0
        for l in r1: r1m |= 1 << l
        a2m = 0
        for l in a2: a2m |= 1 << l
        r2m = 0
        for l in r2: r2m |= 1 << l
        recs = (("R1", r1, a1, r1m, a1m, r1m | a1m, "1", "R_in_C"),
                ("A1", a1, r1, a1m, r1m, r1m | a1m, "1", "A_in_C"),
                ("R2", r2, a2, r2m, a2m, r2m | a2m, "2", "R_in_C"),
                ("A2", a2, r2, a2m, r2m, r2m | a2m, "2", "A_in_C"))
        for key, inside, outside, inm, outm, swm, trade, orient in recs:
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
                if C & outm:
                    continue
                Cnew = C ^ swm
                if Cnew in mask_to_id:
                    aug_id = mask_to_id[Cnew]
                    region = region_of(Cnew)
                    stats["in_aug"] += 1
                    aug_rediscovered.add(Cnew)
                else:
                    aug_id = None
                    region = "outside_aug"
                    stats["new_outside_aug"] += 1
                    new_unique.add(Cnew)
                    new_counts[Cnew] += 1
                stats["valid_switches"] += 1
                events += 1
                by_key[key] += 1; by_trade[trade] += 1; by_orient[orient] += 1
                by_cnew_region[region] += 1
                srcreg = region_of(C)
                by_src_region[srcreg] += 1
                by_src_region_key[srcreg + "_" + trade] += 1
                if srcreg == "known": src_known.add(idx)
                elif srcreg == "round9": src_r9.add(idx)
                else: src_extra.add(idx)
                rec = dict(s=s, key=key, trade=trade, orient=orient, src_id=idx,
                           src_region=srcreg, cnew_in_aug=(region != "outside_aug"),
                           cnew_region=region, aug_id=aug_id, cnew=hex(Cnew), **desc)
                hf.write(json.dumps(rec, separators=(",", ":")) + "\n")
                hf.flush()
        return

    if args.identity_check:
        process((A1, R1, A2, R2), {"type": "identity"}, -1)
        print("identity check done:", dict(stats), flush=True)

    rng = random.Random(args.seed)
    getbits = rng.getrandbits
    W = args.walk
    tstart = time.time()
    for s in range(args.samples):
        a1, r1, a2, r2 = A1[:], R1[:], A2[:], R2[:]
        seq = [getbits(16) % 2400 for _ in range(W)]
        for ti in seq:
            row = P[ti]
            a1 = [row[x] for x in a1]
            r1 = [row[x] for x in r1]
            a2 = [row[x] for x in a2]
            r2 = [row[x] for x in r2]
        process((a1, r1, a2, r2), {"type": "walk", "seed": args.seed, "walk": W, "tseq": seq}, s)
        if args.progress and (s + 1) % args.progress == 0:
            el = time.time() - tstart
            print(f"progress {s+1}/{args.samples} elapsed={el:.1f}s rate={(s+1)/el:.0f}/s events={events} new_unique={len(new_unique)} in_aug={stats['in_aug']} stats={stats}", flush=True)
            sys.stdout.flush()
    hf.close()
    el = time.time() - tstart
    new_sorted = sorted(new_unique)
    new_set = set(new_unique)
    result = dict(
        tag=args.tag, samples=args.samples, walk=W, seed=args.seed,
        n_sources=n, known=N_KNOWN, round9=N_R9, extra=n - N_AUG,
        elapsed_s=round(el, 2), rate_per_s=round(args.samples / el, 2),
        stats=stats, max_candidates=max_cand,
        events=events,
        by_key=dict(by_key), by_trade=dict(by_trade), by_orient=dict(by_orient),
        by_cnew_region=dict(by_cnew_region), by_src_region=dict(by_src_region),
        by_src_region_key=dict(by_src_region_key),
        distinct_source_covers_switched=dict(known=len(src_known), round9=len(src_r9), extra=len(src_extra)),
        distinct_aug_rediscovered_masks=len(aug_rediscovered),
        new_unique=len(new_unique),
        new_complement_closed=all((FULL ^ m) in new_set for m in new_unique),
        new_unique_event_multiplicity=dict(Counter(new_counts.values())),
        new_unique_masks=[hex(m) for m in new_sorted],
        new_unique_counts={hex(m): new_counts[m] for m in new_sorted},
        elapsed_total_s=round(time.time() - t0, 2),
    )
    (HERE / f"result_{args.tag}.json").write_text(json.dumps(result, indent=1))
    with open(HERE / f"new_unique_{args.tag}.txt", "w", newline="\n") as f:
        for m in new_sorted:
            f.write(hex(m) + "\n")
    print("DONE", json.dumps({k: result[k] for k in ("tag", "samples", "walk", "seed", "elapsed_s", "rate_per_s", "stats", "by_key", "by_trade", "by_cnew_region", "by_src_region", "by_src_region_key", "distinct_source_covers_switched", "distinct_aug_rediscovered_masks", "new_unique", "new_complement_closed", "new_unique_event_multiplicity")}), flush=True)


if __name__ == "__main__":
    main()
