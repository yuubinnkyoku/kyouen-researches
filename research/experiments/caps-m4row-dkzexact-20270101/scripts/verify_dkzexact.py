#!/usr/bin/env python3
"""Fail-closed verifier for the DKZ-EXACT kit (caps-m4row-dkzexact-20270101).

Recomputes every gate independently from the gold-standard engine plus the
K8406 T-FACTOR W/Q formulas, compares against output/dkzexact_census.json,
then runs tamper tests (each gate must detect its mutation). Exit 0 only if
ALL gates pass and ALL tamper tests fail-closed."""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from engine import NumL_a, diff
from probe_dkzexact import T0_of, WQ, check_point

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "..", "output", "dkzexact_census.json")

failures = []


def check(name, cond, msg=""):
    if not cond:
        failures.append("%s: %s" % (name, msg))


def recompute_gates():
    """Recompute the full gate data (independent of the JSON)."""
    g = {}
    lat_viol = 0
    lat_n = 0
    sample = []
    for a in range(6, 51):
        for v in range(1, 51):
            r = check_point(a, v)
            lat_n += 1
            if not (r["wq_eq"] and r["collapse_eq"] and r["w_pos"]
                    and r["q_pos"] and r["d1_pos"]):
                lat_viol += 1
            if (a * 7 + v * 3) % 23 == 0:
                sample.append(r)
    g["g1_lattice"] = {"n_points": lat_n, "violations": lat_viol,
                       "sample": sample}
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
    g["g4_spots"] = sp
    viol = 0
    nchk = 0
    for a in range(6, 31):
        for v in range(1, 31):
            T0 = T0_of(a, v)
            for k in range(0, T0 + 1):
                nchk += 1
                if diff(k, 0, a, v) != 0:
                    viol += 1
    g["g5_dkz"] = {"checks": nchk, "violations": viol}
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
    g["g6_small_a"] = small
    pins = []
    for a, v in [(6, 1), (7, 2), (13, 3), (9, 3), (6, 2)]:
        t = T0_of(a, v) + 1
        W, Q = WQ(a, t, v)
        pins.append({"a": a, "v": v, "t": t, "W": str(W), "Q": str(Q),
                     "wq_eq": W * Q == NumL_a(a, t, v)})
    g["g7_proof_pins"] = pins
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
    g["g8_xcheck"] = {"checks": nchk8, "mismatches": mism}
    return g


def run_gates(cen, g):
    """Compare a census dict against recomputed gate data. Returns failures."""
    f = []
    c1 = cen["g1_lattice"]
    if c1["n_points"] != g["g1_lattice"]["n_points"] or c1["violations"] != 0 \
            or g["g1_lattice"]["violations"] != 0:
        f.append("G1 lattice summary mismatch")
    if c1["a_range"] != [6, 50] or c1["v_range"] != [1, 50]:
        f.append("G1 lattice range mismatch")
    # G2/G3: exact sample comparison (w_pos/q_pos/collapse/d1_pos per point)
    for r in g["g1_lattice"]["sample"]:
        if not (r["wq_eq"] and r["collapse_eq"] and r["w_pos"]
                and r["q_pos"] and r["d1_pos"]):
            f.append("G2/G3 sample violation at (%d,%d)" % (r["a"], r["v"]))
    cs = cen["g4_spots"]
    if cs["n_points"] != len(g["g4_spots"]) or cs["violations"] != 0:
        f.append("G4 spot summary mismatch")
    for c, r in zip(cs["points"], g["g4_spots"]):
        if (c["a"], c["v"], c["t"], c["ok"]) != (r["a"], r["v"], r["t"], r["ok"]) \
                or not r["ok"]:
            f.append("G4 spot mismatch at (%d,%d)" % (r["a"], r["v"]))
    c5 = cen["g5_dkz"]
    if c5["checks"] != g["g5_dkz"]["checks"] or c5["violations"] != 0 \
            or g["g5_dkz"]["violations"] != 0:
        f.append("G5 DK-ZEROS regression mismatch")
    if cen["g6_small_a"] != g["g6_small_a"]:
        f.append("G6 small-a classification mismatch")
    for c, r in zip(cen["g7_proof_pins"], g["g7_proof_pins"]):
        if c != r or not r["wq_eq"]:
            f.append("G7 proof pin mismatch at (%d,%d)" % (r["a"], r["v"]))
    c8 = cen["g8_xcheck_difftable"]
    if c8["checks"] != g["g8_xcheck"]["checks"] or c8["mismatches"] != 0 \
            or g["g8_xcheck"]["mismatches"] != 0:
        f.append("G8 difftable xcheck mismatch")
    return f


def main():
    with open(CENSUS) as f:
        cen = json.load(f)
    g = recompute_gates()
    failures.extend(run_gates(cen, g))
    n_checks = (g["g1_lattice"]["n_points"] + len(g["g4_spots"])
                + g["g5_dkz"]["checks"] + g["g8_xcheck"]["checks"]
                + 2 * len(g["g6_small_a"]["a4"]) + 5)
    print("recomputed checks:", n_checks)

    # tamper tests: each mutation must be detected by run_gates
    tampers = {
        "T1-lattice-violations": lambda c: c["g1_lattice"].__setitem__("violations", 1),
        "T2-lattice-npoints": lambda c: c["g1_lattice"].__setitem__("n_points", 2249),
        "T3-spot-ok": lambda c: c["g4_spots"]["points"][3].__setitem__("t", 1),
        "T4-spot-count": lambda c: c["g4_spots"].__setitem__("violations", 2),
        "T5-dkz-checks": lambda c: c["g5_dkz"].__setitem__("checks", g["g5_dkz"]["checks"] - 1),
        "T6-smalla-sign": lambda c: c["g6_small_a"]["a4"][0].__setitem__("sign", "+"),
        "T7-smalla-k": lambda c: c["g6_small_a"]["a5"][3].__setitem__("first_nonzero_k", 1),
        "T8-pin-Q": lambda c: c["g7_proof_pins"][0].__setitem__("Q", "85"),
        "T9-pin-W": lambda c: c["g7_proof_pins"][1].__setitem__("W", "361"),
        "T10-xcheck": lambda c: c["g8_xcheck_difftable"].__setitem__("mismatches", 1),
    }
    tamper_ok = 0
    for name, mut in tampers.items():
        c2 = copy.deepcopy(cen)
        mut(c2)
        f = run_gates(c2, g)
        if f:
            tamper_ok += 1
        else:
            failures.append("TAMPER NOT DETECTED: %s" % name)
    print("tamper: %d/%d detected" % (tamper_ok, len(tampers)))

    if failures:
        print("FAIL (%d):" % len(failures))
        for x in failures[:20]:
            print("  -", x)
        sys.exit(1)
    print("ALL GATES PASS")


if __name__ == "__main__":
    main()
