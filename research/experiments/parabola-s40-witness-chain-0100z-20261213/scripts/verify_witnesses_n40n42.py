#!/usr/bin/env python3
# verify_witnesses_n40n42.py — independent verification (pure Python, no
# shared code with the Node search engine) of the 0100z witnesses:
#   W40 t=[-24,-15,-12,-4,-1,0,1,6,32,34]   (3-swap from s1b)  s(40) <= 10
#   W41 t=[-24,-12,-11,-6,-3,-1,0,1,32,40]  (4-swap from W40)  s(41) <= 10
#   W42 t=[-27,-20,-12,-6,-3,-1,0,1,37,41]  (4-swap from W41)  s(42) <= 10
# [V1] safety, [V2] saturation at n, [V3] maxSat re-derived.
# Controls C1 (published t39 covers 39 not 40), C2 (unsafe set), C3 (random
# safe set not saturated), C4 (W41 fits in board 40 -> saturated at 40 by the
# fitting lemma). Exit 0 iff all pass.
import json, random, sys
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
    with open("witnesses_n40n42.json") as f:
        data = json.load(f)
    t39 = data["control_maxSat39"]
    assert safe(t39) and covers(t39, 39) and not covers(t39, 40)
    print("C1 PASS: published t39 safe, covers 39, not 40")
    bad = [-26, -17, -8, -6, -4, 0, 1, 6, 30, 32]
    assert not safe(bad)
    print("C2 PASS: unsafe set rejected")
    rng = random.Random(4100)  # 0100z
    for _ in range(200):
        r = sorted(rng.sample(range(-41, 42), 10))
        if safe(r) and not covers(r, 41):
            print("C3 PASS: random safe set not saturated at 41:", r)
            break
    else:
        print("C3 FAIL"); sys.exit(1)
    for w in data["witnesses"]:
        t = w["t"]
        assert len(t) == 10 and len(set(t)) == 10, "not a 10-set"
        assert safe(t), f"UNSAFE: {t}"
        ms = maxSat(t)
        assert ms == w["maxSat"], f"maxSat mismatch {ms} != {w['maxSat']}: {t}"
        print(f"V PASS: {t} maxSat={ms}")  
    w41 = data["witnesses"][1]["t"]
    w42 = data["witnesses"][2]["t"]
    # C4: W41 fits in board 40 (maxAbs=40) -> must be saturated on 40 too
    assert max(abs(x) for x in w41) == 40
    assert covers(w41, 40), "C4: W41 must be saturated on 40 (fitting lemma)"
    print("C4 PASS: W41 fits board 40 and is saturated there (fitting lemma instance)")
    # C5: W42 fits in board 41 (maxAbs=41) -> must be saturated on 41 too
    assert max(abs(x) for x in w42) == 41
    assert covers(w42, 41), "C5: W42 must be saturated on 41 (fitting lemma)"
    print("C5 PASS: W42 fits board 41 and is saturated there (fitting lemma instance)")
    # coverage claims
    for w in data["witnesses"]:
        for n in range(34, w["maxSat"] + 1):
            assert covers(w["t"], n), f"must cover {n}"
    print("V PASS: W40 covers n=34..40, W41 covers 34..41, W42 covers 34..42 -> s(34)..s(42) <= 10")
    print("ALL CHECKS PASS")
    sys.exit(0)

if __name__ == "__main__":
    main()
