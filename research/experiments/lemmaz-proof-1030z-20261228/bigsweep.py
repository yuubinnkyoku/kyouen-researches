#!/usr/bin/env python3
"""bigsweep.py — wide-envelope verification of the headline theorems
(TSI, C-parity, JD/Lemma Z full form, E0/E1 level parity, boundedness)."""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0: return 0
    opts = set(); seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1: opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, []); return out

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    zmax_mode = sys.argv[2] if len(sys.argv) > 2 else 'r2'
    n_tsi = n_cpar = n_jd = n_e0 = n_e1 = n_bnd = 0
    bad = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            zf = (lambda R: min(R + 2, 30)) if zmax_mode == 'r2' else (lambda R: 30)
            # TSI + C-parity + boundedness over z
            for R in range(0, s + 1):
                for z in range(0, zf(R) + 1):
                    v = H(R, X, z)
                    if v > 2: bad += 1
                    n_bnd += 1
                    if R >= 2 and z >= 2:
                        n_tsi += 1
                        if H(R, X, z) != H(R - 2, X, z - 2): bad += 1
                    if R >= 1 and z >= 1:
                        n_cpar += 1
                        if H(R, X, z) % 2 != H(R - 1, X, z - 1) % 2: bad += 1
            # JD 4-pair + E0/E1 over lines
            for t in range(0, s):
                h1, g = H(t + 1, X, 1), H(t, X, 0)
                n_jd += 1
                if (h1, g) not in [(0, 0), (1, 1), (2, 0), (0, 2)]: bad += 1
                n_e0 += 1
                if g == 2 and t % 2 == 0: bad += 1
                n_e1 += 1
                if h1 == 2 and t % 2 == 1: bad += 1  # E1: h_t=2 => t even
    print('smax=%s zmode=%s' % (smax, zmax_mode))
    print('TSI checks=%d  C-parity=%d  JD=%d  E0=%d  E1=%d  bounded=%d' % (n_tsi, n_cpar, n_jd, n_e0, n_e1, n_bnd))
    print('BAD:', bad)
    return bad

if __name__ == '__main__':
    sys.exit(0 if main() == 0 else 1)
