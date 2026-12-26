"""Export W(3,7) isotropic line geometry and the verified E=16 near-half candidates.

Reads tracked round11 low-defect JSON only; writes only inside this scratch dir.
Terminology (fixed |H|=100):
  P = sum_p (load_p - 2)^2        (quadratic energy, target 0)
  D = sum_p |load_p - 2|
  E = sum_p max(load_p - 2, 0)    (round11 'E'; D = 2E always, P = 2E when loads<=3)
H0 at loads {1:16, 2:368, 3:16} has P=D=32 and E=16.
"""
from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R11 = ROOT / "research/experiments/w37-near-split-gen2-round11-20261226"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402


def loads_of(S, lines):
    ld = [0] * 400
    for l in S:
        for p in lines[l]:
            ld[p] += 1
    return ld


def main():
    geo = wplane.build(7)
    lines = [tuple(L) for L in geo["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    # structural checks
    through = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            through[p].append(l)
    assert all(len(t) == 8 for t in through)
    inter_pairs = 0
    max_inter = 0
    for a in range(400):
        sa = set(lines[a])
        for b in range(a + 1, 400):
            c = len(sa & set(lines[b]))
            if c:
                inter_pairs += 1
                max_inter = max(max_inter, c)
    print(f"lines=400 size=8; through=8; intersecting pairs={inter_pairs} max intersection={max_inter}")
    assert max_inter == 1
    # every pair of points on at most one line (partial linear space)
    with (HERE / "geom.txt").open("w") as f:
        for L in lines:
            f.write(" ".join(map(str, L)) + "\n")

    cands = []
    for which, path in (("r9", R11 / "r9_quick_low.json"), ("gen2", R11 / "gen2_quick_low.json")):
        recs = json.loads(path.read_text())
        n16 = 0
        for r in recs:
            if r["E"] != 16:
                continue
            n16 += 1
            H = r["H"]
            assert r["nsel"] == 100 and len(H) == 100 and len(set(H)) == 100
            assert all(0 <= l < 400 for l in H)
            ld = loads_of(H, lines)
            assert sorted(set(ld)) == [1, 2, 3], Counter(ld)
            hist = [ld.count(v) for v in range(5)]
            assert hist == r["hist"] == [0, 16, 368, 16, 0], (hist, r["hist"])
            P = sum((v - 2) ** 2 for v in ld)
            D = sum(abs(v - 2) for v in ld)
            Epos = sum(max(v - 2, 0) for v in ld)
            assert (P, D, Epos) == (32, 32, 16), (P, D, Epos)
            Cmask = int(r["hex"], 16)
            Clines = [l for l in range(400) if (Cmask >> l) & 1]
            assert len(Clines) == 200
            ldC = loads_of(Clines, lines)
            assert sorted(set(ldC)) == [4], Counter(ldC)  # C is a valid m=4 cover
            assert set(H) <= set(Clines)
            rec = dict(cid=f"{which}_{r['idx']}", which=which, idx=r["idx"], hex=r["hex"],
                       H=sorted(H), E=Epos, D=D, P=P, hist=hist,
                       status=r.get("status"), class_id=r.get("class_id"),
                       overlap_Y0=r.get("overlap_Y0"), canonical_member=r.get("canonical_member"),
                       skew_hist_C=r.get("skew_hist"))
            cands.append(rec)
    print(f"verified E16 candidates: {len(cands)} (r9={sum(c['which']=='r9' for c in cands)}, gen2={sum(c['which']=='gen2' for c in cands)})")
    print("gen2 status:", dict(Counter(c["status"] for c in cands if c["which"] == "gen2")))
    print("gen2 class:", dict(sorted(Counter(c["class_id"] for c in cands if c["which"] == "gen2").items())))
    print("gen2 canonical:", Counter(c["canonical_member"] for c in cands if c["which"] == "gen2"))
    (HERE / "candidates_E16.json").write_text(json.dumps(cands, indent=1) + "\n")
    print("wrote candidates_E16.json")


if __name__ == "__main__":
    main()
