#!/usr/bin/env python3
"""Step 1b (supplementary): scan cross-pool pairs for multi-component P-N differences.

Pools: A=186 local repaired; B=1428 fixed B_pseudo known; E=7 extras (Y0 + 6 newly
verified CP-SAT/root & trade-closure witnesses). Usage: python scan_pairs.py A-B|A-E|B-E|E-E|B-B|ALL
Writes multi_<group>.jsonl.gz only for k>=2 pairs (full component masks) and stats json.
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hyb_common as HC
from analyze_pairs import components


def load_pools():
    pools = json.load(gzip.open(HERE / "pools.json.gz", "rt", encoding="utf-8"))
    out = {}
    for name in ("A", "B", "E"):
        out[name] = [(int(r["hex"], 16), r.get("cid", r.get("source", r["idx"]))) for r in pools[name]]
    return out


def scan_group(name, P, Q, adj, same=False):
    t0 = time.time()
    k_hist = Counter()
    psize_hist = Counter()
    part_hist = Counter()
    multiset_hist = Counter()
    multi_records = []
    npairs = 0
    balanced_all = True
    for i, (D1, id1) in enumerate(P):
        js = range(i + 1, len(Q)) if same else range(len(Q))
        for j in js:
            D2, id2 = Q[j]
            x = D1 & ~D2
            y = D2 & ~D1
            assert x.bit_count() == y.bit_count()
            ps = x.bit_count()
            comps = components(x, y, adj)
            k = len(comps)
            balanced = all(a == b for a, b, _, _ in comps)
            if not balanced:
                balanced_all = False
            k_hist[k] += 1
            psize_hist[ps] += 1
            if k >= 2:
                part = tuple(sorted(a for a, _, _, _ in comps))
                ms = tuple(sorted((a, b) for a, b, _, _ in comps))
                part_hist[part] += 1
                multiset_hist[ms] += 1
                multi_records.append(dict(group=name, i=i, j=j, id1=id1, id2=id2, ps=ps, k=k, balanced=balanced,
                                          parts=list(part),
                                          comps=[dict(p=a, n=b, Pm=format(cP, "0100x"), Nm=format(cN, "0100x"))
                                                 for a, b, cP, cN in comps]))
            npairs += 1
    dt = time.time() - t0
    stats = dict(group=name, npairs=npairs, elapsed_s=round(dt, 2), all_balanced=balanced_all,
                 k_hist={str(k): v for k, v in sorted(k_hist.items())},
                 psize_min=min(psize_hist) if psize_hist else None, psize_max=max(psize_hist) if psize_hist else None,
                 psize_hist={str(k): v for k, v in sorted(psize_hist.items())},
                 multi_pairs=len(multi_records),
                 k_ge2_partitions={",".join(map(str, k)): v for k, v in sorted(part_hist.items())},
                 multiset_hist={str(list(ms)): v for ms, v in sorted(multiset_hist.items(), key=lambda kv: (-len(kv[1]), str(kv[0])))[:200]})
    with gzip.open(HERE / f"multi_{name}.jsonl.gz", "wt", encoding="utf-8") as f:
        for r in multi_records:
            f.write(json.dumps(r, separators=(",", ":")) + "\n")
    (HERE / f"scan_{name}_stats.json").write_text(json.dumps(stats, indent=1) + "\n")
    print(f"[{name}] pairs={npairs} elapsed={dt:.1f}s all_balanced={balanced_all} k_hist={dict(sorted(k_hist.items()))} "
          f"multi_pairs={len(multi_records)}", flush=True)
    if multi_records:
        print("  k_ge2 part hist:", {",".join(map(str, k)): v for k, v in sorted(part_hist.items())}, flush=True)
    return stats


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "A-B"
    lines = HC.geometry()
    adj, _ = HC.build_adj(lines)
    pools = load_pools()
    groups = []
    if which == "ALL":
        groups = [("A-B", pools["A"], pools["B"], False), ("A-E", pools["A"], pools["E"], False),
                  ("B-E", pools["B"], pools["E"], False), ("E-E", pools["E"], pools["E"], True),
                  ("B-B", pools["B"], pools["B"], True)]
    else:
        for g in which.split(","):
            a, b = g.split("-")
            groups.append((g, pools[a], pools[b], a == b))
    allstats = {}
    for name, P, Q, same in groups:
        allstats[name] = scan_group(name, P, Q, adj, same)
    (HERE / f"scan_{which.replace(',', '_')}_all.json").write_text(json.dumps(allstats, indent=1) + "\n")


if __name__ == "__main__":
    main()
