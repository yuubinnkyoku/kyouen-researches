#!/usr/bin/env python3
"""Check the 25 published b2brute witnesses against my independent condition
checker, plus positive controls."""
import sys
sys.path.insert(0, "/home/user/knowledge/kyouen-research/_b2-xcheck-0434z/scripts")
from b2xcheck import pass_check, n0
import itertools

# published witnesses from b2brute_k5_101.out: (k, S, w, j)
PUB = [
    (5, 0, -22, 106), (17, 1, -1949, 281901), (21, 1, -3839, 1232341),
    (25, 0, -6698, 4201066), (33, 0, -16132, 29821080), (37, 3, -21217, 66860669),
    (41, 4, -28758, 138108708), (49, 0, -54536, 486732974),
    (57, 2, -83832, 1415131924), (61, 2, -104470, 2283505178),
    (65, 1, -129071, 3573866673), (69, 1, -154413, 5444694641),
    (73, 12, -152042, 8097501456), (81, 1, -253005, 16850478957),
    (85, 23, -215073, 23655974843), (89, 0, -338958, 32706844746),
    (93, 0, -389448, 44569252330), (101, 4, -478142, 79655609378),
]
bad = 0
for (k, S, w, j) in PUB:
    ok, errs = pass_check(k, S, w, j)
    tag = "PASS" if ok else "FAIL " + ";".join(errs)
    if not ok: bad += 1
    print(f"pubwitness k={k} (S,w,j)=({S},{w},{j}) -> {tag}")
print(f"published witnesses: {len(PUB)} checked, failures={bad}")

# positive control: actual saturated set on board(6), k=5 b2 board
ok, errs = pass_check(5, 1, 13, 69)   # T={-6,-2,2,3,4}: S=1, u=(9,-4)->w=13, j=Q=69
print(f"positive control (5, S=1, w=13, j=69): {'PASS' if ok else 'FAIL '+str(errs)}")

# independent brute: ALL saturated safe 5-sets on board(6)
def brute_saturated(k, n):
    found = []
    board = list(range(-n, n+1))
    for T in itertools.combinations(board, k):
        Ts = set(T)
        if any(sum(q) == 0 for q in itertools.combinations(T, 4)):
            continue
        sat = all(
            any(sum(tr) == -p for tr in itertools.combinations(T, 3))
            for p in board if p not in Ts
        )
        if sat: found.append(T)
    return found

r = brute_saturated(5, 6)
print(f"board(6) saturated safe 5-sets: {len(r)}")
for T in r: print("   ", T)
has1 = any(set(T) == {-6,-2,2,3,4} for T in r)
has2 = any(set(T) == {-4,-3,-2,2,6} for T in r)
print(f"published set {{-6,-2,2,3,4}} present: {has1}; mirror {{-4,-3,-2,2,6}} present: {has2}")
# also confirm budget of board(6) for k=5 is exactly 2
from math import comb
print("budget b =", comb(5,3) - (2*6+1-5))
