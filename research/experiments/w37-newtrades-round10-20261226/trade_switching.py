"""Round10 task-42 stage D: apply every distinct component trade discovered in
stage B (sizes 24..50, all connected verified trades) to every cover in the
augmented catalog known27480 U new1670. An applicable event is a cover C with one
trade side P contained and the opposite side N disjoint (or vice versa); the
switched cover is C' = C triangle (P union N). Endpoints of the originating pairs
are always applicable. Any target outside the 29,150-cover catalog is a newly
discovered valid m4 cover. Writes only scratch/newtrades-round10.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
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
    known = load_list(HERE / "known27480_masks.txt.gz")
    new = load_list(HERE / "new1670_masks.txt.gz")
    catalog = set(known) | set(new)
    assert len(catalog) == 29150
    trades = []
    with gzip.open(HERE / "distinct_trades.jsonl.gz", "rt") as f:
        for line in f:
            t = json.loads(line)
            trades.append(t)
    print("trades", len(trades), "wall", round(time.time() - t0, 2), flush=True)
    lines = json.load(open(ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"))["lines"]

    def verify(m):
        if m.bit_count() != 200:
            return False
        ld = [0] * 400
        x = m
        while x:
            lsb = x & -x
            i = lsb.bit_length() - 1
            x ^= lsb
            for p in lines[i]:
                ld[p] += 1
        return all(v == 4 for v in ld)

    outside = {}
    stats = {"trades": len(trades), "events": 0, "events_known_source": 0, "events_new_source": 0,
             "events_target_in_known": 0, "events_target_in_new": 0, "events_target_outside": 0}
    per_size = defaultdict(lambda: Counter())
    events_sample = []
    for ti, t in enumerate(trades):
        p = int(t["p_mask_hex"], 16)
        n = int(t["n_mask_hex"], 16)
        assert p.bit_count() == n.bit_count() == t["size"] and p & n == 0
        x = p | n
        for src_kind, arr in (("known", known), ("new", new)):
            for idx, m in enumerate(arr):
                mp = m & p
                if mp == p:
                    if m & n:
                        continue
                    side = "p"
                else:
                    mn = m & n
                    if mn != n or m & p:
                        continue
                    side = "n"
                # applicable
                m2 = m ^ x
                assert m2.bit_count() == 200 and m2 != m
                stats["events"] += 1
                stats[f"events_{src_kind}_source"] += 1
                cs = per_size[t["size"]]
                cs["events"] += 1
                if m2 in known:
                    stats["events_target_in_known"] += 1
                    cs["target_known"] += 1
                    in_cat = True
                elif m2 in new:
                    stats["events_target_in_new"] += 1
                    cs["target_new"] += 1
                    in_cat = True
                else:
                    stats["events_target_outside"] += 1
                    cs["target_outside"] += 1
                    in_cat = False
                    if m2 not in outside:
                        ok = verify(m2)
                        assert ok, ("invalid switch target", hex(m2))
                        outside[m2] = {"mask_hex": f"{m2:x}", "trade_id": t["trade_id"], "trade_size": t["size"],
                                       "trade_count": t["count"], "source_kind": src_kind, "source_index": idx,
                                       "source_mask_hex": f"{m:x}", "side_contained": side}
                if len(events_sample) < 40 and t["size"] != 24:
                    events_sample.append({"trade_id": t["trade_id"], "size": t["size"], "source_kind": src_kind,
                                          "source_index": idx, "target_in_catalog": in_cat, "side": side})
        if (ti + 1) % 250 == 0:
            print("trade progress", ti + 1, "events", stats["events"], "outside", len(outside), "wall", round(time.time() - t0, 2), flush=True)
            if outside:
                # live save immediately
                with gzip.open(HERE / "trade_switch_outside_masks_LIVE.txt.gz", "wt") as f:
                    for m in sorted(outside):
                        f.write(f"{m:x}\n")
                json.dump(list(outside.values()), open(HERE / "trade_switch_outside_LIVE.json", "w"))
    print("DONE events", stats["events"], "outside", len(outside), "wall", round(time.time() - t0, 2), flush=True)
    for sz in sorted(per_size):
        print("size", sz, dict(per_size[sz]), flush=True)
    summary = {**stats, "outside_distinct_masks": len(outside), "per_size": {str(k): dict(v) for k, v in sorted(per_size.items())},
               "seconds": round(time.time() - t0, 2)}
    json.dump(summary, open(HERE / "trade_switch_summary.json", "w"), indent=1)
    json.dump(list(outside.values()), open(HERE / "trade_switch_outside.json", "w"), indent=1)
    if outside:
        with gzip.open(HERE / "trade_switch_outside_masks.txt.gz", "wt") as f:
            for m in sorted(outside):
                f.write(f"{m:x}\n")
        print("!!! OUTSIDE-CATALOG COVERS VIA TRADE SWITCHING:", len(outside), flush=True)
        for m in sorted(outside)[:10]:
            print("   ", f"{m:x}", outside[m], flush=True)
    print("wall", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
