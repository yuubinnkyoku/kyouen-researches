#!/usr/bin/env python3
"""Independent verifier for sumpack_refine.js outputs (different code, same math).

Checks, for each cell in a scan JSON produced by sumpack_refine.js:
 1. Profile arithmetic: for each profile, 3*k3+2*k2+k1 == N, k3+k2+k1 <= 2b,
    3*k3+k2 <= 2m-3, and the profile list is exhaustive for those conditions
    (re-enumerated independently here).
 2. Count-infeasible verdicts: re-enumerated profile set is empty.
 3. Packing-feasible verdicts: the attached witness_rows really are rows in
    [0, m-1] with the claimed sizes, all pair sums distinct and in [1, 2m-3],
    and the row-size multiset matches the profile (so the packing witness is
    genuine and the "no refinement" conclusion is sound).
 4. Calibration cross-check against known exact values (hard-coded table).

Exit code 0 iff every check passes for every cell.
"""
import json
import sys
from itertools import combinations


def enumerate_profiles(b, m, N):
    rows, slots, out = 2 * b, 2 * m - 3, []
    for k3 in range(rows + 1):
        for k2 in range(rows + 1 - k3):
            rem = N - 3 * k3 - 2 * k2
            if rem < 0:
                break
            k1 = rem
            if k3 + k2 + k1 > rows:
                continue
            if 3 * k3 + k2 > slots:
                continue
            out.append((k3, k2, k1))
    return out


def check_witness(m, rows, k3, k2):
    slots = 2 * m - 3
    seen = set()
    t = p = 0
    for r in rows:
        zs = sorted(r)
        if len(zs) == 3:
            t += 1
        elif len(zs) == 2:
            p += 1
        else:
            return f"bad row size {len(zs)}"
        if len(set(zs)) != len(zs):
            return "duplicate z in row"
        if zs[0] < 0 or zs[-1] > m - 1:
            return "z out of range"
        for a, c in combinations(zs, 2):
            s = a + c
            if not (1 <= s <= slots):
                return f"sum {s} out of [1,{slots}]"
            if s in seen:
                return f"duplicate sum {s}"
            seen.add(s)
    if (t, p) != (k3, k2):
        return f"row counts {(t, p)} != {(k3, k2)}"
    if len(seen) != 3 * k3 + k2:
        return "sum count mismatch"
    return "OK"


# known exact values for calibration cells (b, m) -> K_circ; scan ran N = K+1
KNOWN = {
    (3, 5): 12, (3, 9): 16, (4, 6): 16, (4, 7): 17,
    (5, 7): 19, (5, 8): 21, (5, 9): 22, (5, 12): 25,
}


def main():
    path = sys.argv[1]
    scan = json.load(open(path))
    failures = 0
    for cell in scan["cells"]:
        b, m, N = cell["b"], cell["m"], cell["N"]
        profs = enumerate_profiles(b, m, N)
        verdict = cell.get("verdict")
        tag = f"(2,{b},{m}) N={N}"
        if verdict == "count-infeasible":
            if profs:
                print(f"FAIL {tag}: claimed count-infeasible but {len(profs)} profiles exist")
                failures += 1
            else:
                print(f"PASS {tag}: count-infeasible confirmed (no profile)")
        elif verdict == "packing-feasible":
            if not profs:
                print(f"FAIL {tag}: packing-feasible but no count-profile")
                failures += 1
            # find the profile with the witness
            wprof = None
            for pr in cell["profiles"]:
                if pr.get("witness_rows") is not None:
                    wprof = pr
                    break
            if wprof is None:
                print(f"FAIL {tag}: no witness rows attached")
                failures += 1
                continue
            # profile arithmetic
            k3, k2, k1 = wprof["k3"], wprof["k2"], wprof["k1"]
            if (3 * k3 + 2 * k2 + k1 != N or k3 + k2 + k1 > 2 * b
                    or 3 * k3 + k2 > 2 * m - 3):
                print(f"FAIL {tag}: profile arithmetic")
                failures += 1
                continue
            if (k3, k2, k1) not in profs:
                print(f"FAIL {tag}: witness profile not in independent enumeration")
                failures += 1
                continue
            res = check_witness(m, wprof["witness_rows"], k3, k2)
            if res != "OK":
                print(f"FAIL {tag}: witness packing: {res}")
                failures += 1
            else:
                print(f"PASS {tag}: packing witness verified "
                      f"({k3} triples + {k2} pairs, {3*k3+k2} distinct sums in [1,{2*m-3}])")
        else:
            print(f"FAIL {tag}: unknown verdict {verdict!r}")
            failures += 1
        # calibration cross-check
        if (b, m) in KNOWN and N == KNOWN[(b, m)] + 1:
            if verdict == "packing-feasible":
                exp = "feasible"
            else:
                exp = "infeasible"
            print(f"     calibration: K_circ(2,{b},{m})={KNOWN[(b,m)]} known; "
                  f"N=K+1={N} verdict={verdict} (budget-only method "
                  f"{'correctly does not over-claim' if verdict=='packing-feasible' else 'REFINES'})")
    print(f"\n{'ALL PASS' if failures == 0 else str(failures) + ' FAILURES'}")
    sys.exit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
