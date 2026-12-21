#!/usr/bin/env python3
"""sumpack_construct_verify.py — INDEPENDENT Python re-implementation of the
construction moves (L1-L4 + R3 embedding) and full verification of every cell
1 <= b <= m <= M_MAX. Shares NO code with sumpack_construct.js: the moves are
re-derived from the lemma statements, witnesses re-built, and re-verified.
Usage: python3 sumpack_construct_verify.py bases.json M_MAX
Exit 0 + summary JSON iff all cells verified."""
import json, sys

bases = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
M_MAX = int(sys.argv[2])

def budget(b, m):
    if m <= b + 1: return 2*b + 2*m - 3
    if m <= 3*b + 1: return m + 3*b - 2
    return 6*b

def verify(b, m, rows):
    slots = 2*m - 3
    if len(rows) > 2*b: return "too-many-rows"
    seen = set(); pts = 0
    for r in rows:
        if not (1 <= len(r) <= 3): return "bad-size"
        if len(set(r)) != len(r): return "dup-in-row"
        for z in r:
            if z < 0 or z > m-1: return "z-range"
        pts += len(r)
        for i in range(len(r)):
            for j in range(i+1, len(r)):
                s = r[i] + r[j]
                if s < 1 or s > slots: return "sum-range"
                if s in seen: return "dup-sum"
                seen.add(s)
    if pts != budget(b, m): return f"points({pts}!={budget(b,m)})"
    return "OK"

def sums_of(rows):
    s = set()
    for r in rows:
        for i in range(len(r)):
            for j in range(i+1, len(r)):
                s.add(r[i]+r[j])
    return s

def skips(m, rows):
    slots = 2*m - 3
    s = sums_of(rows)
    return [v for v in range(1, slots+1) if v not in s]

def pair_for(s, m):
    if s <= m-1: return [0, s]
    return [s-(m-1), m-1]

cache = {}
def construct(b, m):
    key = (b, m)
    if key in cache: return cache[key]
    if m <= b + 1:
        rows = [[0, s] for s in range(1, m)] + [[a, m-1] for a in range(1, m-1)]
        rows += [[0]] * (2*b - (2*m - 3))
        res = (rows, "R1")
    elif m >= 3*b + 2:
        res = ([list(r) for r in bases[b]], "R3")
    elif m == 3*b - 1:
        src = bases[b-1]
        w = skips(3*(b-1)+2, src)[0]
        res = ([list(r) for r in src] + [pair_for(w, m), [0]], "A")
    elif m == 3*b:
        src = bases[b-1]
        unc = skips(3*(b-1)+2, src) + [2*m-4, 2*m-3]
        res = ([list(r) for r in src] + [pair_for(unc[0], m), pair_for(unc[1], m)], "B")
    elif m == 3*b + 1:
        src = bases[b-1]
        res = ([list(r) for r in src] + [[3*b-3, 3*b-1, 3*b], [3*b-2, 3*b]], "B")
    else:
        srows, sprof = construct(b-1, m)
        if sprof in ("A", "R1"):
            idx = next(i for i, r in enumerate(srows) if len(r) == 3)
            t = srows[idx]
            s1, s2, s3 = t[0]+t[1], t[0]+t[2], t[1]+t[2]
            rows = srows[:idx] + [pair_for(s1, m), pair_for(s2, m), pair_for(s3, m)] + srows[idx+1:]
            res = (rows, "A")
        else:
            w = skips(m, srows)[0]
            res = (srows + [pair_for(w, m), [0]], "A")
    cache[key] = res
    return res

ok = fail = 0
fails = []
for m in range(2, M_MAX + 1):
    for b in range(1, m + 1):
        rows, prof = construct(b, m)
        chk = verify(b, m, rows)
        if chk == "OK": ok += 1
        else:
            fail += 1
            fails.append((b, m, chk, prof))
# also verify the bases themselves in their own cells
base_ok = base_fail = 0
for bb, rows in bases.items():
    if bb == 0: continue
    chk = verify(bb, 3*bb + 2, rows)
    if chk == "OK": base_ok += 1
    else: base_fail += 1; fails.append((bb, 3*bb+2, "BASE:" + chk, "R3"))
print(json.dumps({"M_MAX": M_MAX, "cells": ok + fail, "ok": ok, "fail": fail,
                 "bases_ok": base_ok, "bases_fail": base_fail, "failures": fails[:20]}))
sys.exit(0 if fail == 0 and base_fail == 0 else 1)
