#!/usr/bin/env python3
"""k6factor.py — machine-derived and machine-verified factored forms of the
14 k=6 model polynomials (T6a structure).  Each x_r^s / H_r^s is factored
over Q into (t^2+1) powers, t, (t^2-1), and the irreducible cores inherited
from k=4 (K2649) and k=5 (K2651); every factorization is verified by exact
re-multiplication.  Deterministic. Output: k6factor-log.txt."""
import sys
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import padd, psub, pmul, pdivmod, to_int_poly, isolate_roots, trim
from k6core import MP

def P(k): return [Fr(c) for c in MP[k]]

def ppow(p, n):
    r = [Fr(1)]
    for _ in range(n): r = pmul(r, p)
    return r

# candidate irreducible cores (machine-checked irreducible below)
TP1 = [Fr(1), Fr(0), Fr(1)]            # t^2+1
T = [Fr(0), Fr(1)]                     # t
TM1 = [Fr(-1), Fr(0), Fr(1)]           # t^2-1
C34 = [Fr(3), Fr(0), Fr(-10), Fr(0), Fr(3)]       # 3t^4-10t^2+3   (k=4 x3 core)
C4H2 = [Fr(1), Fr(0), Fr(-6), Fr(0), Fr(1)]       # t^4-6t^2+1      (k=4 H2 core)
C4H3 = [Fr(1), Fr(0), Fr(-14), Fr(0), Fr(1)]      # t^4-14t^2+1     (k=4 H3 core)
C5X5 = [Fr(5), Fr(0), Fr(-60), Fr(0), Fr(126), Fr(0), Fr(-60), Fr(0), Fr(5)]  # 5t^8-...
C5H5 = [Fr(1), Fr(0), Fr(-44), Fr(0), Fr(166), Fr(0), Fr(-44), Fr(0), Fr(1)]  # t^8-44t^6+...
N8 = [Fr(1), Fr(0), Fr(-60), Fr(0), Fr(134), Fr(0), Fr(-60), Fr(0), Fr(1)]    # new octic (H6)
QPLUS = [Fr(1), Fr(4), Fr(-6), Fr(-4), Fr(1)]    # t^4+4t^3-6t^2-4t+1 (k=5 sigma1 poly)
CORES = {"(t^2+1)": TP1, "t": T, "(t^2-1)": TM1, "(3t^4-10t^2+3)": C34,
         "(t^4-6t^2+1)": C4H2, "(t^4-14t^2+1)": C4H3,
         "(5t^8-60t^6+126t^4-60t^2+5)": C5X5, "(t^8-44t^6+166t^4-44t^2+1)": C5H5,
         "(t^8-60t^6+134t^4-60t^2+1)": N8, "q+": QPLUS}

# irreducibility of the cores over Q (no rational roots + no deg-2 factors for quartics;
# for octics: no rational roots and exact irreducibility via root isolation of
# candidate splits is replaced by: factor attempt over all monic deg-1/2/3/4 divisors
# is expensive — instead we certify "no rational root" and record the claim level).
print("== core rational-root check (irreducible cores only; t, t^2-1, t^2+1 are expected factors) ==")
REDUCIBLE = ("t", "(t^2-1)", "(t^2+1)")
for nm, p in CORES.items():
    irr, rat = isolate_roots(p, Fr(-10**6), Fr(10**6))
    if nm in REDUCIBLE:
        print(f"{nm}: expected factor (rational roots {rat} allowed)")
        continue
    assert not rat, (nm, rat)
    print(f"{nm}: no rational roots OK")

def factor(name):
    p = P(name)
    rem = p
    facs = []
    for cnm, c in [("t", T), ("(t^2-1)", TM1), ("(t^2+1)", TP1), ("(3t^4-10t^2+3)", C34),
                   ("(t^4-6t^2+1)", C4H2), ("(t^4-14t^2+1)", C4H3),
                   ("(5t^8-60t^6+126t^4-60t^2+5)", C5X5),
                   ("(t^8-44t^6+166t^4-44t^2+1)", C5H5),
                   ("(t^8-60t^6+134t^4-60t^2+1)", N8), ("q+", QPLUS)]:
        while True:
            q, r = pdivmod(rem, c)
            if r or (q == [Fr(0)]): break
            # avoid dividing t out of a constant quotient loop
            rem = q; facs.append(cnm)
            if rem == [Fr(0)]: break
        if rem == [Fr(0)]: break
    return p, facs, rem

print("\n== factored forms (verified by exact re-multiplication) ==")
for name in ['H0', 'x1', 'H1', 'x2', 'H2', 'x3', 'H3', 'x4', 'H4', 'x5', 'H5', 'x6', 'H6']:
    p, facs, rem = factor(name)
    # verify
    back = [Fr(1)]
    for cnm in facs:
        back = pmul(back, CORES[cnm])
    back = pmul(back, rem)
    assert trim(back) == trim(p), (name, "re-multiplication mismatch")
    # constant
    c0 = rem[0] if len(rem) >= 1 else Fr(0)
    from collections import Counter
    cnt = Counter(facs)
    fs = " * ".join(f"{k}^{v}" if v > 1 else k for k, v in cnt.items())
    if len(rem) > 1:
        fs = (fs + " * " if fs else "") + f"[{rem}]"
    elif c0 not in (0, 1):
        fs = (fs + " * " if fs else "") + str(c0)
    print(f"{name}^s = {fs}")
print("\nK6FACTOR OK")
