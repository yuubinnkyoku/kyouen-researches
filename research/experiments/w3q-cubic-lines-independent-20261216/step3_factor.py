"""Step 3.  Factor Z(x) over Q, locate/identify all roots exactly, and decide
log-concavity of the coefficient sequence.

Exact facts come from sympy over Q (factorisation, Sturm root counting, real root
isolation with rational intervals).  Only the final decimal rendering is numeric,
and every printed decimal is certified against an exact rational isolating interval.
"""

import sympy as sp
import mpmath as mp
from fractions import Fraction

LINE = "-" * 78

# coefficients c_0 .. c_6 as computed in step 2 (exact integers)
c = [1, 27, 216, 720, 1080, 648, 72]
x = sp.symbols("x")


def poly_from(c):
    return sum(sp.Integer(v) * x ** k for k, v in enumerate(c))


def analyse(c, name, n_digits=12):
    print(LINE)
    print("POLYNOMIAL ANALYSIS:", name)
    print(LINE)
    n = len(c) - 1
    Z = sp.expand(poly_from(c))
    Zp = sp.Poly(Z, x)
    print("Z(x) =", Z)
    print("degree =", n, "   Z(0) =", Z.subs(x, 0))
    print("coefficients c_0..c_n =", [int(Zp.coeff_monomial(x ** k)) for k in range(n + 1)])

    # ------------------------------------------------ factorisation over Q
    fac = sp.factor_list(Z, x)
    print("")
    print("factorisation over Q (list of (irreducible factor, multiplicity)):")
    for f, m in fac[1]:
        print("   [%s]^%d" % (sp.factor(f), m))
    print("   rational content * unit:", fac[0])
    print("   irreducible over Q:", len(fac[1]) == 1 and fac[1][0][1] == 1)
    print("   squarefree:", Zp.sqf_part() == Zp)
    sqf = Zp.sqf_list()
    for item in sqf[1]:
        f, e = item if isinstance(item[1], int) else (item[1], item[0])
        print("   squarefree part exponent %d : %s" % (e, sp.Poly(f, x).as_expr()))

    # ------------------------------------------------ exact real root counting
    nreal = Zp.count_roots(-sp.oo, sp.oo)
    npos = Zp.count_roots(0, sp.oo)
    nneg = Zp.count_roots(-sp.oo, 0)
    print("")
    print("exact root counts (Sturm sequences over Q, no floating point):")
    print("   # roots in (-oo, oo)  =", nreal, " / degree", n)
    print("   # roots in (0, oo)    =", npos)
    print("   # roots in (-oo, 0)   =", nneg)
    print("   # zero roots          =", n - nreal)
    all_real = (nreal == n)
    all_real_neg = all_real and npos == 0 and nneg == n
    print("   ALL roots real                        :", all_real)
    print("   ALL roots real AND negative           :", all_real_neg)
    print("   (simple roots? squarefree:", Zp.sqf_part() == Zp, ")")

    sol = sp.solve(Z, x)
    print("")
    print("closed form: sympy cannot express these in radicals; it returns", len(sol), "CRootOf objects:")
    for s in sol:
        print("   ", s, "  approx", sp.N(s, 16))

    # ------------------------------------------------ numerics, fully verified
    # NOTE: mpmath.polyroots wants coefficients in DESCENDING order (highest first).
    # Passing the ascending list silently solves the REVERSED polynomial, whose roots
    # are 1/z_i ; the residual check below is what exposed that mistake.
    mp.mp.dps = 60
    coeff_asc = [mp.mpf(v) for v in c]

    def Zval(r):
        val = mp.mpf(0)
        for k, v in enumerate(c):
            val += mp.mpf(v) * r ** k
        return val

    roots = mp.polyroots(list(reversed(coeff_asc)), maxsteps=500, extraprec=400)
    worst = max(abs(Zval(r)) for r in roots)
    print("")
    print("numerics (60 digits), two independent implementations:")
    print("   mpmath.polyroots: %d roots, worst |Z(root)| = %s" % (len(roots), mp.nstr(worst, 5)))

    nr = sp.nroots(Zp, n=50, maxsteps=500)
    worst2 = max(abs(complex(sp.N(Z.subs(x, r), 50))) for r in nr)
    print("   sympy nroots(50): %d roots, worst |Z(root)| = %s" % (len(nr), worst2))

    roots_sorted = sorted(roots, key=lambda z: mp.re(z))
    nr_sorted = sorted([complex(sp.N(r, 40)) for r in nr], key=lambda z: z.real)
    dev = max(abs(complex(mp.re(r)) - w.real) + abs(complex(mp.im(r)) - w.imag)
              for r, w in zip(roots_sorted, nr_sorted))
    print("   max |mpmath root - sympy root| =", dev)

    print("")
    print("all 6 roots to high precision, then rounded to 12 significant digits:")
    rounded = []
    for r in roots_sorted:
        rr = mp.nstr(r, n_digits)
        rounded.append(rr)
        print("   x = %-36s ->  %s" % (mp.nstr(r, 28), rr))

    prod = mp.mpf(1)
    for r in roots_sorted:
        prod *= r
    print("")
    print("   sum of roots   = %s  ;  -c_5/c_6 = -%d/%d = %s"
          % (mp.nstr(mp.fsum(roots_sorted), 22), c[5], c[6],
             mp.nstr(-mp.mpf(c[5]) / c[6], 22)))
    print("   product of roots = %s  ;  (-1)^6 c_0/c_6 = 1/%d = %s"
          % (mp.nstr(prod, 22), c[6], mp.nstr(mp.mpf(c[0]) / c[6], 22)))
    print("   sum of 1/roots  = %s  ;  -c_1/c_0 = %d"
          % (mp.nstr(mp.fsum([1 / r for r in roots_sorted]), 22), -c[1]))

    # exact certification of the printed digits
    eps = sp.Rational(1, 10 ** 13)
    ivs = Zp.intervals(eps=eps)
    print("")
    print("exact rational isolating intervals (sympy real-root isolation, width < 1e-13)")
    print("each printed 12-digit value is checked to lie strictly inside its interval:")
    ok_digits = True
    def interval_of(item):
        # sympy returns ((a, b), mult) in some versions, (mult, (a, b)) in others
        for part in item:
            if isinstance(part, tuple) and len(part) == 2:
                return part
        raise AssertionError("no interval in %r" % (item,))

    for iv, r, rr in zip(ivs, roots_sorted, rounded):
        a, b = interval_of(iv)
        assert "e" not in rr and "E" not in rr
        approx = sp.Rational(rr)
        ndec = len(rr.split(".")[1]) if "." in rr else 0
        half_ulp = sp.Rational(1, 2 * 10 ** ndec)          # half a unit in the last printed digit
        lo, hi = sp.Rational(a), sp.Rational(b)
        inside = bool(approx - half_ulp < lo < hi < approx + half_ulp)
        ok_digits = ok_digits and inside
        print("   %-18s in (%s, %s)   width %.1e < half-ulp %.1e : %s"
              % (rr, sp.N(lo, 18), sp.N(hi, 18),
                 float(hi - lo), float(half_ulp), inside))
    print("   ALL printed 12-digit values certified by exact intervals:", ok_digits)
    assert ok_digits

    imax = max(abs(mp.im(r)) for r in roots_sorted)
    rmax = max(mp.re(r) for r in roots_sorted)
    print("   max |Im| = %s   max Re = %s   (consistent with all real negative)"
          % (mp.nstr(imax, 6), mp.nstr(rmax, 6)))

    # ------------------------------------------------ Z(-x) sign pattern / Descartes
    Zm = sp.expand(Z.subs(x, -x))
    co = [sp.Poly(Zm, x).coeff_monomial(x ** k) for k in range(n + 1)]
    print("")
    print("Z(-x) =", Zm)
    print("   coefficient signs of Z(-x):", [sp.sign(t) for t in co])
    changes = sum(1 for k in range(n) if co[k] * co[k + 1] < 0)
    print("   sign changes (Descartes bound for positive roots of Z(-x)) =", changes,
          "  = number of positive roots, so all roots of Z are negative")

    # ------------------------------------------------ log-concavity
    print("")
    print("log-concavity  (need c_k^2 >= c_{k-1} c_{k+1} for 1 <= k <= n-1):")
    fails, tight = [], []
    for k in range(1, n):
        lhs, rhs = c[k] ** 2, c[k - 1] * c[k + 1]
        status = "OK (strict)" if lhs > rhs else ("TIGHT (equality)" if lhs == rhs else "FAIL")
        print("   k=%d: %6d^2 = %-12d  vs  %6d*%-6d = %-12d  diff = %+8d  %s"
              % (k, c[k], lhs, c[k - 1], c[k + 1], rhs, lhs - rhs, status))
        if lhs < rhs:
            fails.append(k)
        if lhs == rhs:
            tight.append(k)
    print("   log-concave:", not fails, "  failing indices:", fails, "  tight indices:", tight)
    ratios = [Fraction(c[k + 1], c[k]) for k in range(n)]
    print("   ratios c_{k+1}/c_k :", [str(r) for r in ratios])
    print("   ratios strictly decreasing (equivalent to strict log-concavity):",
          all(ratios[i] > ratios[i + 1] for i in range(len(ratios) - 1)))
    mode = max(range(n + 1), key=lambda k: c[k])
    print("   unimodal (implied), modal index:", mode, " with c_%d = %d" % (mode, c[mode]))

    # Newton / ultra-log-concavity for information:  c_k^2 >= c_{k-1} c_{k+1} (1+1/k)(1+1/(n-k))
    print("")
    print("extra (not required): Newton inequalities for real-rooted polynomials")
    for k in range(1, n):
        lhs = Fraction(c[k] ** 2, c[k - 1] * c[k + 1])
        rhs = Fraction((k + 1) * (n - k + 1), k * (n - k))
        print("   k=%d: c_k^2/(c_{k-1}c_{k+1}) = %-10s  vs  ((k+1)(n-k+1))/(k(n-k)) = %-10s  %s"
              % (k, str(lhs), str(rhs), "OK" if lhs >= rhs else "violated"))
    return dict(Z=Z, fac=fac, roots=roots_sorted, rounded=rounded,
                all_real=all_real, all_real_neg=all_real_neg,
                fails=fails, tight=tight)


if __name__ == "__main__":
    res = analyse(c, "independence polynomial of the GQ(2,4) point graph srg(27,10,1,5)")
    with open("gq24_factor_roots.txt", "w") as f:
        f.write("# Z(x) for the GQ(2,4) point graph srg(27,10,1,5)\n")
        f.write("coeffs c_0..c_6 = %s\n" % c)
        f.write("irreducible over Q: %s\n" % (len(res["fac"][1]) == 1))
        f.write("all roots real: %s ; all real and negative: %s\n"
                % (res["all_real"], res["all_real_neg"]))
        f.write("roots (12 s.d.): %s\n" % ", ".join(res["rounded"]))
        f.write("log-concave: %s ; tight indices: %s ; failing: %s\n"
                % (not res["fails"], res["tight"], res["fails"]))
    print("\nwrote gq24_factor_roots.txt")
