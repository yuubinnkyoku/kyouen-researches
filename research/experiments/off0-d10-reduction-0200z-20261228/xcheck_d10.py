#!/usr/bin/env python3
"""Independent cross-check for the OFF0-D10 law (this work).

Separate code path from verify_d10.js / check_off0d10.js:
- H is re-implemented directly from the game definition (raw recursion +
  dict memo; empty X falls out of the move loop, C still applies).
- The OFF0-D10 claim is an independent Python port written from the law
  table in report.md (not transcribed from claims_d10.js).
Batteries:
  E1: OFF0-D10 claim vs Python H, s=1..24 (all families, census range).
  E2: OUT-OF-SAMPLE claim vs Python H, s=25..27 (all families).
  E3: OFF0-D10 reduction identity (Python H at child coordinates), s=1..12:
      off0d10 = mex{ H(s-1,Y,s-10), H(s-1,X\\1,s-9) if 1 in X,
                     1^H(s-1,X,s-11) if s>=11 }.
  E4: Python claim port vs JS claims_d10.js (node subprocess), s=1..24,
      all families: the two implementations must agree pointwise.
Deterministic; prints a summary; exit 0 iff all checks pass.
"""
import sys
import json
import subprocess

sys.setrecursionlimit(100000)

MEMO = {}


def H(R, X, z):
    """X: tuple, descending. Moves: A (x>=2 -> x-1), B (1 -> remove, z+1),
    C (z>=1 -> z-1, xor 1). H = mex of child values."""
    if R == 0:
        return 0
    key = (R, X, z)
    v = MEMO.get(key)
    if v is not None:
        return v
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    m = 0
    while m in opts:
        m += 1
    MEMO[key] = m
    return m


def parts(n, mx=None):
    if n == 0:
        yield ()
        return
    if mx is None:
        mx = n
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p


def claim(s, X):
    """Independent port of the OFF0-D10 law from the report.md table."""
    r = X.count(1)
    base = s % 2
    sp = 2 * (s % 2)
    Y = tuple(x for x in X if x != 1)
    if not Y:  # ones
        return base if s <= 10 else sp
    if len(Y) == 1:  # m1
        m = Y[0]
        if r == 0:
            return 0 if m >= 11 else base
        if r == 1:
            return 1 if m >= 9 else base
        if r == 2:
            return 0 if m >= 7 else base
        if r == 3:
            return 1 if m >= 5 else base
        if r == 4:
            if m == 4:
                return 1
            if m == 5:
                return 2
            return 0 if m >= 6 else base
        if m == 2:
            return 0
        if m == 3:
            return 2 if (r % 2 == 0 and r >= 8) else base
        if m == 4:
            return 1
        return sp
    n2 = Y.count(2)
    n3 = Y.count(3)
    mu = Y[-1]
    if all(y == 2 for y in Y):  # p2
        j = len(Y)
        if j == 2:
            return base if r <= 6 else sp
        if j == 3:
            return 0 if r == 0 else 1
        return 1 if r == 1 else sp
    if all(y == 3 for y in Y):  # p3
        j = len(Y)
        if j % 2 == 0:
            if j == 2:
                return 2 if (r % 2 == 1 and r >= 5) else base
            if r == 1:
                return 2
            return 2 if (r % 2 == 1 and r >= 5) else base
        # j odd
        if j == 3 and r == 0:
            return base
        if r == 0:
            return base if j == 3 else 0
        if r == 1:
            return base
        if r == 2:
            return 2
        if r == 3:
            return 1
        if r == 4:
            return 0
        return 2 if r % 2 == 0 else 0
    if mu >= 5:  # mu5
        if r == 0:
            return sp if 5 in Y else 0
        return [None, 1, 0, 1, 0][r] if r <= 4 else sp
    if mu == 4:  # mu4
        n4 = Y.count(4)
        m = len(Y) - n4
        if r == 0:
            if m == 0:
                return 1 if len(Y) == 3 else 0
            if m == 1:
                if Y[0] == 5:
                    return 1
                return 1 if n4 == 1 else sp
            return 1 if n4 == 1 else sp
        if r == 1:
            if len(Y) == 2:
                return 1 if Y[0] <= 5 else sp
            return sp
        if r == 2:
            return 0
        if r == 3:
            return 1
        if r == 4:
            return 0
        return sp
    if mu == 3:
        R = tuple(y for y in Y if y != 3)
        if n3 == 1:  # mu3n1
            if r == 0:
                if len(R) == 1:
                    if R[0] == 4:
                        return 1
                    if R[0] == 5:
                        return 0
                    return 1
                if len(R) == 2:
                    if R[1] == 4:
                        return 1 if R[0] <= 5 else sp
                    return 1
                return sp if 4 in R else 1
            if r == 1:
                return 2 if (len(R) == 1 and R[0] == 5) else 0
            if r == 2:
                return 0 if (len(R) == 1 and R[0] == 4) else sp
            if r == 3:
                return 1
            if r == 4:
                return 0
            return sp
        # mu3R
        j = n3
        tight = R in ((6,), (5, 4), (4, 4, 4))
        if r == 0:
            if j == 2 and R == (4,):
                return 1
            if j == 2 and R == (5,):
                return 1
            return sp if tight else 0
        if r == 1:
            if R == (4,) and j % 2 == 0:
                return 0
            return sp
        if r == 2:
            return sp
        if r == 3:
            return 1
        if r == 4:
            return 0
        return sp
    # mu == 2
    R = tuple(y for y in Y if y != 2)
    if len(R) == 1:  # mu2a
        a = R[0]
        j = n2
        if r == 0:
            if j == 1:
                return base if a <= 7 else 1
            if j == 2:
                if a <= 4:
                    return base
                return 2 if a == 5 else 0
            if j == 3 and a == 3:
                return 0
            return sp
        if r == 1:
            if j == 1:
                return base if a <= 5 else 0
            if j == 2:
                return 0 if a <= 5 else 1
            return 0 if a == 5 else 1
        if r == 2:
            if j == 1:
                if a <= 4:
                    return base
                return 2 if a == 5 else 1
            return 1 if a == 3 else sp
        if r == 3:
            if j == 1:
                if a == 3:
                    return 1
                return base if a <= 5 else sp
            return sp
        if r == 4:
            if j == 1:
                return base if a <= 4 else 0
            return 0
        if j == 1:
            if r % 2 == 1:
                return 1 if a == 3 else sp
            return base if a <= 4 else sp
        return sp
    if len(R) == 2:  # mu2ab
        a, b = R
        j = n2
        if r == 0:
            if j == 1:
                if b == 3:
                    if a == 3:
                        return 0
                    if a <= 5:
                        return 1
                    if a == 6:
                        return 2
                    return 0
                if b == 4:
                    if a <= 5:
                        return 1
                    return 2 if a % 2 == 1 else 0
                return 1
            if j == 2:
                return 0
            return sp
        if r == 1:
            if j == 1:
                return 2 if (b == 3 and a % 2 == 1 and a >= 5) else 0
            return 0 if (a == 4 and b == 3) else 1
        if r == 2:
            return 1 if j == 1 else sp
        if r == 3:
            return sp
        if r == 4:
            return 0
        return sp
    # mu2R3
    if r == 0:
        if n2 == 1:
            c = R[-1]
            if c == 3:
                return 0
            return sp if c == 4 else 1
        if n2 == 2:
            return 0
        return sp
    if r == 1:
        if n2 == 1:
            return sp if R[-1] == 3 else 0
        return 0 if R == (3, 3, 3) else 1
    if r == 2:
        return 1 if n2 == 1 else sp
    if r == 3:
        return sp
    if r == 4:
        return 0
    return sp


