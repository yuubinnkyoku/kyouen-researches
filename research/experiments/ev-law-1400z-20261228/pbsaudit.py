#!/usr/bin/env python3
"""pbsaudit.py - Parity-Binary Structure (PBS) audit for the residual game H(R,X,z).

Laws checked (out-of-domain cells: position X, column d>=1, height z>=0, R=s(X)+d):
  EV   : R even => not (0 in S and 1 in S)          [the EV theorem, all z]
  VLE  : R even => H(R,X,z) in {0,1}
  VLO  : R odd  => H(R,X,z) <= 2 and S subset of {0,1}
  T2A  : H == 2 => R odd                            [all cells, both domains]
  T1A/T1B/T1C : mex self-exclusion (A-child / B-child / C-entry)
  MEXC : H(s+d,X,z) == mex(oset(X,d,z))             [oset bookkeeping vs engine]
  CF0  : R_w=s+d-1 odd, H(s+d-1,X,z-1)==0 => every A-child Y has
         H(s-1+d-1,Y,z-1)==1 and (1 in X => H(s-1+d-1,X\\{1},z)==1)   [d>=1, z>=1]
  CF1  : R_w odd, H(s+d-1,X,z-1)==1 => same cells == 0
In-domain cells (R<=s): VLE/VLO/T2A over R in 0..s, z in 0..ZMAX.
z=0 row: Z1 (O != {0,1,2}), SUP (2 in O => R even), MEX21 (R odd: O=={0,1} <=> f==2),
  census of O-types by R parity, O2 count (O == {2}).
Tamper (detection capability, expect BAD>0):
  EV-ODD : EV claimed at odd R
  CF0-2  : CF0 with conclusion == 2
  VLE-0  : R even => H == 0
Coverage: witness-eligible cell counts at even R (0 in S / 1 in S / C-entry in {0,1}).
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

def achildren(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen or x < 2:
            continue
        seen.add(x)
        Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
        out.append(Y)
    return out

def bchild(X):
    if 1 in X:
        i = X.index(1)
        return tuple(sorted(X[:i] + X[i+1:], reverse=True))
    return None

def oset(X, d, z):
    """Option set of the cell (d, z) of X (R = s(X)+d)."""
    s = sum(X)
    S = set()
    for Y in achildren(X):
        S.add(H(s - 1 + d, Y, z))
    B = bchild(X)
    if B is not None:
        S.add(H(s - 1 + d, B, z + 1))
    if z >= 1:
        S.add(1 ^ H(s - 1 + d, X, z - 1))
    return S

def mex(S):
    g = 0
    while g in S:
        g += 1
    return g

BAD = {}
CNT = {}

def bad(name):
    BAD[name] = BAD.get(name, 0) + 1

def cnt(name, n=1):
    CNT[name] = CNT.get(name, 0) + n

def otype(S):
    return '{' + ','.join(str(v) for v in sorted(S)) + '}'

LAW_NAMES = ['EV', 'VLE', 'VLO', 'VLO-SUBSET', 'T2A-OD', 'T2A-IDOM', 'VLE-IDOM', 'VLO-IDOM',
             'T1A', 'T1B', 'T1C', 'MEXC', 'CF0', 'CF0-B', 'CF1', 'CF1-B',
             'Z1', 'SUP', 'MEX21',
             'TAMPER-EVODD', 'TAMPER-CF0-2', 'TAMPER-VLE0']

def run_range(smax, dmax, zmax, tag):
    for n in LAW_NAMES:
        BAD.setdefault(n, 0)
    positions = []
    for s in range(0, smax + 1):
        positions.extend(partitions(s))
    census = {}   # (parity, otype) -> count   [z=0 row]
    for X in positions:
        s = sum(X)
        # ---- in-domain cells: R in 0..s ----
        for R in range(0, s + 1):
            for z in range(0, zmax + 1):
                v = H(R, X, z)
                cnt('IDOM cells')
                if v == 2 and R % 2 == 0:
                    bad('T2A-IDOM')
                if R % 2 == 0 and v not in (0, 1):
                    bad('VLE-IDOM')
                if R % 2 == 1 and v > 2:
                    bad('VLO-IDOM')
        # ---- out-of-domain cells: d in 1..dmax ----
        for d in range(1, dmax + 1):
            R = s + d
            for z in range(0, zmax + 1):
                S = oset(X, d, z)
                v = H(R, X, z)
                cnt('OD cells')
                if v != mex(S):
                    bad('MEXC')
                # T1 self-exclusion
                for Y in achildren(X):
                    if v == H(s - 1 + d, Y, z):
                        bad('T1A')
                B = bchild(X)
                if B is not None and v == H(s - 1 + d, B, z + 1):
                    bad('T1B')
                if z >= 1 and v == (1 ^ H(s - 1 + d, X, z - 1)):
                    bad('T1C')
                if R % 2 == 0:
                    # EV
                    if 0 in S and 1 in S:
                        bad('EV')
                    if v not in (0, 1):
                        bad('VLE')
                    # tamper: EV claimed at odd R is checked below; VLE-0 tamper:
                    if v != 0:
                        bad('TAMPER-VLE0')
                    # coverage
                    if 0 in S:
                        cnt('evenR: 0 in S')
                    if 1 in S:
                        cnt('evenR: 1 in S')
                    if z >= 1 and (1 ^ H(s - 1 + d, X, z - 1)) in (0, 1):
                        cnt('evenR: C-entry in {0,1}')
                else:
                    if v > 2:
                        bad('VLO')
                    if not S <= {0, 1}:
                        bad('VLO-SUBSET')
                    # tamper EV-ODD
                    if 0 in S and 1 in S:
                        bad('TAMPER-EVODD')
                if v == 2 and R % 2 == 0:
                    bad('T2A-OD')
                # CF0 / CF1 (z >= 1): w-cell = (d-1, z-1) of X at R_w = s+d-1
                if z >= 1:
                    Rw = s + d - 1
                    w = H(s + d - 1, X, z - 1)
                    if Rw % 2 == 1:
                        if w == 0:
                            for Y in achildren(X):
                                if H(s - 1 + d - 1, Y, z - 1) != 1:
                                    bad('CF0')
                                if H(s - 1 + d - 1, Y, z - 1) != 2:
                                    bad('TAMPER-CF0-2')
                            if B is not None and H(s - 1 + d - 1, B, z) != 1:
                                bad('CF0-B')
                        if w == 1:
                            for Y in achildren(X):
                                if H(s - 1 + d - 1, Y, z - 1) != 0:
                                    bad('CF1')
                            if B is not None and H(s - 1 + d - 1, B, z) != 0:
                                bad('CF1-B')
                # z=0 row laws
                if z == 0:
                    O = oset(X, d, 0)
                    par = R % 2
                    census[(par, otype(O))] = census.get((par, otype(O)), 0) + 1
                    if O == {0, 1, 2}:
                        bad('Z1')
                    if 2 in O and par == 1:
                        bad('SUP')
                    if O == {2}:
                        cnt('O2 ({2} occurrences)')
                    if par == 1:
                        if (O == {0, 1}) != (v == 2):
                            bad('MEX21')
    print('== range %s (s<=%d, d<=%d, z<=%d) ==' % (tag, smax, dmax, zmax))
    print('cells: IDOM %d, OD %d' % (CNT.get('IDOM cells', 0), CNT.get('OD cells', 0)))
    for k in LAW_NAMES:
        print('BAD %-14s %d' % (k, BAD.get(k, 0)))
    print('coverage: %s' % {k: v for k, v in sorted(CNT.items()) if k not in ('IDOM cells', 'OD cells')})
    print('z=0 option-set census by R parity:')
    for (par, t), n in sorted(census.items()):
        print('  R %s: %-10s x%d' % ('odd' if par else 'even', t, n))
    print()

if __name__ == '__main__':
    run_range(11, 13, 13, 'main')
    BAD.clear(); CNT.clear()
    run_range(14, 8, 8, 'deep')
    BAD.clear(); CNT.clear()
    run_range(9, 16, 16, 'wide')
    BAD.clear(); CNT.clear()
    run_range(17, 5, 5, 'linedeep')
