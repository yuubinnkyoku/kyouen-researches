#!/usr/bin/env python3
"""verify-vs-128th.py <this-kit-output-dir> <128th-kit-raws-dir>

Second-host verification of the 128th-host class-14103 premeasure kit.
Compares every raw line of this host's independent re-measurement
against the 128th host's published raws, field-by-field, excluding
wallS (field 9, 1-indexed). Also compares the results CSV and queue
byte-for-byte via sha256. Exit code 0 iff all checks pass.

Both directories are expected to contain:
  raw-passA.txt (61 lines), raw-passB.txt (53),
  raw-indet-15m.txt (8), calibration-k18.txt (2),
and the kit roots to contain results-class14103-rows598-650.csv and
scen/queue14103.csv respectively (pass the kit roots as args 3, 4).
"""
import hashlib
import sys

def load(p):
    return [l for l in open(p).read().splitlines() if l.strip()]

def strip_walls(line):
    f = line.split(",")
    return f[0:8] + f[9:]  # drop wallS (index 8)

def main():
    out_dir, k128_dir = sys.argv[1], sys.argv[2]
    kit_a, kit_b = sys.argv[3], sys.argv[4]
    failures = 0
    for name, expected in [
        ("raw-passA.txt", 61), ("raw-passB.txt", 53),
        ("raw-indet-15m.txt", 8), ("calibration-k18.txt", 2),
    ]:
        mine = load(f"{out_dir}/{name}")
        theirs = load(f"{k128_dir}/{name}")
        if len(mine) != expected or len(theirs) != expected:
            print(f"FAIL {name}: line counts {len(mine)} vs {len(theirs)} (expected {expected})")
            failures += 1
            continue
        diffs = 0
        for i, (m, t) in enumerate(zip(mine, theirs)):
            if strip_walls(m) != strip_walls(t):
                print(f"FAIL {name} line {i+1}: wallS-excluded fields differ")
                print(f"  mine:   {m}")
                print(f"  128th:  {t}")
                diffs += 1
        status = "PASS" if diffs == 0 else "FAIL"
        print(f"{status} {name}: {expected} lines, wallS-excluded field diffs: {diffs}")
        failures += diffs
    for rel, a_root, b_root in [
        ("output/results-class14103-rows598-650.csv", kit_a, kit_b),
        ("scen/queue14103.csv", kit_a, kit_b),
    ]:
        ha = hashlib.sha256(open(f"{a_root}/{rel}", "rb").read()).hexdigest()
        hb = hashlib.sha256(open(f"{b_root}/{rel}", "rb").read()).hexdigest()
        ok = ha == hb
        print(f"{'PASS' if ok else 'FAIL'} {rel}: byte-identical sha256={ha}")
        if not ok:
            print(f"  128th sha256={hb}")
            failures += 1
    print(f"FAILURES: {failures}")
    sys.exit(1 if failures else 0)

if __name__ == "__main__":
    main()
