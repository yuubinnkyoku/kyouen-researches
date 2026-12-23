"""
Fast (bitset) full verification of the mod-4 shadow over all even S,
plus minimal-certificate extraction and exact-kill cross-checks for
exceptional (shadow-solvable) sets.

Usage:
  python3 mod4_fast.py q [q ...]      -> full enumeration summary per q
"""
import sys, json, time
from itertools import combinations

sys.path.insert(0, 'scripts')
from even_kill_analysis import build_system
from mod4_shadow import shadow_system, exact_kill


def gf2_solve_fast(A, b):
    """Bitset GF(2) solve. Rows as ints: bit c = A[i][c], bit nc = b[i].
    Returns (consistent, cert_bitmask) where cert is a row-combination
    vector (bitmask over rows) with v^T A = 0, v^T b = 1, or None."""
    nr = len(A); nc = len(A[0]) if A else 0
    rows = []
    for i in range(nr):
        v = 0
        for c in range(nc):
            if A[i][c]:
                v |= (1 << c)
        if b[i]:
            v |= (1 << nc)
        rows.append(v)
    combo = [1 << i for i in range(nr)]
    piv = {}  # col -> (rowidx)
    r = 0
    for i in range(nr):
        cur = rows[i]
        if cur == 0:
            continue
        # find lowest set bit < nc (a column pivot); if lowest bit is nc -> inconsistent
        low = cur & (-cur)
        if low == (1 << nc):
            return False, combo[i]
        c = low.bit_length() - 1
        # reduce by existing pivots
        changed = True
        while changed:
            changed = False
            for cc, ri in piv.items():
                if rows[i] & (1 << cc):
                    rows[i] ^= rows[ri]
                    combo[i] ^= combo[ri]
                    changed = True
                    break
        cur = rows[i]
        if cur == 0:
            continue
        low = cur & (-cur)
        if low == (1 << nc):
            return False, combo[i]
        c = low.bit_length() - 1
        piv[c] = i
    return True, None


def main(qs):
    for q in qs:
        t0 = time.time()
        sysd = build_system(q)
        tb = time.time() - t0
        h = sysd['h']
        preps = sysd['pair_reps']
        tot = 0; uns = 0
        exceptions = []
        t1 = time.time()
        for s in range(2, h + 1, 2):
            for S in combinations(preps, s):
                A, b = shadow_system(sysd, list(S))
                ok, cert = gf2_solve_fast(A, b)
                tot += 1
                if not ok:
                    uns += 1
                else:
                    exceptions.append(list(S))
        t2 = time.time() - t1
        # exact check for exceptions (cap size)
        exk = []
        for S in exceptions:
            ek = exact_kill(sysd, S, cap=24)
            exk.append((S, ek))
        print(json.dumps({'q': q, 'h': h, 'build_s': round(tb, 1),
                          'enum_s': round(t2, 1), 'even_sets': tot,
                          'shadow_unsolvable': uns, 'exceptions': exk}))


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1:]])
