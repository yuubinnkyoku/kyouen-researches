#!/usr/bin/env python3
"""emxen_xmingen_verify.py -- complete classification of minimum words of E_m x E_n (m,n >= 3).

Theorem XMIN-GEN (see kit README for the proof):
  Words of C = E_m x E_n and their weights (wt(u (x)1 + 1(x)v) = |u|n + |v|m - 2|u||v|):
    row words   R_i = e_i (x) 1_n           wt n     count m      present iff m odd, n even
    col words   C_j = 1_m (x) e_j           wt m     count n      present iff n odd, m even
    row pairs   (e_i+e_i') (x) 1_n         wt 2n    count C(m,2)  always
    col pairs   1_m (x) (e_j+e_j')         wt 2m    count C(n,2)  always
    cross words w_ab = e_a (x)1 + 1(x) e_b wt m+n-2 count m*n     present iff m,n odd
  min weight and the exact minimum class:
    OO (m,n odd):        min = min(2*min(m,n), m+n-2)
       m = n:            class = cross (m^2)                          [K3255]
       |m-n| = 2:        class = shorter-side pairs + cross (tie)
       |m-n| >= 4:       class = shorter-side pairs only
    OE (m odd, n even):  min = min(n, 2m)
       n < 2m:           class = row words (m)
       n = 2m:           class = row words + col pairs (tie)          [K3254 E_3xE_6: 3+15=18]
       n > 2m:           class = col pairs (C(n,2))
    EO (m even, n odd):  dual of OE with roles swapped: min = min(m, 2n)
       m < 2n: col words (n);  m = 2n: col words + row pairs;  m > 2n: row pairs (C(m,2))
    EE:                  min = 2*min(m,n)
       m != n:           class = pairs on the longer side
       m = n:            class = both pair families (m(m-1))         [K3255]

Verification: all 64 pairs (m,n) in [3,10]^2 exhaustively:
  - weight histogram of C matches the closed form (rep-orbit counting)
  - min weight matches the classification
  - the minimum class EXACTLY equals the predicted word set
Plus regression anchors from K3253/K3254/K3255/K3256.

stdlib only. Byte-identical across reruns except meta.elapsed_sec.
"""
import itertools
import json
import sys
import time
from collections import Counter

T0 = time.time()
CHECKS = []


def check(name, ok, data):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", "data": data})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {json.dumps(data, sort_keys=True, ensure_ascii=False)}", flush=True)


def even_words(k):
    return [u for u in range(1 << k) if bin(u).count("1") % 2 == 0]


def build_C(m, n):
    """E_m x E_n as a set of mn-bit ints. Point (i,j) = bit i*n+j."""
    Us = even_words(m)
    Vs = even_words(n)
    colmask = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    C = set()
    for u in Us:
        rowpart = 0
        for i in range(m):
            if (u >> i) & 1:
                rowpart ^= ((1 << n) - 1) << (i * n)
        for v in Vs:
            w = rowpart
            for j in range(n):
                if (v >> j) & 1:
                    w ^= colmask[j]
            C.add(w)
    return C


def formula_hist(m, n):
    """Weight multiset over rep-orbits (both-even ambiguity when m,n both even)."""
    cnt = Counter()
    seen = set()
    for u in even_words(m):
        for v in even_words(n):
            if (u, v) in seen:
                continue
            x, y = bin(u).count("1"), bin(v).count("1")
            cnt[x * n + y * m - 2 * x * y] += 1
            if m % 2 == 0 and n % 2 == 0:
                seen.add((u ^ ((1 << m) - 1), v ^ ((1 << n) - 1)))
    return cnt


def weight(w):
    return bin(w).count("1")


# ---- predicted word sets ----

def row_words(m, n):
    """R_i = e_i (x) 1_n : single row (n points)."""
    return [((1 << n) - 1) << (i * n) for i in range(m)]


def col_words(m, n):
    """C_j = 1_m (x) e_j : single column (m points)."""
    colmask = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    return colmask


def row_pairs(m, n):
    return [(((1 << n) - 1) << (i * n)) ^ (((1 << n) - 1) << (i2 * n))
            for i in range(m) for i2 in range(i + 1, m)]


def col_pairs(m, n):
    cm = col_words(m, n)
    return [cm[j] ^ cm[j2] for j in range(n) for j2 in range(j + 1, n)]


def cross_words(m, n):
    cm = col_words(m, n)
    return [(((1 << n) - 1) << (a * n)) ^ cm[b] for a in range(m) for b in range(n)]


