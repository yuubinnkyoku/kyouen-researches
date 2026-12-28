#!/usr/bin/env python3
"""check_s1234.py - S1-S4 sibling-separation lemmas via complete 2880-profile enumeration.

X-profile pi = (min(r1,4), min(c2,5), min(c3,3), min(c4,3), min(c5,2), eps6).
For every realizable pi (representative X = (1^a,2^b,3^c,4^d,5^e,6^f)):
  S1: not (0 in T and 1 in T)          [T = set of t6 over A children]
  S2: (0 in T and r1>=1)  => not bV1
  S3: (T=={1} and r1>=1)  => bV1
  S4: (1 in T and 2 in T)  => not bV0
  EX: exactly one of c0/c1/c2 holds.
"""
import sys
sys.path.insert(0, '.')
from law_b6 import b6type, achildren
from law_b7 import b5kind

def check():
    real = 0; badS = {"S1": 0, "S2": 0, "S3": 0, "S4": 0, "EX": 0}
    examples = []
    for a in range(5):
        for b in range(6):
            for c in range(4):
                for d in range(4):
                    for e in range(3):
                        for f in (0, 1):
                            parts = [1]*a + [2]*b + [3]*c + [4]*d + [5]*e + ([6] if f else [])
                            if not parts:
                                continue
                            X = tuple(sorted(parts, reverse=True))
                            real += 1
                            r1 = a
                            T = set(b6type(Y) for Y in achildren(X))
                            if r1 >= 1:
                                lst = list(X); lst.remove(1)
                                bk = b5kind(tuple(lst))
                                bV1 = bk == "V1"; bV0 = bk == "V0"
                            else:
                                bV1 = False; bV0 = False
                            if 0 in T and 1 in T:
                                badS["S1"] += 1; examples.append(("S1", X))
                            if 0 in T and r1 >= 1 and bV1:
                                badS["S2"] += 1; examples.append(("S2", X))
                            if T == {1} and r1 >= 1 and not bV1:
                                badS["S3"] += 1; examples.append(("S3", X))
                            if 1 in T and 2 in T and bV0:
                                badS["S4"] += 1; examples.append(("S4", X))
                            c0 = T <= {1} and (r1 == 0 or bV1)
                            c1 = (1 not in T) and (r1 == 0 or not bV1)
                            c2 = (2 in T) and (0 not in T) and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1))
                            if c0 + c1 + c2 != 1:
                                badS["EX"] += 1; examples.append(("EX", X, sorted(T), bV1, bV0, r1))
    print(f"realizable profiles: {real}/2879 (empty skipped)")
    print(f"violations: {badS}")
    for ex in examples[:10]: print(" ", ex)
    return all(v == 0 for v in badS.values())

if __name__ == "__main__":
    sys.exit(0 if check() else 1)
