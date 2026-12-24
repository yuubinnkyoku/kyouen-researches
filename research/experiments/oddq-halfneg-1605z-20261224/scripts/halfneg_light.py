#!/usr/bin/env python3
"""Lightweight HALF-NEG tester (no O(q^4) tables).

Replicates the model's choices exactly:
  f = lexicographically-first monic irreducible quartic over GF(q)
      (search order f0 in [1,q), f1,f2,f3 in [0,q); root test + x^{q^2}!=x),
  gen = smallest generator of GF(q^4)*,
  tau = t^{q^2} - t   (t = class of x; first y with frob2[y]!=y IS y=t),
  g2 = gen^{q^2+1} (generator of K*), Klog via orbit of g2.

Then: e = dlog_{g2}(tau^2), d = e mod (q+1), k = (e-d)/(q+1),
  c* = tau^2 * tau_K^2 * g2^{-d}  (must land in GF(q)),
  HALF-NEG: chi(c*/2) = -1  <=>  (-1)^k = chi(2).
"""
import sys

def polymul(a, b, q, f):
    ad = []; t = a
    for i in range(4):
        ad.append(t % q); t //= q
    bd = []; t = b
    for i in range(4):
        bd.append(t % q); t //= q
    c = [0] * 7
    for i in range(4):
        if ad[i]:
            for j in range(4):
                if bd[j]:
                    c[i + j] = (c[i + j] + ad[i] * bd[j]) % q
    for dd in range(6, 3, -1):
        coef = c[dd]
        if coef:
            c[dd] = 0
            for i in range(4):
                c[i + dd - 4] = (c[i + dd - 4] - coef * f[i]) % q
    return c[0] + c[1] * q + c[2] * q * q + c[3] * q ** 3

def powmod(a, e, q, f):
    if a == 0:
        return 0 if e else 1
    r = 1
    while e:
        if e & 1:
            r = polymul(r, a, q, f)
        a = polymul(a, a, q, f)
        e >>= 1
    return r

def fsub(a, b, q):
    r = 0
    for i in range(4):
        r += (((a // q**i) - (b // q**i)) % q) * q**i
    return r

def find_irred(q):
    def polymul_l(a, b, f):
        c = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        c[i + j] = (c[i + j] + ai * bj) % q
        for dd in range(len(c) - 1, 3, -1):
            coef = c[dd]
            if coef:
                c[dd] = 0
                for i in range(4):
                    c[i + dd - 4] = (c[i + dd - 4] - coef * f[i]) % q
        return c[:4]
    def polypowmod(base, e, f):
        base = base[:]
        result = [1, 0, 0, 0]
        while e:
            if e & 1:
                result = polymul_l(result, base, f)
            base = polymul_l(base, base, f)
            e >>= 1
        return result
    for f0 in range(1, q):
        for f1 in range(q):
            for f2 in range(q):
                for f3 in range(q):
                    f = (f0, f1, f2, f3)
                    ok = True
                    for r in range(q):
                        if (r**4 + f3*r**3 + f2*r**2 + f1*r + f0) % q == 0:
                            ok = False; break
                    if not ok:
                        continue
                    xq2 = polypowmod([0, 1, 0, 0], q*q, f)
                    if xq2 != [0, 1, 0, 0]:
                        return f
    raise RuntimeError("no irreducible quartic")

def find_gen(q, f):
    n1 = q**4 - 1
    ps = set()
    m = n1; d = 2
    while d * d <= m:
        while m % d == 0:
            ps.add(d); m //= d
        d += 1
    if m > 1:
        ps.add(m)
    for g in range(2, q**4):
        if all(powmod(g, n1 // p, q, f) != 1 for p in ps):
            return g
    raise RuntimeError("no generator")

def legendre(x, q):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1

def run(q, verbose=False):
    f = find_irred(q)
    gen = find_gen(q, f)
    t_el = q  # element "x"
    tau = fsub(powmod(t_el, q * q, q, f), t_el, q)
    assert tau != 0
    neg_tau = fsub(0, tau, q)
    assert powmod(tau, q * q, q, f) == neg_tau, "tau^{q^2} != -tau"
    g2 = powmod(gen, q * q + 1, q, f)
    # Klog table
    Klog = {}
    alog = []
    x = 1
    for i in range(q * q - 1):
        Klog[x] = i
        alog.append(x)
        x = polymul(x, g2, q, f)
    assert x == 1 and len(Klog) == q * q - 1
    tau2 = polymul(tau, tau, q, f)
    e = Klog[tau2]
    ncls = q + 1
    d = e % ncls
    k = (e - d) // ncls
    tau_K = powmod(g2, (q + 1) // 2, q, f)
    m2 = polymul(tau2, polymul(tau_K, tau_K, q, f), q, f)
    cstar = polymul(m2, alog[(-d) % (q * q - 1)], q, f)
    # c* must be in GF(q): fixed by frob1 and a constant
    assert powmod(cstar, q, q, f) == cstar, "c* not in GF(q)"
    assert 0 < cstar < q, "c* not constant"
    chi_cstar = legendre(cstar, q)
    chi2 = legendre(2, q)
    inv2 = (q + 1) // 2
    chi_csh = legendre(cstar * inv2 % q, q)
    # equivalence check: chi(c*) = (-1)^{k+1}
    assert chi_cstar == (1 if (k + 1) % 2 == 0 else -1), "chi(c*) != (-1)^{k+1}"
    halfneg = (chi_csh == -1)
    pred = ((-1) ** k) == chi2
    return dict(q=q, f=f, e=e, d=d, k=k, km2=k % 2, cstar=cstar,
                chi_cstar=chi_cstar, chi2=chi2, chi_csh=chi_csh,
                halfneg=halfneg, pred=pred, qm8=q % 8)

if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]]
    print(f"{'q':>4} {'qm8':>3} {'d':>4} {'k':>4} {'km2':>3} {'chi2':>4} "
          f"{'c*':>5} {'chi(c*)':>7} {'c*/2':>4} {'pred':>4} {'HN':>2}")
    for q in primes:
        r = run(q)
        print(f"{r['q']:>4} {r['qm8']:>3} {r['d']:>4} {r['k']:>4} {r['km2']:>3} "
              f"{r['chi2']:>4} {r['cstar']:>5} {r['chi_cstar']:>7} "
              f"{r['chi_csh']:>4} {str(r['pred']):>5} {str(r['halfneg'])[:1]:>2}")
