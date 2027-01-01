#!/usr/bin/env python3
"""Discriminative census extension for the bandlaws kit: k in [261, 330].

Self-contained (embeds the exact-integer engine NumL_a / diff, identical to
scripts/engine.py and the K8455 T17-EXACT kit engine). For each k, adaptive
per-k census with the exact semantics of census_extend3.py /
verify_bandlaws.py (k>70 branch): scan rows a=k+1.. while diff(k,0,a,1) < 0,
then check the 3 rows past the band end are v=1-clean (holes).

Checks (fail-closed, exit nonzero on any failure):
  C1  w(k)      = floor(3(k-1)/13)          for all k in [261,330]
  C2  depth2(k) = floor((7k-26)/47)         for all k in [261,330]
  C3  depth3(k) = floor((2k-29)/33)         for all k in [261,330]
  C4  holes = []                             for all k in [261,330]
  C5  w jump set == k â¡ {1,6,10} (mod 13)   (16 predicted jumps)
  C6  depth2 onset set == k â¡ {18,24,31,38,44,4,11} (mod 47)  (10 predicted)
  C7  depth3 onset set == k â¡ {15,31} (mod 33)                (5 predicted)
  C8  overlap: recomputed k=260 census equals the published Addendum 1
      endpoints w(260)=59, depth2(260)=38, depth3(260)=14, holes=[]

The jump/onset comparisons at k=261 use the Addendum 1 endpoints as the
previous-k seed. Deterministic: no time, no randomness in the output.

Performance note: a shared NumL table (a in [262,410], v in {1,2,3},
t in [0,330]) is built once in memory; all diff values are exact integers
from the same engine, only evaluation is memoized. ~3 min total.
"""
import json
import hashlib
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
K_LO, K_HI = 261, 330
A_LO, A_HI = K_LO + 1, K_HI + 80          # 262..410 (w<=75 -> max row 408 + margin)
T_MAX = K_HI                               # 330
V_RANGE = (1, 2, 3)

# published Addendum 1 endpoints (kit README)
PREV_K = 260
PREV = {"w": 59, "depth2": 38, "depth3": 14}


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def sign(d):
    return -1 if d < 0 else (0 if d == 0 else 1)


def w_law(k):
    return (3 * (k - 1)) // 13 + (1 if k in (9, 18) else 0)


def d2_law(k):
    return (7 * k - 26) // 47


def d3_law(k):
    return (2 * k - 29) // 33


def census_k(tab, coefs, k):
    """Adaptive census for one k. tab[(a,v)] = list over t of NumL
    (a = PREV_K allowed via the fresh row dict)."""
    def diff(a, v):
        c = coefs
        tv = tab[(a, v)]
        s = 0
        for j in range(k + 1):
            s += c[j] * tv[j]
        return s

    w = d2 = d3 = 0
    a = k + 1
    rows = {}
    while True:
        if a > A_HI:
            raise RuntimeError("row overflow k=%d a=%d" % (k, a))
        s = [sign(diff(a, v)) for v in V_RANGE]
        rows[a - k] = s
        if s[0] == -1:
            w += 1
            if s[1] == -1:
                d2 += 1
                if s[2] == -1:
                    d3 += 1
        else:
            break
        a += 1
    holes = []
    for extra in (1, 2, 3):
        if sign(diff(k + w + extra, 1)) == -1:
            holes.append(w + extra)
    return {"w": w, "depth2": d2, "depth3": d3, "holes": holes,
            "rows": {str(j): rows[j] for j in sorted(rows)}}


