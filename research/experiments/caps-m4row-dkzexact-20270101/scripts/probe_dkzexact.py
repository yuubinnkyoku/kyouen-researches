#!/usr/bin/env python3
"""Deterministic census generator for Theorem DKZ-EXACT (caps m=4 row).

DKZ-EXACT: for all integers a >= 6, v >= 1, with T0 = floor((a-1)/(v+1))
and t = T0+1:
  (i)   d_k(0)|(a,v) = 0 for 0 <= k <= T0          [K8406 DK-ZEROS]
  (ii)  d_t(0)|(a,v) = NumL_a(a,t,v)               [binomial collapse]
  (iii) NumL_a(a,t,v) = W*Q > 0                    [new; hand proof]
so the structural zero block of the t=0 column at board (a,v) is exactly
[0, T0], i.e. NumL_a(a,.,v) is divisible by prod_{i=0}^{T0}(t-i) but not
by prod_{i=0}^{T0+1}(t-i) (the K8444 root-multiplicity formula, here
made universal for a >= 6).

This probe recomputes everything from the gold-standard engine (kit
engine.py, sha f92c0050...) plus the K8406 T-FACTOR W/Q formulas, and
writes output/dkzexact_census.json. Deterministic: byte-identical on
re-run. Exact integer arithmetic throughout."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from engine import NumL_a, diff


def T0_of(a, v):
    return (a - 1) // (v + 1)


def WQ(a, t, v):
    """W and Q per the K8406 T-FACTOR formulas at integer t (1 <= t <= a-1)."""
    tv = t * v
    W = 1
    for m in range(0, a - t):          # m = 0 .. a-1-t
        W *= (tv - m)
    i0 = max(0, 4 - t)
    A = 1
    for i in range(i0, 4):             # i = i0 .. 3
        A *= (tv - i)
    B = 1
    for i in range(i0, 3):             # i = i0 .. 2
        B *= (tv - i)
    L = 1
    for s in range(1, t - 3):          # s = 1 .. t-4
        L *= (tv + s)
    C = 1
    for s in range(1, t):              # s = 1 .. t-1
        C *= (tv + s)
    D = 1
    for s in range(0, t):              # s = 0 .. t-1
        D *= (t * (v + 1) - a - s)
    E = 1
    for s in range(0, t - 1):          # s = 0 .. t-2
        E *= (t * (v + 1) - a - s)
    Q = ((4 * A + 2 * (t - 1) * t * B) * L + t * (a - t - 2 * v) * C
         - 2 * D - (t - 1) * t * E)
    return W, Q


def check_point(a, v):
    """All four DKZ-EXACT checks at one board (a, v), a >= 6."""
    T0 = T0_of(a, v)
    t = T0 + 1
    nl = NumL_a(a, t, v)
    W, Q = WQ(a, t, v)
    d1 = diff(t, 0, a, v)
    return {"a": a, "v": v, "t": t, "wq_eq": W * Q == nl,
            "w_pos": W > 0, "q_pos": Q > 0,
            "collapse_eq": d1 == nl, "d1_pos": d1 > 0}


def main():
    t0 = time.time()
    out = {"meta": {"kit": "caps-m4row-dkzexact-20270101",
                    "engine_sha256_prefix": "f92c0050",
                    "deterministic": True}}

    # G1-G4 lattice: full a in [6,50] x v in [1,50]
    lat = []
    for a in range(6, 51):
        for v in range(1, 51):
            r = check_point(a, v)
            if not (r["wq_eq"] and r["collapse_eq"] and r["w_pos"]
                    and r["q_pos"] and r["d1_pos"]):
                r["VIOLATION"] = True
            lat.append(r)
    out["g1_lattice"] = {
        "a_range": [6, 50], "v_range": [1, 50], "n_points": len(lat),
        "violations": sum(1 for r in lat if r.get("VIOLATION"))}

    # sparse extensions + large spots
    spots = ([(a, v) for a in range(55, 205, 10) for v in range(1, 21)]
             + [(a, v) for a in range(210, 601, 40) for v in range(1, 9)]
             + [(1000, 2), (1000, 3), (1000, 4), (1000, 500), (997, 998),
                (998, 997), (600, 300), (300, 600), (6, 1000), (12, 1000),
                (1000, 1000), (977, 3), (500, 1), (500, 2), (800, 3)])
    sp = []
    for a, v in spots:
        r = check_point(a, v)
        ok = (r["wq_eq"] and r["collapse_eq"] and r["w_pos"]
              and r["q_pos"] and r["d1_pos"])
        sp.append({"a": a, "v": v, "t": r["t"], "ok": ok})
    out["g4_spots"] = {"n_points": len(sp),
                       "violations": sum(1 for r in sp if not r["ok"]),
                       "points": sp}

    # G5: DK-ZEROS regression, all k <= T0, a in [6,30] x v in [1,30]
    viol = 0
    nchk = 0
    for a in range(6, 31):
        for v in range(1, 31):
            T0 = T0_of(a, v)
            for k in range(0, T0 + 1):
                nchk += 1
                if diff(k, 0, a, v) != 0:
                    viol += 1
    out["g5_dkz"] = {"a_range": [6, 30], "v_range": [1, 30],
                     "checks": nchk, "violations": viol}

    # G6: small-a classification (finite, outside the a >= 6 theorem)
    small = {}
    for a in (4, 5):
        rows = []
        for v in list(range(1, 13)) + [50]:
            T0 = T0_of(a, v)
            k = 0
            while True:
                d = diff(k, 0, a, v)
                if d != 0:
                    break
                k += 1
            rows.append({"v": v, "T0": T0, "first_nonzero_k": k,
                         "sign": "-" if d < 0 else "+"})
        small["a%d" % a] = rows
    out["g6_small_a"] = small

    # G7: hand-proof case-boundary pins (exact W, Q)
    pins = []
    for a, v in [(6, 1), (7, 2), (13, 3), (9, 3), (6, 2)]:
        t = T0_of(a, v) + 1
        W, Q = WQ(a, t, v)
        pins.append({"a": a, "v": v, "t": t, "W": str(W), "Q": str(Q),
                     "wq_eq": W * Q == NumL_a(a, t, v)})
    out["g7_proof_pins"] = pins

    # G8: independent difference-table path vs binomial diff
    mism = 0
    nchk8 = 0
    for a in range(6, 26):
        for v in range(1, 26):
            T0 = T0_of(a, v)
            row = [NumL_a(a, j, v) for j in range(0, T0 + 3)]
            tab = list(row)
            for k in range(0, T0 + 2):
                if tab[0] != diff(k, 0, a, v):
                    mism += 1
                tab = [tab[j + 1] - tab[j] for j in range(len(tab) - 1)]
            nchk8 += T0 + 2
    out["g8_xcheck_difftable"] = {"a_range": [6, 25], "v_range": [1, 25],
                                  "checks": nchk8, "mismatches": mism}

    dest = os.path.join(os.path.dirname(__file__), "..", "output",
                        "dkzexact_census.json")
    with open(dest, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", dest, "violations:",
          out["g1_lattice"]["violations"], out["g4_spots"]["violations"],
          out["g5_dkz"]["violations"], out["g8_xcheck_difftable"]["mismatches"],
          "in", round(time.time() - t0, 1), "s")


if __name__ == "__main__":
    main()
