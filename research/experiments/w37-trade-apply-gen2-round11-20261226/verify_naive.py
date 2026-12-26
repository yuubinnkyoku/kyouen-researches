"""Round11 task-46 independent verification of the trade-switching events.

Recomputes applicability from scratch with the plain per-(trade,source)
definition (no containment bitsets): for every one of the 2,955 trades and
every one of the 11,524 gen2 masks test
  P subset C and N disjoint C -> target C xor (P|N), side p
  N subset C and P disjoint C -> target C xor (P|N), side n
and compares the full event multiset against output/events_all.jsonl.gz, the
outside-union target set against output/outside_masks.txt.gz, and each target's
events/sources/trades/first witness against output/outside_targets.jsonl.gz.
Every outside target is re-checked geometrically against geometry.json with
explicit point-load loops (200 lines, loads {4:400}); complement closure and
Y0 overlaps are re-derived from tracked sources.  Read-only on tracked files.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
NT = ROOT / "research/experiments/w37-newtrades-round10-20261226"
SC = ROOT / "research/experiments/w37-switch-closure-round10-20261226"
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
    gen2 = load_list(SC / "output/gen2_unique_masks_all.txt.gz")
    known_set = set(load_list(NT / "known27480_masks.txt.gz"))
    r9_set = set(load_list(NT / "new1670_masks.txt.gz"))
    gen2_set = set(gen2)
    base_set = set(load_list(NT / "trade_switch_outside_masks.txt.gz"))
    extra_set = set(load_list(NT / "closure_extra_masks.txt.gz"))
    assert len(gen2) == 11524 and len(known_set) == 27480 and len(r9_set) == 1670
    trades = []
    with gzip.open(NT / "distinct_trades.jsonl.gz", "rt") as f:
        for line in f:
            if line.strip():
                trades.append(json.loads(line))
    assert len(trades) == 2955

    expected = Counter()
    with gzip.open(OUT / "events_all.jsonl.gz", "rt") as f:
        for line in f:
            e = json.loads(line)
            expected[(e["t"], e["s"], e["o"], e["c"], e["r"])] += 1
    outside_masks_file = set(f"{m:x}" for m in load_list(OUT / "outside_masks.txt.gz"))

    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)

    def verify_geom(m):
        if m.bit_count() != 200:
            return False
        ld = [0] * 400
        x = m
        while x:
            lsb = x & -x
            l = lsb.bit_length() - 1
            x ^= lsb
            for p in lines[l]:
                ld[p] += 1
        return all(v == 4 for v in ld)

    y0 = 0
    for l in json.load(open(SATCL))["solution"]:
        y0 |= 1 << int(l)
    assert y0.bit_count() == 100

    naive = Counter()
    outside_set = set()
    first = {}
    per_target_sizes = defaultdict(set)
    per_target_sources = defaultdict(set)
    per_target_events = Counter()
    tests = 0
    gs = gen2_set
    ks = known_set
    rs = r9_set
    for t in trades:
        tid, z = t["trade_id"], t["size"]
        p = int(t["p_mask_hex"], 16)
        n = int(t["n_mask_hex"], 16)
        x = p | n
        assert p & n == 0 and p.bit_count() == n.bit_count() == z
        for idx, m in enumerate(gen2):
            tests += 1
            if (m & p) == p:
                if m & n:
                    continue
                side = "p"
            else:
                if (m & n) != n or (m & p):
                    continue
                side = "n"
            # applicability re-derived: contained side all present, opposite side absent
            tgt = m ^ x
            assert tgt.bit_count() == 200 and tgt != m
            if tgt in ks:
                region = "known"
            elif tgt in rs:
                region = "round9"
            elif tgt in gs:
                region = "gen2"
            else:
                region = "outside"
            h = f"{tgt:x}"
            naive[(tid, idx, side, h, region)] += 1
            if region == "outside":
                if tgt not in outside_set:
                    outside_set.add(tgt)
                    first[tgt] = (tid, z, side, idx)
                per_target_events[tgt] += 1
                per_target_sizes[tgt].add(z)
                per_target_sources[tgt].add(idx)
    print("naive scan done: tests", tests, "events", sum(naive.values()), "outside distinct",
          len(outside_set), "wall", round(time.time() - t0, 2), flush=True)
    assert tests == 2955 * 11524 == 34053420
    assert naive == expected, ("event multiset mismatch", len(naive), len(expected),
                               list((naive - expected).items())[:3], list((expected - naive).items())[:3])
    print("event multiset exact match (trade,source,side,target,region): True", flush=True)

    bad_loads = [hex(m) for m in sorted(outside_set) if not verify_geom(m)]
    assert not bad_loads
    comp_missing = [hex(m) for m in outside_set if (FULL ^ m) not in outside_set]
    assert not comp_missing
    assert {f"{m:x}" for m in outside_set} == outside_masks_file
    print("outside set exact match:", len(outside_set), "bad loads 0, complement closed True", flush=True)

    # compare per-target aggregated records
    rows = {}
    with gzip.open(OUT / "outside_targets.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            rows[int(r["mask_hex"], 16)] = r
    assert set(rows) == outside_set
    mismatches = 0
    for m in sorted(outside_set):
        r = rows[m]
        tid, z, side, idx = first[m]
        ov = (m & y0).bit_count()
        ok = (r["mask_hex"] == f"{m:x}" and r["overlap_Y0"] == ov
              and r["in_base162"] == (m in base_set) and r["in_extra12"] == (m in extra_set)
              and r["first_trade_id"] == tid and r["first_trade_size"] == z
              and r["first_side"] == side and r["first_source_index"] == idx
              and r["first_source_mask_hex"] == f"{gen2[idx]:x}"
              and r["events"] == per_target_events[m]
              and r["distinct_sources"] == len(per_target_sources[m])
              and r["trade_sizes"] == sorted(per_target_sizes[m])
              and r["source_indices"] == sorted(per_target_sources[m])
              and r["complement_hex"] == f"{(FULL ^ m):x}")
        if not ok:
            mismatches += 1
            print("ROW MISMATCH", hex(m), r, first[m], ov)
    assert mismatches == 0
    # events region totals
    reg = Counter()
    for (tid, idx, side, h, region), c in naive.items():
        reg[region] += c
    print("region totals", dict(reg), "row mismatches", mismatches, flush=True)

    # cross-check apply summary headline numbers against naive results
    summ = json.load(open(OUT / "apply_summary.json"))
    assert summ["events_total"] == sum(naive.values())
    assert summ["events_by_target_region"] == {k: reg.get(k, 0) for k in ("known", "round9", "gen2", "outside")}
    assert summ["outside_distinct_masks"] == len(outside_set)
    assert summ["outside_targets_in_base162"] == len(outside_set & base_set)
    assert summ["outside_targets_in_extra12"] == len(outside_set & extra_set)
    assert summ["outside_targets_new_beyond_base162_extra12"] == len(outside_set - base_set - extra_set)
    assert summ["overlapY0"]["min"] == min((m & y0).bit_count() for m in outside_set)
    assert summ["overlapY0"]["max"] == max((m & y0).bit_count() for m in outside_set)
    assert summ["overlapY0"]["count_overlap_100"] == sum(1 for m in outside_set if (m & y0).bit_count() == 100)
    assert summ["overlapY0"]["count_overlap_0"] == sum(1 for m in outside_set if (m & y0).bit_count() == 0)

    out = dict(tested_pairs=tests, event_multiset_exact_match=True,
               events=sum(naive.values()), outside_targets=len(outside_set),
               outside_bad_loads=0, outside_complement_closed=True,
               per_target_rows_checked=len(outside_set), per_target_rows_mismatches=0,
               events_by_region=dict(reg), summary_consistent=True,
               seconds=round(time.time() - t0, 2))
    (OUT / "naive_verify_summary.json").write_text(json.dumps(out, indent=1))
    print("NAIVE VERIFY DONE", json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
