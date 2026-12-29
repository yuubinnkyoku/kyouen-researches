#!/usr/bin/env python3
"""famdisc.py - multi-part rest phenomenology: d-sequences for (n, rest, 1^j).
Bounded: s<=36, cmax=20, row memo cleared per family (memory)."""
import sys
sys.path.insert(0, "/home/user/work/row3")
from rowengine import row

def allsig(c, X, ywin):
    sig = sum(X) & 1
    return all(row(c, X, y) == sig for y in range(ywin + 1))

def d_of(X, cmax=20):
    s = sum(X); ywin = 2*s+1; d = 0
    for c in range(1, cmax+1):
        if allsig(c, X, ywin): d += 1
        else: return d, True
    return d, False

def analyze(name, rest):
    try:
        sigma = sum(rest) + len(rest)
        print(f"--- {name} rest={rest} sigma={sigma} ---", flush=True)
        for n in range(max(6, sigma+2), sigma+13):
            seq = []
            for j in range(0, 14):
                X = tuple(sorted([n]+list(rest)+[1]*j, reverse=True))
                if sum(X) > 36: seq.append("."); continue
                d, exact = d_of(X)
                seq.append(d if exact else f"{d}*")
            print(f"n={n:2d} d: {' '.join(map(str,seq))}", flush=True)
    finally:
        row.cache_clear()

for name, rest in [
    ("m=5", (5,)), ("m=6", (6,)), ("m=7", (7,)),
    ("(3,3)", (3,3)), ("(2,3)", (2,3)), ("(4,2)", (4,2)),
    ("(4,4)", (4,4)), ("(2,2,2,2)", (2,2,2,2)), ("(3,2,2)", (3,2,2)),
    ("(5,5)", (5,5)), ("(2,2,3,3)", (2,2,3,3)),
]:
    analyze(name, rest)
