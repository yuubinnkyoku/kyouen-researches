#!/usr/bin/env python3
"""Canonical C-cap census for the r0 |R|>=3 n2=2 class (all-equal [q^j,2,2]
complete up to s=40, plus non-all-equal beyond-census spot checks).

Resolves the open anomaly recorded in K3563/report.md (d6-slice kit):
the [3^j,2,2] "C oscillation" is not an oscillation. The unified general
C-cap formula C = min(sigma-13, L(mR)) (L = largest k <= mR with
k not congruent sigma mod 2) holds for every measured all-equal family
except the single-family exception [3^4,2,2]@16 (C=1), and the published
all-equal special formula C = max(j-3, 2q-5) is refuted beyond the census
window (17 of the 25 measured all-equal families with j>=4, s<=40).

H is the raw recursion from the game definition, ported verbatim from the
independent checker xcheck_d6.py (research/experiments/d6-slice-1714z-20261227):
moves A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, xor 1);
R==0 -> 0. D6 slice point: H(sigma+k; X; sigma-6), sigma = sum(X).
Deterministic; exit 0 iff every family's cap structure is clean
(k congruent sigma -> base, contiguous value-2 cap, base beyond).
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def _g(R, X, z):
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
            opts.add(_g(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(_g(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ _g(R - 1, X, z - 1))
    m = 0
    while m in opts:
        m += 1
    return m

KMAX = 14

def measure(R, label):
    X0 = tuple(sorted(list(R) + [2, 2], reverse=True))
    s = sum(X0)
    base = s % 2
    mR = min(R)
    vals = [_g(s + k, X0, s - 6) for k in range(1, KMAX + 1)]
    obsC = 0
    for k in range(1, KMAX + 1):
        if k % 2 != s % 2 and vals[k - 1] == 2:
            obsC = max(obsC, k)
    k_eq_base = all(vals[k - 1] == base for k in range(1, KMAX + 1) if k % 2 == s % 2)
    contig = all(vals[k - 1] == 2 for k in range(1, KMAX + 1) if k % 2 != s % 2 and k <= obsC)
    beyond = all(vals[k - 1] == base for k in range(1, KMAX + 1) if k % 2 != s % 2 and k > obsC)
    L = max((k for k in range(1, mR + 1) if k % 2 != s % 2), default=0)
    gen = min(s - 13, L)
    alleq = None
    if len(set(R)) == 1 and len(R) >= 4:
        q, j = R[0], len(R)
        alleq = max(j - 3, 2 * q - 5)
    struct_ok = k_eq_base and contig and beyond
    print(f"{label}@{s} base={base} vals(k=1..{KMAX})={vals}", flush=True)
    print(f"  obsC={obsC} struct_ok={struct_ok} mR={mR} L={L} gen={gen} all-eq={alleq}"
          f" gen={'HIT' if obsC == gen else 'MISS'}"
          + (f" all-eq={'HIT' if obsC == alleq else 'MISS'}" if alleq is not None else ""), flush=True)
    _g.cache_clear()
    return {'label': label, 's': s, 'obsC': obsC, 'gen': gen, 'alleq': alleq,
            'struct_ok': struct_ok}

def main():
    fams = []
    # all-equal [q^j,2,2], complete for s <= 40, q >= 3, j >= 3
    for q in range(3, 12):
        for j in range(3, 12):
            if q * j + 4 <= 40:
                fams.append(([q] * j, f"[{q}^{j},2,2]"))
    # non-all-equal beyond-census spot checks (|R|>=3, n2=2)
    for R, lab in [([7, 6, 6], "[7,6,6,2,2]"), ([8, 7, 7], "[8,7,7,2,2]"),
                   ([9, 5, 5], "[9,5,5,2,2]"), ([9, 8, 8], "[9,8,8,2,2]"),
                   ([7, 7, 5], "[7,7,5,2,2]"), ([10, 6, 6], "[10,6,6,2,2]")]:
        fams.append((R, lab))
    results = []
    for R, lab in fams:
        results.append(measure(R, lab))
    n = len(results)
    gen_hit = sum(1 for r in results if r['obsC'] == r['gen'])
    struct_ok = sum(1 for r in results if r['struct_ok'])
    alleq_rows = [r for r in results if r['alleq'] is not None]
    alleq_hit = sum(1 for r in alleq_rows if r['obsC'] == r['alleq'])
    gen_miss = [r['label'] + '@' + str(r['s']) for r in results if r['obsC'] != r['gen']]
    print(f"SUMMARY families={n} struct_ok={struct_ok}/{n} gen_HIT={gen_hit}/{n}"
          f" all-eq_HIT={alleq_hit}/{len(alleq_rows)} gen_MISS={gen_miss}", flush=True)
    ok = (struct_ok == n) and (gen_miss == ['[3^4,2,2]@16'])
    print("ALL-CLEAN" if ok else "CHECK-FAILED", flush=True)
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
