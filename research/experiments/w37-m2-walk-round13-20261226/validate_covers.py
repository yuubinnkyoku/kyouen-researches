"""Independent verification + exact skew histogram profile of found 2-covers.

Reads geom.txt (already verified against wplane.build(7)) and found JSON.
For each 100-line set:
  - 100 distinct lines, each point load exactly 2
  - induced line-intersection graph: 8-regular, 400 edges
  - histogram over the C(100,2)-400 = 4550 nonadjacent pairs of # common neighbours
  - compare to known profiles H_A, H_B, Y0_type; anything else => NEW PROFILE
  - overlaps with Y0 and with source cover C / near-half H0
Writes enriched JSON + prints table.
"""
from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def profile(S, lines, pt_lines):
    """S: sorted list of 100 line ids."""
    pos = {l: i for i, l in enumerate(S)}
    adj = [0] * 100
    for p in range(400):
        mem = [pos[l] for l in pt_lines[p] if l in pos]
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                a, b = mem[i], mem[j]
                adj[a] |= 1 << b
                adj[b] |= 1 << a
    deg = Counter(a.bit_count() for a in adj)
    edges = sum(a.bit_count() for a in adj) // 2
    h = Counter()
    for i in range(100):
        ai = adj[i]
        for j in range(i + 1, 100):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(deg=dict(deg), edges=edges, hist=dict(sorted(h.items())), pairs=sum(h.values()))


def main():
    geom = [tuple(map(int, L.split())) for L in (HERE / "geom.txt").read_text().splitlines() if L.strip()]
    geo = wplane.build(7)
    lines = [tuple(L) for L in geo["iso_lines"]]
    assert [tuple(sorted(L)) for L in lines] == [tuple(sorted(L)) for L in geom]
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    cands = {r["cid"]: r for r in json.loads((HERE / "candidates_E16.json").read_text())}
    y0file = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
    y0 = json.loads(y0file.read_text())
    y0lines = [int(l) for l in y0["solution"]]
    assert len(y0lines) == 100 and len(set(y0lines)) == 100
    y0mask = sum(1 << l for l in y0lines)
    files = sys.argv[1:] or ["pilot1_found.json"]
    allrecs = []
    for fn in files:
        p = HERE / fn
        recs = json.loads(p.read_text())
        for r in recs:
            S = sorted(r["H"])
            assert len(S) == 100 and len(set(S)) == 100
            loads = [0] * 400
            for l in S:
                for q in geom[l]:
                    loads[q] += 1
            assert all(v == 2 for v in loads), Counter(loads)
            pr = profile(S, geom, pt_lines)
            label = next((k for k, v in PROFILES.items() if pr["hist"] == v), None)
            smask = sum(1 << l for l in S)
            c = None
            if "cid" in r and r["cid"] in cands:
                c = cands[r["cid"]]
                Cmask = int(c["hex"], 16)
                H0 = set(c["H"])
                r["overlap_C"] = (smask & Cmask).bit_count()
                r["added_outside_C"] = 100 - r["overlap_C"]
                r["overlap_H0"] = len(set(S) & H0)
                r["H_symdiff_H0"] = len(set(S) ^ H0)
            r["S"] = S
            r["valid_2cover"] = True
            r["loads"] = {2: 400}
            r["deg"] = pr["deg"]; r["edges"] = pr["edges"]
            r["profile_hist"] = pr["hist"]; r["profile_label"] = label
            r["overlap_Y0"] = (smask & y0mask).bit_count()
            r["mask_hex"] = format(smask, "0100x")
            allrecs.append(r)
            print(f"{r.get('cid','?'):12s} run{r.get('run','?'):>2} it={r.get('iters','?'):>7} prof={str(label):8s} ovY0={r['overlap_Y0']:>3} ovC={r.get('overlap_C','?'):>3} outC={r.get('added_outside_C','?'):>3} ovH0={r.get('overlap_H0','?'):>3} edges={pr['edges']} hist={pr['hist']}")
    # dedupe by mask
    seen = {}
    for r in allrecs:
        seen.setdefault(r["mask_hex"], r)
    print(f"total={len(allrecs)} distinct_masks={len(seen)}")
    for lab in list(PROFILES) + [None]:
        sub = [r for r in seen.values() if r["profile_label"] == lab]
        if sub:
            print(f"  label {lab}: {len(sub)} distinct; ovY0={sorted(Counter(r['overlap_Y0'] for r in sub).items())}; cids={sorted(set(r.get('cid') for r in sub))}")
    (HERE / "validated_covers.json").write_text(json.dumps(allrecs, indent=1) + "\n")


if __name__ == "__main__":
    main()
