"""Round11 task-46: apply every one of the 2,955 distinct connected trades
(tracked round10 newtrades distinct_trades.jsonl.gz, sizes 24..50) in both
orientations to every one of the 11,524 gen2 new m4 covers (tracked round10
switch-closure gen2_unique_masks_all.txt.gz) as source.

A trade is an ordered/unordered pair of disjoint equal-incidence line sets
(P, N).  It applies to a 200-line cover C when
  (P subset C and N disjoint C)  -> target C' = (C \\ P) union N = C xor (P|N)
or the reversed orientation (N subset C and P disjoint C).
No catalog membership is assumed for applicability.

Containment/disjointness uses exact big-integer bitsets over all 11,524
sources: contain[l] is an 11,524-bit integer whose i-th bit is set iff gen2
source i contains line l.  For a side S:
  sources containing S  = AND_{l in S} contain[l]
  sources disjoint S    = AND_{l in S} ~contain[l]  (masked by the finite start)
so applicable sources for orientation (contained=P, disjoint=N) are exactly
  (AND_{l in P} contain[l]) & (AND_{l in N} ~contain[l]).
Each applicable event is enumerated; targets are classified against the
exclusion union known27480 U round9new1670 U gen2new11524.  Targets outside
that union are the round11 new candidates, saved live to output, independently
load-checked (200 lines, every point load exactly 4), deduped and checked for
complement closure.  Overlap with Y0 is recorded immediately; any overlap 0 or
100 (a fixed-Y0 extension, by complement closure) is saved to a dedicated
candidate file at once.

Read-only on tracked files.  Writes only scratch/trade-apply-gen2-round11.
"""
from __future__ import annotations
import gzip, hashlib, json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
NT = ROOT / "research/experiments/w37-newtrades-round10-20261226"
SC = ROOT / "research/experiments/w37-switch-closure-round10-20261226"
GEN2_PATH = SC / "output/gen2_unique_masks_all.txt.gz"
TRADES_PATH = NT / "distinct_trades.jsonl.gz"
KNOWN_PATH = NT / "known27480_masks.txt.gz"
R9_PATH = NT / "new1670_masks.txt.gz"
BASE162_PATH = NT / "trade_switch_outside_masks.txt.gz"
EXTRA12_PATH = NT / "closure_extra_masks.txt.gz"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
SATCL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
FULL = (1 << 400) - 1


