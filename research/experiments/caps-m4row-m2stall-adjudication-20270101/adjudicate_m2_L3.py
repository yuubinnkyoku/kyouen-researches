"""adjudicate_m2_L3.py — L3 stall-law divergence adjudication at a=45.

The two m(2) stall laws agree for all a so far observed but BRANCH first
at a = 5 mod 8 (a=45):
  OLD law:   m(2)(a) = a - 5 - floor((a-22)/8)
  L3-PRIME (K8338): m(2)(a) = a - 5 - floor((a-21)/8)
At a=45: OLD -> 38, PRIME -> 37. This script builds NumL44 and NumL45
via the independent constructor build_NumL_a (K8303 G6 lineage) and
measures m(2) directly from the dNum(4,2,k) sign pattern, adjudicating
which law (if either) is correct BEFORE the annual precheck lanes reach
those years.

Also records m(2)(43) = 36 (already confirmed in the 0111z predict log)
and m(2)(44) (both laws agree there: 37) for series completeness.

Scope note: only m(2) is extracted. Zero fronts, e(v), and all other
annual quantities are NOT computed here — those stay with the hourly
precheck lanes for each year.

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, v = w-2, N = t(w-1).
"""

from math import comb


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


def vadd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r


def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def vscale(a, c):
    return [x * c for x in a]


def build_NumL_a(a):
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    def NL(j):
        return lin(1, 1, j)

    def TV(i):
        return lin(0, 1, i)

    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r

    def tscale(p, c):
        return [vscale(x, c) for x in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num


def old_law(a):
    return a - 5 - (a - 22) // 8


def prime_law(a):
    return a - 5 - (a - 21) // 8


def main():
    for a in (44, 45, 46, 47, 48):
        tpoly = build_NumL_a(a)
        deg = len(tpoly) - 1
        assert deg == a + 1, (a, deg)

        def pval(cs, x):
            r = 0
            for c in reversed(cs):
                r = r * x + c
            return r

        def Num(t, v):
            r = 0
            for k in range(deg, -1, -1):
                r = r * t + pval(tpoly[k], v)
            return r

        def dNum(t, v, k):
            s = 0
            for j in range(k + 1):
                term = comb(k, j) * Num(t + j, v)
                s += term if (k - j) % 2 == 0 else -term
            return s

        ks = [dNum(4, 2, k) for k in range(deg + 1)]
        # note: dNum(t,v,deg+1) is identically 0 (deg+1-th difference of a
        # degree-deg t-poly), so the search range is k = 0..deg
        m = max(k for k in range(deg + 1) if ks[k] > 0)
        # verify the sign pattern: positive up to m, negative after
        for k in range(m + 1, deg + 1):
            assert ks[k] < 0, (a, k)
        ol, pl = old_law(a), prime_law(a)
        line7 = a - 7  # the a-7 straight line (holds while floor((a-22)/8)=2, i.e. a=38..45)
        verdict = ("OLD law" if m == ol else
                   "L3-PRIME" if m == pl else "**NEITHER**")
        agree = "agree" if ol == pl else "DIVERGE"
        print("a=%d: m(2) = %d  (OLD law %d, L3-PRIME %d, %s; a-7 line %d) -> %s"
              % (a, m, ol, pl, agree, line7, verdict))
        # witnesses: d_m > 0 > d_{m+1}
        print("   witness d_%d(4,2) = %d  > 0 > d_%d(4,2) = %d"
              % (m, ks[m], m + 1, ks[m + 1]))
    print("L3 stall-law divergence adjudication done")


if __name__ == "__main__":
    main()
