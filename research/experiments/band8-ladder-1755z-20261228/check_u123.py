#!/usr/bin/env python3
"""check_u123.py - U1-U3 sibling-separation lemmas via complete pi8-profile enumeration.

pi8(X) = (min(r1,5), min(c2,6), min(c3,4), min(c4,4), min(c5,3), min(c6,2), eps7),
eps7 = [exists part >= 7]. Space 6*7*5*5*4*3*2 = 25,200 (empty composition skipped).

For every realizable profile (representative X = (1^a,2^b,3^c,4^d,5^e,6^f,7^g)):
  U1: not (0 in T7 and 1 in T7)         [T7 = set of t7 over A children]
  U2: (0 in T7 and r1 >= 1) => b != 1   [b = t6(X\\1)]
  U3: (1 in T7 and r1 >= 1) => b != 0
  EX: not (c0 and c1)                   [c0/c1 exclusivity]
  XQ: census of (T7, b, r1>0) feature rows (which are realizable).
"""
import sys
sys.path.insert(0, '.')
from law_b6 import b6type, achildren
from law_b8 import b7type


def check():
    real = 0
    bad = {"U1": 0, "U2": 0, "U3": 0, "EX": 0}
    rows = {}
    examples = []
    for a in range(6):
        for b2 in range(7):
            for c in range(5):
                for d in range(5):
                    for e in range(4):
                        for f in range(3):
                            for g in (0, 1):
                                parts = [1]*a + [2]*b2 + [3]*c + [4]*d + [5]*e + [6]*f + ([7] if g else [])
                                if not parts:
                                    continue
                                X = tuple(sorted(parts, reverse=True))
                                real += 1
                                r1 = a
                                T7 = set(b7type(Y) for Y in achildren(X))
                                if r1 >= 1:
                                    lst = list(X); lst.remove(1)
                                    bt = b6type(tuple(lst))
                                else:
                                    bt = -1
                                rows[(tuple(sorted(T7)), bt, r1 >= 1)] = rows.get((tuple(sorted(T7)), bt, r1 >= 1), 0) + 1
                                if 0 in T7 and 1 in T7:
                                    bad["U1"] += 1; examples.append(("U1", X))
                                if 0 in T7 and r1 >= 1 and bt == 1:
                                    bad["U2"] += 1; examples.append(("U2", X))
                                if 1 in T7 and r1 >= 1 and bt == 0:
                                    bad["U3"] += 1; examples.append(("U3", X))
                                a0 = 0 in T7; a1 = 1 in T7; a2 = 2 in T7
                                c0 = (not a0) and (not a2) and (r1 == 0 or bt == 1)
                                c1 = (not a1) and (a0 or (r1 >= 1 and bt == 0)) and (r1 == 0 or bt != 1)
                                if c0 and c1:
                                    bad["EX"] += 1; examples.append(("EX", X))
    print(f"realizable profiles: {real}/25199 (empty skipped)")
    print(f"violations: {bad}")
    for ex in examples[:10]:
        print("  ", ex)
    print(f"realizable (T7, b, r1>0) rows: {len(rows)}")
    for k in sorted(rows):
        print("  ", k, rows[k])
    return all(v == 0 for v in bad.values())


if __name__ == "__main__":
    sys.exit(0 if check() else 1)
