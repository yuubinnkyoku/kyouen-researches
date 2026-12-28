#!/usr/bin/env python3
"""Independent cross-check for the OFF0-D10 LAW (this work).

Separate code path from verify_d10.js:
- H is re-implemented directly from the game definition (raw recursion +
  global dict memo; empty X falls out of the move loop, C still applies).
- The OFF0-D10 claim is the Python port in claims_d10_py.py. Its
  equivalence with the JS claims_d10.js is implied by the batteries:
  both match the engine on every checked point (JS: full census s=1..24
  + OOS s=25..30, 28,628 families; Py: Y1 census + Y2 OOS sample).
Batteries:
  Y1: OFF0-D10 claim vs Python H, s=1..24 (all 7,337 census families).
  Y2: OUT-OF-SAMPLE claim vs Python H, s=25..26 (4,394 families,
      beyond the extraction census s<=24).
  Y3: OFF0-D10 REDUCTION identity (Python H at child coordinates),
      s=1..12: v10 = mex{ H(s-1,Y,s-10) A-children, H(s-1,X\\1,s-9) B,
      1^H(s-1,X,s-11) C (s>=11) }.
  Y4: spot audit: 6 EXC rows at their own s; mod-6 spines [6,3^j],
      [5,4,3^j], [4,4,4,3^j] at s=15,21,27 (census + OOS) and s=24,30
      (zero side); [3,3,3,2^j,1] j=2..10 (census j<=7 + OOS j=8..10).
Deterministic; prints a summary; exit 0 iff all checks pass.
"""
import sys

sys.setrecursionlimit(1000000)

_MEMO = {}


def _g(R, X, z):
    # X: tuple, descending. Moves: A (x>=2 -> x-1), B (1 -> remove, z+1),
    # C (z>=1 -> z-1, xor 1). H(0,.,.)=0.
    if R == 0:
        return 0
    key = (R, X, z)
    hit = _MEMO.get(key)
    if hit is not None:
        return hit
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            opts.add(_g(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            opts.add(_g(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ _g(R - 1, X, z - 1))
    m = 0
    while m in opts:
        m += 1
    _MEMO[key] = m
    return m


def H(R, X, z):
    return _g(R, tuple(sorted(X, reverse=True)), z)


def mex(s):
    m = 0
    while m in s:
        m += 1
    return m


def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    hi = n if cap is None else min(n, cap)
    for x in range(hi, 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p


def a_children(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            out.append(tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True)))
    return out


def remove_one(X):
    i = X.index(1)
    return tuple(X[:i] + X[i + 1:])


sys.path.insert(0, __file__.rsplit('/', 1)[0])
from claims_d10_py import off0d10par


def main():
    bad = 0
    total = 0
    fails = []

    # Y1: claim vs Python H, s=1..24
    c = b1 = 0
    for s in range(1, 25):
        for X in parts(s):
            exp = H(s, X, s - 10)
            got = off0d10par(s, list(X))
            c += 1
            if got != exp:
                b1 += 1
                if len(fails) < 40:
                    fails.append(f"Y1 s={s} X={list(X)} got={got} exp={exp}")
    print(f"Y1 claim-vs-PyH s=1..24: {c} checks, {b1} bad")
    bad += b1
    total += c

    # Y2: OOS s=25..26
    c = b2 = 0
    for s in (25, 26):
        for X in parts(s):
            exp = H(s, X, s - 10)
            got = off0d10par(s, list(X))
            c += 1
            if got != exp:
                b2 += 1
                if len(fails) < 40:
                    fails.append(f"Y2 s={s} X={list(X)} got={got} exp={exp}")
    print(f"Y2 OOS s=25,26: {c} checks, {b2} bad")
    bad += b2
    total += c

    # Y3: reduction identity, s=1..12
    c = b3 = 0
    for s in range(1, 13):
        for X in parts(s):
            X = tuple(sorted(X, reverse=True))
            opts = set()
            for Y in a_children(X):
                opts.add(H(s - 1, Y, s - 10))
            if 1 in X:
                opts.add(H(s - 1, remove_one(X), s - 9))
            if s >= 11:
                opts.add(1 ^ H(s - 1, X, s - 11))
            red = mex(opts)
            v = H(s, X, s - 10)
            c += 1
            if v != red:
                b3 += 1
                if len(fails) < 40:
                    fails.append(f"Y3 s={s} X={list(X)} v={v} red={red}")
    print(f"Y3 reduction s=1..12: {c} checks, {b3} bad")
    bad += b3
    total += c

    # Y4: spot audit
    c = b4 = 0
    spots = [
        # 6 EXC rows (family, expected)
        ((3, 2, 2, 2), 0), ((3, 2, 1, 1, 1, 1), 1), ((5, 3, 1), 2),
        ((4, 3, 1, 1), 0), ((4, 3, 3), 1), ((5, 3, 3), 1),
    ]
    # mod-6 spines: s=15,21,27 -> 2; s=24,30 -> 0 (OOS side s=27,30)
    for j in range(2, 10):
        spots.append(((6,) + (3,) * j, 2 if (6 + 3 * j) % 6 == 3 else 0))
        spots.append(((5, 4) + (3,) * j, 2 if (9 + 3 * j) % 6 == 3 else 0))
        spots.append(((4, 4, 4) + (3,) * j, 2 if (12 + 3 * j) % 6 == 3 else 0))
    # [3,3,3,2^j,1] -> 0, j=2..10 (OOS j=8..10)
    for j in range(2, 11):
        spots.append(((3, 3, 3) + (2,) * j + (1,), 0))
    for fam, exp in spots:
        s = sum(fam)
        got = H(s, fam, s - 10)
        cl = off0d10par(s, list(fam))
        c += 2
        if got != exp:
            b4 += 1
            if len(fails) < 40:
                fails.append(f"Y4 X={list(fam)} eng={got} exp={exp}")
        if cl != exp:
            b4 += 1
            if len(fails) < 40:
                fails.append(f"Y4 X={list(fam)} claim={cl} exp={exp}")
    print(f"Y4 spot audit: {c} checks, {b4} bad")
    bad += b4
    total += c

    print(f"TOTAL: {total} checks, {bad} bad")
    for f in fails[:40]:
        print(f)
    sys.exit(0 if bad == 0 else 1)


if __name__ == '__main__':
    main()