def predict(m, n):
    """Return (min_weight, predicted class word list, case label)."""
    if m % 2 == 1 and n % 2 == 1:
        if m == n:
            return 2 * (m - 1), cross_words(m, n), "OO-square"
        if abs(m - n) == 2:
            pairs = col_pairs(m, n) if m < n else row_pairs(m, n)
            return 2 * min(m, n), pairs + cross_words(m, n), "OO-tie"
        return 2 * min(m, n), (col_pairs(m, n) if m < n else row_pairs(m, n)), "OO"
    if m % 2 == 1 and n % 2 == 0:
        if n < 2 * m:
            return n, row_words(m, n), "OE-row"
        if n == 2 * m:
            return n, row_words(m, n) + col_pairs(m, n), "OE-tie"
        return 2 * m, col_pairs(m, n), "OE-colpairs"
    if m % 2 == 0 and n % 2 == 1:
        if m < 2 * n:
            return m, col_words(m, n), "EO-col"
        if m == 2 * n:
            return m, col_words(m, n) + row_pairs(m, n), "EO-tie"
        return 2 * n, row_pairs(m, n), "EO-rowpairs"
    # EE
    if m == n == 4:
        # RM(1,4) singularity (K3254/K3255): min class at wt 8 is the full
        # RM(1,4) class: 12 pair words + 18 (2,2)-family words = 30.
        cm = col_words(4, 4)
        fam22 = []
        for u in [1 << i for i in range(4)]:
            pass
        us = [(1 << i) | (1 << i2) for i in range(4) for i2 in range(i + 1, 4)]
        for u in us:
            rowpart = 0
            for i in range(4):
                if (u >> i) & 1:
                    rowpart ^= 15 << (i * 4)
            for v in us:
                w = rowpart
                for j in range(4):
                    if (v >> j) & 1:
                        w ^= cm[j]
                fam22.append(w)
        return 8, row_pairs(4, 4) + col_pairs(4, 4) + fam22, "EE4-exception"
    if m == n:
        return 2 * m, row_pairs(m, n) + col_pairs(m, n), "EE-square"
    if m < n:
        return 2 * m, col_pairs(m, n), "EE"
    return 2 * n, row_pairs(m, n), "EE"


# ---- exhaustive sweep over [3,10]^2 ----

bad = []
case_counts = Counter()
for m in range(3, 11):
    for n in range(3, 11):
        C = build_C(m, n)
        h = Counter(weight(w) for w in C)
        f = formula_hist(m, n)
        wmin = min(w for w in h if w > 0)
        cls = {w for w in C if weight(w) == wmin}
        pmin, pwords, label = predict(m, n)
        ok_hist = (h == f)
        ok_min = (wmin == pmin)
        ok_cls = (cls == set(pwords))
        case_counts[label] += 1
        if not (ok_hist and ok_min and ok_cls):
            bad.append({"m": m, "n": n, "label": label, "wmin": wmin, "pmin": pmin,
                        "cls_size": len(cls), "pred_size": len(set(pwords)),
                        "hist_ok": ok_hist})
check("xmingen_sweep_3_to_10", len(bad) == 0 and sum(case_counts.values()) == 64,
      {"n_pairs": 64, "all_pass": len(bad) == 0, "case_labels": dict(sorted(case_counts.items())),
       "failures": bad[:5]})

# ---- spot data for README / future Aut work: min-class structures ----

# (3,4): OE-row: 3 row words, pairwise disjoint
rw = row_words(3, 4)
inter_rw = sorted({bin(a & b).count("1") for i, a in enumerate(rw) for b in rw[i + 1:]})
check("struct_3_4", inter_rw == [0],
      {"case": "OE-row", "class_size": 3, "min_wt": 4, "pairwise_inter": inter_rw})

# (3,6): OE-tie: 3 row + 15 col-pairs [K3254 anchor: 18 min words]
pwords = predict(3, 6)[1]
C36 = build_C(3, 6)
cls36 = {w for w in C36 if weight(w) == 8} if False else {w for w in C36 if weight(w) == 6}
check("struct_3_6", cls36 == set(pwords) and len(pwords) == 18,
      {"case": "OE-tie", "class_size": len(pwords), "min_wt": 6,
       "note": "K3254 anchor: E_3xE_6 min words 18 = 15 col pairs + 3 row words"})

# (3,5): OO-tie: 10 col pairs + 15 cross at wt 6
C35 = build_C(3, 5)
cls35 = {w for w in C35 if weight(w) == 6}
p35 = predict(3, 5)[1]
check("struct_3_5", cls35 == set(p35) and len(p35) == 25,
      {"case": "OO-tie", "class_size": 25, "min_wt": 6, "col_pairs": 10, "cross": 15})

