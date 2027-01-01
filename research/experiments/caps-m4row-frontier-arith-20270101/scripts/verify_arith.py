#!/usr/bin/env python3
"""FRONTIER-ARITH kit verifier (fail-closed).

Usage:
  python3 verify_arith.py <arith_results.json>          -> exit 0 iff ALL PASS
  python3 verify_arith.py <json> --tamper NAME           -> tamper then verify, expect exit 1

Gates:
  G1-META   theorem/kind/kit/range
  G2-TABLE  every frontier entry directly confirmed:
            d(k_f) < 0 and (k_f > 10 => d(k_f - 1) >= 0); None entries
            confirmed non-negative over the whole k range
  G3-CONJ1  CONJ-FRONT1 recomputed: ceil(13j/3)+1 vs observed, j in [5,30]
  G4-CONJ3  CONJ-FRONT3 recomputed: ceil((33j+29)/2) vs observed, j in [1,8]
  G5-COUNTS cells_computed, match counts
"""
import json
import sys
import time
from math import comb, ceil

KLO, KHI = 10, 160
TARGETS = {1: 30, 2: 20, 3: 8, 4: 4}

def prodr(xs):
    r = 1
    for x in xs: r *= x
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

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

TAMPERS = {
    "table31":   ("table", "(3,1)", 13),
    "table13v3": ("table", "(1,3)", 32),
    "conj1":     ("conj_front1", "10", None),
    "conj3":     ("conj_front3", "2", None),
    "v4claim":   ("table", "(1,4)", 155),
    "counts":    ("cells_computed", None, 4343),
    "theorem":   ("theorem", None, "FRONTIER-ARITH-X"),
}

def apply_tamper(rep, name):
    if name not in TAMPERS:
        print(f"unknown tamper {name}")
        sys.exit(2)
    field, key, val = TAMPERS[name]
    if key is None:
        rep[field] = val
    elif val is None:
        if field == "conj_front1":
            rep[field][key]["observed"] = rep[field][key]["predicted"] + 1
            rep[field][key]["match"] = False
        else:
            rep[field][key]["observed"] = rep[field][key]["predicted"] + 1
            rep[field][key]["match"] = False
    else:
        rep[field][key] = val
    return rep

def verify(rep):
    errs = []
    checks = 0
    def chk(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            errs.append(label)

    # G1-META
    chk(rep.get("theorem") == "FRONTIER-ARITH", "theorem")
    chk(rep.get("kind") == "census_plus_conjectures_not_universal", "kind")
    chk(rep.get("kit") == "caps-m4row-frontier-arith-20270101", "kit")
    rng = rep.get("range", {})
    chk(rng.get("k_lo") == KLO and rng.get("k_hi") == KHI, "range k")
    chk(rng.get("targets") == {str(v): jm for v, jm in TARGETS.items()}, "range targets")

    # G2-TABLE: direct confirmation of each entry
    n_cells = 0
    table = rep.get("table", {})
    for v, jmax in TARGETS.items():
        for j in range(1, jmax + 1):
            key = f"({j},{v})"
            kf = table.get(key, "MISSING")
            chk(kf != "MISSING", f"table missing {key}")
            if kf in ("MISSING",):
                continue
            if kf is None:
                # confirm non-negative over whole range
                for k in range(KLO, KHI + 1):
                    n_cells += 1
                    chk(diff(k, 0, k + j, v) >= 0,
                         f"v4-claim broken at (j={j},v={v},k={k})")
            else:
                chk(KLO <= kf <= KHI, f"table {key} out of range")
                n_cells += 1
                chk(diff(kf, 0, kf + j, v) < 0, f"table {key}: d(k_f) not negative")
                if kf > KLO:
                    n_cells += 1
                    chk(diff(kf - 1, 0, kf - 1 + j, v) >= 0,
                         f"table {key}: d(k_f - 1) not non-negative")

    # G3-CONJ1
    c1 = rep.get("conj_front1", {})
    m1 = 0
    for j in range(5, 31):
        pred = ceil(13 * j / 3) + 1
        e = c1.get(str(j))
        chk(e is not None, f"conj1 missing j={j}")
        if e is not None:
            chk(e.get("predicted") == pred, f"conj1 predicted j={j}")
            chk(e.get("observed") == table.get(f"({j},1)"), f"conj1 observed j={j}")
            chk(e.get("match") == (e.get("observed") == pred), f"conj1 match j={j}")
            if e.get("match"):
                m1 += 1
    chk(rep.get("conj1_matches") == m1, "conj1_matches")
    chk(rep.get("conj1_total") == 26, "conj1_total")

    # G4-CONJ3
    c3 = rep.get("conj_front3", {})
    m3 = 0
    for j in range(1, 9):
        pred = ceil((33 * j + 29) / 2)
        e = c3.get(str(j))
        chk(e is not None, f"conj3 missing j={j}")
        if e is not None:
            chk(e.get("predicted") == pred, f"conj3 predicted j={j}")
            chk(e.get("observed") == table.get(f"({j},3)"), f"conj3 observed j={j}")
            chk(e.get("match") == (e.get("observed") == pred), f"conj3 match j={j}")
            if e.get("match"):
                m3 += 1
    chk(rep.get("conj3_matches") == m3, "conj3_matches")
    chk(rep.get("conj3_total") == 8, "conj3_total")

    # G5-COUNTS
    chk(rep.get("cells_computed") == 4342, "cells_computed")

    return errs, checks

def main():
    if len(sys.argv) < 2:
        print("usage: verify_arith.py <json> [--tamper NAME]")
        sys.exit(2)
    path = sys.argv[1]
    tamper = None
    if len(sys.argv) >= 4 and sys.argv[2] == "--tamper":
        tamper = sys.argv[3]
    try:
        with open(path) as f:
            rep = json.load(f)
    except Exception as e:
        print(f"FAIL: cannot read {path}: {e}")
        sys.exit(1)
    if tamper:
        rep = apply_tamper(rep, tamper)
    t0 = time.time()
    errs, checks = verify(rep)
    dt = time.time() - t0
    ok = not errs
    print(json.dumps({
        "all_pass": ok, "failed_gates": errs[:8], "checks": checks,
        "seconds": round(dt, 3), "tamper": tamper,
    }, sort_keys=True))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
