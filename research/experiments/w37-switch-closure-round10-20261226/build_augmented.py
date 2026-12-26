"""Round10: rebuild the maximal tracked known catalog (27,480 masks) from tracked
compressed sources (same logic as tracked catalog_round9.py), load the round9
new1670 masks, verify both, and build the augmented source catalog.

Read-only on tracked repo; writes only scratch/switch-closure-round10.
"""
from __future__ import annotations
import gzip, hashlib, json, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INV = ROOT / "research/experiments/w37-invariant-m4-census-20261226/output"
SYM = ROOT / "research/experiments/w37-symmetric-m4-covers-20261226/output"
NONS = ROOT / "research/experiments/w37-nonsinger-m4-20261226/output"
GEOM = ROOT / "research/experiments/w37-m4-local-round6-20261226/geometry.json"
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226/output"
FULL = (1 << 400) - 1
NBYTES = 50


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


def mask_rows(masks):
    arr = np.zeros((len(masks), 7), dtype=np.uint64)
    for i, m in enumerate(masks):
        for w in range(7):
            arr[i, w] = (m >> (64 * w)) & ((1 << 64) - 1)
    return arr


def rows_masks(arr):
    out = []
    for row in arr:
        m = 0
        for w in range(7):
            m |= int(row[w]) << (64 * w)
        out.append(m)
    return out


def main():
    t0 = time.time()
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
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
    for name in ("B_pseudo_inv_m4.json", "C_outer_inv_m4.json", "p3_00_inv_m4.json",
                 "p3_01_inv_m4.json", "p5_02_inv_m4.json"):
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
    zpath = ROOT / "research/experiments/w37-zero-fixed-involution-20261226/output/B_pseudo_zero_fixed_parent.json"
    zf = json.load(open(zpath))
    zc = 0
    for v in zf["lines"]:
        zc |= 1 << v
    groups["zero"] = {zc, FULL ^ zc} if zc.bit_count() == 200 else set()
    for k, v in groups.items():
        print(k, len(v), "complement_closed", all((FULL ^ m) in v for m in v))
    names = ["known48", "p5_closed", "p3_00_closed", "p3_01_closed", "B_closed", "C_closed",
             "zero", "tracked_invariant_closed"]
    allm = set()
    for k in names:
        allm |= groups[k]
    print("known maximal union", len(allm))
    overlaps = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            ov = len(groups[names[i]] & groups[names[j]])
            if ov:
                overlaps[names[i] + "&" + names[j]] = ov
                print("overlap", names[i], names[j], ov)
    outside_tr = tr - allm
    print("tracked_invariant not in union", len(outside_tr))
    known = sorted(allm)
    assert len(known) == 27480, len(known)

    # round9 new1670 masks (each is a full 400-bit mask, complement closed)
    with gzip.open(R9 / "new_covers_all1670_masks.txt.gz", "rt") as f:
        new9 = [int(line.strip(), 16) for line in f if line.strip()]
    print("round9 new masks read", len(new9))
    assert len(set(new9)) == len(new9) == 1670
    assert all((FULL ^ m) in set(new9) for m in new9)
    known_set = set(known)
    inter = known_set & set(new9)
    assert not inter, len(inter)
    # also verify against stored round9 canonical gzip sha256/hex members
    with gzip.open(R9 / "new_covers_canonical835.jsonl.gz", "rt") as f:
        canon = [json.loads(line) for line in f if line.strip()]
    assert len(canon) == 835
    canon_masks = set()
    for r in canon:
        c = int(r["canonical_hex"], 16)
        co = int(r["complement_hex"], 16)
        assert c ^ co == FULL and c.bit_count() == 200
        assert "sha256:" + hashlib.sha256(c.to_bytes(NBYTES, "little")).hexdigest() == r["sha256_400bit"]
        canon_masks.add(c); canon_masks.add(co)
    assert canon_masks == set(new9)
    print("canonical gzip member set equals all1670 masks: True")

    # independent load verification of every known and new mask
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    def check_loads(m):
        for p in range(400):
            c = 0
            for l in pt_lines[p]:
                if (m >> l) & 1:
                    c += 1
            if c != 4:
                return False
        return True
    t1 = time.time()
    bad = [m for m in known if not check_loads(m)]
    print("known load check bad", len(bad), "elapsed", round(time.time() - t1, 1))
    assert not bad
    t1 = time.time()
    bad9 = [m for m in new9 if not check_loads(m)]
    print("round9 load check bad", len(bad9), "elapsed", round(time.time() - t1, 1))
    assert not bad9

    augmented = sorted(known_set | set(new9))
    assert len(augmented) == 29150, len(augmented)
    assert all((FULL ^ m) in set(augmented) for m in augmented)
    # labels: 0..27479 known (sorted), 27480..29149 round9 new (sorted)
    np.save(HERE / "known27480_masks.npy", mask_rows(known))
    np.save(HERE / "new1670_masks.npy", mask_rows(sorted(new9)))
    np.save(HERE / "augmented29150_masks.npy", mask_rows(augmented))
    stats = dict(known_maximal=len(known), round9_new=len(new9), overlap_known_round9=len(inter),
                 augmented_unique=len(augmented), complement_closed=True,
                 known_overlaps=overlaps,
                 group_counts={k: len(v) for k, v in groups.items()},
                 tracked_invariant_outside_union=len(outside_tr),
                 round9_canonical835_matches_all1670=True,
                 load_check_bad_known=len(bad), load_check_bad_round9=len(bad9),
                 elapsed_s=round(time.time() - t0, 2))
    (HERE / "catalog_stats.json").write_text(json.dumps(stats, indent=1))
    # index map augmented id -> known id or new9 canonical id
    print(json.dumps({k: stats[k] for k in ("known_maximal", "round9_new", "augmented_unique",
                                             "elapsed_s")}, indent=1))


if __name__ == "__main__":
    main()
