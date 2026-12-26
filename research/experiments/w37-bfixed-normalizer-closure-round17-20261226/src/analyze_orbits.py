#!/usr/bin/env python3
"""Independently verify all covers in the normalizer orbit closure and compute
exact graph profiles and Y0 overlaps using the tracked round9 Geo helper."""
from __future__ import annotations
import json
import multiprocessing as mp
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
OUT = HERE / "out"
sys.path.insert(0, str(ROOT / "research/experiments/w37-anchored2-round9-20261226"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))

_GEO = None


def get_geo():
    global _GEO
    if _GEO is None:
        import common as ACM
        # The tracked copy was written for a scratch cwd; point its data paths at repo root.
        ACM.ROOT = ROOT
        ACM.Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
        ACM.HINT_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json"
        _GEO = ACM.Geo()
    return _GEO


def work(chunk):
    geo = get_geo()
    out = []
    for h in chunk:
        mask = int(h, 16)
        S = [i for i in range(400) if (mask >> i) & 1]
        v = geo.verify(S)
        pr = geo.profile(S)
        out.append((h, v["ok"], v["size"], pr["profile_label"], geo.overlap_y0(S)))
    return out


def main():
    t0 = time.time()
    import quotient as Q
    pts, lines = Q.geometry(7)
    geo = get_geo()
    qsets = [tuple(sorted(L)) for L in lines]
    print("line ordering identical to tracked wplane:", qsets == geo.lines)
    if qsets != geo.lines:
        raise SystemExit("ordering differs; mapping needed")
    _pp, B_lp = Q.action([0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0], pts, lines,
                         {p: i for i, p in enumerate(pts)},
                         {s: i for i, s in enumerate(lines)}, 7)
    closure = json.loads((OUT / "orbit_closure.json").read_text())
    hexes = closure["mask_hex"]
    print("masks", len(hexes), "unique", len(set(hexes)), flush=True)
    # B-invariance on every mask
    badB = 0
    for h in hexes:
        m = int(h, 16)
        img = 0
        x = m
        while x:
            lsb = x & -x
            img |= 1 << B_lp[lsb.bit_length() - 1]
            x ^= lsb
        if img != m:
            badB += 1
    print("B-invariance failures", badB, flush=True)
    chunks = [hexes[i:i + 126] for i in range(0, len(hexes), 126)]
    results = []
    nproc = min(8, mp.cpu_count())
    with mp.Pool(nproc) as pool:
        for k, res in enumerate(pool.imap_unordered(work, chunks)):
            results.extend(res)
            print("chunk", k + 1, "/", len(chunks), "t=%.1f" % (time.time() - t0), flush=True)
    bad = [r for r in results if not r[1]]
    print("verified ok", sum(1 for r in results if r[1]), "/", len(results), "bad", len(bad), flush=True)
    prof = Counter(r[3] for r in results)
    ov = Counter(r[4] for r in results)
    print("profiles", dict(prof))
    print("overlap Y0 hist", dict(sorted(ov.items())))
    print("overlap min", min(ov), "max", max(ov))
    # profile by fixed-line count
    sysjson = json.loads((OUT / "B_system.json").read_text())
    fixed_lines = sorted(li for k in sysjson["fixed_vars"] for li in sysjson["variables"][k])
    fmask = sum(1 << li for li in fixed_lines)
    byf = Counter()
    byfprof = {}
    for h, ok, size, lab, o in results:
        f = (int(h, 16) & fmask).bit_count()
        byf[(f, lab)] += 1
        byfprof.setdefault(f, Counter())[lab] += 1
    print("by fixed count", dict(sorted(byf.items())))
    print("profile per f", {k: dict(v) for k, v in sorted(byfprof.items())})
    # old1428 profile/overlap recomputed for comparison
    oldpath = ROOT / "research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log"
    bits = [ln.split()[1] for ln in oldpath.read_text(errors="replace").splitlines() if ln.startswith("sol ")]
    variables = sysjson["variables"]
    oldhex = []
    for b in bits:
        mask = 0
        for k, c in enumerate(b):
            if c == "1":
                for li in variables[k]:
                    mask |= 1 << li
        oldhex.append(format(mask, "0100x"))
    oldset = set(oldhex)
    print("old unique", len(oldset), "old subset of closure", oldset <= set(hexes))
    mapres = {r[0]: r for r in results}
    oldprof = Counter(mapres[h][3] for h in oldset)
    oldov = Counter(mapres[h][4] for h in oldset)
    newh = [h for h in hexes if h not in oldset]
    newprof = Counter(mapres[h][3] for h in newh)
    newo = Counter(mapres[h][4] for h in newh)
    print("old1428 profiles", dict(oldprof), "overlap", dict(sorted(oldov.items())))
    print("new beyond old1428 profiles", dict(newprof), "min/max overlap", min(newo), max(newo))
    print("new beyond old1428 overlap hist", dict(sorted(newo.items())))
    summary = dict(
        verified_ok=sum(1 for r in results if r[1]), total=len(results), bad=len(bad),
        B_invariance_failures=badB,
        profiles=dict(prof), overlapY0_hist={str(k): v for k, v in sorted(ov.items())},
        overlap_min=min(ov), overlap_max=max(ov),
        by_fixed_count={str(k): v for k, v in sorted(byf.items())},
        profile_per_fixed_count={str(k): dict(v) for k, v in sorted(byfprof.items())},
        old1428_profiles=dict(oldprof),
        old1428_overlapY0_hist={str(k): v for k, v in sorted(oldov.items())},
        new_beyond_old1428_profiles=dict(newprof),
        new_beyond_old1428_overlapY0_hist={str(k): v for k, v in sorted(newo.items())},
        min_Y0_overlap_new_beyond_old1428=min(newo),
        record=[dict(hex=h, ok=ok, size=size, profile=lab, overlapY0=o, is_old1428=h in oldset) for h, ok, size, lab, o in results],
    )
    (OUT / "analysis_orbits.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("elapsed", time.time() - t0)


if __name__ == "__main__":
    main()
