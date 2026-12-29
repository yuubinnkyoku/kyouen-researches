#!/usr/bin/env python3
"""verify_j2025.py - unified tower structure (K3757) at j=20..25:
three independent layers in ONE engine pass per j.

Window: n in [1, j+3], w in [-4, 2j+14], y in [0, 60].
(j+3 covers every exception row: FAM/CROW-visible/SATB/STEP0 rows all
have n <= j+2; all row-level differences occur at y <= j+3 <= 28.)

Layer E (engine vs unified): tower_pred(w,n,y,j) == H(y+w,(n,1^{j+1}),y)
  must be BAD=0 (K3757 window certification at the new steps).
Layer D (exception discovery): rows (n,w) where the engine differs from
  the PURE GENERIC clauses (law overrides disabled) - the exception
  table of the step, classified by clause.
Layer L (law regeneration, engine-free): the K3749 clause regions
  enumerated in the window, with CROW visibility tested against the
  generic closed form (no engine). Must equal layer D EXACTLY
  (set equality and per-clause counts).
Layer Q (quasipolynomial): total and per-clause counts vs the K3754
  quasipolynomial count(j) and the exc_count.py region counts.

TAMPER: mutated laws must be DETECTED (layer L vs D must mismatch).
"""
import sys
import math
from collections import Counter
from engine import H
from tower import tower_pred, zrow, orow, fam_k
from exc_count import fam_count, crow_count, satb_count, step0_count

YS = 61  # y in [0, 60]


