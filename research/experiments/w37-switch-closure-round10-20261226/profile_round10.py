"""Round10 exact graph-profile analysis of all second-generation new m4 covers.

For every unique gen2 mask (outside augmented known27480+round9 1670):
  * geometry check: 200 isotropic lines, loads {4:400}, collinearity graph
    2,400 edges, 24-regular, 1,600 triangles, adjacent CN hist {2:2400},
  * exact skew common-neighbour histogram (17,500 skew pairs) used as exact
    profile, computed with the same bitmask definition as tracked
    compare_known_profiles.py / round9 known383+new76 profiles,
  * overlap with Y0, canonical complement pairing, histogram classification
    against known383 and round976 and any NEW-ONLY classes.
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
SATCL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output"
FULL = (1 << 400) - 1

G_N = None
G_LINES = None
G_Y0 = None


def init_worker():
    global G_N, G_LINES, G_Y0
    geo = json.load(open(GEOM))
    G_LINES = [tuple(L) for L in geo["lines"]]
    G_N = []
    for i in range(400):
        m = 0
        si = set(G_LINES[i])
        for j in range(400):
            if si & set(G_LINES[j]):
                m |= 1 << j
        G_N.append(m)
    y0 = json.load(open(SATCL / "dual_q7_m2.json"))["solution"]
    ym = 0
    for l in y0:
        ym |= 1 << int(l)
    G_Y0 = ym


def profile_mask(mask):
    N = G_N
    ids = [i for i in range(400) if (mask >> i) & 1]
    assert len(ids) == 200
    adj = Counter(); skew = Counter()
    edges = 0; trisum = 0
    for ai in range(200):
        a = ids[ai]
        na = N[a] & mask
        assert na.bit_count() == 25, (hex(mask), a, na.bit_count())
        for bj in range(ai + 1, 200):
            b = ids[bj]
            cn = (na & N[b] & mask).bit_count()
            if (na >> b) & 1:
                adj[cn - 2] += 1
                trisum += cn - 2
                edges += 1
            else:
                skew[cn] += 1
    assert edges == 2400 and sum(adj.values()) == 2400 and sum(skew.values()) == 17500
    assert trisum == 4800, trisum
    assert adj == Counter({2: 2400}), adj
    return tuple(sorted(adj.items())), tuple(sorted(skew.items())), (mask & G_Y0).bit_count()


def work(items):
    out = []
    for mask in items:
        try:
            adj, skew, ov = profile_mask(mask)
            out.append((mask, adj, skew, ov, None))
        except AssertionError as e:
            out.append((mask, None, None, None, repr(e)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--masks", default="new_gen2_all_unique_masks.txt")
    ap.add_argument("--procs", type=int, default=8)
    args = ap.parse_args()
    t0 = time.time()
    with open(HERE / args.masks) as f:
        masks = [int(line.strip(), 16) for line in f if line.strip()]
    print(f"masks {len(masks)}", flush=True)
    # load comparison profile sets
    pc = json.loads((R9 / "profile_comparison.json").read_text())
    known_counts = Counter()
    for s, c in pc["known_profile_counts"].items():
        sig = tuple((int(k), int(v)) for k, v in eval(s))
        known_counts[sig] += int(c)
    round9_counts = Counter()
    for e in pc["new_profiles_not_in_known_catalog"]:
        sig = tuple(sorted((int(k), int(v)) for k, v in e["profile"].items()))
        round9_counts[sig] += int(e["count"])
    assert len(known_counts) == 383 and sum(known_counts.values()) == 27480, (len(known_counts), sum(known_counts.values()))
    assert len(round9_counts) == 76 and sum(round9_counts.values()) == 1670, (len(round9_counts), sum(round9_counts.values()))
    assert not (set(known_counts) & set(round9_counts))
    print(f"reference profiles: known383 total {sum(known_counts.values())}; round9 76 total {sum(round9_counts.values())}", flush=True)

    # Self-test definition against tracked round9 canonical gzip first record.
    # Canonical member must match the stored canonical histogram. (The complement
    # has its own profile: we compute every mask separately; no invariance assumed.)
    with gzip.open(R9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        r0 = json.loads(f.readline())
    init_worker()
    st = r0["line_graph"]["skew_common_neighbors_hist"]
    expect = tuple(sorted((int(k), int(v)) for k, v in st.items()))
    adj, skew, ov = profile_mask(int(r0["canonical_hex"], 16))
    assert skew == expect and ov == r0["overlap_Y0"], (skew, expect)
    adj_c, skew_c, ov_c = profile_mask(int(r0["complement_hex"], 16))
    assert ov_c == r0["complement_overlap_Y0"]
    print("self-test canonical member skew histogram+overlap matches tracked round9 gzip: True; complement profile equals canonical:",
          skew_c == skew, "(complement overlap_Y0", ov_c, ")", flush=True)

    chunks = [masks[i:i + 200] for i in range(0, len(masks), 200)]
    results = []
    errors = []
    if args.procs > 1:
        import multiprocessing as mp
        with mp.Pool(args.procs, initializer=init_worker) as pool:
            for ri, res in enumerate(pool.imap(work, chunks)):
                for mask, adj, skew, ov, err in res:
                    if err:
                        errors.append((hex(mask), err))
                    else:
                        results.append((mask, adj, skew, ov))
                if (ri + 1) % 10 == 0:
                    print(f"profiled {min((ri+1)*200, len(masks))}/{len(masks)} elapsed={time.time()-t0:.1f}s", flush=True)
    else:
        for ci, ch in enumerate(chunks):
            for mask, adj, skew, ov, err in work(ch):
                if err:
                    errors.append((hex(mask), err))
                else:
                    results.append((mask, adj, skew, ov))
    print(f"profiled {len(results)} errors {len(errors)} elapsed {time.time()-t0:.1f}s", flush=True)
    assert not errors, errors[:3]
    assert len(results) == len(masks)
    bym = {m: (adj, skew, ov) for m, adj, skew, ov in results}
    pair_reps = []
    for m, adj, skew, ov in results:
        if (FULL ^ m) in bym and m < (FULL ^ m):
            pair_reps.append((m, adj, skew, ov))
    assert len(pair_reps) * 2 == len(masks), (len(pair_reps), len(masks))

    # class aggregation
    sig_counts = Counter()
    canon_sig_counts = Counter()
    for m, adj, skew, ov in pair_reps:
        canon_sig_counts[skew] += 1
    examples = {}
    for m, adj, skew, ov in results:
        sig_counts[skew] += 1
        examples.setdefault(skew, m)
    classes = []
    for ci, (sk, cnt) in enumerate(sorted(sig_counts.items(), key=lambda kv: (-kv[1], kv[0]))):
        in_known = sk in known_counts
        in_r9 = sk in round9_counts
        status = "known_profile_match" if in_known else ("round9_profile_match" if in_r9 else "NEW_ONLY_vs_known383_and_round9_76")
        ex = examples[sk]
        classes.append(dict(class_id=ci, count=cnt, complement_pairs=None,
                            canonical_members=canon_sig_counts.get(sk, 0),
                            complement_members=cnt - canon_sig_counts.get(sk, 0),
                            status=status, known_count=known_counts.get(sk, 0),
                            round9_count=round9_counts.get(sk, 0),
                            skew_hist={str(k): v for k, v in sk},
                            adjacent_hist={"2": 2400}, example_hex=hex(ex),
                            example_overlap_Y0=bym[ex][2]))
    for c in classes:
        print("class", c["class_id"], "count", c["count"], "status", c["status"], "known", c["known_count"], "r9", c["round9_count"], "ovY0", c["example_overlap_Y0"], "skew", c["skew_hist"], flush=True)
    status_counts = Counter()
    for c in classes:
        status_counts[c["status"]] += c["count"]
    class_status_by_sig = {tuple((int(k), int(v)) for k, v in c["skew_hist"].items()): c["status"] for c in classes}
    canon_status_counts = Counter()
    pair_status_combo = Counter()
    for m, adj, skew, ov in pair_reps:
        s1 = class_status_by_sig[skew]
        s2 = class_status_by_sig[bym[FULL ^ m][1]]
        canon_status_counts[s1] += 1
        pair_status_combo["+".join(sorted((s1, s2)))] += 1
    class_counts_by_status = Counter()
    for c in classes:
        class_counts_by_status[c["status"]] += 1

    # overlap Y0 statistics
    ov_all = Counter(ov for _, _, _, ov in results)
    ov_canon = Counter(ov for m, adj, skew, ov in pair_reps)
    ov_high = sorted(((ov, hex(m)) for m, adj, skew, ov in results), reverse=True)[:25]
    ov_low = sorted(((ov, hex(m)) for m, adj, skew, ov in results))[:25]
    overlap_stats = dict(min=min(ov_all), max=max(ov_all), distinct_values=len(ov_all),
                         value_hist={str(k): ov_all[k] for k in sorted(ov_all)},
                         canonical_min=min(ov_canon), canonical_max=max(ov_canon),
                         canonical_hist={str(k): ov_canon[k] for k in sorted(ov_canon)},
                         count_overlap_100=ov_all.get(100, 0), count_overlap_0=ov_all.get(0, 0),
                         overlap_100_masks=[hex(m) for m, _, _, ov in results if ov == 100],
                         overlap_0_masks=[hex(m) for m, _, _, ov in results if ov == 0],
                         top25_high=[dict(overlap=v, mask=hexm) for v, hexm in ov_high],
                         top25_low=[dict(overlap=v, mask=hexm) for v, hexm in ov_low])
    print("overlap_Y0:", json.dumps({k: overlap_stats[k] for k in ("min", "max", "distinct_values", "canonical_min", "canonical_max", "count_overlap_100", "count_overlap_0")}), flush=True)

    # compact deliverables
    class_of_sig = {tuple((int(k), int(v)) for k, v in c["skew_hist"].items()): c["class_id"] for c in classes}
    with gzip.open(HERE / "gen2_unique_masks_all.txt.gz", "wt", newline="\n") as f:
        for m, adj, skew, ov in sorted(results):
            f.write(hex(m) + "\n")
    seed_map = defaultdict(set)
    # read per-event seeds from verified events gzip (compact)
    with gzip.open(HERE / "gen2_all_verified_events.jsonl.gz", "rt") as f:
        for line in f:
            e = json.loads(line)
            if e["cnew_region"] == "outside_aug":
                seed_map[int(e["cnew"], 16)].add(e["seed"])
    # canonical one-record-per-complement-pair gzip with lines
    with gzip.open(HERE / "gen2_canonical_pairs.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for pid, (m, adj, skew, ov) in enumerate(sorted(pair_reps)):
            co = FULL ^ m
            rec_lines = [i for i in range(400) if (m >> i) & 1]
            sig = bym[m][1]
            cid = class_of_sig[sig]
            rec = dict(pair_id=pid, canonical_hex=hex(m), complement_hex=hex(co),
                       canonical_is_min_numeric=True,
                       sha256_400bit="sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
                       lines=rec_lines, point_load_hist={"4": 400},
                       line_graph=dict(edges=2400, degree=24, triangles=1600,
                                       adjacent_common_neighbors_hist={"2": 2400},
                                       skew_common_neighbors_hist={str(k): v for k, v in sig}),
                       profile_class_id=cid, profile_status=classes[cid]["status"],
                       complement_profile_class_id=class_of_sig[bym[co][1]],
                       complement_profile_status=class_status_by_sig[bym[co][1]],
                       overlap_Y0=ov, complement_overlap_Y0=bym[co][2],
                       seeds=sorted(seed_map.get(m, set()) | seed_map.get(co, set())))
            f.write(json.dumps(rec, separators=(",", ":")) + "\n")
    # full per-mask compact profiles gz
    with gzip.open(HERE / "gen2_profiles_all.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for m, adj, skew, ov in sorted(results):
            f.write(json.dumps(dict(mask=hex(m), skew_hist={str(k): v for k, v in skew},
                                    adjacent_hist={"2": 2400}, overlap_Y0=ov,
                                    profile_class_id=class_of_sig[skew]), separators=(",", ":")) + "\n")
    out = dict(masks=len(results), complement_pairs=len(pair_reps),
               elapsed_s=round(time.time() - t0, 2),
               reference=dict(known_catalog_masks=27480, known_distinct_profiles=383,
                              round9_masks=1670, round9_distinct_profiles=76),
               gen2_distinct_profiles=len(classes),
               gen2_classes_by_status=dict(class_counts_by_status),
               gen2_masks_by_status=dict(status_counts),
               gen2_canonical_masks_by_status=dict(canon_status_counts),
               gen2_complement_pairs_by_status_combo=dict(pair_status_combo),
               gen2_new_only_profiles_beyond_known_and_round9=class_counts_by_status.get("NEW_ONLY_vs_known383_and_round9_76", 0),
               gen2_new_only_masks_beyond_known_and_round9=status_counts.get("NEW_ONLY_vs_known383_and_round9_76", 0),
               fully_independent_class_count=len(sig_counts),
               overlap_Y0=overlap_stats, classes=classes)
    (HERE / "profile_gen2_summary.json").write_text(json.dumps(out, indent=1))
    print("DONE profiles", len(classes), "by_status", dict(class_counts_by_status), "masks_by_status", dict(status_counts), flush=True)


if __name__ == "__main__":
    main()