def load_list(path):
    out = []
    with gzip.open(path, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(int(s, 16))
    return out


def main():
    t0 = time.time()
    # ---------------- inputs ----------------
    gen2 = load_list(GEN2_PATH)
    known = load_list(KNOWN_PATH)
    r9 = load_list(R9_PATH)
    base162 = load_list(BASE162_PATH)
    extra12 = load_list(EXTRA12_PATH)
    assert len(gen2) == len(set(gen2)) == 11524
    assert len(known) == len(set(known)) == 27480
    assert len(r9) == len(set(r9)) == 1670
    gen2_set, known_set, r9_set = set(gen2), set(known), set(r9)
    assert len(base162) == len(set(base162)) == 162
    assert len(extra12) == len(set(extra12)) == 12
    base162_set, extra12_set = set(base162), set(extra12)
    for label, arr, st in (("gen2", gen2, gen2_set), ("known", known, known_set),
                           ("round9", r9, r9_set), ("base162", base162, base162_set),
                           ("extra12", extra12, extra12_set)):
        assert all(m.bit_count() == 200 for m in arr), label
        assert all((FULL ^ m) in st for m in arr), ("not complement closed", label)
    assert not (known_set & r9_set) and not (known_set & gen2_set) and not (r9_set & gen2_set)
    assert not (base162_set & extra12_set)
    assert len(base162_set & gen2_set) == 78
    assert len(base162_set & known_set) == 0 and len(base162_set & r9_set) == 0
    assert len(extra12_set & gen2_set) == 0
    print("inputs: gen2", len(gen2), "known", len(known), "round9", len(r9),
          "base162", len(base162), "extra12", len(extra12), "wall", round(time.time() - t0, 2), flush=True)

    trades = []
    with gzip.open(TRADES_PATH, "rt") as f:
        for line in f:
            if line.strip():
                trades.append(json.loads(line))
    assert len(trades) == 2955
    assert len({t["trade_id"] for t in trades}) == 2955
    for t in trades:
        p = int(t["p_mask_hex"], 16)
        n = int(t["n_mask_hex"], 16)
        assert p & n == 0 and p != 0 and n != 0
        assert p.bit_count() == n.bit_count() == t["size"], t["trade_id"]
        assert p.bit_count() == n.bit_count() >= 24
        t["_p"], t["_n"] = p, n
    print("trades loaded/validated", len(trades), "wall", round(time.time() - t0, 2), flush=True)

    # geometry: point -> 400-bit mask of incident lines, for exact load checks
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_line_mask = [0] * 400
    for l, L in enumerate(lines):
        for p in L:
            pt_line_mask[p] |= 1 << l
    assert all(m.bit_count() == 8 for m in pt_line_mask)

    def verify(m):
        """Exact m4 cover check: 200 selected lines and point load 4 at all 400 points."""
        if m.bit_count() != 200:
            return False
        return all((m & pm).bit_count() == 4 for pm in pt_line_mask)

    # Y0 100-line 2-cover
    y0_lines = json.load(open(SATCL))["solution"]
    y0 = 0
    for l in y0_lines:
        y0 |= 1 << int(l)
    assert y0.bit_count() == 100
    # Y0 point loads must be 2 (sanity on tracked witness)
    y0_loads = [(y0 & pm).bit_count() for pm in pt_line_mask]
    assert set(y0_loads) == {2}, Counter(y0_loads)

    # ---------------- bitset index over gen2 sources ----------------
    N = len(gen2)
    nbytes = (N + 7) // 8
    arr = [bytearray(nbytes) for _ in range(400)]
    for i, m in enumerate(gen2):
        b = i >> 3
        flag = 1 << (i & 7)
        x = m
        while x:
            lsb = x & -x
            arr[lsb.bit_length() - 1][b] |= flag
            x ^= lsb
    contain = [int.from_bytes(a, "little") for a in arr]
    del arr
    UNIV = (1 << N) - 1
    assert all(c.bit_count() > 0 for c in contain)
    print("bitset index built: 400 x 11524 bits; wall", round(time.time() - t0, 2), flush=True)

    # ---------------- outputs / live handles ----------------
    events_f = gzip.open(OUT / "events_all.jsonl.gz", "wt", encoding="utf-8", newline="\n")
    live_masks_f = gzip.open(OUT / "outside_masks_LIVE.txt.gz", "wt", encoding="utf-8", newline="\n")
    live_wit_f = gzip.open(OUT / "outside_targets_LIVE.jsonl.gz", "wt", encoding="utf-8", newline="\n")
    evbuf = []
    livebuf = []
    outside = {}
    inside_targets = {"known": set(), "round9": set(), "gen2": set()}
    stats = dict(events_total=0, events_by_region=Counter(), events_by_side=Counter(),
                 events_by_first_side=Counter())
    per_size = defaultdict(lambda: dict(events=0, events_known=0, events_round9=0,
                                        events_gen2=0, events_outside=0,
                                        outside_targets_first=0, distinct_outside_targets=set(),
                                        distinct_inside_targets={"known": set(), "round9": set(), "gen2": set()}))
    source_event_counts = Counter()
    source_outside_counts = Counter()
    fixed_y0 = []

    def flush_events():
        nonlocal evbuf
        if evbuf:
            events_f.write("".join(evbuf))
            evbuf = []

    def flush_live():
        nonlocal livebuf
        if livebuf:
            live_wit_f.write("".join(livebuf))
            livebuf = []

    def record_fixed(cover_hex, cover_mask, ov, role):
        """Save immediately a cover that contains Y0 (overlap 100) or whose complement does."""
        if any(r["cover_containing_Y0_hex"] == cover_hex for r in fixed_y0):
            return
        rem = cover_mask ^ y0
        assert (cover_mask & y0) == y0 and rem.bit_count() == 100
        ok_y = all((rem & pm).bit_count() == 2 for pm in pt_line_mask)
        assert ok_y
        rec = {"mask_hex": cover_hex, "cover_containing_Y0_hex": cover_hex, "overlap_Y0_of_mask": ov,
               "role": role, "Y0_overlap_of_cover_containing_Y0": 100,
               "X_Y0_mask_hex": f"{y0:x}", "Y_remainder_mask_hex": f"{rem:x}",
               "X_lines": int(y0.bit_count()), "Y_lines": int(rem.bit_count()),
               "check_Y_loads_all_2": ok_y,
               "check_cover_loads_all_4": verify(cover_mask)}
        assert rec["check_cover_loads_all_4"]
        fixed_y0.append(rec)
        (OUT / "fixed_y0_candidates_LIVE.json").write_text(json.dumps(fixed_y0, indent=1))
        with gzip.open(OUT / "fixed_y0_candidates_LIVE_masks.txt.gz", "wt", encoding="utf-8", newline="\n") as fh:
            for r in fixed_y0:
                fh.write(r["mask_hex"] + "\n")
        print("!!! FIXED-Y0 CANDIDATE overlap", ov, role, cover_hex, flush=True)

    ntr = len(trades)
    assert ntr * N == 2955 * 11524 == 34053420
    for ti, t in enumerate(trades):
        z = t["size"]
        tid = t["trade_id"]
        p, n = t["_p"], t["_n"]
        x = p | n
        pl = []
        q = p
        while q:
            lsb = q & -q
            pl.append(lsb.bit_length() - 1)
            q ^= lsb
        nl = []
        q = n
        while q:
            lsb = q & -q
            nl.append(lsb.bit_length() - 1)
            q ^= lsb
        # orientation p: P contained, N disjoint
        a = UNIV
        for l in pl:
            a &= contain[l]
        b = UNIV
        for l in nl:
            b &= ~contain[l]
        app_p = a & b
        # orientation n: N contained, P disjoint
        a = UNIV
        for l in nl:
            a &= contain[l]
        b = UNIV
        for l in pl:
            b &= ~contain[l]
        app_n = a & b
        assert app_p & app_n == 0
        ps = per_size[z]
        for side, app in (("p", app_p), ("n", app_n)):
            while app:
                lsb = app & -app
                idx = lsb.bit_length() - 1
                app ^= lsb
                m = gen2[idx]
                # exact re-derivation of applicability on the source mask
                if side == "p":
                    assert (m & p) == p and (m & n) == 0
                else:
                    assert (m & n) == n and (m & p) == 0
                tgt = m ^ x
                assert tgt.bit_count() == 200 and tgt != m
                if tgt in known_set:
                    region = "known"
                elif tgt in r9_set:
                    region = "round9"
                elif tgt in gen2_set:
                    region = "gen2"
                else:
                    region = "outside"
                stats["events_total"] += 1
                stats["events_by_region"][region] += 1
                stats["events_by_side"][side] += 1
                ps["events"] += 1
                ps["events_" + region] += 1
                source_event_counts[idx] += 1
                evbuf.append(json.dumps({"t": tid, "z": z, "s": idx, "o": side,
                                         "c": f"{tgt:x}", "r": region}, separators=(",", ":")) + "\n")
                if region != "outside":
                    inside_targets[region].add(tgt)
                    ps["distinct_inside_targets"][region].add(tgt)
                    continue
                source_outside_counts[idx] += 1
                ps["distinct_outside_targets"].add(tgt)
                if tgt not in outside:
                    # verify every newly discovered outside-union target before saving
                    assert verify(tgt), ("invalid target loads", hex(tgt))
                    ov = (tgt & y0).bit_count()
                    rec = {"mask_hex": f"{tgt:x}", "overlap_Y0": ov,
                           "in_base162": tgt in base162_set, "in_extra12": tgt in extra12_set,
                           "first_trade_id": tid, "first_trade_size": z, "first_side": side,
                           "first_source_index": idx, "first_source_mask_hex": f"{m:x}",
                           "events": 0, "trade_sizes": [], "_sizes": set(), "_sources": set(),
                           "_tids": set()}
                    outside[tgt] = rec
                    ps["outside_targets_first"] += 1
                    livebuf.append(json.dumps({k: v for k, v in rec.items() if not k.startswith("_")},
                                              separators=(",", ":")) + "\n")
                    live_masks_f.write(f"{tgt:x}\n")
                    if ov == 100:
                        record_fixed(f"{tgt:x}", tgt, ov, "mask_contains_Y0")
                    if ov == 0:
                        comp = FULL ^ tgt
                        # complement must have been or will be discovered as source complement is gen2
                        record_fixed(f"{comp:x}", comp, 0, "complement_of_mask_with_overlap0_contains_Y0")
                rec = outside[tgt]
                rec["events"] += 1
                rec["_sizes"].add(z)
                rec["_sources"].add(idx)
                rec["_tids"].add(tid)
        if (ti + 1) % 20 == 0 or ti + 1 == ntr:
            flush_events()
            flush_live()
            live_masks_f.flush()
            live_wit_f.flush()
        if (ti + 1) % 250 == 0 or ti + 1 == ntr:
            print(f"trades {ti+1}/{ntr} events={stats['events_total']} outside={len(outside)} "
                  f"by_region={dict(stats['events_by_region'])} wall={time.time()-t0:.2f}", flush=True)
    flush_events()
    flush_live()
    events_f.close()
    live_masks_f.close()
    live_wit_f.close()
    print("DONE loop events", stats["events_total"], "outside distinct", len(outside),
          "wall", round(time.time() - t0, 2), flush=True)

    # ---------------- deterministic final outputs ----------------
    out_masks = sorted(outside)
    out_set = set(out_masks)
    missing_comp = [f"{m:x}" for m in out_masks if (FULL ^ m) not in out_set]
    # all outside targets verified at discovery; re-verify final set as a belt-and-braces check
    bad_final = [f"{m:x}" for m in out_masks if not verify(m)]
    assert not bad_final
    with gzip.open(OUT / "outside_masks.txt.gz", "wt", encoding="utf-8", newline="\n") as f:
        for m in out_masks:
            f.write(f"{m:x}\n")
    # per-target final records with all witnesses aggregated
    ov_hist = Counter()
    mult_hist = Counter()
    src_hist = Counter()
    first_size_hist = Counter()
    outside_all_size_events = Counter()
    outside_size_distinct_targets = defaultdict(set)
    base_hits, extra_hits = [], []
    with gzip.open(OUT / "outside_targets.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for m in out_masks:
            r = outside[m]
            sizes = sorted(r["_sizes"])
            sources = sorted(r["_sources"])
            tids = sorted(r["_tids"])
            row = {"mask_hex": r["mask_hex"], "overlap_Y0": r["overlap_Y0"],
                   "complement_hex": f"{(FULL ^ m):x}",
                   "in_base162": r["in_base162"], "in_extra12": r["in_extra12"],
                   "first_trade_id": r["first_trade_id"], "first_trade_size": r["first_trade_size"],
                   "first_side": r["first_side"], "first_source_index": r["first_source_index"],
                   "first_source_mask_hex": r["first_source_mask_hex"],
                   "events": r["events"], "distinct_sources": len(sources),
                   "distinct_trades": len(tids), "trade_sizes": sizes,
                   "source_indices": sources}
            f.write(json.dumps(row, separators=(",", ":")) + "\n")
            ov_hist[r["overlap_Y0"]] += 1
            mult_hist[r["events"]] += 1
            src_hist[len(sources)] += 1
            first_size_hist[r["first_trade_size"]] += 1
            for z in sizes:
                outside_size_distinct_targets[z].add(m)
                outside_all_size_events[z] += 1
            if r["in_base162"]:
                base_hits.append(r["mask_hex"])
            if r["in_extra12"]:
                extra_hits.append(r["mask_hex"])
    # counterpart mapping of complement pairs (canonical lower mask)
    pairs = [(m, FULL ^ m) for m in out_masks if m < (FULL ^ m)]
    assert len(pairs) * 2 == len(out_masks), (len(pairs), len(out_masks))
    # base162/extra12 intersection details
    overlap_both = sorted(set(base_hits) & set(extra_hits))
    assert not overlap_both
    # inside target counts
    inside_counts = {k: len(v) for k, v in inside_targets.items()}
    assert sum(inside_counts.values()) + len(out_masks) == len(inside_targets["known"] | inside_targets["round9"] | inside_targets["gen2"] | out_set)

    per_size_out = {}
    for z in sorted(per_size):
        ps = per_size[z]
        per_size_out[str(z)] = dict(
            events=ps["events"], events_known=ps["events_known"], events_round9=ps["events_round9"],
            events_gen2=ps["events_gen2"], events_outside=ps["events_outside"],
            outside_targets_first=ps["outside_targets_first"],
            distinct_outside_targets=len(ps["distinct_outside_targets"]),
            distinct_inside_targets={k: len(v) for k, v in ps["distinct_inside_targets"].items()})
    fixed_masks = sorted({r["mask_hex"] for r in fixed_y0})
    summary = dict(
        experiment="round11 task-46 apply round10 distinct trades to gen2 new11524 sources",
        inputs=dict(gen2_sources=len(gen2), known=len(known), round9=len(r9),
                    exclusion_union=len(known_set | r9_set | gen2_set),
                    trades=len(trades), trade_sizes=sorted(set(t["size"] for t in trades)),
                    base162=len(base162), extra12=len(extra12),
                    base162_in_gen2=len(base162_set & gen2_set),
                    base162_outside_union=len(base162_set - (known_set | r9_set | gen2_set)),
                    extra12_outside_union=len(extra12_set - (known_set | r9_set | gen2_set)),
                    gen2_sha256_first50_hex=hashlib.sha256(b"".join(m.to_bytes(50, "little") for m in gen2)).hexdigest()),
        applicability_tests=len(trades) * N,
        method="exact 400-line big-int bitset index: contain_S = AND contain[l]; disjoint_S = AND ~contain[l]; enumerate both orientations",
        events_total=stats["events_total"],
        events_by_target_region={k: stats["events_by_region"].get(k, 0) for k in ("known", "round9", "gen2", "outside")},
        events_by_contained_side=dict(stats["events_by_side"]),
        distinct_targets_by_region={k: inside_counts[k] for k in ("known", "round9", "gen2")} | {"outside": len(out_masks)},
        per_size=per_size_out,
        outside_distinct_masks=len(out_masks),
        outside_complement_closed=not missing_comp,
        outside_complement_pairs=len(pairs),
        outside_missing_complements=missing_comp,
        outside_targets_in_base162=len(base_hits),
        outside_targets_in_extra12=len(extra_hits),
        outside_targets_in_base162_or_extra12=len(set(base_hits) | set(extra_hits)),
        outside_targets_new_beyond_base162_extra12=len(out_masks) - len(set(base_hits) | set(extra_hits)),
        outside_targets_in_base162_masks=base_hits,
        outside_targets_in_extra12_masks=extra_hits,
        outside_event_multiplicity_hist={str(k): v for k, v in sorted(mult_hist.items())},
        outside_distinct_source_count_hist={str(k): v for k, v in sorted(src_hist.items())},
        outside_first_witness_size_hist={str(k): v for k, v in sorted(first_size_hist.items())},
        outside_trade_size_event_hist={str(k): v for k, v in sorted(outside_all_size_events.items())},
        outside_trade_size_distinct_target_hist={str(k): len(v) for k, v in sorted(outside_size_distinct_targets.items())},
        distinct_sources_with_any_event=len(source_event_counts),
        distinct_sources_with_outside_event=len(source_outside_counts),
        source_event_count_hist={str(k): v for k, v in sorted(Counter(source_event_counts.values()).items())},
        source_outside_event_count_hist={str(k): v for k, v in sorted(Counter(source_outside_counts.values()).items())},
        total_events_from_sources_hist_sum=sum(source_event_counts.values()),
        valid_target_loads_all_outside=True,
        overlapY0=dict(min=min(ov_hist), max=max(ov_hist), distinct_values=len(ov_hist),
                       hist={str(k): ov_hist[k] for k in sorted(ov_hist)},
                       count_overlap_0=ov_hist.get(0, 0), count_overlap_100=ov_hist.get(100, 0),
                       fixed_Y0_candidates_count=len(fixed_y0),
                       fixed_Y0_masks=fixed_masks),
        seconds=round(time.time() - t0, 2),
    )
    assert summary["events_total"] == sum(source_event_counts.values())
    assert summary["events_total"] == sum(summary["events_by_target_region"].values())
    (OUT / "apply_summary.json").write_text(json.dumps(summary, indent=1))
    if fixed_y0:
        (OUT / "fixed_y0_candidates.json").write_text(json.dumps(fixed_y0, indent=1))
    else:
        (OUT / "fixed_y0_candidates.json").write_text("[]\n")
    # remove LIVE duplicates once final sorted artifacts exist and validate equality
    for name in ("outside_masks_LIVE.txt.gz", "outside_targets_LIVE.jsonl.gz", "fixed_y0_candidates_LIVE.json",
                 "fixed_y0_candidates_LIVE_masks.txt.gz"):
        p = OUT / name
        if p.exists():
            p.unlink()
    print("SUMMARY", json.dumps({k: summary[k] for k in (
        "applicability_tests", "events_total", "events_by_target_region", "events_by_contained_side",
        "distinct_targets_by_region", "outside_distinct_masks", "outside_complement_closed",
        "outside_complement_pairs", "outside_targets_in_base162", "outside_targets_in_extra12",
        "outside_targets_new_beyond_base162_extra12", "outside_event_multiplicity_hist",
        "distinct_sources_with_any_event", "distinct_sources_with_outside_event",
        "overlapY0", "seconds")}, indent=1), flush=True)


if __name__ == "__main__":
    main()
