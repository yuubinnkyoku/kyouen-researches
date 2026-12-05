# below_mu_py.py — independent Python cross-check of the below-mu cells (q=8, 4xm).
#
# For each cell (m, |E|) with 3(m-7) < |E| <= 4m-24:
#   * PRIMARY: run service_first (independent Python implementation, Fraction
#     exact circumcenter catalog) on the unique single-deficient-row profile
#     (kDef = |E| - 3(m-7) empties in one row, m-7 in each other row), for all
#     4 choices of the deficient row.  Expected total 0.
#   * Multi-deficient-row profiles are excluded by the elementary injection
#     bound: a serving circle for a deficient empty x has |C cap E| = 1, so
#     it serves exactly one empty; candidates for distinct deficient cells
#     are therefore distinct circles (code-level proof: a candidate for x
#     must have C cap E_r = {x} in x's row and C cap E_r2 = 0 in every other
#     deficient row, which excludes any circle containing another deficient
#     empty); hence #deficient empties <= m-3 catalog circles.  Every
#     multi-row profile of these cells has #deficient empties > m-3, so it
#     dies at the per-cell candidate filter.  The disjointness premise is
#     additionally validated empirically on random samples per profile.
import json, sys, time, random, itertools
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from census_q8 import service_first, build_catalog
from census_q8 import cols_of  # noqa: F401  (used via module)

def profiles(m, total):
    lo = m - 7
    out = []
    def rec(start, left, cur):
        if len(cur) == 4:
            if left == 0:
                out.append(tuple(cur))
            return
        for v in range(max(lo, start), left - lo * (3 - len(cur)) + 1):
            rec(v, left - v, cur + [v])
    rec(lo, total, [])
    return out

def disjointness_sample(m, def_sizes, samples=3000, seed=42):
    """Sample Ed combinations for a multi-deficient-row profile and verify:
    (a) candidate lists of distinct deficient cells are pairwise disjoint;
    (b) some cell has an empty candidate list (pigeonhole death at filter).
    Returns (checked, disjoint_ok, all_killed)."""
    rng = random.Random(seed)
    cat = build_catalog(m)
    circ_row_mask = []
    for on in cat:
        rm = [0, 0, 0, 0]
        for cell in on:
            rm[cell // m] |= 1 << (cell % m)
        circ_row_mask.append(rm)
    cc = [[] for _ in range(4 * m)]
    for ci, on in enumerate(cat):
        for cell in on:
            cc[cell].append(ci)
    disjoint_ok = True
    all_killed = True
    checked = 0
    ranges = [range(m)] * len(def_sizes)
    for _ in range(samples):
        chosen = []
        for (r, k) in def_sizes:
            cols = rng.sample(range(m), k)
            chosen.append((r, sum(1 << c for c in cols)))
        cand = []
        for r, mask in chosen:
            for col in cols_of(mask):
                x = r * m + col
                lst = []
                for ci in cc[x]:
                    good = True
                    for r2, mask2 in chosen:
                        inter = circ_row_mask[ci][r2] & mask2
                        if r2 == r:
                            if inter != (1 << col):
                                good = False; break
                        else:
                            if inter != 0:
                                good = False; break
                    if good:
                        lst.append(ci)
                cand.append((x, lst))
        # (a) pairwise disjointness
        for i in range(len(cand)):
            for j in range(i + 1, len(cand)):
                if set(cand[i][1]) & set(cand[j][1]):
                    disjoint_ok = False
        # (b) pigeonhole death: some cell has no candidate
        if all(lst for (_, lst) in cand):
            all_killed = False
        checked += 1
    return checked, disjoint_ok, all_killed

def main():
    cells = [(8, 8), (9, 11), (9, 12), (10, 14), (10, 15), (10, 16)]
    out = {"meta": {"script": "below_mu_py.py",
                    "started": time.strftime("%Y-%m-%dT%H:%M:%S")},
           "cells": {}}
    allzero = True
    for m, E in cells:
        t1 = time.time()
        kDef = E - 3 * (m - 7)
        ncat = len(build_catalog(m))
        assert kDef <= ncat, "single-deficient profile violates injection bound itself"
        # PRIMARY: single-deficient-row profile, all 4 deficient-row choices
        prim = {"profile": [kDef, m - 7, m - 7, m - 7], "byDefRow": {}, "total": 0}
        for d in range(4):
            def_sizes = [(d, kDef)]
            tot, _ = service_first(m, def_sizes, m - 7)
            prim["byDefRow"][str(d)] = tot
            prim["total"] += tot
        # SECONDARY: multi-deficient-row profiles — pigeonhole + sampled checks
        multi = []
        for prof in profiles(m, E):
            ndef = sum(1 for k in prof if k > m - 7)
            defcells = sum(k for k in prof if k > m - 7)
            if ndef <= 1:
                continue
            entry = {"profile": list(prof), "deficientRows": ndef,
                     "deficientCells": defcells, "catalogCircles": ncat,
                     "pigeonholeDeath": defcells > ncat}
            if defcells > ncat:
                chk, dok, kil = disjointness_sample(
                    m, [(r, k) for r, k in enumerate(prof) if k > m - 7])
                entry["sampled"] = {"checked": chk, "disjointOk": dok,
                                     "allKilledAtFilter": kil}
            multi.append(entry)
        zero = prim["total"] == 0 and all(e["pigeonholeDeath"] for e in multi)
        allzero = allzero and zero
        out["cells"]["m=%d|E|=%d" % (m, E)] = {
            "m": m, "E": E, "kDef": kDef, "catalogCircles": ncat,
            "singleDeficientRow": prim, "multiRowProfiles": multi,
            "expected": 0, "allZero": zero,
            "sec": round(time.time() - t1, 2)}
        print("m=%d |E|=%d: single-row total=%d byDefRow=%s; %d multi-row profiles "
              "(all pigeonhole-dead: %s) -> %s (%.1fs)" %
              (m, E, prim["total"], prim["byDefRow"], len(multi),
               all(e["pigeonholeDeath"] for e in multi),
               "OK" if zero else "*** NONZERO ***", time.time() - t1))
        for e in multi:
            s = e.get("sampled", {})
            print("   multi %s: defCells=%d vs circles=%d sampled=%s" %
                  (e["profile"], e["deficientCells"], e["catalogCircles"], s))
    out["meta"]["allZero"] = allzero
    with open(__file__.rsplit("/", 1)[0] + "/../output/below_mu_py.json", "w") as f:
        json.dump(out, f)
    print("allZero:", allzero)

main()
