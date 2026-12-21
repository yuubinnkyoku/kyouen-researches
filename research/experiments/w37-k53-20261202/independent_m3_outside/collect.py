"""Aggregate the fixed-p sweeps: coverage, best near-miss, defect structure."""
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ovoid_lib import Board, load_w37, hist_of, line_counts

HERE = os.path.dirname(os.path.abspath(__file__))


def defect_structure(bd, p, pts):
    """Describe the defective lines of a candidate 149-set S (p forced outside)."""
    S = set(int(x) for x in pts)
    tgt = np.full(bd.nlines, 3, dtype=np.int16)
    tgt[list(bd.plines[p])] = 2
    cnt = line_counts(bd, S)
    d = cnt - tgt
    bad = [int(li) for li in range(bd.nlines) if d[li] != 0]
    thr_p = set(bd.plines[p])
    out = dict(size=len(S), p_outside=bool(p not in S), F=int(np.abs(d).sum()),
               hist=hist_of(cnt), nbad=len(bad),
               bad_through_p=len([li for li in bad if li in thr_p]),
               bad_elsewhere=len([li for li in bad if li not in thr_p]),
               excess=[li for li in bad if d[li] > 0],
               deficient=[li for li in bad if d[li] < 0])
    # is there a point incident with all bad lines?  (a "hot point")
    hot = []
    for x in range(bd.npts):
        if set(bd.plines[x]) >= set(bad):
            hot.append(x)
    out["points_on_all_bad_lines"] = hot
    # pairwise intersections among bad lines
    meet = {}
    for a in bad:
        for b in bad:
            if a < b:
                inter = set(bd.lines[a]) & set(bd.lines[b])
                if inter:
                    x = next(iter(inter))
                    meet[x] = meet.get(x, 0) + 1
    out["bad_line_meet_points"] = dict(sorted(meet.items(), key=lambda kv: -kv[1]))
    # points carrying the defect (how many bad lines through each point of S / outside)
    return out


def main():
    files = sorted(glob.glob(os.path.join(HERE, "sw_w1_*.json")))
    allrecs = []
    covered = []
    best = None
    for f in files:
        with open(f) as fh:
            o = json.load(fh)
        if "WITNESS" in o:
            print("!!! WITNESS in", f)
            print(json.dumps(o["WITNESS"], indent=1)[:2000])
        for r in o.get("results", []):
            allrecs.append(r)
            covered.append(r["p"])
            if best is None or r["best"] < best["best"]:
                best = r
        print(f"{os.path.basename(f)}: {len(o.get('results', []))} p covered, "
              f"range [{o.get('covered', ['?'])[0]}, {o.get('covered', ['?'])[-1]}]")
    if not allrecs:
        print("no records yet")
        return
    covered = sorted(set(covered))
    Fs = np.array([r["best"] for r in allrecs])
    print(f"\nTOTAL: {len(allrecs)} (p, run) records over {len(covered)} distinct p "
          f"= {len(covered)/400*100:.1f}% of the 400 points")
    print(f"best F over all runs: {Fs.min()}   median {np.median(Fs):.1f}   "
          f"mean {Fs.mean():.2f}")
    h = {}
    for v in Fs:
        h[int(v)] = h.get(int(v), 0) + 1
    print("distribution of bestF:", dict(sorted(h.items())))
    bd = load_w37()
    ds = defect_structure(bd, best["p"], best["best_points"])
    print(f"\nBEST NEAR-MISS: p={best['p']}  F={best['best']}  "
          f"iters={best['iters']} ({best['elapsed']}s)")
    print(json.dumps({k: v for k, v in ds.items() if k not in ("excess", "deficient")},
                     indent=1))
    print(" excess lines:", ds["excess"])
    print(" deficient lines:", ds["deficient"])
    # does adding p give anything?  and how far from a 3-ovoid is S u {p}?
    Sp = set(best["best_points"]) | {best["p"]}
    cnt2 = line_counts(bd, Sp)
    print(f" S u {{p}}: |.|={len(Sp)} hist={hist_of(cnt2)}")
    out = dict(n_records=len(allrecs), n_p_covered=len(covered),
               p_min=min(covered), p_max=max(covered),
               best=dict(p=best["p"], F=best["best"], hist=best["hist"],
                         iters=best["iters"], points=best["best_points"]),
               defect=ds,
               F_distribution=dict(sorted(h.items())))
    with open(os.path.join(HERE, "collect.json"), "w") as f:
        json.dump(out, f)
    print("\nwrote collect.json")


if __name__ == "__main__":
    main()
