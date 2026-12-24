"""
0400z session: Smith normal form of the core C_q, two independent
implementations (integer pivoting and Fraction pivoting) that must agree.

Computed fact (q <= 37): SNF(C_q) = [1^(n-2), gamma, delta] with all but
the last two invariant factors equal to 1; gamma = delta except q = 13
([1^5, 3]), q = 29 ([1^12, 5, 25]), and the odd part of det C_41 =
5 * 127^2 is not a square.

Usage: python3 cprime_snf_core.py OUT.json DATA1.json [DATA2.json ...]
"""
import sys
import json
from fractions import Fraction

sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_core import core_C, det_exact


def snf_int(M):
    """Integer SNF: repeated min-|value| pivoting with divisibility repair."""
    A = [row[:] for row in M]
    m, n = len(A), len(A[0])
    divs = []
    for k in range(min(m, n)):
        while True:
            piv = None
            for i in range(k, m):
                for j in range(k, n):
                    if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                        piv = (i, j)
            if piv is None:
                break
            i0, j0 = piv
            if i0 != k:
                A[k], A[i0] = A[i0], A[k]
            if j0 != k:
                for row in A:
                    row[k], row[j0] = row[j0], row[k]
            p = A[k][k]
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    qq = A[k][j] // p
                    for i in range(k, m):
                        A[i][j] -= qq * A[i][k]
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    qq = A[i][k] // p
                    for j in range(k, n):
                        A[i][j] -= qq * A[k][j]
            p = A[k][k]
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] != 0 and A[i][j] % p != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad:
                i, j = bad
                # column repair: col k += col j brings the non-divisible
                # entry into the pivot column (row-add repair is a no-op
                # because col k was already cleared)
                for t in range(m):
                    A[t][k] += A[t][j]
                continue
            if (all(A[k][j] == 0 for j in range(k + 1, n)) and
                    all(A[i][k] == 0 for i in range(k + 1, m))):
                break
        if A[k][k] == 0:
            break
        divs.append(abs(A[k][k]))
    return divs


def snf_fraction(M):
    """Fraction SNF: clear row/col by exact division, repair on remainder."""
    A = [[Fraction(x) for x in row] for row in M]
    m, n = len(A), len(A[0])
    divs = []
    for k in range(min(m, n)):
        while True:
            piv = None
            for i in range(k, m):
                for j in range(k, n):
                    if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                        piv = (i, j)
            if piv is None:
                break
            i0, j0 = piv
            if i0 != k:
                A[k], A[i0] = A[i0], A[k]
            if j0 != k:
                for row in A:
                    row[k], row[j0] = row[j0], row[k]
            p = A[k][k]
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    f = A[k][j] // p
                    for i in range(k, m):
                        A[i][j] -= f * A[i][k]
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    f = A[i][k] // p
                    for j in range(k, n):
                        A[i][j] -= f * A[k][j]
            p = A[k][k]
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] != 0 and A[i][j] % p != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad:
                i, j = bad
                # column repair: col k += col j brings the non-divisible
                # entry into the pivot column (row-add repair is a no-op
                # because col k was already cleared)
                for t in range(m):
                    A[t][k] += A[t][j]
                continue
            if (all(A[k][j] == 0 for j in range(k + 1, n)) and
                    all(A[i][k] == 0 for i in range(k + 1, m))):
                break
        if A[k][k] == 0:
            break
        v = A[k][k]
        assert v.denominator == 1
        divs.append(abs(v.numerator))
    return divs


def main():
    outp = sys.argv[1]
    datas = []
    for fn in sys.argv[2:]:
        d = json.load(open(fn))
        if isinstance(d, list):
            datas.extend(d)
        else:
            datas.append(d)
    res = []
    for D in datas:
        q = D['q']
        E, pairs, u = build_Efull(D)
        C = core_C(E)
        s1 = snf_int(C)
        s2 = snf_fraction(C)
        agree = (s1 == s2)
        detC = det_exact(C)
        prod = 1
        for d in s1:
            prod *= d
        prod_ok = (prod == abs(detC.numerator)) if detC != 0 else (len(s1) < len(C))
        nonone = [d for d in s1 if d != 1]
        res.append({'q': q, 'core_order': len(C),
                    'snf_nonone': nonone, 'agree_two_impls': agree,
                    'product_eq_absdet': prod_ok,
                    'paired_last_two': (len(nonone) == 2 and nonone[0] == nonone[1])})
        print(f"q={q}: nonone={nonone} agree={agree} prod_ok={prod_ok}", flush=True)
    json.dump({'results': res,
               'implementations': 'snf_int (integer min-|piv|) vs snf_fraction (Fraction)'},
              open(outp, 'w'), indent=1)
    print("wrote", outp, flush=True)


if __name__ == '__main__':
    main()
