#!/usr/bin/env python3
"""Independent cross-check for the DIAGONAL-PROOF kit (xcheck5).
Reimplements the residual engine H(R;X;z) from scratch in Python and re-runs:
  X1: MASTER direct, complete s=2..10, all multisets (len<=8), rows 0..s+3.
  X2: W extended, multi families, rows rho=0..s-1.
  X3: MASTER induction STEP rewrite (options from the IH only; holes must be 0
      and mex must equal the claim), s<=9.
  X4: W induction STEP rewrite, s<=9.
  X5: sharpness: at row s+1 violations occur only at the diagonal position s+1.
Deterministic; exit 0 iff all pass.
"""
import sys
sys.setrecursionlimit(100000)

memo = {}

def norm(X):
    return tuple(sorted(X, reverse=True))

def mex(s):
    g = 0
    while g in s:
        g += 1
    return g

def H(R, X, z):
    if R == 0:
        return 0
    if len(X) == 0:
        return 0
    X = norm(X)
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
    opts = set()
    for i, x in enumerate(X):
        if x >= 2:
            opts.add(H(R - 1, X[:i] + (x - 1,) + X[i + 1:], z))
        else:
            opts.add(H(R - 1, X[:i] + X[i + 1:], z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    v = mex(opts)
    memo[key] = v
    return v

def all_parts(s, max_len):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        if len(cur) >= max_len:
            return
        for x in range(min(mx, rem), 0, -1):
            rec(rem - x, x, cur + [x])
    rec(s, s, [])
    return out

def sm(X):
    return sum(X)

def ih_master(pi, X, rho):
    if pi == 0:
        return 0
    if pi <= min(rho, sm(X)):
        return 2 * (pi % 2)
    return None

def main():
    ok = True

    # X1: MASTER direct
    pts = bad = 0
    for s in range(2, 11):
        for X in all_parts(s, 8):
            for rho in range(0, s + 4):
                for pi in range(0, min(rho, s) + 1):
                    pts += 1
                    if H(pi, X, rho) != 2 * (pi % 2):
                        bad += 1
    print(f"X1 MASTER pts={pts} bad={bad}")
    if bad:
        ok = False

    # X2: W extended
    wp = wbad = 0
    for s in range(2, 11):
        for X in all_parts(s, 8):
            if len(X) < 2:
                continue
            for rho in range(0, s):
                wp += 1
                if H(rho + 1, X, rho) != 1:
                    wbad += 1
    print(f"X2 W-extended pts={wp} bad={wbad}")
    if wbad:
        ok = False

    # X3: MASTER step rewrite
    steps = holes = mism = 0
    for s in range(2, 10):
        for X in all_parts(s, 8):
            for rho in range(0, s + 4):
                for pi in range(1, min(rho, s) + 1):
                    steps += 1
                    opts = set()
                    hole = False
                    for i, x in enumerate(X):
                        if x >= 2:
                            child = norm(X[:i] + (x - 1,) + X[i + 1:])
                            v = ih_master(pi - 1, child, rho)
                            if v is None:
                                hole = True
                            else:
                                opts.add(v)
                        elif x == 1:
                            child = norm(X[:i] + X[i + 1:])
                            v = ih_master(pi - 1, child, rho + 1)
                            if v is None:
                                hole = True
                            else:
                                opts.add(v)
                    if rho >= 1:
                        v = ih_master(pi - 1, X, rho - 1)
                        if v is None:
                            hole = True
                        else:
                            opts.add(1 ^ v)
                    if hole:
                        holes += 1
                    elif mex(opts) != 2 * (pi % 2):
                        mism += 1
    print(f"X3 MASTER-step steps={steps} holes={holes} mism={mism}")
    if holes or mism:
        ok = False

    # X4: W step rewrite
    wsteps = wholes = wmism = 0
    for s in range(2, 10):
        for X in all_parts(s, 8):
            if len(X) < 2:
                continue
            for rho in range(0, s):
                wsteps += 1
                opts = set()
                hole = False
                for i, x in enumerate(X):
                    if x >= 2:
                        child = norm(X[:i] + (x - 1,) + X[i + 1:])
                        v = ih_master(rho, child, rho)
                        if v is None:
                            hole = True
                        else:
                            opts.add(v)
                    elif x == 1:
                        child = norm(X[:i] + X[i + 1:])
                        v = ih_master(rho, child, rho + 1)
                        if v is None:
                            hole = True
                        else:
                            opts.add(v)
                if rho >= 1:
                    opts.add(1 ^ 1)
                if hole:
                    wholes += 1
                elif mex(opts) != 1:
                    wmism += 1
    print(f"X4 W-step steps={wsteps} holes={wholes} mism={wmism}")
    if wholes or wmism:
        ok = False

    # X5: sharpness at row s+1
    below = 0
    for s in range(2, 10):
        for X in all_parts(s, 7):
            for pi in range(0, s + 1):
                if H(pi, X, s + 1) != 2 * (pi % 2):
                    below += 1
    print(f"X5 sharpness below-diagonal violations at row s+1: {below}")
    if below:
        ok = False

    print("XCHECK " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
