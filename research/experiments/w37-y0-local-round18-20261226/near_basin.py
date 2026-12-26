#!/usr/bin/env python3
"""Relate low-energy fixed-Y0 residual local-search best states to the tracked
overlap-2 near-cover Zfree (K3290/K3292), and summarize defect supports.

Read-only use of tracked w37-near-repair-overlap2-20261226/geom.py for M_O2
action on lines; independent re-verification of Zfree 98 lines, loads1 on D.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-near-repair-overlap2-20261226"))
from geom import build_geometry, apply_M, M_O2, point_loads  # noqa: E402

pts, lines, y0, lset, lop, pindex = build_geometry()
perm, Zall = apply_M(M_O2, pts, lines, lset, lop, pindex, y0)
Y0set = set(y0)
Zall = sorted(set(Zall))
Zfree = sorted(set(Zall) - Y0set)
U = sorted(set(range(400)) - Y0set - set(Zfree))
assert len(Zall) == 100 and len(Zfree) == 98 and Y0set & set(Zfree) == set()
lz = point_loads(lines, Zfree)
D = sorted(p for p in range(400) if lz[p] != 2)
assert len(D) == 16 and set(lz[p] for p in D) == {1}
assert all(lz[p] == 2 for p in range(400) if p not in D)
L103 = sorted(lines[103]); H117 = sorted(lines[117])
assert sorted(L103 + H117) == D
info = json.loads((HERE / "free_to_orig.json").read_text())
free = info["free_to_orig"]; orig2free = {o: i for i, o in enumerate(free)}
Zfree_f = set(orig2free[x] for x in Zfree)

runs = sorted(HERE.glob("*.tsv"))
records = []
for path in runs:
    for ln in path.read_text().splitlines():
        c = ln.split("\t")
        if c[0] != "TASK" or c[1] == "descent":
            continue
        E = int(c[6]); hx = c[11]
        mask = int(hx, 16)
        bits = [i for i in range(400) if mask >> i & 1]
        assert len(bits) == 100 and not (set(bits) & Y0set)
        loads = [0] * 400
        for li in bits:
            for p in lines[li]:
                loads[p] += 1
        assert sum((l - 2) ** 2 for l in loads) == E
        low = tuple(p for p in range(400) if loads[p] < 2)
        high = tuple(p for p in range(400) if loads[p] > 2)
        records.append({
            "run": path.name, "task": int(c[2]), "E": E, "hex": hx,
            "ovZfree": len(set(bits) & set(Zfree)),
            "ovM2Y0": len(set(bits) & set(Zall)),
            "ovY0": len(set(bits) & Y0set),
            "low": low, "high": high,
            "low_counts": dict(Counter(loads[p] for p in low)),
            "high_counts": dict(Counter(loads[p] for p in high)),
        })
print(f"Zfree lines={len(Zfree)} loads D={len(D)} all1={all(lz[p]==1 for p in D)}; D==L103+H117:{sorted(L103+H117)==D}")
print(f"parsed {len(records)} tabu/sa TASK rows from {len(runs)} tsv files")
summary = {"Zfree_size": len(Zfree), "D": D, "L103": L103, "H117": H117,
           "Zfree_lines": Zfree, "records": records}
# overlap with Zfree by energy bin
byE = defaultdict(list)
for r in records:
    byE[r["E"]].append(r)
print("\nE -> n, overlap with Zfree (min/mean/max), overlap with full M2(Y0) (min/mean/max)")
for E in sorted(byE):
    rs = byE[E]
    if E <= 64:
        oz = [r["ovZfree"] for r in rs]; om = [r["ovM2Y0"] for r in rs]
        print(f" E={E:3d} n={len(rs):3d} ovZfree {min(oz)}/{sum(oz)/len(oz):.1f}/{max(oz)}  ovM2Y0 {min(om)}/{sum(om)/len(om):.1f}/{max(om)}")
print("\nAll energies ovZfree: min/mean/max = ", min(r["ovZfree"] for r in records), round(sum(r["ovZfree"] for r in records) / len(records), 2), max(r["ovZfree"] for r in records))
# defect-support frequencies
key = lambda r: (r["low"], r["high"])
supp = Counter(key(r) for r in records)
print("\nTop defect-support pairs (low tuple -> high tuple) across all runs:")
for (low, high), n in supp.most_common(12):
    Es = sorted(set(r["E"] for r in records if r["low"] == low and r["high"] == high))
    print(f" n={n:3d} Es={Es} low={list(low)} high={list(high)}")
print("\nE==16 states:")
for r in records:
    if r["E"] == 16:
        print(f" {r['run']} task={r['task']} ovZfree={r['ovZfree']} ovM2Y0={r['ovM2Y0']} low={r['low']} high={r['high']}")
# relation of defect point sets to lines
linesets = {tuple(sorted(x)) for x in lines}
print("\nTop support sets that are lines or unions/differences of the two E lines:")
for (low, high), n in supp.most_common(8):
    def desc(ps):
        if tuple(sorted(ps)) in linesets:
            li = lines.index(tuple(sorted(x)) for x in []) if False else None
            # find line id
            li = next(i for i, x in enumerate(lines) if sorted(x) == sorted(ps))
            return f"LINE {li}"
        return f"size{len(ps)}"
    print(f" n={n} low: {desc(low)} high: {desc(high)}")
# histogram of ovZfree among min-energy states E<=24
print("\novZfree histogram among E<=24 best states:", dict(sorted(Counter(r["ovZfree"] for r in records if r["E"] <= 24).items())))
# do E<=24 states contain all of Zfree? max overlap
print("max ovZfree overall:", max(r["ovZfree"] for r in records))
(HERE / "near_basin.json").write_text(json.dumps(summary, indent=1) + "\n")
