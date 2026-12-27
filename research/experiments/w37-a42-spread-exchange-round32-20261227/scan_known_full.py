#!/usr/bin/env python3
"""Containment/disjointness scan of tracked known 2covers against a42/a49 trade sides.

Sources:
  L: literal B-fixed known10080 masks (orbit_closure.json, order of masks).
  O: 39,000 explicit known-Sp-orbit transports (orbit-flips-round27 validation TSV).
Checks both orientations: contains R & disjoint A, and contains A & disjoint R.
For every hit (if any), validates switched cover loads directly and tests membership.
Writes results/known_containment_scan.json.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane

PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
OC = ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"
ORB = ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"


def masks_of(ls):
    return sum(1 << l for l in ls)


def main():
    t0 = time.time()
    spreads = json.load(open(PACK))["spreads"]
    S0 = set(spreads[8])
    geo = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    through = geo["lines_through"]
    ptmask = [masks_of(through[p]) for p in range(400)]
    oc = json.load(open(OC))
    lit = [int(h, 16) for h in oc["mask_hex"]]
    assert len(lit) == 10080 and len(set(lit)) == 10080
    assert all(m.bit_count() == 100 and m < (1 << 400) for m in lit)
    orb = []
    with open(ORB, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        mi = header.index("mask_hex")
        ki = header.index("popcount")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) <= mi:
                continue
            m = int(parts[mi], 16)
            assert int(parts[ki]) == m.bit_count() == 100
            orb.append(m)
    assert len(orb) == 39000, len(orb)
    orb_uniq = set(orb)
    allknown = set(lit) | orb_uniq
    print("literal", len(lit), "orbit", len(orb), "orbit_uniq", len(orb_uniq), "union", len(allknown), flush=True)

    # verify literal loads and orbit masks are valid 2covers (sanity on geometry)
    bad = 0
    for m in lit:
        for pm in ptmask:
            if (m & pm).bit_count() != 2:
                bad += 1
                break
    # check all orb masks? 39000*400=15.6M popcounts; do sample/ all fast enough
    badorb = 0
    for m in orb_uniq:
        ok = True
        for pm in ptmask:
            if (m & pm).bit_count() != 2:
                ok = False
                break
        if not ok:
            badorb += 1
    print("literal load failures", bad, "orbit load failures", badorb, flush=True)
    assert bad == 0 and badorb == 0

    partners8 = [i for i, T in enumerate(spreads) if i != 8 and len(S0 & set(T)) == 8]
    partners1 = [i for i, T in enumerate(spreads) if i != 8 and len(S0 & set(T)) == 1]
    assert len(partners8) == 875 and len(partners1) == 300

    def scan_pairs(pairs, label):
        rows = []
        hits = []
        # aggregate overlap histograms for literal covers only (cheap enough)
        overlap_hist_R_lit = Counter()
        overlap_hist_A_lit = Counter()
        maxR_lit = 0
        maxA_lit = 0
        maxR_orb = 0
        maxA_orb = 0
        for i in pairs:
            T = set(spreads[i])
            R = sorted(S0 - T); A = sorted(T - S0)
            Rm = masks_of(R); Am = masks_of(A)
            row = dict(T=i, contain_R_lit=0, contain_A_lit=0, both_R_lit=0, both_A_lit=0,
                       contain_R_orb=0, contain_A_orb=0, both_R_orb=0, both_A_orb=0)
            for src, ms in (("lit", lit), ("orb", orb_uniq)):
                cR = cA = bR = bA = 0
                for m in ms:
                    hasR = (m & Rm) == Rm
                    hasA = (m & Am) == Am
                    if hasR:
                        cR += 1
                        if (m & Am) == 0:
                            bR += 1
                            hits.append(dict(kind=label, T=i, source=src, contains="R", mask_hex=f"{m:0100x}",
                                             switched_hex=f"{m ^ Rm ^ Am:0100x}"))
                    if hasA:
                        cA += 1
                        if (m & Rm) == 0:
                            bA += 1
                            hits.append(dict(kind=label, T=i, source=src, contains="A", mask_hex=f"{m:0100x}",
                                             switched_hex=f"{m ^ Rm ^ Am:0100x}"))
                    if src == "lit":
                        rv = (m & Rm).bit_count(); av = (m & Am).bit_count()
                        overlap_hist_R_lit[rv] += 1; overlap_hist_A_lit[av] += 1
                        maxR_lit = max(maxR_lit, rv); maxA_lit = max(maxA_lit, av)
                    else:
                        rv = (m & Rm).bit_count(); av = (m & Am).bit_count()
                        maxR_orb = max(maxR_orb, rv); maxA_orb = max(maxA_orb, av)
                row[f"contain_R_{src}"] = cR
                row[f"contain_A_{src}"] = cA
                row[f"both_R_{src}"] = bR
                row[f"both_A_{src}"] = bA
            rows.append(row)
        out = dict(label=label, n_pairs=len(pairs), rows=rows, hits=hits,
                   sum_contain_R_lit=sum(r["contain_R_lit"] for r in rows),
                   sum_contain_A_lit=sum(r["contain_A_lit"] for r in rows),
                   sum_contain_R_orb=sum(r["contain_R_orb"] for r in rows),
                   sum_contain_A_orb=sum(r["contain_A_orb"] for r in rows),
                   max_overlap_R_lit=maxR_lit, max_overlap_A_lit=maxA_lit,
                   max_overlap_R_orb=maxR_orb, max_overlap_A_orb=maxA_orb,
                   overlap_hist_R_lit_max_overall_only=dict(sorted(overlap_hist_R_lit.items())),
                   overlap_hist_A_lit=dict(sorted(overlap_hist_A_lit.items())))
        return out

    res42 = scan_pairs(partners8, "a42")
    print("a42 done", time.time() - t0, "hits", len(res42["hits"]), flush=True)
    # a49 fixed S0: all300 partners; plus explicit lead pair (U=index0,V=index25)
    res49 = scan_pairs(partners1, "a49")
    print("a49 done", time.time() - t0, "hits", len(res49["hits"]), flush=True)
    # explicit pair (0,25)
    U0 = set(spreads[0]); V25 = set(spreads[25])
    R0 = sorted(U0 - {0}); A0 = sorted(V25 - {0})
    Rm = masks_of(R0); Am = masks_of(A0)
    extra_hits = []
    for src, ms in (("lit", lit), ("orb", orb_uniq)):
        for m in ms:
            if (m & Rm) == Rm and (m & Am) == 0:
                extra_hits.append(dict(kind="a49_pair0_25", source=src, contains="R", mask_hex=f"{m:0100x}",
                                       switched_hex=f"{m ^ Rm ^ Am:0100x}"))
            if (m & Am) == Am and (m & Rm) == 0:
                extra_hits.append(dict(kind="a49_pair0_25", source=src, contains="A", mask_hex=f"{m:0100x}",
                                       switched_hex=f"{m ^ Rm ^ Am:0100x}"))

    # validate all hits
    validated = []
    for h in res42["hits"] + res49["hits"] + extra_hits:
        nm = int(h["switched_hex"], 16)
        ok100 = nm.bit_count() == 100
        okload = ok100 and all((nm & pm).bit_count() == 2 for pm in ptmask)
        rec = dict(h, switched_bitcount=nm.bit_count(), valid_2cover=bool(okload),
                   in_literal10080=nm in set(lit), in_orbit39000=nm in orb_uniq, in_tracked_union=nm in allknown)
        validated.append(rec)
    out = dict(
        sources=dict(literal10080=len(lit), orbit39000=len(orb), orbit_distinct=len(orb_uniq), union_distinct=len(allknown)),
        literal_load_failures=bad, orbit_load_failures=badorb,
        a42=res42, a49=res49, a49_pair0_25=dict(hits=extra_hits),
        hits_total=len(validated), hits_valid=sum(1 for r in validated if r["valid_2cover"]),
        hit_records=validated,
        wall=time.time() - t0,
    )
    (HERE / "results" / "known_containment_scan.json").write_text(json.dumps(out, indent=1))
    # compact print
    summary = dict(sources=out["sources"], hits_total=out["hits_total"], hits_valid=out["hits_valid"])
    for key in ("a42", "a49"):
        r = out[key]
        summary[key] = {k: v for k, v in r.items() if k not in ("rows", "hits", "overlap_hist_R_lit_max_overall_only", "overlap_hist_A_lit")}
        # key distribution
        summary[key]["contain_R_lit_dist"] = dict(Counter(x["contain_R_lit"] for x in r["rows"]))
        summary[key]["contain_A_lit_dist"] = dict(Counter(x["contain_A_lit"] for x in r["rows"]))
        summary[key]["max_R_lit_hist"] = dict(sorted(r["overlap_hist_R_lit_max_overall_only"].items()))
    print(json.dumps(summary, indent=1))
    print("wall", out["wall"])


if __name__ == "__main__":
    main()
