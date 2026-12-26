"""Reconnaissance for round11 fixed-Y0 pair/hybrid scan.

Reads tracked mask catalogs + round11 outside masks, verifies cover integrity
(200 lines, every point load 4), overlap with Y0, complement closure, and
pair multiplicities.  Read-only on tracked files; writes only this scratch dir.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
NT = ROOT / "research/experiments/w37-newtrades-round10-20261226"
SC = ROOT / "research/experiments/w37-switch-closure-round10-20261226"
R9D = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
R11 = ROOT / "scratch/trade-apply-gen2-round11/output/outside_masks.txt.gz"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
Y0P = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
FULL = (1 << 400) - 1


def load_list(path):
    out = []
    with gzip.open(path, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(int(s, 16))
    return out


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(set(L)) == 8 for L in lines)
    y0_lines = json.load(open(Y0P))["solution"]
    y0 = 0
    for l in y0_lines:
        y0 |= 1 << l
    assert y0.bit_count() == 100
    # verify Y0 is an m2 cover: 100 lines, every point load 2
    loads = [0] * 400
    for l in y0_lines:
        for p in lines[l]:
            loads[p] += 1
    print("Y0 summary: lines", y0.bit_count(), "loads", dict(Counter(loads)), flush=True)
    assert set(loads) == {2}
    # point -> lines
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    assert all(len(v) == 8 for v in pt_lines)

    sets = {}
    paths = {
        "k": NT / "known27480_masks.txt.gz",
        "g": SC / "output/gen2_unique_masks_all.txt.gz",
        "r": R9D / "output/new_covers_all1670_masks.txt.gz",
        "n": R11,
    }
    expected = {"k": 27480, "g": 11524, "r": 1670, "n": 236}
    for tag, path in paths.items():
        arr = load_list(path)
        assert len(arr) == expected[tag] == len(set(arr)), (tag, len(arr), len(set(arr)))
        sets[tag] = arr
        print(tag, path.name, len(arr), "unique", len(set(arr)), flush=True)

    # verify every mask is an exact m4 cover and collect Y0 overlap
    all_masks = []
    tags = []
    ovs = {}
    tcheck = time.time()
    for tag in ("k", "g", "r", "n"):
        arr = sets[tag]
        ov = []
        for m in arr:
            assert m.bit_count() == 200, (tag, m.bit_count())
            ld = [0] * 400
            x = m
            while x:
                b = x & -x
                l = b.bit_length() - 1
                for p in lines[l]:
                    ld[p] += 1
                x ^= b
            assert set(ld) == {4} and ld.count(4) == 400, tag
            ov.append((m & y0).bit_count())
        ovs[tag] = ov
        hist = Counter(ov)
        print(f"{tag}: verified {len(arr)} m4 covers; Y0 overlap min={min(ov)} max={max(ov)} "
              f"mean={sum(ov)/len(ov):.2f} hist_top={sorted(hist.items())[:8]} ... "
              f"high>=80: {[(k,v) for k,v in sorted(hist.items()) if k>=80]} "
              f"wall={time.time()-tcheck:.2f}", flush=True)
        # any cover already containing Y0?
        cont = [i for i, o in enumerate(ov) if o == 100]
        print(f"  {tag}: covers containing Y0: {len(cont)}", cont[:10], flush=True)
        all_masks.extend(arr)
        tags.extend([tag] * len(arr))
    N = len(all_masks)
    print("total covers", N, "unique masks", len(set(all_masks)), flush=True)
    assert N == len(set(all_masks))
    # cross-set intersection counts
    setmaps = {tag: set(sets[tag]) for tag in sets}
    for a in ("k", "g", "r", "n"):
        for b in ("k", "g", "r", "n"):
            if a < b:
                inter = len(setmaps[a] & setmaps[b])
                print(f"set intersection {a}&{b}: {inter}", flush=True)
    # complement closure
    allset = set(all_masks)
    for tag in ("k", "g", "r", "n"):
        comp_in = sum(1 for m in sets[tag] if (FULL ^ m) in allset)
        comp_self = sum(1 for m in sets[tag] if (FULL ^ m) in setmaps[tag])
        print(f"{tag}: complements present in union {comp_in}/{len(sets[tag])}, in same set {comp_self}", flush=True)

    # save compact combined file for next stages: tag ov hexmask
    with gzip.open(OUT / "all_masks_hex.txt.gz", "wt") as f:
        for tag in ("k", "g", "r", "n"):
            for m, o in zip(sets[tag], ovs[tag]):
                f.write(f"{tag} {o} {m:x}\n")
    print("recon DONE", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