def main():
    total = 0
    bad = 0
    fails = []

    # E1: census range vs Python H
    c = b = 0
    for s in range(1, 25):
        for X in parts(s):
            c += 1
            exp = H(s, X, s - 10)
            got = claim(s, X)
            if exp != got:
                b += 1
                if len(fails) < 40:
                    fails.append(f"E1 s={s} X={X} pyH={exp} claim={got}")
    print(f"E1 census s=1..24: {c} checks, {b} bad")
    total += c
    bad += b

    # E2: out-of-sample vs Python H
    c = b = 0
    for s in range(25, 28):
        for X in parts(s):
            c += 1
            exp = H(s, X, s - 10)
            got = claim(s, X)
            if exp != got:
                b += 1
                if len(fails) < 40:
                    fails.append(f"E2 s={s} X={X} pyH={exp} claim={got}")
    print(f"E2 OOS s=25..27: {c} checks, {b} bad")
    total += c
    bad += b

    # E3: reduction identity with Python H at child coordinates
    c = b = 0
    for s in range(1, 13):
        for X in parts(s):
            opts = set()
            seen = set()
            for i, x in enumerate(X):
                if x in seen:
                    continue
                seen.add(x)
                if x >= 2:
                    Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
                    opts.add(H(s - 1, Y, s - 10))
                else:
                    Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
                    opts.add(H(s - 1, Y, s - 9))
            if s >= 11:
                opts.add(1 ^ H(s - 1, X, s - 11))
            m = 0
            while m in opts:
                m += 1
            v = H(s, X, s - 10)
            c += 1
            if v != m:
                b += 1
                if len(fails) < 40:
                    fails.append(f"E3 s={s} X={X} v={v} red={m}")
    print(f"E3 reduction identity s=1..12: {c} checks, {b} bad")
    total += c
    bad += b

    # E4: Python port vs JS claims_d10.js (node subprocess), s=1..24
    import os
    kit = os.path.dirname(os.path.abspath(__file__))
    js = subprocess.run(
        ["node", "-e", """
const { off0d10claim } = require(process.argv[1]);
function parts(n, mx) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, mx || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const rows = [];
for (let s = 1; s <= 24; s++) for (const X of parts(s)) rows.push([s, X, off0d10claim(s, X)]);
console.log(JSON.stringify(rows));
""", os.path.join(kit, "claims_d10.js")],
        capture_output=True, text=True, cwd=kit)
    if js.returncode != 0:
        print("E4 node subprocess FAILED:", js.stderr[-300:])
        sys.exit(1)
    rows = json.loads(js.stdout)
    c = b = 0
    for (s, X, v) in rows:
        c += 1
        if claim(s, tuple(X)) != v:
            b += 1
            if len(fails) < 40:
                fails.append(f"E4 s={s} X={X} js={v} py={claim(s, tuple(X))}")
    print(f"E4 py-vs-js claim equivalence s=1..24: {c} checks, {b} bad")
    total += c
    bad += b

    print(f"TOTAL: {total} checks, {bad} bad")
    for f in fails[:40]:
        print("  FAIL", f)
    if bad:
        print("XCHECK FAIL")
        sys.exit(1)
    print("XCHECK PASS")


if __name__ == '__main__':
    main()
