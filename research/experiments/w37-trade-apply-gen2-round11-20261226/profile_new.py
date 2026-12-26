"""Round11 task-46 exact skew common-neighbour profiles for every round11 new
m4 target (outside known27480 U round9new1670 U gen2new11524), compared with
the full explicit profile universe:
  known catalog 383 classes (27,480 masks),
  round9 new-only 76 classes (1,670 masks),
  gen2 147 classes (11,524 masks) = 6 known-match + 76 round9-match + 65 new-only,
  round10 newtrades base162 53 classes (162 masks),
  round10 trade closure extra12 8 classes (12 masks),
  union expected 528 explicit classes.

Profile = exact skew common-neighbour histogram over the 17,500 non-adjacent
pairs of the line-collinearity graph on the 200 selected lines, computed
separately for every mask (both complement members; the histogram is not
invariant under complement).  Same bitmask definition as tracked round10
profile_round10.py / compare_known_profiles.py.  Adjacent pairs must give
{2:2400} => 2,400 edges, 24-regular, 1,600 triangles; skew pairs 17,500.
Also records overlap with Y0 for every mask.  Writes only this scratch dir.
"""
from __future__ import annotations
import argparse, ast, gzip, json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
NT = ROOT / "research/experiments/w37-newtrades-round10-20261226"
SC = ROOT / "research/experiments/w37-switch-closure-round10-20261226"
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
SATCL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
FULL = (1 << 400) - 1

G_N = None
G_Y0 = None


def init_worker():
    global G_N, G_Y0
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    # line-collinearity (intersection) graph on all 400 isotropic lines;
    # closed neighbourhood N[i] on the full 400-line set has 57 bits: self +
    # 56 lines intersecting line i (each of 8 points lies on 8 lines).
    # Restricted to a selected m4 cover, N[a] & mask has exactly 25 bits
    # (self + 24 selected lines intersecting a), checked in profile_mask.
    line_sets = [set(L) for L in lines]
    G_N = []
    for i in range(400):
        m = 0
        si = line_sets[i]
        for j in range(400):
            if si & line_sets[j]:
                m |= 1 << j
        assert m.bit_count() == 57, (i, m.bit_count())
        G_N.append(m)
    ym = 0
    for l in json.load(open(SATCL))["solution"]:
        ym |= 1 << int(l)
    assert ym.bit_count() == 100
    G_Y0 = ym


def profile_mask(mask):
    N = G_N
    ids = [i for i in range(400) if (mask >> i) & 1]
    assert len(ids) == 200
    adj = Counter()
    skew = Counter()
    edges = 0
    trisum = 0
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


