"""Validate random-multistart HIT masks, exact profiles, direct known membership.

Usage: python validate_hits.py out.jsonl hits1.tsv [hits2.tsv ...]
Geometry: own geom.txt (exported from tracked wplane.build(7)).
"""
from __future__ import annotations
import gzip, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
geom = [tuple(map(int, L.split())) for L in (HERE / "geom.txt").read_text().splitlines() if L.strip()]
assert len(geom) == 400 and all(len(L) == 8 for L in geom)
pt_lines = [[] for _ in range(400)]
for l, L in enumerate(geom):
    for p in L:
        pt_lines[p].append(l)
assert all(len(t) == 8 for t in pt_lines)

PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}

def validate(mask):
    assert mask.bit_count() == 100, ("size", mask.bit_count())
    S = [l for l in range(400) if (mask >> l) & 1]
    loads = [0] * 400
    for l in S:
        for p in geom[l]:
            loads[p] += 1
    assert all(v == 2 for v in loads), Counter(loads)
    return S, loads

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
    deg = Counter(a.bit_count() for a in adj)
    edges = sum(a.bit_count() for a in adj) // 2
    return dict(sorted(h.items())), dict(deg), edges

def main():
    outf = Path(sys.argv[1])
    known = [int(h, 16) for h in (HERE / "known1428_hex.txt").read_text().split()]
    repaired = [int(h, 16) for h in (HERE / "repaired186_hex.txt").read_text().split()]
    known_set, repaired_set = set(known), set(repaired)
    y0 = int((HERE / "y0_hex.txt").read_text().strip(), 16)
    assert len(known) == 1428 and len(known_set) == 1428 and len(repaired) == 186
    allhits = {}
    raw = 0
    for fn in sys.argv[2:]:
        for line in (HERE / fn).read_text().splitlines():
            if not line.startswith("HIT\t"):
                continue
            parts = line.split("\t")
            hx = parts[-1].strip()
            mask = int(hx, 16)
            raw += 1
            r = allhits.get(mask)
            if r is None:
                r = dict(mask_hex=hx, n=0, sources=[])
                allhits[mask] = r
            r["n"] += 1
            if len(r["sources"]) < 12:
                r["sources"].append(parts[1:-1])
    t0 = time.time()
    recs = []
    for mask, r in sorted(allhits.items(), key=lambda kv: kv[1]["mask_hex"]):
        S, loads = validate(mask)
        hist, deg, edges = profile(S)
        assert edges == 400 and deg == {8: 100}, (edges, deg)
        r["profile_label"] = next((k for k, v in PROFILES.items() if hist == v), None)
        r["hist"] = hist
        r["direct_known1428"] = mask in known_set
        r["in_repaired186"] = mask in repaired_set
        r["overlap_Y0"] = (mask & y0).bit_count()
        r["maxov_known1428"] = max((mask & m).bit_count() for m in known)
        r["maxov_repaired186"] = max((mask & m).bit_count() for m in repaired)
        r["valid_2cover"] = True
        recs.append(r)
    with gzip.open(outf, "wt") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")
    labs = Counter(r["profile_label"] for r in recs)
    print(f"raw HIT lines={raw} distinct masks={len(recs)} elapsed={time.time()-t0:.2f}s")
    print("profile counts:", dict(labs))
    print("direct known1428:", sum(r["direct_known1428"] for r in recs), "in repaired186:", sum(r["in_repaired186"] for r in recs))
    for r in recs:
        print(f"{r['mask_hex']} n={r['n']} prof={r['profile_label']} ovY0={r['overlap_Y0']} known={r['direct_known1428']} repaired={r['in_repaired186']} maxovK={r['maxov_known1428']} maxovR={r['maxov_repaired186']} hist={r['hist']} src={r['sources'][0]}")

if __name__ == "__main__":
    main()