def main():
    # shared table
    tab = {}
    for a in range(A_LO, A_HI + 1):
        for v in V_RANGE:
            tab[(a, v)] = [NumL_a(a, t, v) for t in range(0, T_MAX + 1)]
    # fresh row for the k=260 overlap check (first row a = 261)
    for v in V_RANGE:
        tab[(PREV_K + 1, v)] = [NumL_a(PREV_K + 1, t, v) for t in range(0, PREV_K + 1)]

    per_k = {}
    for k in range(K_LO, K_HI + 1):
        coefs = [(-1) ** (k - j) * comb(k, j) for j in range(k + 1)]
        per_k[k] = census_k(tab, coefs, k)
        print("k=%d w=%d d2=%d d3=%d holes=%s"
              % (k, per_k[k]["w"], per_k[k]["depth2"], per_k[k]["depth3"],
                 per_k[k]["holes"]), flush=True)

    # ---- checks ----
    failures = []
    checks = 0

    def check(name, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((name, detail))

    for k in range(K_LO, K_HI + 1):
        check("C1-w", per_k[k]["w"] == w_law(k),
              "k=%d w=%d expect=%d" % (k, per_k[k]["w"], w_law(k)))
        check("C2-d2", per_k[k]["depth2"] == d2_law(k),
              "k=%d d2=%d expect=%d" % (k, per_k[k]["depth2"], d2_law(k)))
        check("C3-d3", per_k[k]["depth3"] == d3_law(k),
              "k=%d d3=%d expect=%d" % (k, per_k[k]["depth3"], d3_law(k)))
        check("C4-holes", per_k[k]["holes"] == [],
              "k=%d holes=%s" % (k, per_k[k]["holes"]))

    prev = {PREV_K: PREV}
    jumps = [k for k in range(K_LO, K_HI + 1)
             if per_k[k]["w"] > (prev[k - 1] if k - 1 in prev else per_k[k - 1])["w"]]
    pred_jumps = [k for k in range(K_LO, K_HI + 1) if w_law(k) > w_law(k - 1)]
    check("C5-jumps", jumps == pred_jumps,
          "jumps=%s pred=%s" % (jumps, pred_jumps))

    on2 = [k for k in range(K_LO, K_HI + 1)
           if per_k[k]["depth2"] > (prev[k - 1] if k - 1 in prev else per_k[k - 1])["depth2"]]
    pred_on2 = [k for k in range(K_LO, K_HI + 1) if k % 47 in (18, 24, 31, 38, 44, 4, 11)]
    check("C6-d2onsets", on2 == pred_on2, "on2=%s pred=%s" % (on2, pred_on2))

    on3 = [k for k in range(K_LO, K_HI + 1)
           if per_k[k]["depth3"] > (prev[k - 1] if k - 1 in prev else per_k[k - 1])["depth3"]]
    pred_on3 = [k for k in range(K_LO, K_HI + 1) if k % 33 in (15, 31)]
    check("C7-d3onsets", on3 == pred_on3, "on3=%s pred=%s" % (on3, pred_on3))

    # C8 overlap: k=260 recomputed vs published Addendum 1 endpoints
    coefs260 = [(-1) ** (PREV_K - j) * comb(PREV_K, j) for j in range(PREV_K + 1)]
    o = census_k(tab, coefs260, PREV_K)
    check("C8-overlap",
          (o["w"], o["depth2"], o["depth3"], o["holes"]) ==
          (PREV["w"], PREV["depth2"], PREV["depth3"], []),
          "k=260 w=%d d2=%d d3=%d holes=%s" % (o["w"], o["depth2"], o["depth3"], o["holes"]))

    out = {
        "meta": {
            "kit": "caps-m4row-bandlaws-20270101",
            "addendum": 2,
            "tool": "census_k261_330.py",
            "k_range": [K_LO, K_HI],
            "engine": "NumL_a/diff exact integers (identical to kit engine.py)",
            "semantics": "census_extend3.py adaptive scan, holes = 3 rows past band end",
            "laws": {
                "w": "floor(3(k-1)/13) + [k in {9,18}]",
                "depth2": "floor((7k-26)/47) (k >= 111 phase)",
                "depth3": "floor((2k-29)/33) (k >= 31)",
            },
            "overlap_k260": {"w": o["w"], "depth2": o["depth2"],
                             "depth3": o["depth3"], "holes": o["holes"]},
        },
        "verdict": "PASS" if not failures else "FAIL",
        "checks": checks,
        "failures": [{"gate": g, "detail": d} for g, d in failures],
        "derived": {
            "w_jumps": jumps,
            "w_jumps_predicted": pred_jumps,
            "depth2_onsets": on2,
            "depth2_onsets_predicted": pred_on2,
            "depth3_onsets": on3,
            "depth3_onsets_predicted": pred_on3,
            "endpoints": {
                "w_330": per_k[K_HI]["w"],
                "depth2_330": per_k[K_HI]["depth2"],
                "depth3_330": per_k[K_HI]["depth3"],
            },
        },
        "k": {str(k): per_k[k] for k in range(K_LO, K_HI + 1)},
    }
    blob = json.dumps(out, sort_keys=True, separators=(",", ":"))
    md5 = hashlib.md5(blob.encode()).hexdigest()
    out["meta"]["canonical_md5"] = md5
    dest = os.path.join(HERE, "..", "output", "band_census_k261_330.json")
    with open(dest, "w") as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print("verdict:", out["verdict"])
    print("checks:", checks, "failures:", len(failures))
    for g, d in failures[:20]:
        print("FAIL:", g, d)
    print("canonical md5:", md5)
    print("w jumps:", jumps)
    print("d2 onsets:", on2)
    print("d3 onsets:", on3)
    print("overlap k=260:", o["w"], o["depth2"], o["depth3"], o["holes"])
    sys.exit(0 if not failures else 1)


if __name__ == "__main__":
    main()