def sig_from_hist(h):
    return tuple(sorted((int(k), int(v)) for k, v in h.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--masks", default=str(OUT / "outside_masks.txt.gz"))
    ap.add_argument("--procs", type=int, default=8)
    args = ap.parse_args()
    t0 = time.time()
    masks = []
    with gzip.open(args.masks, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                masks.append(int(s, 16))
    assert len(masks) == len(set(masks)) == 236
    masks = sorted(masks)

    # ---- reference profile classes ----
    pc = json.loads((R9 / "profile_comparison.json").read_text())
    known_counts = Counter()
    for s, c in pc["known_profile_counts"].items():
        sig = tuple((int(k), int(v)) for k, v in ast.literal_eval(s))
        known_counts[sig] += int(c)
    round9_counts = Counter()
    for e in pc["new_profiles_not_in_known_catalog"]:
        round9_counts[sig_from_hist(e["profile"])] += int(e["count"])
    assert len(known_counts) == 383 and sum(known_counts.values()) == 27480
    assert len(round9_counts) == 76 and sum(round9_counts.values()) == 1670
    assert not (set(known_counts) & set(round9_counts))

    gen2_counts = Counter()
    gen2_masks_seen = set()
    with gzip.open(SC / "output/gen2_profiles_all.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            sig = sig_from_hist(r["skew_hist"])
            gen2_counts[sig] += 1
            gen2_masks_seen.add(int(r["mask"], 16))
    assert len(gen2_masks_seen) == 11524 and sum(gen2_counts.values()) == 11524
    assert len(gen2_counts) == 147
    gen2_known = set(gen2_counts) & set(known_counts)
    gen2_r9 = set(gen2_counts) & set(round9_counts)
    gen2_only = set(gen2_counts) - set(known_counts) - set(round9_counts)
    assert len(gen2_known) == 6 and len(gen2_r9) == 76 and len(gen2_only) == 65
    assert len(gen2_counts) == len(gen2_known) + len(gen2_r9) + len(gen2_only)

    nt = json.load(open(NT / "new162_profiles.json"))
    nt_counts = Counter()
    for r in nt["records"]:
        nt_counts[sig_from_hist(r["skew_hist"])] += 1
    assert sum(nt_counts.values()) == 162 and len(nt_counts) == 53
    nt_in_known = set(nt_counts) & set(known_counts)
    nt_in_r9 = set(nt_counts) & set(round9_counts)
    nt_in_gen2 = set(nt_counts) & set(gen2_counts)
    nt_only = set(nt_counts) - set(known_counts) - set(round9_counts) - set(gen2_counts)
    assert not nt_only & set(gen2_counts)

    init_worker()  # needed for extra12 profiles in main process
    extra_masks = []
    with gzip.open(NT / "closure_extra_masks.txt.gz", "rt") as f:
        for line in f:
            if line.strip():
                extra_masks.append(int(line.strip(), 16))
    assert len(extra_masks) == 12
    extra_counts = Counter()
    for m in extra_masks:
        adj, skew, ov = profile_mask(m)
        extra_counts[skew] += 1
    assert len(extra_counts) == 8 and sum(extra_counts.values()) == 12
    ex_in_known = set(extra_counts) & set(known_counts)
    ex_in_r9 = set(extra_counts) & set(round9_counts)
    ex_in_gen2 = set(extra_counts) & set(gen2_counts)
    ex_in_nt = set(extra_counts) & set(nt_counts)
    ex_only = set(extra_counts) - set(known_counts) - set(round9_counts) - set(gen2_counts) - set(nt_counts)

    all_explicit = set(known_counts) | set(round9_counts) | set(gen2_counts) | set(nt_counts) | set(extra_counts)
    assert len(all_explicit) == 528, len(all_explicit)
    assert len(nt_only) == 2 and len(ex_only) == 2, (len(nt_only), len(ex_only))
    print(f"reference classes: known383 r9_76 gen2_147(known6/r9_76/only65) nt53(only{len(nt_only)}) "
          f"ex8(known{len(ex_in_known)} r9{len(ex_in_r9)} gen2{len(ex_in_gen2)} nt{len(ex_in_nt)} only{len(ex_only)}) union{len(all_explicit)}", flush=True)

    # self-tests of profile definition against tracked artifacts
    with gzip.open(R9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        r0 = json.loads(f.readline())
    st = r0["line_graph"]["skew_common_neighbors_hist"]
    expect = sig_from_hist(st)
    adj0, skew0, ov0 = profile_mask(int(r0["canonical_hex"], 16))
    assert skew0 == expect and ov0 == r0["overlap_Y0"]
    gen2_first = None
    with gzip.open(SC / "output/gen2_profiles_all.jsonl.gz", "rt") as f:
        r = json.loads(f.readline())
        gen2_first = int(r["mask"], 16)
        a1, s1, o1 = profile_mask(gen2_first)
        assert s1 == sig_from_hist(r["skew_hist"]) and o1 == r["overlap_Y0"]
    print("self-tests: round9 canonical stored hist+overlap match True; tracked gen2 first mask hist+overlap match True", flush=True)

    # ---- profile every round11 outside-union mask (both complement members present) ----
    chunk = max(1, (len(masks) + args.procs * 4 - 1) // (args.procs * 4))
    chunks = [masks[i:i + chunk] for i in range(0, len(masks), chunk)]
    results = []
    errors = []
    if args.procs > 1:
        import multiprocessing as mp
        with mp.Pool(args.procs, initializer=init_worker) as pool:
            for res in pool.imap(work, chunks):
                for mask, adj, skew, ov, err in res:
                    if err:
                        errors.append((hex(mask), err))
                    else:
                        results.append((mask, adj, skew, ov))
    else:
        for ch in chunks:
            for mask, adj, skew, ov, err in work(ch):
                if err:
                    errors.append((hex(mask), err))
                else:
                    results.append((mask, adj, skew, ov))
    assert not errors, errors[:3]
    assert len(results) == len(masks)
    results.sort(key=lambda t: t[0])
    print(f"profiled {len(results)} outside-union masks, errors0, elapsed {time.time()-t0:.2f}s", flush=True)

    # sanity: masks also present in base162 have identical tracked skew hist / overlap
    base_check = 0
    for m, adj, skew, ov in results:
        if m in {int(x["mask_hex"], 16) for x in nt["records"]}:
            rec = next(x for x in nt["records"] if int(x["mask_hex"], 16) == m)
            assert skew == sig_from_hist(rec["skew_hist"]) and ov == rec["overlap_Y0"], hex(m)
            base_check += 1
    print("base162 rediscovery cross-check against tracked new162_profiles.json:", base_check, "masks exact", flush=True)

    # ---- classify ----
    def tier(sig):
        if sig in known_counts:
            return "known383_profile"
        if sig in round9_counts:
            return "round9_76_profile"
        if sig in gen2_only:
            return "gen2_new_only65_profile"
        if sig in nt_only:
            return "newtrades_only_profile"
        if sig in ex_only:
            return "extra12_only_profile"
        return "UNSEEN_beyond_all_528_profiles"

    def tier_baseline(sig):
        if sig in known_counts:
            return "known_profile_match"
        if sig in round9_counts:
            return "round9_profile_match"
        if sig in gen2_counts:
            return "gen2_profile_match_new_only"
        return "NEW_ONLY_beyond_known_round9_gen2"

    bym = {m: (adj, skew, ov) for m, adj, skew, ov in results}
    assert all((FULL ^ m) in bym for m in bym)
    # base/extra membership annotations from tracked masks
    base162 = set()
    with gzip.open(NT / "trade_switch_outside_masks.txt.gz", "rt") as f:
        for line in f:
            if line.strip():
                base162.add(int(line.strip(), 16))
    extra_set = set(extra_masks)
    assert len(base162) == 162 and len(extra_set) == 12

    sig_counts = Counter()
    sig_examples = {}
    for m, adj, skew, ov in results:
        sig_counts[skew] += 1
        sig_examples.setdefault(skew, m)
    # global class ids consistent with union: assign after sorting by count desc
    classes = []
    for ci, (sig, cnt) in enumerate(sorted(sig_counts.items(), key=lambda kv: (-kv[1], kv[0]))):
        ex = sig_examples[sig]
        classes.append(dict(new_class_id=ci, count=cnt, status=tier(sig),
                            status_vs_known_r9=tier_baseline(sig),
                            in_known383=sig in known_counts, in_round9_76=sig in round9_counts,
                            in_gen2_147=sig in gen2_counts, in_gen2_new_only65=sig in gen2_only,
                            in_newtrades53=sig in nt_counts, in_newtrades_only= sig in nt_only,
                            in_extra12_8=sig in extra_counts, in_extra12_only=sig in ex_only,
                            known_count=known_counts.get(sig, 0), round9_count=round9_counts.get(sig, 0),
                            gen2_count=gen2_counts.get(sig, 0), newtrades162_count=nt_counts.get(sig, 0),
                            extra12_count=extra_counts.get(sig, 0),
                            skew_hist={str(k): v for k, v in sig},
                            example_hex=hex(ex), example_overlap_Y0=bym[ex][2]))
    cls_of_sig = {sig: c["new_class_id"] for sig, c in zip(sorted(sig_counts.items(), key=lambda kv: (-kv[1], kv[0])), classes)}
    # sorted order keys repeat exactly? ensure sig order matches classes
    ordered_sigs = [sig for sig, _ in sorted(sig_counts.items(), key=lambda kv: (-kv[1], kv[0]))]
    cls_of_sig = {sig: i for i, sig in enumerate(ordered_sigs)}

    status_counts = Counter(tier(skew) for _, _, skew, _ in results)
    status_masks_baseline = Counter(tier_baseline(skew) for _, _, skew, _ in results)
    # brand-new subset = outside union AND not in base162/extra12
    brand_new = [(m, skew, ov) for m, adj, skew, ov in results if m not in base162 and m not in extra_set]
    status_counts_brand_new = Counter(tier(skew) for _, skew, _ in brand_new)
    status_masks_brand_new_baseline = Counter(tier_baseline(skew) for _, skew, _ in brand_new)
    prof_hist_brand_new = Counter(skew for _, skew, _ in brand_new)

    # per mask output
    with gzip.open(OUT / "profiles_new.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for m, adj, skew, ov in results:
            f.write(json.dumps({"mask_hex": hex(m), "overlap_Y0": ov,
                                "adjacent_hist": {"2": 2400}, "skew_hist": {str(k): v for k, v in skew},
                                "new_class_id": cls_of_sig[skew], "profile_status": tier(skew),
                                "profile_status_vs_known_r9_gen2": tier_baseline(skew),
                                "in_base162": m in base162, "in_extra12": m in extra_set},
                               separators=(",", ":")) + "\n")

    # complement-pair status combos
    pairs = [(m, FULL ^ m) for m in sorted(bym) if m < (FULL ^ m)]
    assert len(pairs) * 2 == len(results)
    pair_status = Counter()
    pair_status_baseline = Counter()
    for m, co in pairs:
        s1, s2 = tier(bym[m][1]), tier(bym[co][1])
        pair_status["+".join(sorted((s1, s2)))] += 1
        b1, b2 = tier_baseline(bym[m][1]), tier_baseline(bym[co][1])
        pair_status_baseline["+".join(sorted((b1, b2)))] += 1

    # overlap Y0
    ov_all = Counter(ov for _, _, _, ov in results)
    ov_brand_new = Counter(ov for _, _, ov in brand_new)
    ov100 = [hex(m) for m, adj, skew, ov in results if ov == 100]
    ov0 = [hex(m) for m, adj, skew, ov in results if ov == 0]
    hi = sorted(((ov, hex(m)) for m, adj, skew, ov in results), reverse=True)[:10]
    lo = sorted(((ov, hex(m)) for m, adj, skew, ov in results))[:10]

    summary = dict(
        experiment="round11 task-46 exact skew-CN profiles of round11 new m4 targets",
        masks=len(results), elapsed_s=round(time.time() - t0, 2),
        complement_pairs=len(pairs),
        reference=dict(known_classes=383, known_masks=27480, round9_classes=76, round9_masks=1670,
                       gen2_classes=147, gen2_masks=11524,
                       gen2_breakdown=dict(known_match=len(gen2_known), round9_match=len(gen2_r9),
                                           new_only_beyond_known_r9=len(gen2_only),
                                           new_only_masks=sum(gen2_counts[s] for s in gen2_only)),
                       newtrades_base162_classes=53, newtrades_base162_masks=162,
                       newtrades_breakdown=dict(in_known=len(nt_in_known), in_round9=len(nt_in_r9),
                                                in_gen2=len(nt_in_gen2), only_beyond_known_r9_gen2=len(nt_only)),
                       extra12_classes=len(extra_counts), extra12_masks=12,
                       extra12_breakdown=dict(in_known=len(ex_in_known), in_round9=len(ex_in_r9),
                                              in_gen2=len(ex_in_gen2), in_newtrades=len(ex_in_nt),
                                              only_beyond_known_r9_gen2_newtrades=len(ex_only)),
                       total_explicit_classes_including_round11=528),
        distinct_profiles_round11=len(classes),
        status_counts_round11_new_masks=dict(status_counts),
        status_vs_known_r9_gen2=dict(status_masks_baseline),
        brand_new_222_status_counts=dict(status_counts_brand_new),
        brand_new_222_status_vs_known_r9_gen2=dict(status_masks_brand_new_baseline),
        brand_new_222_distinct_profiles=len(prof_hist_brand_new),
        brand_new_222_overlap_Y0=dict(min=min(ov_brand_new), max=max(ov_brand_new),
                                      distinct_values=len(ov_brand_new),
                                      hist={str(k): ov_brand_new[k] for k in sorted(ov_brand_new)}),
        complement_pair_status_combos=dict(pair_status),
        complement_pair_status_combos_vs_known_r9_gen2=dict(pair_status_baseline),
        new_profile_classes_beyond_all_528=[c for c in classes if c["status"].startswith("UNSEEN")],
        classes_matching_newtrades_added_classes=[c for c in classes if c["in_newtrades_only"]],
        classes_matching_extra12_added_classes=[c for c in classes if c["in_extra12_only"]],
        classes=[{k: c[k] for k in ("new_class_id", "count", "status", "status_vs_known_r9", "skew_hist",
                                    "example_hex", "example_overlap_Y0")} for c in classes],
        overlap_Y0=dict(min=min(ov_all), max=max(ov_all), distinct_values=len(ov_all),
                        hist={str(k): ov_all[k] for k in sorted(ov_all)},
                        count_overlap_0=len(ov0), count_overlap_100=len(ov100),
                        overlap_0_masks=ov0, overlap_100_masks=ov100,
                        top10_high=[dict(overlap=v, mask=h) for v, h in hi],
                        top10_low=[dict(overlap=v, mask=h) for v, h in lo]),
        base162_rediscovery_crosscheck_masks=base_check,
        base162_rediscovery_crosscheck_exact=True,
        note="exact skew-CN histogram equality is a graph invariant, not a full isomorphism proof; "
             "histograms are not complement-invariant, every mask profiled separately",
    )
    (OUT / "profile_summary.json").write_text(json.dumps(summary, indent=1))
    (OUT / "new_profile_classes.json").write_text(json.dumps(classes, indent=1))
    print("STATUS", json.dumps({k: summary[k] for k in (
        "masks", "distinct_profiles_round11", "status_counts_round11_new_masks",
        "status_vs_known_r9_gen2", "brand_new_222_status_counts",
        "brand_new_222_distinct_profiles", "complement_pair_status_combos")}, indent=1), flush=True)
    print("NEW PROFILE CLASSES BEYOND 528:", len(summary["new_profile_classes_beyond_all_528"]), flush=True)
    for c in summary["new_profile_classes_beyond_all_528"]:
        print("  UNSEEN class", c["new_class_id"], "count", c["count"], "example", c["example_hex"], "ovY0", c["example_overlap_Y0"], "skew", c["skew_hist"], flush=True)
    print("Y0", json.dumps({k: summary["overlap_Y0"][k] for k in ("min", "max", "distinct_values", "count_overlap_0", "count_overlap_100")}), flush=True)


if __name__ == "__main__":
    main()
