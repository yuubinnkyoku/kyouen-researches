"""Validate walker HIT masks, dedup, profile, overlaps with known sets.

Usage: python classify_hits.py hits1.tsv [hits2.tsv ...]
Writes hits_classified.jsonl.gz (all distinct hits) and prints summary.
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
geom = [tuple(map(int, L.split())) for L in (HERE / "geom.txt").read_text().splitlines() if L.strip()]
pt_lines = [[] for _ in range(400)]
for l, L in enumerate(geom):
    for p in L:
        pt_lines[p].append(l)
PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}

def validate(mask):
    assert mask.bit_count() == 100
    S = [l for l in range(400) if (mask >> l) & 1]
    loads = [0] * 400
    for l in S:
        for p in geom[l]:
            loads[p] += 1
    assert all(v == 2 for v in loads), Counter(loads)
    return S

def profile(S):
    pos = {l: i for i, l in enumerate(S)}
    adj = [0] * 100
    for p in range(400):
        mem = [pos[l] for l in pt_lines[p] if l in pos]
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                a, b = mem[i], mem[j]
                adj[a] |= 1 << b
                adj[b] |= 1 << a
    h = Counter()
    for i in range(100):
        ai = adj[i]
        for j in range(i + 1, 100):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))

recs = json.loads((HERE / "validated_covers.json").read_text())
repaired = {int(r["mask_hex"], 16) for r in recs}
y0 = int(json.loads((HERE / "y0.json").read_text())["mask"], 16)
known = [int(h, 16) for h in json.loads((HERE / "pseudo1428_masks.json").read_text())["mask_hex"]]
known_set = set(known)
print("loaded repaired", len(repaired), "known", len(known), "Y0", y0.bit_count())

allhits = {}
for fn in sys.argv[1:]:
    path = HERE / fn if not Path(fn).is_absolute() else Path(fn)
    lines = path.read_text().splitlines()
    cnt = 0
    for line in lines:
        if not line.startswith("HIT\t"):
            continue
        parts = line.split("\t")
        mode, ci, run, cyc, iters, el, hx = parts[1], int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5]), float(parts[6]), parts[7]
        mask = int(hx, 16)
        r = allhits.get(mask)
        if r is None:
            r = dict(mask_hex=hx, sources=[], n=0, first_file=fn, ci0=ci, cyc0=cyc, iters0=iters)
            allhits[mask] = r
        r["n"] += 1
        if len(r["sources"]) < 16:
            r["sources"].append([mode, ci, run, cyc, iters])
        cnt += 1
    print(fn, "HIT lines", cnt)

t0 = time.time()
for mask, r in allhits.items():
    S = validate(mask)
    hist = profile(S)
    r["profile_label"] = next((k for k, v in PROFILES.items() if hist == v), None)
    r["hist"] = hist
    r["direct_known1428"] = mask in known_set
    r["in_repaired186"] = mask in repaired
    r["overlap_Y0"] = (mask & y0).bit_count()
    # closest repaired / known
    best_r = max((mask & m).bit_count() for m in repaired)
    best_k = max((mask & m).bit_count() for m in known)
    r["maxov_repaired186"] = best_r
    r["maxov_known1428"] = best_k
    assert mask.bit_count() == 100

labels = Counter(r["profile_label"] for r in allhits.values())
print("distinct hits", len(allhits), "profiles", dict(labels), "elapsed", round(time.time() - t0, 2))
print("direct known1428:", sum(r["direct_known1428"] for r in allhits.values()),
      "in repaired186:", sum(r["in_repaired186"] for r in allhits.values()))
for lab in list(PROFILES) + [None]:
    sub = [r for r in allhits.values() if r["profile_label"] == lab]
    if sub:
        print(" ", lab, len(sub), "ovY0", dict(sorted(Counter(r["overlap_Y0"] for r in sub).items())),
              "maxovKnown", dict(sorted(Counter(r["maxov_known1428"] for r in sub).items())),
              "maxovRep", dict(sorted(Counter(r["maxov_repaired186"] for r in sub).items())))
out = HERE / "hits_classified.jsonl.gz"
with gzip.open(out, "wt") as f:
    for mask in sorted(allhits, key=lambda m: (str(allhits[m]["profile_label"]), allhits[m]["overlap_Y0"], allhits[m]["mask_hex"])):
        f.write(json.dumps(allhits[mask]) + "\n")
print("wrote", out)
