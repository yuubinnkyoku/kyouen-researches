#!/usr/bin/env python3
"""verify_addendum.py — fail-closed verification for the degenerate-children
addendum of ag2q13-childprofile-determinacy-20261128 (pre-registered values).

Gate A: q=5..11: degenerate all-children-identical-profile groups exist but
        every (profile,nc) group has a single k value (no k-collision).
Gate B: q=13: exactly 31 (profile,nc) groups, 1,829,283 degenerate positions,
        exactly 2 groups with a k-collision, both with profile vector
        [0,0,1,0,0,0,0] (i.e. {10:1}), 904,344 positions in colliding groups,
        matching the 2 mixed K3 classes.
Gate C: all q: profile brute verification 0 violations.
Gate D: determinism handled by the driver (2 runs byte-identical).

Usage: verify_addendum.py <kitdir>
"""
import json
import os
import sys
from collections import defaultdict

FAIL = []

def chk(cond, name):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL.append(name)

def load(p):
    with open(p) as f:
        return json.load(f)

def groups(d):
    by = defaultdict(list)
    for key, v in d["degenerate_children_profile"].items():
        profid, nc, k = map(int, key.split("|"))
        for g, c in v.items():
            if g.isdigit():
                by[(profid, nc)].append((k, int(g), c))
    return by

def main():
    kd = sys.argv[1]
    out = os.path.join(kd, "out")
    exp = {5: (2, 7), 7: (2, 240), 9: (9, 4471), 11: (15, 107457)}
    for q, (ng, tot) in exp.items():
        d = load(os.path.join(out, f"deg{q}.json"))
        by = groups(d)
        npos = sum(c for v in by.values() for (_, _, c) in v)
        coll = {kk: v for kk, v in by.items() if len({x[0] for x in v}) > 1}
        chk(len(by) == ng, f"A1 q={q} degenerate groups == {ng}")
        chk(npos == tot, f"A2 q={q} degenerate positions == {tot}")
        chk(len(coll) == 0, f"A3 q={q} zero k-collisions")
        chk(d["profile_bruteforce_violations"] == 0
            and d["profile_divisibility_violations"] == 0,
            f"C q={q} profile gates")
    d = load(os.path.join(out, "deg13.json"))
    by = groups(d)
    npos = sum(c for v in by.values() for (_, _, c) in v)
    coll = {kk: v for kk, v in by.items() if len({x[0] for x in v}) > 1}
    cpos = sum(c for v in coll.values() for (_, _, c) in v)
    chk(len(by) == 31, "B1 q=13 degenerate groups == 31")
    chk(npos == 1829283, "B2 q=13 degenerate positions == 1,829,283")
    chk(len(coll) == 2, "B3 q=13 exactly 2 k-colliding groups")
    chk(cpos == 904344, "B4 q=13 colliding positions == 904,344")
    pv = d["profile_vectors"]
    chk(all(pv[p] == [0, 0, 1, 0, 0, 0, 0] for (p, nc) in coll),
        "B5 both colliding groups have profile vector {10:1}")
    chk(sum(g == 1 for v in coll.values() for (_, g, _) in v) == 2
        and sum(g == 0 for v in coll.values() for (_, g, _) in v) == 2,
        "B6 colliding groups split (k=8,G=0)/(k=9,G=1)")
    chk(d["profile_bruteforce_violations"] == 0
        and d["profile_divisibility_violations"] == 0,
        "C q=13 profile gates")
    print()
    if FAIL:
        print(f"VERIFY-FAIL: {FAIL}")
        return 1
    print("VERIFY-PASS: addendum gates all passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
