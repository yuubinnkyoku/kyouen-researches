"""Round9: load tracked known m=4 covers (closed under complement), verify, save mask arrays.
Read-only on tracked repo; writes only scratch/automorphic-switch-round9.
"""
from __future__ import annotations
import gzip, json, os, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
INV = ROOT / "research/experiments/w37-invariant-m4-census-20261226/output"
SYM = ROOT / "research/experiments/w37-symmetric-m4-covers-20261226/output"
NONS = ROOT / "research/experiments/w37-nonsinger-m4-20261226/output"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
FULL = (1 << 400) - 1


def tsv_masks(path):
    out = []
    with gzip.open(path, "rt") as f:
        header = f.readline().rstrip("\n").split("\t")
        mi = header.index("mask_hex")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) <= mi:
                continue
            try:
                m = int(parts[mi], 16)
            except ValueError:
                continue
            if m.bit_count() == 200:
                out.append(m)
    return out


def main():
    geo = json.load(open(GEOM))
    lines = geo["lines"]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    groups = {}
    ca = json.load(open(NONS / "cover_analysis.json"))
    km = set()
    for r in ca["records"]:
        m = 0
        for v in r["canonical_lines_sorted"]:
            m |= 1 << v
        km.add(m)
    groups["known48"] = km
    for name, fn in [("p5", "p5_02_c_covers.tsv.gz"), ("p3_00", "p3_00_c_covers.tsv.gz"),
                     ("p3_01", "p3_01_c_covers.tsv.gz"), ("B", "B_pseudo_milp_covers.tsv.gz"),
                     ("C", "C_outer_milp_covers.tsv.gz")]:
        raw = set(tsv_masks(INV / fn))
        groups[name + "_raw"] = raw
        groups[name + "_closed"] = raw | {FULL ^ m for m in raw}
    tr = set()
    for name in ("B_pseudo_inv_m4.json", "C_outer_inv_m4.json", "p3_00_inv_m4.json", "p3_01_inv_m4.json", "p5_02_inv_m4.json"):
        p = SYM / name
        if not p.exists():
            print("missing invariant witness (skipped):", name)
            continue
        d = json.load(open(p))
        m = 0
        for v in d["lines"]:
            m |= 1 << v
        if m.bit_count() == 200:
            tr.add(m)
    groups["tracked_invariant"] = tr
    groups["tracked_invariant_closed"] = tr | {FULL ^ m for m in tr}
    # zero-fixed parent and its complement (used by round7 applicability check)
    zpath = ROOT / "research/experiments/w37-zero-fixed-involution-20261226/output/B_pseudo_zero_fixed_parent.json"
    zf = json.load(open(zpath))
    zc = 0
    for v in zf["lines"]:
        zc |= 1 << v
    groups["zero"] = {zc, FULL ^ zc} if zc.bit_count() == 200 else set()
    for k, v in groups.items():
        print(k, len(v), "complement_closed", all((FULL ^ m) in v for m in v))
    # verify loads
    bad = 0
    for k, v in groups.items():
        for m in v:
            if m.bit_count() != 200:
                bad += 1
                continue
            ld = [0] * 400
            x = m
            while x:
                lsb = x & -x
                i = lsb.bit_length() - 1
                for p in lines[i]:
                    ld[p] += 1
                x ^= lsb
            if any(c != 4 for c in ld):
                bad += 1
                print("BAD", k, hex(m)[:20], [c for c in ld if c != 4][:5])
                break
    print("verify bad", bad)
    # maximal catalog = closed union of listed known covers
    allm = set()
    for k in ("known48", "p5_closed", "p3_00_closed", "p3_01_closed", "B_closed", "C_closed", "zero", "tracked_invariant_closed"):
        allm |= groups[k]
    print("maximal union", len(allm))
    # overlap diagnostics
    names = ["known48", "p5_closed", "p3_00_closed", "p3_01_closed", "B_closed", "C_closed", "zero", "tracked_invariant_closed"]
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            ov = len(groups[names[i]] & groups[names[j]])
            if ov:
                print("overlap", names[i], names[j], ov)
    outside_tr = tr - allm
    print("tracked_invariant not in union", len(outside_tr))
    # save arrays sorted deterministic: ints as 7 uint64
    ms_sorted = sorted(allm)
    arr = np.zeros((len(ms_sorted), 7), dtype=np.uint64)
    for i, m in enumerate(ms_sorted):
        for w in range(7):
            arr[i, w] = (m >> (64 * w)) & ((1 << 64) - 1)
    np.save(Path(__file__).with_name("catalog27426_masks.npy"), arr)
    labels = [[k for k in names if m in groups[k]] for m in ms_sorted]
    json.dump(labels, open(Path(__file__).with_name("catalog_labels.json"), "w"))
    json.dump({"count": len(ms_sorted), "groups": {k: len(v) for k, v in groups.items()}},
              open(Path(__file__).with_name("catalog_counts.json"), "w"), indent=1)
    print("saved", arr.shape)


if __name__ == "__main__":
    main()
