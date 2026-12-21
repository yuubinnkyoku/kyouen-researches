#!/usr/bin/env python3
# verify_witnesses_n40.py — independent verification of the n=40 10-point
# saturated witness found by the 0100z fast-lane 3-swap sweep
# (engine: scripts/swapfast.mjs, Node.js; this verifier: pure Python, no
# shared code with the search engine).
#
# [V1] safety: no 4-subset of t sums to 0 (no concyclic quadruple on the
#      parabola board; index-sum criterion, published equivalence).
# [V2] saturation at n: every p in board(n) \ t completes a zero-sum
#      quadruple with 3 elements of t (i.e. -p is a triple sum of t).
# [V3] maxSat: largest n such that t is safe and saturated on board(n),
#      re-derived from scratch.
# Controls:
#   [C1] the published maxSat=39 witness (2254z) covers 39 but not 40.
#   [C2] a deliberately unsafe set fails V1.
#   [C3] a random safe set fails V2 at 40.
# Exit code 0 iff all checks pass.

import json
import random
import sys
from itertools import combinations

def safe(t):
    return all(sum(q) != 0 for q in combinations(t, 4))

def triple_sums(t):
    return {sum(c) for c in combinations(t, 3)}

def covers(t, n):
    S = triple_sums(t)
    return all((-p in S) for p in range(-n, n + 1) if p not in t)

def maxSat(t):
    n = max(abs(x) for x in t)
    if not covers(t, n):
        return None
    while covers(t, n + 1):
        n += 1
    return n

def main():
    with open("witnesses_n40.json") as f:
        data = json.load(f)
    ok = True

    # C1: published maxSat=39 witness (2254z kit, byte-copy)
    t39 = data["control_maxSat39"]
    assert safe(t39), "C1: t39 must be safe"
    assert covers(t39, 39), "C1: t39 must cover 39"
    assert not covers(t39, 40), "C1: t39 must NOT cover 40"
    print("C1 PASS: published t39 safe, covers 39, missing +-40 at 40")

    # C2: unsafe set fails V1
    bad = [-26, -17, -8, -6, -4, 0, 1, 6, 30, 32]  # -26-4+0+30=0
    assert not safe(bad), "C2: bad set must fail safety"
    print("C2 PASS: unsafe set correctly rejected")

    # C3: random safe sets fail V2 at 40
    rng = random.Random(4001)
    found_ctl = False
    for _ in range(200):
        r = sorted(rng.sample(range(-40, 41), 10))
        if safe(r) and not covers(r, 40):
            print("C3 PASS: random safe set", r, "not saturated at 40")
            found_ctl = True
            break
    assert found_ctl, "C3 FAIL: no random control found"

    # main verification
    for w in data["witnesses"]:
        t = w["t"]
        assert len(t) == 10 and len(set(t)) == 10, "not a 10-set"
        assert safe(t), f"UNSAFE: {t}"
        ms = maxSat(t)
        assert ms == w["maxSat"], f"maxSat mismatch {ms} != {w['maxSat']}: {t}"
        assert covers(t, 40), f"not saturated at 40: {t}"
        print(f"V PASS: {t} maxSat={ms}")
        for n in range(34, 41):
            assert covers(t, n), f"must cover {n}"
        print(f"V PASS: covers n=34..40 (s(34)..s(40) <= 10)")

    # pigeonhole re-derivation printed for the record
    for n in (40, 46, 47, 64, 65):
        m = 2 * n + 1
        print(f"pigeonhole n={n}: m={m}, k=9 possible={m - 9 <= 84}, "
              f"k=10 possible={m - 10 <= 120}")
    assert 2 * 46 + 1 - 9 <= 84      # k=9 possible at n=46
    assert 2 * 47 + 1 - 9 > 84        # k=9 impossible at n>=47
    assert 2 * 64 + 1 - 10 <= 120     # k=10 possible at n=64
    assert 2 * 65 + 1 - 10 > 120      # k=10 impossible at n>=65

    print("ALL CHECKS PASS")
    sys.exit(0)

if __name__ == "__main__":
    main()
