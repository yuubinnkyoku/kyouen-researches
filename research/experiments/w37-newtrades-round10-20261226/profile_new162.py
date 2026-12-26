"""Round10 task-42 follow-up: characterize the 162 newly discovered outside-catalog
m4 covers (trade-switched from known27480 U new1670): verify masks, overlap with
Y0, exact 200-vertex line-collinearity skew common-neighbour profiles, compare
against tracked known383 + round9 new-only76 profiles.
"""
from __future__ import annotations
import ast, gzip, json, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = (1 << 400) - 1
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
SATCL = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
PC = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226/profile_comparison.json"


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    edges = json.load(open(HERE / "trade_switch_outside.json"))
    out = sorted(int(r["mask_hex"], 16) for r in edges)
    assert len(out) == 162 and len(set(out)) == 162
    pc = json.load(open(PC))
    known_profiles = {tuple(tuple(x) for x in ast.literal_eval(k)): v for k, v in pc["known_profile_counts"].items()}
    r9_profiles = {}
    for rec in pc["new_profiles_not_in_known_catalog"]:
        prof = rec["profile"]
        sig = tuple(sorted((int(k), v) for k, v in prof.items()))
        r9_profiles[sig] = rec["count"]
    print("known profile classes", len(known_profiles), "round9 new-only profiles", len(r9_profiles), flush=True)
    y0 = 0
    for l in json.load(open(SATCL))["solution"]:
        y0 |= 1 << int(l)
    assert y0.bit_count() == 100
    records = []
    prof_hist = Counter()
    overlap_hist = Counter()
    bad = 0
    for m in out:
        idx = []
        x = m
        while x:
            lsb = x & -x
            idx.append(lsb.bit_length() - 1)
            x ^= lsb
        if len(idx) != 200:
            bad += 1
        pos = [-1] * 400
        for i, l in enumerate(idx):
            pos[l] = i
        adj = [0] * 200
        ld = [0] * 400
        edge_count = 0
        for p in range(400):
            mem = [pos[l] for l in pt_lines[p] if pos[l] >= 0]
            ld[p] = len(mem)
            for a in range(len(mem)):
                for b in range(a + 1, len(mem)):
                    adj[mem[a]] |= 1 << mem[b]
                    adj[mem[b]] |= 1 << mem[a]
                    edge_count += 1
        if any(v != 4 for v in ld):
            bad += 1
        skew = Counter()
        adjh = Counter()
        for i in range(200):
            ai = adj[i]
            for j in range(i + 1, 200):
                cn = (ai & adj[j]).bit_count()
                if (ai >> j) & 1:
                    adjh[cn] += 1
                else:
                    skew[cn] += 1
        assert sum(adjh.values()) == 2400 and sum(skew.values()) == 17500
        sig = tuple(sorted(skew.items()))
        prof_hist[sig] += 1
        ov = (m & y0).bit_count()
        overlap_hist[ov] += 1
        if sig in r9_profiles:
            cls = "round9_new_only_profile"
        elif sig in known_profiles:
            cls = "known_catalog_profile"
        else:
            cls = "UNSEEN_profile_outside_known383_plus_round9new76"
        records.append({"mask_hex": f"{m:x}", "edges": edge_count, "degree24": all(v.bit_count() == 24 for v in adj),
                        "triangles": sum(int(k) * v for k, v in adjh.items()) // 3, "overlap_Y0": ov,
                        "skew_hist": {str(k): v for k, v in sorted(skew.items())}, "profile_class": cls})
    print("bad", bad, "distinct profiles among162", len(prof_hist), "overlapY0 hist", dict(sorted(overlap_hist.items())), flush=True)
    summary = {"count": len(out), "bad": bad, "distinct_skew_profiles": len(prof_hist), "overlapY0_hist": {str(k): v for k, v in sorted(overlap_hist.items())},
               "overlapY0_min": min(overlap_hist), "overlapY0_max": max(overlap_hist),
               "overlapY0_100_containing_Y0": overlap_hist.get(100, 0),
               "profile_class_counts": dict(Counter(r["profile_class"] for r in records)),
               "round9_newprofile_matches": sum(v for sig, v in prof_hist.items() if sig in r9_profiles),
               "known_profile_matches": sum(v for sig, v in prof_hist.items() if sig in known_profiles),
               "unseen_profile_covers": sum(v for sig, v in prof_hist.items() if sig not in r9_profiles and sig not in known_profiles),
               "seconds": round(time.time() - t0, 2)}
    print(json.dumps(summary, indent=1))
    json.dump({"summary": summary, "records": records}, open(HERE / "new162_profiles.json", "w"), indent=1)
    # also masks gz already present; ensure
    assert not any(r["degree24"] is False for r in records)


if __name__ == "__main__":
    main()
