#!/usr/bin/env python3
"""FRONTIER kit verifier (fail-closed).

Usage:
  python3 verify_frontier.py <frontier_results.json>            -> exit 0 iff ALL PASS
  python3 verify_frontier.py <json> --tamper NAME               -> tamper then verify, expect exit 1

Gates (all must pass; any mismatch -> exit 1):
  G1-RANGE   kit metadata + probe range constants
  G2-GRID    full recomputation of all 13,632 cells; counts match
  G3-FRONT   frontier table recomputed from scratch matches every entry
  G4-MONO    monotonicity: no positive after first negative (recheck)
  G5-BAND    band width w(k) table matches
  G6-ROWS    per-k negative v-sets match
  G7-ZERO    zero-cell count and zeros-after-negative match

Fail-closed: missing file, malformed JSON, wrong theorem name, any
mismatched number -> nonzero exit with a printed reason.
"""
import json
import sys
import time
from math import comb

KLO, KHI = 10, 80
JMAX, VMAX = 24, 8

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

def sign(x):
    return -1 if x < 0 else (1 if x > 0 else 0)

TAMPERS = {
    "frontier31": ("frontier", "(3,1)", 13),
    "frontier13v3": ("frontier", "(1,3)", 32),
    "rowsets31": ("row_negative_vsets", "31", None),
    "band45": ("band_width_w", "45", 9),
    "negcount": ("negative_cells_total", None, 1196),
    "cellcount": ("cells_total", None, 13631),
    "rangekhi": ("range", "k_hi", 81),
    "zerocount": ("zero_cells_total", None, 110),
    "monoviol": ("monotonicity_violations", None, [[1, 1, 10, 11]]),
    "theorem": ("theorem", None, "FRONTIER-CENSUS-X"),
}

def apply_tamper(rep, name):
    if name not in TAMPERS:
        print(f"unknown tamper {name}")
        sys.exit(2)
    field, key, val = TAMPERS[name]
    if key is None:
        rep[field] = val
    elif isinstance(rep.get(field), dict):
        if val is None:
            # rowsets31: drop v=3 from k=31 j=1
            rep[field][key]["1"] = [1, 2]
        else:
            rep[field][key] = val
    else:
        rep[field] = val
    return rep

def verify(rep, quiet=False):
    errs = []
    checks = 0
    def chk(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            errs.append(label)
            if not quiet:
                print(f"FAIL: {label}")

    # G1-RANGE
    chk(rep.get("theorem") == "FRONTIER-CENSUS", "theorem")
    chk(rep.get("kind") == "finite_census_not_universal", "kind")
    chk(rep.get("kit") == "caps-m4row-frontier-20270101", "kit")
    rng = rep.get("range", {})
    chk(rng.get("k_lo") == KLO and rng.get("k_hi") == KHI, "range k")
    chk(rng.get("j_max") == JMAX and rng.get("v_max") == VMAX, "range jv")

    # G2-GRID: full recomputation; every zero cell must be an in-band
    # structural zero (v <= floor((j-1)/k) = band_k(k+j) per T_k-EXACT)
    signs = {}
    n_cells = n_neg = n_zero = 0
    for k in range(KLO, KHI + 1):
        for j in range(1, JMAX + 1):
            for v in range(1, VMAX + 1):
                s = sign(diff(k, 0, k + j, v))
                signs[(k, j, v)] = s
                n_cells += 1
                if s == -1: n_neg += 1
                elif s == 0:
                    n_zero += 1
                    chk(v <= (j - 1) // k,
                         f"out-of-band zero at (k={k},j={j},v={v})")
    chk(rep.get("cells_total") == n_cells, f"cells_total {rep.get('cells_total')} != {n_cells}")
    chk(rep.get("negative_cells_total") == n_neg, f"negative_cells_total {rep.get('negative_cells_total')} != {n_neg}")
    chk(rep.get("zero_cells_total") == n_zero, f"zero_cells_total {rep.get('zero_cells_total')} != {n_zero}")

    # G3-FRONT
    frontier = {}
    for j in range(1, JMAX + 1):
        for v in range(1, VMAX + 1):
            for k in range(KLO, KHI + 1):
                if signs[(k, j, v)] == -1:
                    frontier[(j, v)] = k
                    break
    rep_fr = rep.get("frontier", {})
    chk(len(rep_fr) == len(frontier), f"frontier size {len(rep_fr)} != {len(frontier)}")
    for (j, v), k in frontier.items():
        chk(rep_fr.get(f"({j},{v})") == k, f"frontier ({j},{v})")

    # G4-MONO
    mono = []
    for (j, v), kf in frontier.items():
        for k in range(kf, KHI + 1):
            if signs[(k, j, v)] == 1:
                mono.append([j, v, kf, k])
    chk(rep.get("monotonicity_violations") == mono, "monotonicity_violations")
    zeros_after = []
    for (j, v), kf in frontier.items():
        for k in range(kf, KHI + 1):
            if signs[(k, j, v)] == 0:
                zeros_after.append([j, v, k])
    chk(rep.get("zeros_after_negative") == zeros_after, "zeros_after_negative")

    # G5-BAND
    w = {}
    for k in range(KLO, KHI + 1):
        mx = 0
        for j in range(1, JMAX + 1):
            if any(signs[(k, j, v)] == -1 for v in range(1, VMAX + 1)):
                mx = j
        w[k] = mx
    rep_w = rep.get("band_width_w", {})
    chk(len(rep_w) == len(w), "band_width size")
    for k, mx in w.items():
        chk(rep_w.get(str(k)) == mx, f"band_width_w[{k}]")

    # G6-ROWS
    rep_rs = rep.get("row_negative_vsets", {})
    chk(len(rep_rs) == KHI - KLO + 1, "rowsets size")
    for k in range(KLO, KHI + 1):
        rs = {}
        for j in range(1, JMAX + 1):
            vs = [v for v in range(1, VMAX + 1) if signs[(k, j, v)] == -1]
            if vs:
                rs[str(j)] = vs
        chk(rep_rs.get(str(k)) == rs, f"row_negative_vsets[{k}]")

    return errs, checks

def main():
    if len(sys.argv) < 2:
        print("usage: verify_frontier.py <json> [--tamper NAME]")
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
