#!/usr/bin/env python3
"""prove_cm3.py - induction-step checker for the c=j-3 line classification.

For every parent cell (b,m,j,z) in a covering grid, compute the children
positions (A/D token decrements, B one-removal, C z-move), evaluate each
child's value via the CLAIM ORACLE (classifier + the two boundary slice
laws), take mex, and compare with the parent's claimed value.

If this passes on a grid covering all structural case types, the lex
induction on (m+b, j, z) closes and the classification is proved.

Oracle pieces:
  - family (m,b,1^j) in-domain (m>=max(b,2), len>=2, not all-ones):
      the c=j-3 classifier (same as check_cm3.claim).
  - all-ones X=(1^k) arising ONLY as A-child of (m=2,b=1):
      slice R=2k+z-5 (line c=k-5): V = k%2 for k>=3; k=2: V=2 at z=2
      else 0.  (Proved: self-closed slice induction, see NOTES.)
  - single X=(m,) arising ONLY as B-child of (m,1,j=0):
      slice R=m+z-4 (line c=-4): V = m%2 for m>=5; m=4: 2 at z in {1,3}
      else 0; m=3: 2 at z in {2,4}, 1 for z>=5, else 0; m=2: 2 at z=3
      else 0 (z>=2).  (Proved: self-closed slice induction, see NOTES.)
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H  # only used in the cross-check mode

def claim(m, b, j, z):
    sg = (m + b + j) % 2
    zraw = (b + 4 - 2*j) - abs(m - 4)
    eps = 1 if (j <= 1 and m >= 4) else 0
    zstar = zraw - 2*eps
    if j >= 2:
        alive = zstar >= 0
    elif j == 1:
        alive = zstar >= 1
    else:
        alive = zstar >= 2
    if not alive:
        return sg
    echo = (j <= 1) and (zstar <= 3 - j) and (zstar - 2 >= 0)
    flip = (j == 1) and (zstar == 1)
    if z == zstar:
        return 2
    if echo and z == zstar - 2:
        return 2
    if z > zstar:
        return sg
    if flip and z == 0:
        return sg
    if j == 0 and zstar == 2 and z == 1:
        return sg
    return 1 ^ sg

def allones_slice(k, z):
    # slice R = 2k+z-5 (only arising from (2,1,j) A-child, k=j+2)
    if k >= 3:
        return k % 2
    # k == 2
    return 2 if z == 2 else 0

def single_slice(m, z):
    # slice R = m+z-4 (only arising from (m,1,0) B-child)
    if m >= 5:
        return m % 2
    if m == 4:
        return 2 if z in (1, 3) else 0
    if m == 3:
        if z in (2, 4):
            return 2
        return 1 if z >= 5 else 0
    # m == 2
    return 2 if z == 3 else 0

def oracle(X, z):
    """X: sorted-desc tuple, z: pile. Return claimed value."""
    if len(X) == 0:
        return 0
    if max(X) == 1:
        # all-ones: only valid on the slice R=2k+z-5; caller guarantees
        return allones_slice(len(X), z)
    if len(X) == 1:
        return single_slice(X[0], z)
    m = X[0]; b = X[1]; j = len(X) - 2
    # tokens between b and 1? family requires X[1] >= 1 and rest all 1s
    assert all(t == 1 for t in X[2:]), f"non-family child {X}"
    return claim(m, b, j, z)

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def step(b, m, j, z, verbose=False):
    """Check mex of children's oracle values == claim, for parent (b,m,j,z)."""
    R = m + b + 2*j + z - 3
    if R < 0:
        return None  # not a cell
    if R == 0:
        # engine base case: H(0, X, z) = 0.  Only (2,1,0,0) has R=0.
        want = claim(m, b, j, z)
        return (want, 0, set()) if want == 0 else (want, None, set())
    X = tuple(sorted((m, b) + (1,)*j, reverse=True))
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(oracle(Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(oracle(Y, z + 1))
    if z >= 1:
        opts.add(1 ^ oracle(X, z - 1))
    want = claim(m, b, j, z)
    got = mex(opts)
    return want, got, opts

def main():
    bmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    jmax = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    zmax = int(sys.argv[4]) if len(sys.argv) > 4 else 14
    BAD = 0
    TOTAL = 0
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                for z in range(0, zmax + 1):
                    r = step(b, m, j, z)
                    if r is None:
                        continue
                    want, got, opts = r
                    TOTAL += 1
                    if want != got:
                        BAD += 1
                        if BAD <= 40:
                            print(f"STEP-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got} opts={sorted(opts)}")
        print(f"b={b} done, steps={TOTAL} BAD={BAD}")
    print(f"TOTAL steps={TOTAL} BAD={BAD}")
    print("ALL PASS" if BAD == 0 else "FAILED")

if __name__ == "__main__":
    main()
