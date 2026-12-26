"""Round10 task-42 follow-up: iterate switching by all 2,955 stage-B trades starting
from the 162 new covers discovered in stage D (second-generation closure).
Each wave applies each verified trade to every cover in the previous frontier;
targets outside the augmented pool are new m4 covers. Deterministic; cap/time guard.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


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
    base162 = sorted(int(r["mask_hex"], 16) for r in json.load(open(HERE / "trade_switch_outside.json")))
    pool = set(known) | set(new) | set(base162)
    trades = []
    with gzip.open(HERE / "distinct_trades.jsonl.gz", "rt") as f:
        for line in f:
            t = json.loads(line)
            trades.append((int(t["p_mask_hex"], 16), int(t["n_mask_hex"], 16), t["size"], t["trade_id"]))
    print("pool", len(pool), "trades", len(trades), "wall", round(time.time() - t0, 2), flush=True)
    geo = json.load(open(ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"))
    lines = [tuple(L) for L in geo["lines"]]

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

    waves = []
    frontier = base162
    all_new = set(base162)
    for wave in range(1, 9):
        newmap = {}
        stats = {"wave": wave, "frontier": len(frontier), "events": 0, "outside_events": 0, "new_distinct": 0, "by_size": Counter()}
        for p, n, sz, tid in trades:
            x = p | n
            for idx, m in enumerate(frontier):
                if (m & p) == p:
                    if m & n:
                        continue
                elif (m & n) == n and not (m & p):
                    pass
                else:
                    continue
                stats["events"] += 1
                m2 = m ^ x
                assert m2.bit_count() == 200
                if m2 in pool:
                    continue
                stats["outside_events"] += 1
                if m2 not in newmap:
                    assert verify(m2)
                    newmap[m2] = {"mask_hex": f"{m2:x}", "wave": wave, "trade_id": tid, "trade_size": sz,
                                  "source_mask_hex": f"{m:x}", "source_index_in_frontier": idx}
                    stats["new_distinct"] += 1
                    stats["by_size"][sz] += 1
            # live save per trade
        stats["by_size"] = dict(stats["by_size"])
        stats["wall"] = round(time.time() - t0, 2)
        waves.append(stats)
        print("wave", wave, "frontier", len(frontier), "events", stats["events"], "outside_events", stats["outside_events"],
              "new_distinct", stats["new_distinct"], "by_size", stats["by_size"], "wall", stats["wall"], flush=True)
        if not newmap:
            break
        for m, info in newmap.items():
            pool.add(m)
            all_new.add(m)
        # save incrementally
        json.dump({"waves": waves, "new_after_base162": [info for m, info in sorted(newmap.items())]}, open(HERE / f"closure_wave{wave}.json", "w"), indent=1)
        frontier = sorted(newmap)
        if len(all_new) > 5000 or time.time() - t0 > 90:
            print("cap reached", len(all_new), round(time.time() - t0, 2), flush=True)
            break
    extra = sorted(all_new - set(base162))
    summary = {"waves": waves, "extra_beyond_base162": len(extra), "total_outside_original29150": len(all_new),
               "seconds": round(time.time() - t0, 2)}
    json.dump(summary, open(HERE / "closure_summary.json", "w"), indent=1)
    if extra:
        allrecs = {}
        for w in range(1, len(waves) + 1):
            p = HERE / f"closure_wave{w}.json"
            if p.exists():
                for r in json.load(open(p))["new_after_base162"]:
                    allrecs[r["mask_hex"]] = r
        json.dump([allrecs[f"{m:x}"] for m in extra], open(HERE / "closure_extra_covers.json", "w"), indent=1)
        with gzip.open(HERE / "closure_extra_masks.txt.gz", "wt") as f:
            for m in extra:
                f.write(f"{m:x}\n")
        print("!!! EXTRA COVERS BEYOND BASE162:", len(extra), flush=True)
    print("DONE wall", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
