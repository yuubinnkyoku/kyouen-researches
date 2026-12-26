"""Round10 independent verification and aggregation of augmented-catalog sweep events.

Every event in hits_<tag>.jsonl is re-derived from tracked trades + geometry +
the stored transvection sequence, then checked for:
  * images are partial spreads with equal point incidences (trade property),
  * source cover C is a valid m4 cover in the augmented catalog,
  * removed side subset C, added side disjoint C,
  * C' = (C \\ removed) union added equals stored mask, has 200 lines loads {4:400},
  * membership classification against known27,480 and round9 new1,670.
Outputs verified per-event rows, aggregate statistics, unique new-gen masks.
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRADE1 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
TRADE2 = ROOT / "research/experiments/w37-trades25-20261226/output/a24_second_trade.json"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
FULL = (1 << 400) - 1


def load_masks(name):
    arr = np.load(HERE / name)
    out = []
    for row in arr:
        m = 0
        for w in range(7):
            m |= int(row[w]) << (64 * w)
        out.append(m)
    return out


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    d1 = json.load(open(TRADE1)); d2 = json.load(open(TRADE2))
    A1, R1, A2, R2 = d1["A"], d1["R"], d2["A"], d2["R"]
    P = np.load(HERE / "transvections_2400x400.npy").tolist()
    K = load_masks("known27480_masks.npy"); N9 = load_masks("new1670_masks.npy")
    A = load_masks("augmented29150_masks.npy")
    Kset, Nset, Aset = set(K), set(N9), set(A)
    assert len(Kset) == 27480 and len(Nset) == 1670 and not (Kset & Nset)
    assert Kset | Nset == Aset
    ida = {m: i for i, m in enumerate(A)}

    def region(m):
        if m in Kset:
            return "known"
        if m in Nset:
            return "round9"
        return "outside_aug"

    def loads_ok(m):
        if m.bit_count() != 200:
            return False
        for p in range(400):
            c = 0
            x = m
            for l in pt_lines[p]:
                c += (m >> l) & 1
            if c != 4:
                return False
        return True

    def side_check(S):
        pts = []
        for l in S:
            pts.extend(lines[l])
        return len(set(S)) == len(S) and len(pts) == len(set(pts)) == 8 * len(S)

    def incidence(S):
        c = Counter()
        for l in S:
            c.update(lines[l])
        return c

    tags = sys.argv[1:]
    if not tags:
        tags = sorted(p.name[len("result_"):-len(".json")] for p in HERE.glob("result_gen2_s*.json"))
    all_hits = []
    per_tag = {}
    all_new = set()
    new_first_seed = {}
    new_seeds = defaultdict(set)
    c_ok_cache = {}
    sample_cache = {}
    for tag in tags:
        rp = HERE / f"result_{tag}.json"
        if not rp.exists():
            print("skip unfinished tag", tag)
            continue
        res = json.loads(rp.read_text())
        hits = [json.loads(line) for line in open(HERE / f"hits_{tag}.jsonl", encoding="utf-8") if line.strip()]
        nbad = 0
        verified = []
        for h in hits:
            try:
                assert h["type"] == "walk"
                seq = h["tseq"]
                assert h["seed"] == res["seed"] and h["walk"] == res["walk"] == len(seq)
                assert all(isinstance(t, int) and 0 <= t < 2400 for t in seq)
                ck = (h["seed"], h["s"])
                if ck not in sample_cache:
                    a1, r1, a2, r2 = A1[:], R1[:], A2[:], R2[:]
                    for ti in seq:
                        row = P[ti]
                        a1 = [row[x] for x in a1]; r1 = [row[x] for x in r1]
                        a2 = [row[x] for x in a2]; r2 = [row[x] for x in r2]
                    sample_cache[ck] = (a1, r1, a2, r2)
                a1, r1, a2, r2 = sample_cache[ck]
                key = h["key"]
                assert key in ("R1", "A1", "R2", "A2")
                trade, orient = key[1], ("R_in_C" if key[0] == "R" else "A_in_C")
                assert h["trade"] == trade and h["orient"] == orient
                img = {"R1": (r1, a1), "A1": (a1, r1), "R2": (r2, a2), "A2": (a2, r2)}[key]
                inside, outside = img
                # trade images are valid partial spreads with equal point incidences
                assert side_check(a1) and side_check(r1) and side_check(a2) and side_check(r2)
                assert incidence(a1) == incidence(r1) and incidence(a2) == incidence(r2)
                idx = h["src_id"]
                C = A[idx]
                assert h["src_region"] == region(C)
                # containment / disjointness exact on geometry
                assert all((C >> l) & 1 for l in inside)
                assert all(not ((C >> l) & 1) for l in outside)
                if idx not in c_ok_cache:
                    c_ok_cache[idx] = loads_ok(C)
                assert c_ok_cache[idx]
                rm = 0
                for l in inside: rm |= 1 << l
                am = 0
                for l in outside: am |= 1 << l
                assert (C & rm) == rm and (C & am) == 0
                Cnew = (C & ~rm) | am
                assert Cnew == int(h["cnew"], 16)
                assert Cnew != C and loads_ok(Cnew)
                reg = region(Cnew)
                assert h["cnew_region"] == reg
                assert h["cnew_in_aug"] == (reg != "outside_aug")
                if reg != "outside_aug":
                    assert h["aug_id"] == ida[Cnew]
                else:
                    assert h["aug_id"] is None
                    all_new.add(Cnew)
                    new_first_seed.setdefault(Cnew, h["seed"])
                    new_seeds[Cnew].add(h["seed"])
                verified.append(dict(tag=tag, seed=h["seed"], s=h["s"], key=key, trade=trade,
                                     orient=orient, src_id=idx, src_region=h["src_region"],
                                     src_hex=hex(C), cnew=hex(Cnew), cnew_region=reg,
                                     aug_id=h["aug_id"], tseq=seq))
                all_hits.append(verified[-1])
            except AssertionError as e:
                nbad += 1
                print("BAD EVENT", tag, h.get("s"), h.get("key"), repr(e), flush=True)
                if nbad > 10:
                    raise
        cnt = Counter(v["cnew_region"] for v in verified)
        srcc = Counter(v["src_region"] for v in verified)
        per_tag[tag] = dict(samples=res["samples"], walk=res["walk"], seed=res["seed"],
                            events_result=res["events"], events_verified=len(verified), bad=nbad,
                            new_unique_in_tag=res["new_unique"],
                            cnew_region=dict(cnt), src_region=dict(srcc),
                            src_distinct_result=res["distinct_source_covers_switched"],
                            in_aug_result=res["stats"]["in_aug"],
                            elapsed_s=res["elapsed_s"], rate_per_s=res["rate_per_s"])
        print(f"{tag}: events {len(verified)} verified bad={nbad} new_unique={res['new_unique']} cnew={dict(cnt)} src={dict(srcc)}", flush=True)

    new_sorted = sorted(all_new)
    newset = set(new_sorted)
    comp_ok = all((FULL ^ m) in newset for m in new_sorted)
    c_low = Counter()
    for m in new_sorted:
        pass
    multi_seed = sum(1 for m in new_sorted if len(new_seeds[m]) > 1)
    ev_multi = Counter(v["cnew"] for v in all_hits if v["cnew_region"] == "outside_aug")
    agg = dict(tags=per_tag, total_samples=sum(p["samples"] for p in per_tag.values()),
               total_events_result=sum(p["events_result"] for p in per_tag.values()),
               total_events_verified=sum(p["events_verified"] for p in per_tag.values()),
               total_bad=sum(p["bad"] for p in per_tag.values()),
               cnew_region_total=dict(Counter(v["cnew_region"] for v in all_hits)),
               src_region_total=dict(Counter(v["src_region"] for v in all_hits)),
               by_trade=dict(Counter(v["trade"] for v in all_hits)),
               by_orient=dict(Counter(v["orient"] for v in all_hits)),
               by_key=dict(Counter(v["key"] for v in all_hits)),
               by_trade_orient=dict(Counter(v["trade"] + "/" + v["orient"] for v in all_hits)),
               by_pair=dict(Counter(v["src_region"] + "->" + v["cnew_region"] for v in all_hits)),
               distinct_source_covers=dict(
                   known=len({v["src_id"] for v in all_hits if v["src_region"] == "known"}),
                   round9=len({v["src_id"] for v in all_hits if v["src_region"] == "round9"}),
                   extra=len({v["src_id"] for v in all_hits if v["src_region"] == "extra"})),
               distinct_aug_rediscovered_masks=len({v["cnew"] for v in all_hits if v["cnew_region"] != "outside_aug"}),
               distinct_aug_rediscovered_known=len({v["cnew"] for v in all_hits if v["cnew_region"] == "known"}),
               distinct_aug_rediscovered_round9=len({v["cnew"] for v in all_hits if v["cnew_region"] == "round9"}),
               new_unique_total=len(new_sorted),
               new_complement_closed=comp_ok,
               new_masks_in_multiple_seeds=multi_seed,
               new_events_total=sum(ev_multi.values()),
               new_event_multiplicity_of_masks=dict(Counter(ev_multi.values())),
               all_events_verified=True, elapsed_s=round(time.time() - t0, 2))
    assert agg["total_bad"] == 0
    # write compact outputs
    with open(HERE / "new_gen2_all_unique_masks.txt", "w", newline="\n") as f:
        for m in new_sorted:
            f.write(hex(m) + "\n")
    with gzip.open(HERE / "gen2_all_verified_events.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for v in all_hits:
            f.write(json.dumps(v, separators=(",", ":")) + "\n")
    (HERE / "analysis_gen2.json").write_text(json.dumps(agg, indent=1))
    print(json.dumps({k: agg[k] for k in ("total_samples", "total_events_result", "total_events_verified", "total_bad", "cnew_region_total", "src_region_total", "by_trade", "by_orient", "by_key", "by_pair", "distinct_source_covers", "distinct_aug_rediscovered_masks", "distinct_aug_rediscovered_known", "distinct_aug_rediscovered_round9", "new_unique_total", "new_complement_closed", "new_masks_in_multiple_seeds", "new_events_total", "new_event_multiplicity_of_masks", "elapsed_s")}, indent=1), flush=True)


if __name__ == "__main__":
    main()
