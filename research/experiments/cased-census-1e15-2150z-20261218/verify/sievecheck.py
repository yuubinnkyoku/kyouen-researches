#!/usr/bin/env python3
"""End-to-end completeness spot-check of the 1e15 census on sampled columns.

For each sampled odd w (famB) / odd k (famA), recompute the column's class set
from scratch by independent means:
  - factor w^2+4 (resp. 4k^2+1) by strip+Miller-Rabin+Pollard-rho,
  - squarefree split (s, b) with s squarefree,
  - replicate the scan's bound: famB ymax = floor(MBOUND*b/(w^2+4)),
    famA emax = floor(MBOUND/(s*a)),
  - enumerate Pell solutions with the independent Python CF / closed forms,
  - form classes (m = s*a*b <= MBOUND, fam side condition),
and compare the resulting (k, m) class set exactly with the census records
at that column. Sampled columns not present in the census must yield the
empty set. This tests sieve marks, sfFromMarks, pell bounds and class
formation in one shot, per column.

Samples: all columns that produced census classes (complete re-derivation)
plus 300+300 seeded-random columns that produced none (false-negative check).
"""
import json, random, sys
from math import isqrt

sys.argv = ["x"]
exec(open("/home/user/work/cased-1e15/verify/verify15.py").read().split("def check_structural")[0])
exec(open("/home/user/work/cased-1e15/verify/pellcheck.py").read().split("def main()")[0])

MBOUND = 10**15
WMAX = 44721359
KMAX = 11180339

def sf_split(n):
    """(s, b) with n = s*b^2, s squarefree, by independent factorization."""
    f = factorize(n)
    s, b = 1, 1
    for p, e in f.items():
        s *= p ** (e & 1)
        b *= p ** (e >> 1)
    return s, b

def famB_classes_at(w):
    n2 = w * w + 4
    s, b = sf_split(n2)
    if s == 1:
        return []
    ymax = (MBOUND * b) // n2
    if ymax < 1:
        return []
    out = []
    for x, y in py_pellM1(s, ymax):
        assert x * x - s * y * y == -1
        k = x // 2
        m = s * b * y
        if m <= MBOUND and 4 * k > w:
            out.append((k, m))
    return out

def famA_classes_at(k):
    N = 4 * k * k + 1
    s, a = sf_split(N)
    if s == 1 or s % 8 != 5:
        return []
    emax = MBOUND // (s * a)
    if emax < 1:
        return []
    out = []
    for w, e in py_pellM4(s, emax):
        assert w * w - s * e * e == -4
        m = s * a * e
        if m <= MBOUND and w > 4 * k:
            out.append((w, m))
    return out

def main():
    B = [json.loads(l) for l in open("/home/user/work/cased-1e15/outputs/famB-1e15.jsonl") if l.strip()]
    A = [json.loads(l) for l in open("/home/user/work/cased-1e15/outputs/famA-1e15.jsonl") if l.strip()]
    BbyW, AbyK = {}, {}
    for r in B:
        BbyW.setdefault(r["w"], set()).add((r["k"], r["m"]))
    for r in A:
        AbyK.setdefault(r["k"], set()).add((r["w"], r["m"]))

    rng = random.Random(20261218)
    wcols = sorted(set(BbyW) | {rng.randrange(1, WMAX + 1, 2) for _ in range(300)})
    kcols = sorted(set(AbyK) | {rng.randrange(1, KMAX + 1, 2) for _ in range(300)})
    print(f"famB: {len(BbyW)} census columns + randoms = {len(wcols)} w-columns to re-derive")
    print(f"famA: {len(AbyK)} census columns + randoms = {len(kcols)} k-columns to re-derive")

    fails = 0
    for i, w in enumerate(wcols):
        mine = set(famB_classes_at(w))
        theirs = BbyW.get(w, set())
        if mine != theirs:
            print(f"FAIL famB w={w}: mine={sorted(mine)[:4]} census={sorted(theirs)[:4]}")
            fails += 1
        if (i + 1) % 500 == 0:
            print(f"  ... famB {i + 1}/{len(wcols)} fails={fails}", flush=True)
    for i, k in enumerate(kcols):
        mine = set(famA_classes_at(k))
        theirs = AbyK.get(k, set())
        if mine != theirs:
            print(f"FAIL famA k={k}: mine={sorted(mine)[:4]} census={sorted(theirs)[:4]}")
            fails += 1
        if (i + 1) % 100 == 0:
            print(f"  ... famA {i + 1}/{len(kcols)} fails={fails}", flush=True)
    nc = sum(len(v) for v in BbyW.values()) + sum(len(v) for v in AbyK.values())
    print(f"SIEVE CHECK: columns re-derived={len(wcols) + len(kcols)}, census classes covered={nc}, fails={fails}")
    sys.exit(1 if fails else 0)

main()
