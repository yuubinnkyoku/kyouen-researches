#!/usr/bin/env python3
"""Independent Python replica of abstract_dp.cpp (K8479 xcheck).

Re-implements the abstract DP from the published C++ source in Python
(no compiler available in the xcheck environment): for K = 1..10,
enumerate all multisets of the 15 abstract behaviors, compute the
disjunctive-sum h value by mex over one-component replacements in
increasing total-depth order, and compare against the published
quotient formula F.  Checks the pre-registered state counts
(15, 120, 680, 3060, 11628, 38760, 116280, 319770, 817190, 1961256)
and requires zero mismatches.
"""
import json
import sys
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
EXPECTED = {1: 15, 2: 120, 3: 680, 4: 3060, 5: 11628, 6: 38760,
            7: 116280, 8: 319770, 9: 817190, 10: 1961256}


def main():
    doc = json.loads((EXP / "output" / "behavior_table.json").read_bytes())
    rows = doc["behaviors"]
    N = len(rows)
    g = [r["g"] for r in rows]
    depth = [r["depth"] for r in rows]
    is_a = [r["is_a"] for r in rows]
    children = [tuple(r["children"]) for r in rows]

    def predicted(ids):
        x = 0
        big = False
        has_a = False
        for i in ids:
            x ^= g[i]
            big = big or g[i] >= 2
            has_a = has_a or is_a[i]
        if big or has_a:
            return x
        return 1 - x if x in (0, 1) else x

    report_cases = {}
    total_mismatches = 0
    for K in range(1, 11):
        # generate all multisets of size K over N behaviors
        states = []

        def gen(start, left, dsum, acc):
            if left == 0:
                states.append((dsum, tuple(acc)))
                return
            for i in range(start, N):
                acc.append(i)
                gen(i, left - 1, dsum + depth[i], acc)
                acc.pop()

        gen(0, K, 0, [])
        states.sort(key=lambda s: s[0])
        values = {}
        mismatches = 0
        for _, st in states:
            seen = bytearray(256)
            move = False
            for pos in range(K):
                i = st[pos]
                for c in children[i]:
                    move = True
                    # replace position pos with child c, re-sort
                    lst = list(st)
                    lst[pos] = c
                    lst.sort()
                    v = values.get(tuple(lst))
                    if v is None:
                        print("uncomputed child", file=sys.stderr)
                        return 3
                    seen[v] = 1
            value = 0
            if not move:
                value = 1
            else:
                while seen[value]:
                    value += 1
            values[st] = value
            exp = predicted(st)
            if value != exp:
                mismatches += 1
                total_mismatches += 1
        assert len(values) == len(states)
        report_cases[K] = {"states": len(states), "mismatches": mismatches}
        print("k=%d states=%d mismatches=%d" % (K, len(states), mismatches))
        sys.stdout.flush()

    failures = []
    for k, exp in EXPECTED.items():
        if report_cases[k]["states"] != exp:
            failures.append({"check": "k=%d/states" % k,
                             "actual": report_cases[k]["states"],
                             "expected": exp})
        if report_cases[k]["mismatches"] != 0:
            failures.append({"check": "k=%d/mismatches" % k,
                             "actual": report_cases[k]["mismatches"],
                             "expected": 0})
    report = {
        "all_pass": not failures and total_mismatches == 0,
        "cases": {str(k): v for k, v in report_cases.items()},
        "total_states": sum(c["states"] for c in report_cases.values()),
        "expected_total_states": sum(EXPECTED.values()),
        "failures": failures,
        "implementation": "independent Python replica of abstract_dp.cpp",
    }
    out = EXP / "output" / "abstract_dp_python_replica.json"
    out.write_bytes((json.dumps(report, indent=2, sort_keys=True) + "\n").encode())
    print(json.dumps({k: report[k] for k in
                      ("all_pass", "total_states", "failures")}, sort_keys=True))
    sys.exit(0 if report["all_pass"] else 1)


if __name__ == "__main__":
    main()
