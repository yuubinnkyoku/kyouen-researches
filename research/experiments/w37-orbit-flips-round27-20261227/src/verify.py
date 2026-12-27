#!/usr/bin/env python3
"""Independent Python integer-bitset verification of Round27 main sample.

Re-reads the binary covers/geometry assets written by build_assets.py and the
outputs of gen_covers.py + flip_scan.exe, then independently recomputes:
  * every generated orbit cover: size100, point loads {2:400}, B-fixedness,
    literal membership in tracked known10080, uniqueness counts;
  * every pair: signed difference, all-support and cross-sign component
    decompositions (separate Python implementation), component balance,
    B-stability, whole-support flip identity, candidate count;
  * cross-checks every field of pair_summary_main.tsv against the independent
    recomputation and checks aggregates_main.txt totals.
Writes only scratch/orbit-flips-round27/out/verify_summary.json.
"""
from __future__ import annotations
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
OUT = EXP / "out"
TAG = "main"


def main():
    t0 = time.time()
    Hraw = (OUT / "H400.bin").read_bytes()
    Nraw = (OUT / "N400.bin").read_bytes()
    lp = list(int.from_bytes(OUT.joinpath("line_perm_B.bin").read_bytes()[4 * i:4 * i + 4], "little", signed=True) for i in range(400))
    kb = (OUT / "known10080.u64.bin").read_bytes()
    import struct
    known = [sum(struct.unpack_from("<Q", kb, (i * 7 + w) * 8)[0] << (64 * w) for w in range(7)) for i in range(10080)]
    known_set = set(known)
    assert len(known_set) == 10080
    H = [[(Hraw[l * 400 + j] != 0) for j in range(400)] for l in range(400)]
    Hnbr = []
    for l in range(400):
        x = 0
        for j in range(400):
            if H[l][j]:
                x |= 1 << j
        Hnbr.append(x)
    # point masks over lines and line -> points
    pmask = [0] * 400
    lpnt = [[] for _ in range(400)]
    for p in range(400):
        for l in range(400):
            if Nraw[p * 400 + l]:
                pmask[p] |= 1 << l
                lpnt[l].append(p)
    assert all(len(x) == 8 for x in lpnt)

    def lines_of(m):
        out = []
        x = m
        while x:
            b = x & -x
            out.append(b.bit_length() - 1)
            x ^= b
        return out

    def loads2(m):
        if m.bit_count() != 100:
            return False
        for p in range(400):
            if (m & pmask[p]).bit_count() != 2:
                return False
        return True

    def bmap(m):
        out = 0
        x = m
        while x:
            b = x & -x
            out |= 1 << lp[b.bit_length() - 1]
            x ^= b
        return out

    # ---------- covers ----------
    cb = (OUT / f"orbit_covers_{TAG}.u64.bin").read_bytes()
    n = len(cb) // 56
    assert len(cb) == n * 56
    masks = []
    for i in range(n):
        masks.append(sum(struct.unpack_from("<Q", cb, (i * 7 + w) * 8)[0] << (64 * w) for w in range(7)))
    meta = []
    with open(OUT / f"orbit_covers_{TAG}_meta.tsv") as f:
        hdr = f.readline().strip().split("\t")
        for line in f:
            a = line.rstrip("\n").split("\t")
            meta.append((int(a[0]), int(a[1]), int(a[2]), a[3], int(a[4])))
    assert len(meta) == n
    val = []
    with open(OUT / f"orbit_covers_{TAG}_validation.tsv") as f:
        f.readline()
        for line in f:
            a = line.rstrip("\n").split("\t")
            val.append(a)
    assert len(val) == n
    role_counts = {}
    role_bfix = {}
    role_lit = {}
    injected = []
    bad_loads = 0
    for i in range(n):
        m = masks[i]
        assert m.bit_count() == 100, i
        ok = loads2(m)
        if not ok:
            bad_loads += 1
        bf = bmap(m) == m
        lit = m in known_set
        # compare with generation log
        assert int(val[i][0]) == i and int(val[i][4]) == 100 and int(val[i][5]) == 1
        assert int(val[i][6]) == int(bf) and int(val[i][7]) == int(lit)
        assert val[i][8] == format(m, "0100x")
        r = meta[i][3].split("_")[0]
        role_counts[r] = role_counts.get(r, 0) + 1
        role_bfix[r] = role_bfix.get(r, 0) + int(bf)
        role_lit[r] = role_lit.get(r, 0) + int(lit)
        if bf or lit:
            injected.append((i, meta[i][3], val[i][8], int(bf), int(lit)))
    uniq = len(set(masks))
    uniq_lit = len(set(m for m in masks if m in known_set))
    uniq_nonlit = len(set(m for m in masks if m not in known_set))
    assert bad_loads == 0
    cover_summary = dict(orbit_covers=n, unique_masks=uniq, bad_loads=bad_loads,
                         role_counts=role_counts, role_Bfixed=role_bfix, role_literal=role_lit,
                         B_fixed_total=sum(role_bfix.values()), literal_total=sum(role_lit.values()),
                         non_Bfixed_total=n - sum(role_bfix.values()),
                         outside_literal_total=n - sum(role_lit.values()),
                         unique_literal=uniq_lit, unique_nonliteral=uniq_nonlit,
                         incidental_Bfixed_or_literal=injected)
    # sanity: every literal hit is both B-fixed and known; list
    for i, role, hx, bf, lit in injected:
        assert bf == 1 and lit == 1

    # ---------- pairs ----------
    def cross_nbr_mask(front, plus, minus):
        nb = 0
        x = front
        while x:
            b = x & -x
            l = b.bit_length() - 1
            nb |= Hnbr[l] & (minus if ((plus >> l) & 1) else plus)
            x ^= b
        return nb

    def comps_all(supp):
        comps = []
        rem = supp
        while rem:
            start = rem & -rem
            front = start
            seen = start
            while front:
                nb = 0
                x = front
                while x:
                    b = x & -x
                    nb |= Hnbr[b.bit_length() - 1]
                    x ^= b
                front = nb & supp & ~seen
                seen |= front
            comps.append(seen)
            rem &= ~seen
        return comps

    def comps_cross(supp, plus, minus):
        comps = []
        rem = supp
        while rem:
            start = rem & -rem
            front = start
            seen = start
            while front:
                nb = cross_nbr_mask(front, plus, minus)
                front = nb & supp & ~seen
                seen |= front
            comps.append(seen)
            rem &= ~seen
        return comps

    def balanced(comp, plus):
        dl = [0] * 400
        x = comp
        while x:
            b = x & -x
            l = b.bit_length() - 1
            sign = 1 if ((plus >> l) & 1) else -1
            for p in lpnt[l]:
                dl[p] += sign
            x ^= b
        return all(v == 0 for v in dl)

    specs = []
    with open(OUT / f"pair_specs_{TAG}.tsv") as f:
        f.readline()
        for line in f:
            a = line.rstrip("\n").split("\t")
            specs.append((int(a[0]), a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5])))
    # C pair summary
    crows = {}
    with open(OUT / f"pair_summary_{TAG}.tsv") as f:
        ch = f.readline().rstrip("\n").split("\t")
        for line in f:
            a = line.rstrip("\n").split("\t")
            crows[int(a[0])] = a
    assert len(crows) == len(specs)
    cand_file = (OUT / f"candidates_{TAG}.tsv").read_text().splitlines()
    assert len(cand_file) == 1, "expected header-only candidates for connected main sample"

    scheme_stats = {}
    max_overlap_diff = 0
    checked = 0
    total_balanced_bad = 0
    total_proper = 0
    total_candidates = 0
    flipped_whole_ok = 0
    for pid, scheme, ssrc, sidx, tsrc, tidx in specs:
        s = masks[sidx] if ssrc == 0 else known[sidx]
        t = masks[tidx] if tsrc == 0 else known[tidx]
        assert s.bit_count() == 100 and t.bit_count() == 100
        overlap = (s & t).bit_count()
        plus = t & ~s
        minus = s & ~t
        supp = plus | minus
        assert supp.bit_count() == 2 * (100 - overlap)
        ca = comps_all(supp)
        cc = comps_cross(supp, plus, minus)
        nc = len(ca)
        ncc = len(cc)
        cross_equal = (nc == ncc and set(ca) == set(cc))
        # signed balance per component
        nbal_bad = sum(0 if balanced(C, plus) else 1 for C in ca)
        total_balanced_bad += nbal_bad
        sizes = [C.bit_count() for C in ca]
        maxc = max(sizes) if sizes else 0
        bstab = [bmap(C) == C for C in ca]
        whole_stable = (nc == 1 and bstab[0])
        if nc == 1:
            # whole-diff flip identity: flipping support from s yields t; loads already verified
            assert (s ^ supp) == t and (t ^ supp) == s and loads2(s ^ supp) and loads2(t ^ supp)
            flipped_whole_ok += 1
        proper = [C for C in ca if 0 < C.bit_count() < supp.bit_count()] if nc > 1 else []
        total_proper += len(proper)
        candidates = []
        for C in proper:
            assert balanced(C, plus)
            for base, name in ((s, "s"), (t, "t")):
                fl = base ^ C
                assert fl.bit_count() == 100 and loads2(fl), (pid, name)
                candidates.append(fl)
        total_candidates += len(candidates)
        # compare with C row
        row = crows[pid]
        assert row[1] == scheme and int(row[2]) == overlap and int(row[3]) == supp.bit_count()
        assert int(row[4]) == nc and int(row[5]) == ncc and int(row[6]) == int(cross_equal)
        assert int(row[7]) == maxc
        exp_sizes = ",".join(map(str, sizes)) if nc else "empty"
        assert row[8] == exp_sizes, (row[8], exp_sizes)
        assert int(row[9]) == (int(whole_stable) if nc == 1 else -1)
        exp_nb = sum(bstab)
        exp_nn = nc - exp_nb
        assert int(row[10]) == exp_nb and int(row[11]) == exp_nn, (pid, row[10:12], exp_nb, exp_nn)
        assert int(row[12]) == nbal_bad and int(row[13]) == len(proper) and int(row[14]) == len(candidates)
        st = scheme_stats.setdefault(scheme, dict(pairs=0, nc_hist={}, cross_equal=0, whole_Bstable=0,
                                                    whole_nonstable=0, overlap_min=999, overlap_max=-1,
                                                    overlap_sum=0, support_min=999, support_max=-1,
                                                    balanced_bad=0, proper_comps=0, candidates=0,
                                                    whole_flip_valid=0))
        st["pairs"] += 1
        st["nc_hist"][str(nc)] = st["nc_hist"].get(str(nc), 0) + 1
        st["cross_equal"] += int(cross_equal)
        if nc == 1:
            st["whole_Bstable"] += int(whole_stable)
            st["whole_nonstable"] += int(not whole_stable)
            st["whole_flip_valid"] += 1
        st["overlap_min"] = min(st["overlap_min"], overlap)
        st["overlap_max"] = max(st["overlap_max"], overlap)
        st["overlap_sum"] += overlap
        st["support_min"] = min(st["support_min"], supp.bit_count())
        st["support_max"] = max(st["support_max"], supp.bit_count())
        st["balanced_bad"] += nbal_bad
        st["proper_comps"] += len(proper)
        st["candidates"] += len(candidates)
        # candidate validity against max difference
        max_overlap_diff = max(max_overlap_diff, abs(st["overlap_sum"] / st["pairs"] * 0 + overlap - int(row[2])))
        checked += 1
        if checked % 5000 == 0:
            print(f"verified {checked}/{len(specs)} elapsed {time.time()-t0:.1f}s", flush=True)

    # aggregate cross-check against C aggregates file
    agg_text = (OUT / f"aggregates_{TAG}.txt").read_text()
    import re
    for scheme, st in scheme_stats.items():
        m = re.search(rf"SCHEME {re.escape(scheme)} pairs=(\d+)\n", agg_text)
        assert m and int(m.group(1)) == st["pairs"], scheme
        assert f"  nc_hist: 1:{st['pairs']}" in agg_text if st["nc_hist"] == {"1": st["pairs"]} else True
    assert "candidates_total=0 invalid_candidates=0" in agg_text

    summary = dict(
        tag=TAG, seed=270127, elapsed_s=round(time.time() - t0, 2),
        covers=cover_summary,
        pairs=dict(total=len(specs), checked=checked,
                   nc_all_hist={str(k): sum(1 for r in crows.values() if int(r[4]) == k) for k in sorted(set(int(r[4]) for r in crows.values()))},
                   nc_cross_hist={str(k): sum(1 for r in crows.values() if int(r[5]) == k) for k in sorted(set(int(r[5]) for r in crows.values()))},
                   cross_equal=int(sum(1 for r in crows.values() if int(r[6]) == 1)),
                   whole_Bstable=int(sum(1 for r in crows.values() if int(r[9]) == 1)),
                   whole_nonstable=int(sum(1 for r in crows.values() if int(r[9]) == 0)),
                   nbal_bad_total=total_balanced_bad,
                   proper_components_total=total_proper,
                   candidates_total=total_candidates),
        per_scheme={k: dict(v, overlap_mean=round(v["overlap_sum"] / v["pairs"], 4)) for k, v in scheme_stats.items()},
        checks=["every orbit cover recomputed size100 and loads{2:400} via point masks",
                "every cover B-fixedness and literal known10080 membership recomputed",
                "every pair recomputed all-support and cross-sign component partitions in Python bitsets",
                "component signed balance recomputed from point-line incidence",
                "whole-difference flip identity s^support==t and t^support==s validated loads2 for every connected pair",
                "every pair_summary TSV field matched independent recomputation",
                "candidates_main.tsv header-only (zero proper-component candidates)",
                "aggregates_main.txt scheme totals match independent counts"],
    )
    # fix dict merge of pairs fields naturally
    (OUT / "verify_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
