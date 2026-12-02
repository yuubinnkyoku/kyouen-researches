"""Exact two-valued ghost residuals for all (line size s, k) pairs -- arithmetic only."""
import sympy as sp

al, be = sp.symbols('alpha beta', real=True)
print("s  k   alpha,beta (exact)                                   |k a^3+(s-k)b^3-3|")
for s in (4, 6, 8):
    for k in range(1, s):
        sols = sp.solve([k * al + (s - k) * be - 3, k * al ** 2 + (s - k) * be ** 2 - 3],
                        [al, be], dict=True)
        for sd in sols:
            a = sp.nsimplify(sd[al]); b = sp.nsimplify(sd[be])
            r = sp.simplify(k * a ** 3 + (s - k) * b ** 3 - 3)
            print(f"{s}  {k}   a={str(sp.simplify(a)):>22}  b={str(sp.simplify(b)):>22}   "
                  f"{str(r):>18} = {float(r): .6f}")