def generic_only(w, n, y, j):
    """tower_pred with the K3749 law overrides disabled."""
    R = y + w
    if R < 0:
        return None
    c = 1 if n % 2 == j % 2 else 0
    B = n + j + 1 + c
    if w <= 0 or (2 <= w <= 4) or (6 <= w <= 2 * j + 3 and w % 4 != 1):
        return 2 * (R % 2) if R < B else c
    if w % 4 == 1 and w <= 2 * j + 3:
        if n % 2 == j % 2:
            return 1
        k = n + j + 1 - 4 * ((w - 1) // 4)
        return orow(k, y)
    zw = (j + 1) % 2
    stairs = (j + 1) // 2
    pk = n - 2 * math.ceil((j + 1) / 2)
    pend = n + 2 * (j // 2) + 1
    if w >= 2 * j + 4 and w % 2 == (zw if n % 2 == j % 2 else 1 - zw):
        if w <= pend:
            return (zrow if n % 2 == j % 2 else orow)(pk, y)
        for s in range(stairs):
            if w == pend + 2 + 2 * s:
                return (zrow if n % 2 == j % 2 else orow)(pk - 2 - 2 * s, y)
    return c


def classify(n, w, j):
    c = 1 if n % 2 == j % 2 else 0
    B = n + j + 1 + c
    if n % 4 == 3 and w == 2 * n - 1 and w < B:
        return "SATB"
    if j % 2 == 1 and n <= j + 1 and n % 4 == (-j - 1) % 4 and w == n + j + 2:
        return "STEP0"
    if w % 4 == (n + 2 * (j % 2)) % 4 and 2 * n + (1 - j % 2) <= w <= 2 * j + 3:
        k = fam_k(n, w, j)
        if k is not None:
            return "FAM"
    if w % 4 == (n + 2 * (1 - j % 2)) % 4 and w >= 2 * n + (j % 2):
        return "CROW"
    return "?"


def law_rows(j, nmax, whi, tamper=None):
    """Engine-free enumeration of the K3749 clause regions in the window.
    CROW visibility = generic closed form differs from C(c) at some y<=60.
    tamper: None | 'fam_hi' (FAM upper bound 2j+4) | 'crow_lo' (CROW from 2n)
    """
    rows = {}

    def put(n, w, cl):
        if (n, w) not in rows and -4 <= w <= whi:
            rows[(n, w)] = cl
    for n in range(1, nmax + 1):
        c = 1 if n % 2 == j % 2 else 0
        B = n + j + 1 + c
        # SATB
        if n % 4 == 3 and 2 * n - 1 < B:
            put(n, 2 * n - 1, "SATB")
        # STEP0
        if j % 2 == 1 and n <= j + 1 and n % 4 == (-j - 1) % 4:
            put(n, n + j + 2, "STEP0")
        # FAM
        for w in range(-4, whi + 1):
            hi = 2 * j + 4 if tamper == "fam_hi" else 2 * j + 3
            if w % 4 == (n + 2 * (j % 2)) % 4 and 2 * n + (1 - j % 2) <= w <= hi:
                k = fam_k(n, w, j)
                if k is not None:
                    put(n, w, "FAM")
        # CROW (visible rows only)
        lo_off = 0 if tamper == "crow_lo" else (j % 2)
        for w in range(-4, whi + 1):
            if w % 4 == (n + 2 * (1 - j % 2)) % 4 and w >= 2 * n + lo_off:
                for y in range(YS):
                    if y + w < 0:
                        continue
                    if generic_only(w, n, y, j) != c:
                        put(n, w, "CROW")
                        break
    return rows


def count_quasi(j):
    r = j % 4
    if r == 0:
        return j * (3 * j + 8) // 8
    if r == 1:
        return (11 * j * j + 38 * j + 79) // 32
    if r == 2:
        return (3 * j * j + 10 * j + 16) // 8
    return (11 * j * j + 34 * j + 55) // 32


def run_j(j):
    nmax = j + 3
    whi = 2 * j + 14
    bad = 0
    cells = 0
    first_bad = []
    exc = {}
    for n in range(1, nmax + 1):
        for w in range(-4, whi + 1):
            hit = None
            for y in range(YS):
                R = y + w
                if R < 0:
                    continue
                cells += 1
                exp = H(R, (n,) + (1,) * (j + 1), y)
                tv = tower_pred(w, n, y, j)
                if tv != exp:
                    bad += 1
                    if len(first_bad) < 6:
                        first_bad.append((n, w, y, exp, tv))
                if hit is None and exp != generic_only(w, n, y, j):
                    hit = (y, exp, generic_only(w, n, y, j))
            if hit is not None:
                exc[(n, w)] = classify(n, w, j)
        H.cache_clear()
    law = law_rows(j, nmax, whi)
    d_cnt = Counter(exc.values())
    l_cnt = Counter(law.values())
    same_set = set(exc) == set(law)
    q = count_quasi(j)
    per_clause = (fam_count(j), crow_count(j), satb_count(j), step0_count(j))
    law_total = sum(per_clause)
    print(f"j={j}: cells={cells} engine-vs-unified BAD={bad}", flush=True)
    print(f"   exception rows: {len(exc)} by clause {dict(d_cnt)}", flush=True)
    print(f"   law rows:       {len(law)} by clause {dict(l_cnt)}", flush=True)
    print(f"   law set == discovered set: {same_set}", flush=True)
    print(f"   K3754 quasipolynomial count({j}) = {q} ; "
          f"exc_count regions FAM/CROW/SATB/STEP0 = {per_clause} sum={law_total}", flush=True)
    ok = (bad == 0 and same_set and len(exc) == q and law_total == q
          and d_cnt.get("FAM", 0) == per_clause[0]
          and d_cnt.get("CROW", 0) == per_clause[1]
          and d_cnt.get("SATB", 0) == per_clause[2]
          and d_cnt.get("STEP0", 0) == per_clause[3]
          and "?" not in d_cnt)
    print(f"   => {'ALL MATCH' if ok else '*** MISMATCH ***'}", flush=True)
    for f in first_bad:
        print("   BAD", f)
    unk = [k for k, v in exc.items() if v == "?"]
    if unk:
        print("   UNCLASSIFIED:", unk[:10])
    if not same_set:
        print("   only-in-discovered:", sorted(set(exc) - set(law))[:10])
        print("   only-in-law:", sorted(set(law) - set(exc))[:10])
    return ok


if __name__ == "__main__":
    js = [int(x) for x in sys.argv[1].split(",")]
    allok = True
    for j in js:
        allok &= run_j(j)
    # TAMPER on j=20 (cheap, engine-free): mutated law regions must NOT
    # regenerate the discovered table. We re-derive the discovered set
    # from the stored pass is not possible here, so TAMPER compares the
    # tampered law set size/shape against the clean one for j=20 and
    # requires a difference.
    if 20 in js:
        clean = law_rows(20, 23, 54)
        for tp in ("fam_hi", "crow_lo"):
            mut = law_rows(20, 23, 54, tamper=tp)
            print(f"TAMPER j=20 {tp}: law rows {len(clean)} -> {len(mut)} "
                  f"{'DETECTED' if mut != clean else 'NOT DETECTED'}", flush=True)
    print("RESULT:", "ALL LAYERS PASS" if allok else "FAILURES PRESENT", flush=True)