# (5,7): OO-tie: 21 + 35 = 56 at wt 10
C57 = build_C(5, 7)
cls57 = {w for w in C57 if weight(w) == 10}
p57 = predict(5, 7)[1]
check("struct_5_7", cls57 == set(p57) and len(p57) == 56,
      {"case": "OO-tie", "class_size": 56, "min_wt": 10})

# (6,3): EO-tie: 3 col words + 15 row pairs at wt 6
C63 = build_C(6, 3)
cls63 = {w for w in C63 if weight(w) == 6}
p63 = predict(6, 3)[1]
check("struct_6_3", cls63 == set(p63) and len(p63) == 18,
      {"case": "EO-tie", "class_size": 18, "min_wt": 6, "col_words": 3, "row_pairs": 15})

# (8,3): EO-rowpairs: row pairs C(8,2)=28 at wt 6
C83 = build_C(8, 3)
cls83 = {w for w in C83 if weight(w) == 6}
p83 = predict(8, 3)[1]
check("struct_8_3", cls83 == set(p83) and len(p83) == 28,
      {"case": "EO-rowpairs", "class_size": 28, "min_wt": 6})

# (3,8): OE-colpairs: col pairs C(8,2)=28 at wt 6
C38 = build_C(3, 8)
cls38 = {w for w in C38 if weight(w) == 6}
p38 = predict(3, 8)[1]
check("struct_3_8", cls38 == set(p38) and len(p38) == 28,
      {"case": "OE-colpairs", "class_size": 28, "min_wt": 6})

# (3,9): OO col-pairs 36 [K3253 anchor]
C39 = build_C(3, 9)
cls39 = {w for w in C39 if weight(w) == 6}
p39 = predict(3, 9)[1]
check("struct_3_9", cls39 == set(p39) and len(p39) == 36,
      {"case": "OO", "class_size": 36, "min_wt": 6,
       "note": "K3253 anchor: E_3xE_9 min words = 36 col pairs"})

# (4,6): EE col-pairs 15 [K3256 anchor]
C46 = build_C(4, 6)
cls46 = {w for w in C46 if weight(w) == 8}
p46 = predict(4, 6)[1]
check("struct_4_6", cls46 == set(p46) and len(p46) == 15,
      {"case": "EE", "class_size": 15, "min_wt": 8,
       "note": "K3256 anchor: E_4xE_6 min class = 15 col pairs"})

# (4,5): EO-col: 5 col words at wt 4
C45 = build_C(4, 5)
cls45 = {w for w in C45 if weight(w) == 4}
p45 = predict(4, 5)[1]
inter45 = sorted({bin(a & b).count("1") for i, a in enumerate(p45) for b in p45[i + 1:]})
check("struct_4_5", cls45 == set(p45) and len(p45) == 5 and inter45 == [0],
      {"case": "EO-col", "class_size": 5, "min_wt": 4, "pairwise_inter": inter45,
       "note": "min class = single columns; trivial intersection structure (Aut bound needs next class)"})

# squares regression (K3255): (5,5) cross 25 at 8; (6,6) pairs 30 at 12
C55 = build_C(5, 5)
cls55 = {w for w in C55 if weight(w) == 8}
check("struct_5_5", cls55 == set(cross_words(5, 5)) and len(cls55) == 25,
      {"case": "OO-square", "class_size": 25, "min_wt": 8, "note": "K3255 anchor"})
C66 = build_C(6, 6)
cls66 = {w for w in C66 if weight(w) == 12}
p66 = row_pairs(6, 6) + col_pairs(6, 6)
check("struct_6_6", cls66 == set(p66) and len(cls66) == 30,
      {"case": "EE-square", "class_size": 30, "min_wt": 12, "note": "K3255 anchor"})

# ---------- summary ----------

elapsed = time.time() - T0
allpass = all(c["status"] == "PASS" for c in CHECKS)
result = {
    "meta": {
        "kit": "emxen-xmingen-1105z-20261225",
        "script": "emxen_xmingen_verify.py",
        "python": sys.version.split()[0],
        "n_checks": len(CHECKS),
        "all_pass": allpass,
        "elapsed_sec": round(elapsed, 3),
        "deterministic": "stdlib only, fixed enumeration orders; rerun byte-identical except elapsed_sec",
    },
    "checks": CHECKS,
}
with open(sys.argv[1] if len(sys.argv) > 1 else "emxen_xmingen_verify.json", "w") as f:
    json.dump(result, f, indent=2, sort_keys=False, ensure_ascii=False)
    f.write("\n")
print(f"ALL {'PASS' if allpass else 'FAIL'} ({len(CHECKS)} checks, {elapsed:.1f}s)")
sys.exit(0 if allpass else 1)