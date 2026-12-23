"""Smith normal forms / cokernel torsion of incidence operators among natural W(E6)-sets (K3087).

For the same 11 W(E6)-equivariant incidence/overlap matrices M as in K3086
(rows = domain, columns = target), compute the Smith normal form invariant factors
d_1 | d_2 | ... | d_r (nonzero diagonal entries) of M over Z.  The cokernel of
M: Z^rows -> Z^cols is  Z^{cols-r} (+) Z/d_1 (+) ... (+) Z/d_r.

The pure-Python SNF implementation below is adapted from
research/experiments/w33-link-spheres-20261211/exact.py (textbook pivot/remainder
algorithm with the pivot-divisibility correction).

Result highlight (torsion only):
  L->DS:   (Z/2)^14 (+) Z/4
  S->L:    (Z/3)^5  (+) Z/18
  S->P:    (Z/3)^5  (+) Z/18   (+ free Z^24)
  P->DS:   (Z/2)^15 (+) (Z/6)^5 (+) Z/36
all other 7 maps have no torsion (all invariant factors 1).

Writes output/incidence_snf.json.
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (HERE, E6DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from sixer_fixed_counts import sixers  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def invariant_factors(matrix):
    """The invariant factors d_1 | d_2 | ... of an integer matrix, 1's included.

    Textbook Smith normal form: repeatedly bring the smallest nonzero entry of
    the remaining submatrix to the pivot position, clear its row and column by
    division with remainder (swapping whenever a remainder survives, which is
    what makes the pivot strictly decrease and the loop terminate), then check
    that the pivot divides the whole remaining block.  If it does not, the
    offending row is added to the pivot row and the pivot step is repeated.

    (Adapted from w33-link-spheres-20261211/exact.py.)
    """
    if not matrix:
        return []
    a = copy.deepcopy(matrix)
    m, n = len(a), len(a[0])
    out = []
    t = 0
    while t < m and t < n:
        pos = None
        best = None
        for i in range(t, m):
            for j in range(t, n):
                v = abs(a[i][j])
                if v and (best is None or v < best):
                    best = v
                    pos = (i, j)
        if pos is None:
            break
        i, j = pos
        a[t], a[i] = a[i], a[t]
        for row in a:
            row[t], row[j] = row[j], row[t]
        for _step in range(10000):
            for i in range(t + 1, m):
                if a[i][t]:
                    q = a[i][t] // a[t][t]
                    for k in range(t, n):
                        a[i][k] -= q * a[t][k]
                    if a[i][t]:
                        a[t], a[i] = a[i], a[t]
                        break
            else:
                for j in range(t + 1, n):
                    if a[t][j]:
                        q = a[t][j] // a[t][t]
                        for k in range(t, m):
                            a[k][j] -= q * a[k][t]
                        if a[t][j]:
                            for row in a:
                                row[t], row[j] = row[j], row[t]
                            break
                else:
                    bad = None
                    for i in range(t + 1, m):
                        for j in range(t + 1, n):
                            if a[i][j] % a[t][t]:
                                bad = i
                                break
                        if bad is not None:
                            break
                    if bad is None:
                        break
                    for k in range(n):
                        a[t][k] += a[bad][k]
                    continue
                continue
        else:
            raise RuntimeError("Smith normal form did not converge at pivot %d" % t)
        out.append(abs(a[t][t]))
        t += 1
    return out


def factor_small(d):
    """prime factorization of a small positive invariant factor."""
    out = {}
    x = d
    p = 2
    while p * p <= x:
        while x % p == 0:
            out[p] = out.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def rank_mod(rows, p):
    """rank of an integer matrix modulo prime p."""
    A = [[x % p for x in row] for row in rows]
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def main():
    ls = e6.lines()
    meet = e6.meet_matrix()
    six = [frozenset(s) for s in sixers()]
    planes = [frozenset(p) for p in tritangent_planes()]
    assert (len(ls), len(six), len(planes)) == (27, 72, 45)

    partners = {}
    for i, S in enumerate(six):
        for j, T in enumerate(six):
            if i != j and all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S):
                partners[i] = j
                break
        assert i in partners
    ds = [six[a] | six[b] for a, b in
          sorted(set(tuple(sorted((i, partners[i]))) for i in partners))]
    assert len(ds) == 36

    intpairs = [(i, j) for i in range(27) for j in range(i + 1, 27)
                if meet[i][j] == 1]
    flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
    sflags = [(s, l) for s, S in enumerate(six) for l in sorted(S)]
    assert (len(intpairs), len(flags), len(sflags)) == (135, 135, 432)

    def row_lp(l):
        return [1 if l in P else 0 for P in planes]

    def row_ld(l):
        return [1 if l in D else 0 for D in ds]

    def row_sl(s):
        return [1 if l in six[s] else 0 for l in range(27)]

    def row_sp(s):
        return [len(six[s] & P) for P in planes]

    def row_pd(k):
        return [len(planes[k] & D) for D in ds]

    def row_ip(l1, l2):
        return [1 if l1 in P and l2 in P else 0 for P in planes]

    def row_fp(l, k):
        return [1 if l in Q else 0 for Q in planes]

    def row_fl(l, k):
        return [1 if l == m else 0 for m in range(27)]

    def row_sfp(s, l):
        return [1 if l in Q else 0 for Q in planes]

    def row_sfl(s, l):
        return [1 if l == m else 0 for m in range(27)]

    def row_sfs(s, l):
        return [1 if s == t else 0 for t in range(72)]

    maps = {
        "L->P": ([row_lp(l) for l in range(27)], 45),
        "L->DS": ([row_ld(l) for l in range(27)], 36),
        "S->L": ([row_sl(s) for s in range(72)], 27),
        "S->P": ([row_sp(s) for s in range(72)], 45),
        "P->DS": ([row_pd(k) for k in range(45)], 36),
        "I135->P": ([row_ip(l1, l2) for l1, l2 in intpairs], 45),
        "F135->P": ([row_fp(l, k) for l, k in flags], 45),
        "F135->L": ([row_fl(l, k) for l, k in flags], 27),
        "SF432->P": ([row_sfp(s, l) for s, l in sflags], 45),
        "SF432->L": ([row_sfl(s, l) for s, l in sflags], 27),
        "SF432->S": ([row_sfs(s, l) for s, l in sflags], 72),
    }

    expected = {
        "L->P": [1] * 21,
        "L->DS": [1] * 6 + [2] * 14 + [4],
        "S->L": [1] * 21 + [3] * 5 + [18],
        "S->P": [1] * 15 + [3] * 5 + [18],
        "P->DS": [2] * 15 + [6] * 5 + [36],
        "I135->P": [1] * 45,
        "F135->P": [1] * 21,
        "F135->L": [1] * 27,
        "SF432->P": [1] * 21,
        "SF432->L": [1] * 27,
        "SF432->S": [1] * 72,
    }

    out_maps = {}
    checks = {}
    primes = [2, 3, 5, 7, 11, 13]
    for name, (rows, ncols) in maps.items():
        nrows = len(rows)
        assert all(len(r) == ncols for r in rows)
        inv = invariant_factors(rows)
        rank = len(inv)
        exp = expected[name]
        ok_exp = inv == exp
        ok_div = all(exp[i] % exp[i - 1] == 0 for i in range(1, len(exp)))
        tors = [d for d in inv if d > 1]
        prim = {}
        for d in tors:
            for p, e in factor_small(d).items():
                prim.setdefault(str(p), []).append(p ** e)
        # p-primary invariant factors: e.g. p^e blocks; store multiplicities
        prim_mult = {}
        for p, lst in prim.items():
            cc = {}
            for q in lst:
                cc[q] = cc.get(q, 0) + 1
            prim_mult[p] = cc
        coker_free = ncols - rank
        kernel_rank = nrows - rank
        ranks_mod = {p: rank_mod(rows, p) for p in primes}
        div_by_p = {p: sum(1 for d in inv if d % p == 0) for p in primes}
        out_maps[name] = {
            "domain": nrows, "target": ncols,
            "rank": rank,
            "invariant_factors": inv,
            "torsion_factors": tors,
            "torsion_primary": prim_mult,
            "torsion_order": int(__import__("math").prod(tors)) if tors else 1,
            "cokernel_free_rank": coker_free,
            "kernel_rank": kernel_rank,
            "invariants_match_expected": ok_exp,
            "ranks_mod_p": {str(p): ranks_mod[p] for p in primes},
            "invariants_divisible_by_p": {str(p): div_by_p[p] for p in primes},
            "rank_drop_equals_p_divisible": all(
                rank - ranks_mod[p] == div_by_p[p] for p in primes),
            "all_entries_even": all(x % 2 == 0 for row in rows for x in row),
        }
        checks[name + "_invariants"] = ok_exp
        checks[name + "_divisibility"] = ok_div
        checks[name + "_modular_rank_consistency"] = all(
            rank - ranks_mod[p] == div_by_p[p] for p in primes)
        print("%-10s rank %2d coker_free %2d torsion %-28s" % (
            name, rank, coker_free,
            str([(d, tors.count(d)) for d in sorted(set(tors))])), flush=True)

    out = {
        "title": "Smith normal forms and cokernel torsion of incidence operators (W(E6))",
        "maps": out_maps,
        "primes": primes,
        "checks": checks,
    }
    with open(os.path.join(OUT, "incidence_snf.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("checks all true:", all(checks.values()),
          [k for k, v in checks.items() if not v])
    assert all(checks.values())
    return out


if __name__ == "__main__":
    main()
