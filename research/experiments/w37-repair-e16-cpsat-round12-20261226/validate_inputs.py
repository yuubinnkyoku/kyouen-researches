"""Independently validate tracked round11 near-half records against wplane geometry.

Checks for every E==16 record:
  * C = bits of rec['hex']: 200 distinct lines, every point load 4 (m4 cover)
  * H = rec['H']: 100 distinct lines, H subset C, loads histogram == rec['hist'], E,D recomputed
Outputs candidates_e16.json (all E16 records, with point class and per-line stats) and summary.
"""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRACK = ROOT / "research/experiments/w37-near-split-gen2-round11-20261226"
lines = [tuple(map(int, s.split())) for s in (HERE / "geom.txt").read_text().splitlines() if s.strip()]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
pt_lines = [[] for _ in range(400)]
for l, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(l)
assert all(len(v) == 8 for v in pt_lines)

def loads(S):
    ld = [0] * 400
    for l in S:
        for p in lines[l]:
            ld[p] += 1
    return ld

def check(which):
    path = TRACK / f"{which}_quick_low.json"
    recs = json.loads(path.read_text())
    out = []
    for r in recs:
        if r["E"] != 16:
            continue
        Cmask = int(r["hex"], 16)
        assert Cmask.bit_length() <= 400
        C = [l for l in range(400) if (Cmask >> l) & 1]
        assert len(C) == 200
        ldC = loads(C)
        assert set(ldC) == {4}, Counter(ldC)
        H = list(r["H"])
        assert len(H) == 100 and len(set(H)) == 100
        assert r["nsel"] == 100
        assert set(H) <= set(C)
        ld = loads(H)
        hist = [0] * 5
        for v in ld:
            hist[v] += 1
        assert hist == r["hist"], (hist, r["hist"])
        E = sum(max(v - 2, 0) for v in ld)
        D = sum(abs(v - 2) for v in ld)
        assert E == r["E"] == 16 and D == r["D"] == 32
        # point classes: 0=excess(load3),1=normal(load2),2=deficient(load1)
        cls = {}
        for p, v in enumerate(ld):
            cls[p] = {3: 0, 2: 1, 1: 2}[v]
        assert Counter(cls.values()) == Counter({1: 368, 0: 16, 2: 16})
        # per-line stats relative to H0
        stats = []
        for l in range(400):
            cnt = [0, 0, 0]
            for p in lines[l]:
                cnt[cls[p]] += 1
            stats.append(cnt)
        rec = dict(id=f"{which}_{r['idx']}", which=which, idx=r["idx"], hex=r["hex"], E=E, D=D,
                   hist=hist, H=sorted(H), C=sorted(C), nC=len(C),
                   status=r.get("status"), class_id=r.get("class_id"),
                   overlap_Y0=r.get("overlap_Y0"), canonical_member=r.get("canonical_member"),
                   skew_hist=r.get("skew_hist"), cls=cls, line_cls=stats)
        out.append(rec)
    return out

def main():
    t0 = time.time()
    cands = check("gen2") + check("r9")
    new_only = [c for c in cands if c["status"] == "NEW_ONLY_vs_known383_and_round9_76"]
    print("E16 records validated:", len(cands), "gen2", sum(c["which"] == "gen2" for c in cands),
          "r9", sum(c["which"] == "r9" for c in cands), "gen2 NEW_ONLY", len(new_only))
    print("status/class:", dict(Counter((c["status"], c["class_id"]) for c in cands)))
    # structural stats: how many removal candidates cover only excess points etc.
    from collections import defaultdict
    agg = defaultdict(Counter)
    for c in cands:
        key = (c["which"], c["status"], c["class_id"])
        st = c["line_cls"]
        H = set(c["H"])
        # best usefulness: removal lines in H covering many excess and no deficient
        rem = [st[l] for l in H]
        add = [st[l] for l in range(400) if l not in H]
        agg[key]["pure_excess_rem"] += sum(1 for x in rem if x[2] == 0 and x[0] > 0)
        agg[key]["max_excess_rem"] += max(x[0] for x in rem)
        agg[key]["pure_def_add"] += sum(1 for x in add if x[0] == 0 and x[2] > 0)
        agg[key]["max_def_add"] += max(x[2] for x in add)
        agg[key]["add_in_C"] += sum(1 for l in c["C"] if l not in H)
        agg[key]["n"] += 1
    for k, v in sorted(agg.items()):
        print(k, dict(v))
    (HERE / "candidates_e16.json").write_text(json.dumps(cands) + "\n")
    print("wrote candidates_e16.json", (HERE / "candidates_e16.json").stat().st_size, "elapsed", round(time.time() - t0, 2))

if __name__ == "__main__":
    main()
