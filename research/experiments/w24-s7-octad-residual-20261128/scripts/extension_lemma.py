#!/usr/bin/env python3
"""extension_lemma.py — the 13-cap extension lemma for the W_24 s=7 game
(K1377/K1350 thread, 2026-11-29).

Lemma: for any (octad O, omitted point x) and any plane-free S in the
16-point complement with |S| = e <= 4, the number of octads O'' with
x in O'', |O'' & O| = 2 and S ⊆ O'' equals

    lambda_{e+1}({x} ∪ S)  -  #{AG(4,2) planes P ⊇ S}

where lambda_t = number of octads through a t-subset = C(24-t, 5-t)/C(8-t, 5-t)
(the S(5,8,24) Steiner numbers: lambda_2 = 77, lambda_3 = 21, lambda_4 = 5,
lambda_5 = 1) and the plane counts through an e-subset are 35, 7, 1, 0
(Gaussian counts of the AG(4,2) residual: [4 choose 2]_2 = 35 planes through
a point, 7 through a pair, 1 through a triple, 0 for a plane-free quadruple).
Expected values 42, 14, 4, 1 - matching the published 13-cap parent profiles
of the non-dodecad 8/9/10/11-caps (14/4/1 for e = 2/3/4).

This script enumerates all plane-free S for three x values of one octad and
checks the formula and uniformity. Construction (proven in the log):
D = O delta O'' is a dodecad (Golay code linearity, weight 12), and
D ∪ {m} (m = the other point of O'' ∩ O) is a safe 13-point position
(dodecad-octad crossings are <= 6), i.e. a maximal 13-cap, containing
(O∖{x}) ∪ S.
Usage: python3 extension_lemma.py <board_w24.txt>
"""
import itertools, sys
from collections import Counter

def main():
    octs = []
    with open(sys.argv[1]) as f:
        f.readline()
        for line in f:
            t = line.split()
            if len(t) == 9 and t[0] == '8':
                octs.append(frozenset(int(v) for v in t[1:]))
    assert len(octs) == 759
    O = octs[0]
    outside = [p for p in range(24) if p not in O]
    outside_set = set(outside)
    lam = {1: 77, 2: 21, 3: 5, 4: 1}          # octads through {x}∪S, e=1..4
    planes_through = {1: 35, 2: 7, 3: 1, 4: 0}  # AG(4,2) planes ⊇ S
    expect = {e: lam[e] - planes_through[e] for e in (1, 2, 3, 4)}
    print("expected #O'' by formula:", expect)
    ok_all = True
    for x in (sorted(O)[0], sorted(O)[3], sorted(O)[-1]):
        planes = set()
        for o in octs:
            if o != O and len(o & O) == 4 and x not in o:
                planes.add(frozenset(o & outside_set))
        assert len(planes) == 140
        O2x = [o for o in octs if x in o and len(o & O) == 2]
        for e in (1, 2, 3, 4):
            hist = Counter()
            for S in itertools.combinations(outside, e):
                S = frozenset(S)
                if any(P <= S for P in planes):
                    continue
                hist[sum(1 for o in O2x if S <= o)] += 1
            uniform = list(hist) == [expect[e]] and hist[expect[e]] == len(list(itertools.combinations(outside, e))) - sum(1 for S in itertools.combinations(outside, e) if any(P <= frozenset(S) for P in planes))
            ok = len(hist) == 1 and next(iter(hist)) == expect[e]
            ok_all &= ok
            n_pf = sum(hist.values())
            print("x=%d e=%d: hist=%s plane-free=%d formula=%d OK=%s" % (x, e, dict(hist), n_pf, expect[e], ok))
    print("LEMMA VERIFIED" if ok_all else "MISMATCH FOUND")

if __name__ == "__main__":
    main()
