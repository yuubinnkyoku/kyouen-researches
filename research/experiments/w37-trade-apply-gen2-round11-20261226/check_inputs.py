"""Round11 task-46 independent input audit (read-only on tracked files).

1. Rebuilds the maximal known m4 catalog (expected 27,480 masks) from tracked
   compressed sources, compares it set-for-set with the tracked round10
   reconstructed known27480_masks.txt.gz used for the exclusion union.
2. Loads round9 new1670 from its tracked original mask gzip and compares with
   new1670_masks.txt.gz; loads gen2 new11524 from tracked gen2 output.
3. Independently verifies every known/round9/gen2 mask: 200 lines, every point
   load exactly 4 (explicit geometry point-line loops), complement closure and
   pairwise disjointness.
4. Validates all 2,955 trades: disjoint sides, equal sizes, point-incidence
   vectors equal, and size distribution.
5. Audits base162/extra12 masks and their overlaps with the exclusion union.
Writes only output/inputs_check.json.
"""
from __future__ import annotations
import gzip, json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
NT = ROOT / "research/experiments/w37-newtrades-round10-20261226"
SC = ROOT / "research/experiments/w37-switch-closure-round10-20261226"
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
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
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)

    def verify_geom(m):
        """Explicit geometry load check (no bitset index): 200 lines, loads {4:400}."""
        if m.bit_count() != 200:
            return False
        ld = [0] * 400
        x = m
        while x:
            lsb = x & -x
            l = lsb.bit_length() - 1
            x ^= lsb
            for p in lines[l]:
                ld[p] += 1
        return all(v == 4 for v in ld)

    # ---- 1. fresh known reconstruction from tracked sources ----
    ca = json.load(open(NONS / "cover_analysis.json"))
    groups = {}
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
    groups["tracked_invariant_closed"] = tr | {FULL ^ m for m in tr}
    zf = json.load(open(ROOT / "research/experiments/w37-zero-fixed-involution-20261226/output/B_pseudo_zero_fixed_parent.json"))
    zc = 0
    for v in zf["lines"]:
        zc |= 1 << v
    groups["zero"] = {zc, FULL ^ zc}
    names = ["known48", "p5_closed", "p3_00_closed", "p3_01_closed", "B_closed", "C_closed",
             "zero", "tracked_invariant_closed"]
    rebuilt = set()
    for k in names:
        rebuilt |= groups[k]
    assert len(rebuilt) == 27480, len(rebuilt)
    print("fresh known rebuild:", len(rebuilt), "mask sets", {k: len(v) for k, v in groups.items()},
          "wall", round(time.time() - t0, 2), flush=True)

    known = load_list(NT / "known27480_masks.txt.gz")
    r9 = load_list(NT / "new1670_masks.txt.gz")
    r9_orig = load_list(R9 / "output/new_covers_all1670_masks.txt.gz")
    gen2 = load_list(SC / "output/gen2_unique_masks_all.txt.gz")
    base162 = load_list(NT / "trade_switch_outside_masks.txt.gz")
    extra12 = load_list(NT / "closure_extra_masks.txt.gz")
    known_set, r9_set, gen2_set = set(known), set(r9), set(gen2)
    base_set, extra_set = set(base162), set(extra12)
    assert len(known) == len(known_set) == 27480
    assert len(r9) == len(r9_set) == 1670
    assert len(gen2) == len(gen2_set) == 11524
    assert len(base162) == len(base_set) == 162 and len(extra12) == len(extra_set) == 12
    assert known_set == rebuilt, "tracked known27480 differs from fresh tracked-source rebuild"
    assert r9_set == set(r9_orig), "round9 tracked original masks differ from reconstructed list"
    # round9 canonical gzip member check (hash + masks)
    import hashlib
    canon_masks = set()
    with gzip.open(R9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        nrec = 0
        for line in f:
            r = json.loads(line)
            c = int(r["canonical_hex"], 16)
            co = int(r["complement_hex"], 16)
            assert c ^ co == FULL and c.bit_count() == 200
            assert "sha256:" + hashlib.sha256(c.to_bytes(50, "little")).hexdigest() == r["sha256_400bit"]
            canon_masks.add(c)
            canon_masks.add(co)
            nrec += 1
    assert nrec == 835 and canon_masks == r9_set
    print("known tracked-equality True; round9 original/canonical equality True; wall", round(time.time() - t0, 2), flush=True)

    # ---- 2. independent load/closure checks for all source catalogs ----
    audits = {}
    for label, arr, st in (("known", known, known_set), ("round9", r9, r9_set), ("gen2", gen2, gen2_set)):
        bad = [hex(m) for m in arr if not verify_geom(m)]
        assert not bad
        closed = all((FULL ^ m) in st for m in arr)
        assert closed
        audits[label] = dict(count=len(arr), unique=len(st), bad_loads=len(bad), complement_closed=closed)
        print("audit", label, audits[label], "wall", round(time.time() - t0, 2), flush=True)
    assert not (known_set & r9_set) and not (known_set & gen2_set) and not (r9_set & gen2_set)
    union = known_set | r9_set | gen2_set
    assert len(union) == 27480 + 1670 + 11524 == 40674
    for label, arr, st in (("base162", base162, base_set), ("extra12", extra12, extra_set)):
        bad = [hex(m) for m in arr if not verify_geom(m)]
        assert not bad
        assert all((FULL ^ m) in st for m in arr)
        audits[label] = dict(count=len(arr), bad_loads=len(bad), complement_closed=True,
                             in_known=len(st & known_set), in_round9=len(st & r9_set),
                             in_gen2=len(st & gen2_set), outside_exclusion_union=len(st - union))
    assert len(base_set & known_set) == len(base_set & r9_set) == 0
    assert len(base_set & gen2_set) == 78 and len(base_set - union) == 84
    assert len(extra_set & union) == 0
    print("audit base162/extra12", audits["base162"], audits["extra12"], flush=True)

    # ---- 3. trades ----
    trades = []
    with gzip.open(NT / "distinct_trades.jsonl.gz", "rt") as f:
        for line in f:
            if line.strip():
                trades.append(json.loads(line))
    assert len(trades) == 2955
    assert len({t["trade_id"] for t in trades}) == 2955
    size_hist = Counter()
    bad_inc = []
    for t in trades:
        p = int(t["p_mask_hex"], 16)
        n = int(t["n_mask_hex"], 16)
        z = t["size"]
        assert p.bit_count() == n.bit_count() == z
        assert p & n == 0 and p and n
        ip = [0] * 400
        x = p
        while x:
            lsb = x & -x
            l = lsb.bit_length() - 1
            x ^= lsb
            for q in lines[l]:
                ip[q] += 1
        in_ = [0] * 400
        x = n
        while x:
            lsb = x & -x
            l = lsb.bit_length() - 1
            x ^= lsb
            for q in lines[l]:
                in_[q] += 1
        if ip != in_ or sum(ip) != 8 * z:
            bad_inc.append(t["trade_id"])
        size_hist[z] += 1
    assert not bad_inc, bad_inc[:5]
    print("trades audited: 2955, incidence-equal all True, size counts", dict(sorted(size_hist.items())), flush=True)

    out = dict(
        experiment="round11 task-46 independent input audit",
        known_rebuilt_fresh=len(rebuilt),
        known_masks_tracked_equal_fresh_rebuild=True,
        known_groups={k: len(v) for k, v in groups.items()},
        round9_tracked_list_equals_original_gzip=True,
        round9_canonical835_sha256_and_members_exact=True,
        catalogs=audits,
        exclusion_union_size=len(union),
        base162_in_gen2=len(base_set & gen2_set),
        base162_outside_union_masks=sorted(f"{m:x}" for m in base_set - union),
        extra12_outside_union_masks=sorted(f"{m:x}" for m in extra_set - union),
        trades=dict(count=len(trades), all_sides_disjoint=True, all_sizes_equal_bits=True,
                    all_incidence_vectors_equal=True, size_hist={str(k): v for k, v in sorted(size_hist.items())}),
        seconds=round(time.time() - t0, 2),
    )
    (OUT / "inputs_check.json").write_text(json.dumps(out, indent=1))
    print("INPUT AUDIT DONE", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
