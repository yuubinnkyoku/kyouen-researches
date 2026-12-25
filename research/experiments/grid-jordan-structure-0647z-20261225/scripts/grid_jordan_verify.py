#!/usr/bin/env python3
"""
grid_jordan_verify.py -- verification kit for K3242 (provisional number).

Closed-form Jordan structure of the diagonal shift X on A/T for the grid
tensor code T = (x)_r C_r at gcd > 1, any parity, any k >= 2.

New universal claims (proved in the kit README; this script is a
deterministic finite check):

  L1  Unique essential factor: t_r := v2(c_r) = B - b_r, and factor r is
      essential iff t_r < b_r iff 2 b_r > B. At most one essential factor
      exists. Inessential factors act as scalars on every chi-component:
      (1+y_s)^{c_s} = 1 in F_q[y_s]/(y_s^{2^{b_s}}) whenever t_s >= b_s.
      Hence the "mixed monomial" case of K3241's open question is VACUOUS.
  TA' Semisimplicity criterion: X semisimple on A/T  <=>  no bad chi has
      e(chi) >= 2  <=>  [no essential factor] or [essential r* with
      g_s = 1 for all s != r* and every irreducible factor of g_{r*}
      having multiplicity <= 2^{t*}]. An essential factor alone does NOT
      imply non-semisimplicity: (3,4),(1,x+1) is essential yet g_T =
      x^3+1 is squarefree (verified below).
  TB  e(chi) closed form (essential r*): largest Jordan block of X at
      lambda(chi) on the chi-component of A/T is
        2^{b*-t*} (= 2^{v2(D)}) if some v_s > 0 with s != r*,
        ceil(v*/2^{t*})   if v_s = 0 for all s != r* (then v* > 0).
      e_pi = max over bad chi with minpoly(lambda(chi)) = pi.
  TC  Full Jordan structure: K_j(chi) = dim ker(N^j | M_chi/S_chi)
        = a_j * P - max(0, a_j - v*) * Q,
      a_j = min(j*2^{t*}, 2^{b*}), P = prod_{s!=r*} 2^{b_s},
      Q = prod_{s!=r*} (2^{b_s} - v_s); blocks of size >= j: K_j - K_{j-1}.
      dim ker(pi(X)^j | A/T) = sum over ALL chi with minpoly(lambda(chi))
      = pi of K_j(chi) (NO deg-pi factor: extension of scalars to F_q
      preserves F_2-dimensions; each root of pi contributes via its own
      chi-tuples).
  TD  Jump criterion: deg g_T > deg g_char  <=>  essential factor exists AND
      some bad chi has e(chi) >= 2. Always e_pi <= 2^{v2(D)}.

Independent direct side (no use of K3241's lcm machinery or character
formulas): g_T from the nullspace of R -> A/T (x-stability re-verified,
min-degree element, span equality, g_T | x^D+1), e_pi by factoring g_T,
Jordan block counts by kernel dimensions of pi(X)^j on A/T.

stdlib only. Deterministic: no randomness, no clocks in outputs except
elapsed_seconds. Exit 0 iff all checks pass.
"""

import json
import sys
import time
from itertools import product

# ---------------------------------------------------------------------------
# GF(2)[x] arithmetic (polynomials as ints, bit i = coefficient of x^i)
# ---------------------------------------------------------------------------

def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r

def pdeg(a):
    return a.bit_length() - 1

def pdivmod(a, b):
    db = pdeg(b)
    q = 0
    while a and a.bit_length() - 1 >= db and db >= 0:
        s = a.bit_length() - 1 - db
        q ^= 1 << s
        a ^= b << s
    return q, a

def pmod(a, b):
    return pdivmod(a, b)[1]

def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a

def psquarefree_part(f, xpow):
    # rad(f) when supp(f) ⊆ supp(x^xpow + 1): gcd strips multiplicities.
    return pgcd(f, (1 << xpow) | 1)

# ---------------------------------------------------------------------------
# Irreducible polynomials over F_2 (deterministic sparse search + Rabin test)
# ---------------------------------------------------------------------------

_PD_CACHE = {}

def prime_divisors(n):
    if n in _PD_CACHE:
        return _PD_CACHE[n]
    ps = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            ps.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        ps.append(m)
    _PD_CACHE[n] = ps
    return ps

def _is_irreducible(f, L):
    if pdeg(f) != L or (f & 1) == 0:
        return False
    r = 2  # x
    for _ in range(L):
        r = pmod(pmul(r, r), f)
    if r != 2:
        return False
    for p in sorted(prime_divisors(L)):
        r = 2
        for _ in range(L // p):
            r = pmod(pmul(r, r), f)
        if pgcd(f, r ^ 2) != 1:
            return False
    return True

_IRRED_CACHE = {}

def irreducible_of_degree(L):
    if L in _IRRED_CACHE:
        return _IRRED_CACHE[L]
    if L == 1:
        _IRRED_CACHE[1] = 3
        return 3
    for w in (3, 5, 7):
        if w == 3:
            for e in range(1, L):
                f = (1 << L) | (1 << e) | 1
                if _is_irreducible(f, L):
                    _IRRED_CACHE[L] = f
                    return f
        else:
            from itertools import combinations
            for combo in combinations(range(1, L), w - 2):
                f = (1 << L) | 1
                for e in combo:
                    f |= 1 << e
                if _is_irreducible(f, L):
                    _IRRED_CACHE[L] = f
                    return f
    raise RuntimeError("no irreducible of degree %d found" % L)

# ---------------------------------------------------------------------------
# F_{2^L} arithmetic
# ---------------------------------------------------------------------------

_FIELD_CACHE = {}

class Field:
    def __init__(self, L):
        if L in _FIELD_CACHE:
            self.__dict__ = _FIELD_CACHE[L].__dict__
            return
        self.L = L
        self.P = irreducible_of_degree(L)
        self.mask = (1 << L) - 1
        self._gen = None
        self._mp = {}
        _FIELD_CACHE[L] = self

    def mul(self, a, b):
        return pmod(pmul(a & self.mask, b & self.mask), self.P)

    def add(self, a, b):
        return (a ^ b) & self.mask

    def pow(self, a, e):
        r = 1
        a &= self.mask
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def inv(self, a):
        return self.pow(a, (1 << self.L) - 2)

    def generator(self):
        if self._gen is not None:
            return self._gen
        order = (1 << self.L) - 1
        ps = prime_divisors(order)
        for c in range(2, order):
            if all(self.pow(c, order // p) != 1 for p in ps):
                self._gen = c
                return c
        raise RuntimeError("no generator")

    def mu(self, m):
        """All m-th roots of unity (m odd, m | 2^L - 1), deterministic."""
        if m == 1:
            return [1]
        order = (1 << self.L) - 1
        g = self.generator()
        h = self.pow(g, order // m)
        out = [1]
        cur = 1
        for _ in range(1, m):
            cur = self.mul(cur, h)
            out.append(cur)
        return out

    def eval_poly(self, f, alpha):
        """Evaluate F_2-poly f (int) at alpha."""
        v = 0
        pw = 1
        while f:
            if f & 1:
                v = self.add(v, pw)
            pw = self.mul(pw, alpha)
            f >>= 1
        return v

    def minpoly(self, alpha):
        """Minimal polynomial of alpha over F_2 (monic, as int)."""
        if alpha in self._mp:
            return self._mp[alpha]
        if alpha == 0:
            r = 2
        elif alpha == 1:
            r = 3
        else:
            piv = {}
            d = 0
            cur = 1
            r = None
            while True:
                v = cur
                c = 1 << d
                while v:
                    p = v.bit_length() - 1
                    if p in piv:
                        v ^= piv[p][0]
                        c ^= piv[p][1]
                    else:
                        break
                if v == 0:
                    r = c
                    break
                piv[p] = (v, c)
                d += 1
                cur = self.mul(cur, alpha)
                if d > self.L:
                    raise RuntimeError("minpoly failed")
        self._mp[alpha] = r
        return r

# ---------------------------------------------------------------------------
# GF(2) bitset linear algebra (vectors as ints; pivots at HIGHEST set bit)
# ---------------------------------------------------------------------------

def rref_highest(rows):
    """Fully reduced row echelon, pivots at highest set bit, pivot list
    sorted descending."""
    ech = []
    pivots = []
    for r in rows:
        if not r:
            continue
        for p, e in zip(pivots, ech):
            if (r >> p) & 1:
                r ^= e
        if r:
            p = r.bit_length() - 1
            idx = 0
            while idx < len(pivots) and pivots[idx] > p:
                idx += 1
            pivots.insert(idx, p)
            ech.insert(idx, r)
            for i in range(len(ech)):
                if i != idx and (ech[i] >> p) & 1:
                    ech[i] ^= r
    return ech, pivots

def reduce_vs(r, pivots, ech):
    for p, e in zip(pivots, ech):
        if (r >> p) & 1:
            r ^= e
    return r

def nullspace(rows, width):
    """Basis of {f: XOR of rows selected by f == 0}, f as width-bit int."""
    aug = [(r << width) | (1 << i) for i, r in enumerate(rows)]
    pivots = []
    ech = []
    for a in aug:
        for p, e in zip(pivots, ech):
            if (a >> p) & 1:
                a ^= e
        if a:
            pivots.append(a.bit_length() - 1)
            ech.append(a)
            # light re-reduction to keep echelon consistent
            for i in range(len(ech) - 1):
                if (ech[i] >> pivots[-1]) & 1:
                    ech[i] ^= ech[-1]
    ker = [a & ((1 << width) - 1) for a in ech if (a >> width) == 0]
    return rref_highest(ker)[0]

def rank_rows(rows):
    return len(rref_highest(rows)[0])

def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm_int(a, b):
    return a // gcd_int(a, b) * b

def v2(n):
    return (n & -n).bit_length() - 1

def odd_part(n):
    return n >> v2(n)

def mult_order(a, m):
    if m == 1:
        return 1
    r = 1
    cur = a % m
    while cur != 1:
        cur = (cur * a) % m
        r += 1
        if r > m:
            raise RuntimeError("order failed")
    return r

# ---------------------------------------------------------------------------
# Polynomial factorization helpers (via roots in F_{2^L})
# ---------------------------------------------------------------------------

def factor_xn_plus_1(n):
    """dict pi -> multiplicity for x^n+1 over F_2 (n = 2^b * n')."""
    b = v2(n)
    np_ = odd_part(n)
    if np_ == 1:
        return {3: 1 << b}
    L = mult_order(2, np_)
    fld = Field(L)
    pis = {3: 1 << b}
    for alpha in fld.mu(np_):
        if alpha == 1:
            continue
        pis[fld.minpoly(alpha)] = 1 << b
    return pis

def divisors_xn_plus_1(n, cap=7):
    fac = factor_xn_plus_1(n)
    items = sorted(fac.items(), key=lambda kv: (pdeg(kv[0]), kv[0]))
    divs = [1]
    for pi, m in items:
        pw = [1]
        for _ in range(m):
            pw.append(pmul(pw[-1], pi))
        divs = [pmul(d, p) for d in divs for p in pw]
        if len(divs) > 512:
            step = max(1, len(divs) // 512)
            divs = divs[::step]
    divs = sorted(set(divs), key=lambda f: (pdeg(f), f))
    if len(divs) > cap:
        out = []
        for i in range(cap):
            out.append(divs[(i * (len(divs) - 1)) // (cap - 1)])
        divs = sorted(set(out), key=lambda f: (pdeg(f), f))
    return divs

def factor_code_poly(g, npr, fld, mu_r):
    """dict pi -> multiplicity for g | x^n+1 (n' = odd part)."""
    if g == 1:
        return {}
    rad = psquarefree_part(g, npr)
    pis = set()
    if bin(rad).count("1") % 2 == 0:
        pis.add(3)
    if npr > 1:
        for alpha in mu_r:
            if alpha == 1:
                continue
            if fld.eval_poly(rad, alpha) == 0:
                pis.add(fld.minpoly(alpha))
    out = {}
    rem = g
    for pi in sorted(pis):
        e = 0
        while pmod(rem, pi) == 0:
            rem = pdivmod(rem, pi)[0]
            e += 1
        if e:
            out[pi] = e
    if rem != 1:
        raise RuntimeError("factorization incomplete")
    return out

# ---------------------------------------------------------------------------
# Case
# ---------------------------------------------------------------------------

class Case:
    def __init__(self, ns, gs):
        self.ns = list(ns)
        self.gs = list(gs)
        self.k = len(ns)
        self.N = 1
        for n in ns:
            self.N *= n
        self.cs = [self.N // n for n in ns]
        self.bs = [v2(n) for n in ns]
        self.npr = [odd_part(n) for n in ns]
        self.B = sum(self.bs)
        self.D = 1
        for n, c in zip(ns, self.cs):
            self.D = lcm_int(self.D, n // gcd_int(n, c))

    def strides(self):
        st = []
        acc = 1
        for n in self.ns:
            st.append(acc)
            acc *= n
        return st

    def build(self):
        N = self.N
        st = self.strides()
        self.xmap = []
        for idx in range(N):
            out = 0
            for r in range(self.k):
                i = (idx // st[r]) % self.ns[r]
                out += ((i + self.cs[r]) % self.ns[r]) * st[r]
            self.xmap.append(out)
        # per-factor code bases (echelon of {g x^j})
        cbases = []
        for r in range(self.k):
            n = self.ns[r]
            mod = (1 << n) | 1
            v = pmod(self.gs[r], mod)
            basis = []
            for _ in range(n):
                basis.append(v)
                v = pmod(pmul(v, 2), mod)
            cbases.append(rref_highest([b for b in basis if b])[0])
        # tensor basis of T
        acc = [1]
        for r in range(self.k):
            new = []
            for v in acc:
                for cvec in cbases[r]:
                    w = 0
                    for b in range(self.ns[r]):
                        if (cvec >> b) & 1:
                            w |= v << (b * st[r])
                    new.append(w)
            acc = new
        self.tech, self.tpiv = rref_highest(acc)
        self.dimT = len(self.tech)
        self.nonpiv = [i for i in range(N) if i not in set(self.tpiv)]
        self.q = N - self.dimT
        self.pos = {i: j for j, i in enumerate(self.nonpiv)}

    def reduce_in_T(self, v):
        return reduce_vs(v, self.tpiv, self.tech)

    def psi_column(self, j):
        st = self.strides()
        out = 0
        for r in range(self.k):
            out += ((j * self.cs[r]) % self.ns[r]) * st[r]
        return 1 << out

    def compute_gT(self):
        N = self.N
        mask = (1 << N) - 1
        cols = [self.reduce_in_T(self.psi_column(j)) for j in range(N)]
        ker = nullspace(cols, N)
        self.dimker = len(ker)
        kech, kpiv = rref_highest(ker)
        stable = True
        for r0 in kech:
            sh = ((r0 << 1) & mask) | ((r0 >> (N - 1)) & 1)
            if reduce_vs(sh, kpiv, kech) != 0:
                stable = False
                break
        self.xstable = stable
        if not kech:
            # zero ideal: g_T = x^N + 1 (degree N, dim ker = 0)
            self.gT = (1 << N) | 1
            self.span_ok = True
        else:
            self.gT = kech[-1]  # min-degree element (smallest pivot)
            span_ok = True
            v = self.gT
            for _ in range(N):
                v = ((v << 1) & mask) | ((v >> (N - 1)) & 1)
                if reduce_vs(v, kpiv, kech) != 0:
                    span_ok = False
                    break
            self.span_ok = span_ok
        self.gT_divides = (pmod((1 << self.D) | 1, self.gT) == 0
                           if self.gT > 1 else True)

    def factor_gT(self, fld, mus_all):
        if self.gT == 1:
            return {}
        Dp = odd_part(self.D)
        rad = psquarefree_part(self.gT, Dp)
        pis = set()
        if bin(rad).count("1") % 2 == 0:
            pis.add(3)
        for alpha in mus_all:
            if alpha == 1:
                continue
            if fld.eval_poly(rad, alpha) == 0:
                pis.add(fld.minpoly(alpha))
        out = {}
        rem = self.gT
        for pi in sorted(pis):
            e = 0
            while pmod(rem, pi) == 0:
                rem = pdivmod(rem, pi)[0]
                e += 1
            if e:
                out[pi] = e
        self.rad_complete = (rem == 1)
        return out

    def Xbar_columns(self):
        cols = []
        for i in self.nonpiv:
            v = self.xmap[i]
            red = self.reduce_in_T(1 << v)
            c = 0
            for b in self.nonpiv:
                if (red >> b) & 1:
                    c |= 1 << self.pos[b]
            cols.append(c)
        return cols

    def jordan_direct(self, pis, extra=1):
        """K_j = dim ker(pi(X)^j on A/T) for j = 1..e+extra, per pi."""
        if self.q == 0:
            return {}
        Xc = self.Xbar_columns()
        q = self.q
        out = {}
        for pi, e in sorted(pis.items()):
            Mp = [0] * q
            cur = [1 << i for i in range(q)]
            coeff = pi
            t = 0
            while coeff:
                if t > 0:
                    newc = []
                    for v in cur:
                        acc = 0
                        while v:
                            b = v.bit_length() - 1
                            acc ^= Xc[b]
                            v ^= 1 << b
                        newc.append(acc)
                    cur = newc
                if coeff & 1:
                    for i in range(q):
                        Mp[i] ^= cur[i]
                coeff >>= 1
                t += 1
            Ks = []
            cur = [1 << i for i in range(q)]
            for _ in range(e + extra):
                newc = []
                for v in cur:
                    acc = 0
                    while v:
                        b = v.bit_length() - 1
                        acc ^= Mp[b]
                        v ^= 1 << b
                    newc.append(acc)
                cur = newc
                Ks.append(q - rank_rows(cur))
            out[pi] = Ks
        return out

# ---------------------------------------------------------------------------
# Closed-form side
# ---------------------------------------------------------------------------

def Kj_pred(P, Q, vstar, bstar, tstar, j):
    aj = min(j << tstar, 1 << bstar)
    return aj * P - max(0, aj - vstar) * Q

def closed_form(case, fld, mus_all):
    k = case.k
    bs, B = case.bs, case.B
    cs = case.cs
    bmax = max(bs)
    rstar = bs.index(bmax) if 2 * bmax > B else None
    essential = rstar is not None
    tstar = B - bmax if essential else None
    vfac = case._vfac
    mus_r = case._mu_r
    e_pred = {}
    lam_data = {}
    bad_exists_e2 = False
    n_bad = 0
    for chi in product(*[range(len(m)) for m in mus_r]):
        zetas = [mus_r[r][chi[r]] for r in range(k)]
        vs = [vfac[r].get(fld.minpoly(zetas[r]), 0) for r in range(k)]
        if not any(vs):
            continue
        n_bad += 1
        lam = 1
        for r in range(k):
            lam = fld.mul(lam, fld.pow(zetas[r], cs[r]))
        pi_lam = fld.minpoly(lam)
        if essential:
            vstar = vs[rstar]
            if any(vs[s] > 0 for s in range(k) if s != rstar):
                e_chi = 1 << (bs[rstar] - tstar)
            else:
                e_chi = (vstar + (1 << tstar) - 1) >> tstar
            P = 1
            Q = 1
            for s in range(k):
                if s == rstar:
                    continue
                P <<= bs[s]
                Q *= (1 << bs[s]) - vs[s]
            lam_data.setdefault(lam, []).append((P, Q, vstar, bs[rstar], tstar))
        else:
            e_chi = 1
            dimM = 1 << B
            dimS = 1
            for r in range(k):
                dimS *= (1 << bs[r]) - vs[r]
            lam_data.setdefault(lam, []).append(("ss", dimM - dimS))
        if e_chi >= 2:
            bad_exists_e2 = True
        if pi_lam in e_pred:
            e_pred[pi_lam] = max(e_pred[pi_lam], e_chi)
        else:
            e_pred[pi_lam] = e_chi
    return {"essential": essential, "rstar": rstar, "tstar": tstar,
            "e_pred": e_pred, "lam_data": lam_data,
            "bad_exists_e2": bad_exists_e2, "n_bad": n_bad}

# ---------------------------------------------------------------------------
# L1 mechanism spot checks over F_{2^L}
# ---------------------------------------------------------------------------

def poly_pow_local(fld, e, bound):
    """(1+y)^e mod y^bound, coefficients over F_q."""
    if bound <= 1:
        return [1]
    r = [1] + [0] * (bound - 1)
    b = [1] + [0] * (bound - 1)
    b[1] = 1  # 1 + y
    while e:
        if e & 1:
            r = _pmulc(fld, r, b, bound)
        b = _pmulc(fld, b, b, bound)
        e >>= 1
    return r

def _pmulc(fld, a, b, bound):
    out = [0] * min(bound, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y and i + j < bound:
                    out[i + j] = fld.add(out[i + j], fld.mul(x, y))
    return out + [0] * (bound - len(out))

def L1_spot_check(case, fld, max_chi=3, do_rank=True):
    """For the first bad chi-tuples: verify
    (i) (1+y_s)^{c_s} = 1 for every inessential s,
    (ii) essential: Z = X - lambda has all monomials with y_{r*}-exponent
        >= 2^{t*} and min exponent exactly 2^{t*} (unit normal form),
    (iv) small cases: rank of mult-by-Z equals dim ideal(y_{r*}^{2^{t*}})."""
    k = case.k
    bs = case.bs
    B = case.B
    bmax = max(bs)
    rstar = bs.index(bmax) if 2 * bmax > B else None
    tstar = B - bmax if rstar is not None else None
    mus_r = case._mu_r
    vfac = case._vfac
    results = []
    count = 0
    for chi in product(*[range(len(m)) for m in mus_r]):
        zetas = [mus_r[r][chi[r]] for r in range(k)]
        if not any(vfac[r].get(fld.minpoly(zetas[r]), 0) for r in range(k)):
            continue
        count += 1
        if count > max_chi:
            break
        ok = True
        # (i) inessential factors act trivially
        for s in range(k):
            if rstar is not None and s == rstar:
                continue
            bound = 1 << bs[s]
            f = poly_pow_local(fld, case.cs[s], bound)
            if f != [1] + [0] * (bound - 1):
                ok = False
        if rstar is None:
            results.append(ok)
            continue
        # (ii) essential factor normal form
        bound = 1 << bmax
        f = poly_pow_local(fld, case.cs[rstar], bound)
        Zc = list(f)
        Zc[0] = fld.add(Zc[0], 1)
        lo = None
        for i in range(bound):
            if Zc[i]:
                lo = i
                break
        if lo != (1 << tstar):
            ok = False
        # cross terms with other factors must be absent: X = lambda*(1+y)^{c*}
        # is equivalent to (i); Z support check above is per-factor.
        # (iv) rank check on the full tensor component (small cases)
        if do_rank and (1 << B) <= 64:
            lam = 1
            for r in range(k):
                lam = fld.mul(lam, fld.pow(zetas[r], case.cs[r]))
            per = []
            for r in range(k):
                bnd = 1 << bs[r]
                fr = poly_pow_local(fld, case.cs[r], bnd)
                zc = fld.pow(zetas[r], case.cs[r])
                per.append([fld.mul(zc, fr[i]) for i in range(bnd)])
            vec, dims, strides = tensor_element(fld, per, bs, k)
            Z = list(vec)
            Z[0] = fld.add(Z[0], lam)
            total = 1
            for d in dims:
                total *= d
            images = []
            for idx in range(total):
                mono = []
                rem = idx
                for r in range(k - 1, -1, -1):
                    mono.insert(0, rem // strides[r])
                    rem %= strides[r]
                images.append(mono_mul(fld, Z, mono, dims, strides, total, k))
            rk = field_rank(fld, images, total)
            dim_ideal = (dims[rstar] - (1 << tstar))
            for r in range(k):
                if r != rstar:
                    dim_ideal *= dims[r]
            if rk != dim_ideal:
                ok = False
        results.append(ok)
    return results

def tensor_element(fld, per_factor, bs, k):
    dims = [1 << b for b in bs]
    strides = []
    acc = 1
    for d in dims:
        strides.append(acc)
        acc *= d
    total = acc
    vec = [0] * total
    # dense tensor of per-factor coefficient lists
    cur = {(): 1}
    for r in range(k):
        new = {}
        f = per_factor[r]
        for mono, co in cur.items():
            if co == 0:
                continue
            for i, c in enumerate(f):
                if c == 0:
                    continue
                key = mono + (i,)
                new[key] = fld.add(new.get(key, 0), fld.mul(co, c))
        cur = new
    for mono, co in cur.items():
        idx = 0
        for r in range(k):
            idx += mono[r] * strides[r]
        vec[idx] = co
    return vec, dims, strides

def mono_mul(fld, Zv, mono, dims, strides, total, k):
    out = [0] * total
    for idx, co in enumerate(Zv):
        if co == 0:
            continue
        rem = idx
        tgt = [0] * k
        okm = True
        for r in range(k - 1, -1, -1):
            e = rem // strides[r]
            rem -= e * strides[r]
            ne = e + mono[r]
            if ne >= dims[r]:
                okm = False
                break
            tgt[r] = ne
        if not okm:
            continue
        tidx = sum(tgt[r] * strides[r] for r in range(k))
        out[tidx] = fld.add(out[tidx], co)
    return out

def field_rank(fld, vecs, d):
    piv = {}
    rank = 0
    for v in vecs:
        w = list(v)
        for pos in sorted(piv.keys(), reverse=True):
            if w[pos]:
                c = w[pos]
                row = piv[pos]
                for i in range(d):
                    if row[i]:
                        w[i] = fld.add(w[i], fld.mul(c, row[i]))
        pos = -1
        for i in range(d - 1, -1, -1):
            if w[i]:
                pos = i
                break
        if pos >= 0:
            inv = fld.inv(w[pos])
            piv[pos] = [fld.mul(x, inv) for x in w]
            rank += 1
    return rank

# ---------------------------------------------------------------------------
# Case lists
# ---------------------------------------------------------------------------

LENGTH_TUPLES = [
    (2, 2), (2, 6), (2, 10), (2, 14), (2, 18), (2, 22),
    (4, 4), (4, 12), (6, 6), (8, 8), (12, 12), (6, 12),
    (2, 2, 2), (2, 2, 4), (2, 4, 4), (2, 4, 8), (2, 8, 8),
    (4, 4, 4), (4, 4, 8), (2, 6, 6), (2, 2, 6), (6, 12),
    (2, 2, 2, 2), (2, 2, 2, 4), (2, 2, 2, 2, 2), (2, 2, 3, 3),
    (2, 2, 2, 3), (2, 2, 4, 8), (4, 4, 4, 4), (2, 2, 4, 4),
    (2, 2, 2, 2, 4), (4, 8, 8), (2, 4, 4, 8), (16, 16),
    (2, 4), (2, 8), (2, 12), (2, 16), (2, 20), (2, 24), (2, 28), (2, 32),
    (3, 4), (3, 6), (3, 8), (3, 12), (3, 16), (4, 6), (4, 8), (4, 16),
    (8, 12), (8, 16), (2, 2, 8), (2, 2, 16), (2, 4, 16),
    (2, 3, 4), (2, 3, 8), (2, 3, 12), (2, 5, 4), (2, 5, 8),
    (3, 3, 4), (3, 3, 8), (5, 5, 4), (3, 4, 8), (2, 2, 2, 8),
    (2, 3, 3, 4), (3, 3, 3, 4), (3, 3, 3, 3),
    (4, 3), (4, 5), (4, 9), (8, 3), (8, 5), (8, 9), (16, 3), (16, 5),
    (32, 3), (4, 15), (8, 15), (2, 2, 2, 16), (3, 3, 16), (3, 4, 16),
    (2, 6, 8), (4, 6, 8), (3, 6, 12), (2, 2, 32), (16, 8),
    (2, 3), (3, 5), (3, 9), (5, 15), (3, 15), (9, 9), (5, 5), (3, 3, 9),
    (7, 21), (3, 3, 3), (3, 7), (5, 7), (9, 5), (7, 9), (5, 5, 5),
    (5, 10), (7, 14), (9, 6), (9, 18), (5, 20), (3, 24), (21, 4), (15, 6),
    (4, 10), (4, 14), (8, 6), (8, 10), (8, 24), (5, 6), (5, 12), (6, 7),
    (7, 8), (7, 16), (9, 8), (9, 16), (11, 4), (11, 8), (8, 15), (15, 16),
    (17, 2), (17, 4), (31, 2), (31, 4), (8, 21), (2, 33), (3, 33),
    (3, 4, 4), (2, 3, 16),
]

JORDAN_MAX_N = 128

L1_SPOTS = [
    ((2, 4), [0b11, 1]),
    ((2, 4), [1, 0b11]),
    ((2, 4), [0b11, 0b11]),
    ((2, 8), [1, 0b1111]),  # (x+1)^3
    ((2, 8), [0b11, 0b11]),
    ((2, 16), [1, None]),   # None -> (x+1)^13, patched below
    ((4, 8), [0b11, 0b11]),
    ((3, 4), [1, 0b11]),
    ((3, 6), [0b11, 0b11]),
    ((4, 6), [0b11, 0b11]),
    ((2, 12), [0b11, 1]),
    ((2, 2, 8), [1, 1, 0b11]),
    ((2, 4, 8), [0b11, 1, 1]),
    ((8, 8), [0b11, 0b11]),
    ((4, 4), [0b11, 0b11]),
    ((3, 8), [1, 0b11]),
    ((3, 16), [1, 0b1111]),
    ((5, 6), [0b11, 0b11]),
    ((6, 7), [0b11, 1]),
    ((2, 2, 16), [1, 1, 0b11]),
    ((2, 2, 16), [1, 1, 0b1111]),
    ((2, 2, 2, 16), [1, 1, 1, 0b11]),
]

def code_combos(ns, per_cap=8, total_cap=12):
    div_lists = [divisors_xn_plus_1(n, cap=per_cap) for n in ns]
    all1 = tuple(1 for _ in ns)
    allfull = tuple((1 << n) | 1 for n in ns)
    combos = [all1, allfull]
    seen = {all1, allfull}
    ranges = [range(len(d)) for d in div_lists]
    total = 1
    for r in ranges:
        total *= len(r)
    idxs = set()
    if total <= 20:
        for c in product(*ranges):
            idxs.add(c)
    else:
        m = min(total, 40)
        for i in range(m):
            x = (i * (total - 1)) // (m - 1) if m > 1 else 0
            c = []
            for r in reversed(ranges):
                c.insert(0, x % len(r))
                x //= len(r)
            idxs.add(tuple(c))
    for c in sorted(idxs):
        gtup = tuple(div_lists[r][c[r]] for r in range(len(ns)))
        if gtup not in seen:
            seen.add(gtup)
            combos.append(gtup)
        if len(combos) >= total_cap:
            break
    return combos

def prepare_case(case, fld, mus_all):
    case._mu_r = []
    for r in range(case.k):
        npr = case.npr[r]
        case._mu_r.append([a for a in mus_all if fld.pow(a, npr) == 1])
    case._vfac = [factor_code_poly(case.gs[r], case.npr[r], fld,
                                   case._mu_r[r]) for r in range(case.k)]

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    t0 = time.time()
    results = {
        "kit": "grid-jordan-structure",
        "failed_cases": [],
        "census": {"jump_cases": [], "n_jump": 0, "e_histogram": {}},
        "class_counts": {"essential": 0, "no_essential_even": 0,
                         "odd_semisimple": 0},
        "l1_spots": [],
        "worked_examples": [],
        "aggregate": {},
    }
    tuples = sorted(set(tuple(sorted(t)) for t in LENGTH_TUPLES))
    field_cache = {}
    cases = []
    for nt in tuples:
        N = 1
        for n in nt:
            N *= n
        if N > 256:
            continue
        M_odd = 1
        for n in nt:
            M_odd = lcm_int(M_odd, odd_part(n))
        L = mult_order(2, M_odd) if M_odd > 1 else 1
        if L > 16:
            continue
        for gs in code_combos(nt):
            cases.append((nt, tuple(gs), M_odd, L))

    n_cases = 0
    n_pass = 0
    n_jordan = 0
    n_e_checks = 0
    n_support = 0
    n_semi = 0
    n_jump = 0
    n_tight = 0
    n_below = 0
    e_hist = {}

    for (nt, gs, M_odd, L) in cases:
        case = Case(nt, gs)
        fld = field_cache.get(L)
        if fld is None:
            fld = Field(L)
            field_cache[L] = fld
        mus_all = fld.mu(M_odd) if M_odd > 1 else [1]
        prepare_case(case, fld, mus_all)
        case.build()
        case.compute_gT()
        n_cases += 1
        ok = True
        fails = []
        if not case.xstable:
            ok = False; fails.append("xstable")
        if not case.span_ok:
            ok = False; fails.append("span")
        if not case.gT_divides:
            ok = False; fails.append("gT|x^D+1")
        if case.dimker != case.N - pdeg(case.gT):
            ok = False; fails.append("dimker")
        if not getattr(case, "rad_complete", True) and case.gT != 1:
            ok = False; fails.append("rad_complete")

        pis_direct = case.factor_gT(fld, mus_all)
        cf = closed_form(case, fld, mus_all)

        supp_d = set(pis_direct)
        supp_p = set(cf["e_pred"])
        n_support += 1
        if supp_d != supp_p:
            ok = False; fails.append("support")
        for pi in sorted(supp_d & supp_p):
            n_e_checks += 1
            if pis_direct[pi] != cf["e_pred"][pi]:
                ok = False; fails.append("e_pi:%d" % pi)

        essential = cf["essential"]
        sqfree = all(e <= 1 for e in pis_direct.values())
        if case.B == 0:
            results["class_counts"]["odd_semisimple"] += 1
        elif essential:
            results["class_counts"]["essential"] += 1
        else:
            results["class_counts"]["no_essential_even"] += 1
        n_semi += 1
        semi_pred = not (essential and cf["bad_exists_e2"])
        if sqfree != semi_pred:
            ok = False; fails.append("semisimple-criterion")
        if case.q == 0:
            results["class_counts"]["trivial_AT"] = \
                results["class_counts"].get("trivial_AT", 0) + 1
        if essential and sqfree and case.q > 0:
            results["class_counts"]["essential_semisimple"] = \
                results["class_counts"].get("essential_semisimple", 0) + 1
            ess = results["census"].setdefault(
                "essential_semisimple_examples", [])
            if len(ess) < 10:
                ess.append({"n": list(nt),
                            "gdeg": [pdeg(g) for g in gs],
                            "b": case.bs, "B": case.B, "tstar": cf["tstar"],
                            "D": case.D})

        v2D = v2(case.D)
        rad = psquarefree_part(case.gT, odd_part(case.D)) if case.gT != 1 else 1
        jump = pdeg(case.gT) > pdeg(rad)
        n_jump += 1
        if jump != (essential and cf["bad_exists_e2"]):
            ok = False; fails.append("jump-criterion")
        for pi, e in pis_direct.items():
            if e > (1 << v2D):
                ok = False; fails.append("e<=2^v2(D)")
            if e > 1:
                e_hist[e] = e_hist.get(e, 0) + 1
                if e == (1 << v2D):
                    n_tight += 1
                else:
                    n_below += 1
        if jump:
            results["census"]["n_jump"] += 1
            if len(results["census"]["jump_cases"]) < 125:
                results["census"]["jump_cases"].append({
                    "n": list(nt), "gdeg": [pdeg(g) for g in gs],
                    "b": case.bs, "B": case.B, "D": case.D,
                    "gT_deg": pdeg(case.gT), "gchar_deg": pdeg(rad),
                    "e": {str(pi): e for pi, e in sorted(pis_direct.items())},
                })

        if case.N <= JORDAN_MAX_N and case.q > 0:
            jd = case.jordan_direct(pis_direct)
            for pi, Ks in sorted(jd.items()):
                lam_list = []
                for alpha in mus_all:
                    if fld.minpoly(alpha) == pi:
                        lam_list.extend(cf["lam_data"].get(alpha, []))
                for j in range(1, len(Ks) + 1):
                    pred = 0
                    for item in lam_list:
                        if item[0] == "ss":
                            pred += item[1]
                        else:
                            P, Q, vstar, bstar, tstar = item
                            pred += Kj_pred(P, Q, vstar, bstar, tstar, j)
                    if Ks[j - 1] != pred:
                        ok = False; fails.append("Kj:%d:%d" % (pi, j))
                n_jordan += 1
        if ok:
            n_pass += 1
        else:
            results["failed_cases"].append({
                "n": list(nt), "gdeg": [pdeg(g) for g in gs],
                "reasons": fails[:8]})

    # ---- L1 spot checks ----
    n_l1 = 0
    n_l1_pass = 0
    for (nt, gs0) in L1_SPOTS:
        nt = tuple(sorted(nt))
        gs = list(gs0)
        if gs[1] is None and nt == (2, 16):
            g13 = 1
            for _ in range(13):
                g13 = pmul(g13, 3)
            gs = [1, g13]
        N = 1
        for n in nt:
            N *= n
        if N > 256:
            continue
        M_odd = 1
        for n in nt:
            M_odd = lcm_int(M_odd, odd_part(n))
        L = mult_order(2, M_odd) if M_odd > 1 else 1
        if L > 16:
            continue
        fld = field_cache.get(L) or Field(L)
        field_cache[L] = fld
        mus_all = fld.mu(M_odd) if M_odd > 1 else [1]
        case = Case(nt, gs)
        prepare_case(case, fld, mus_all)
        if (1 << case.B) > 64:
            continue
        res = L1_spot_check(case, fld)
        n_l1 += len(res)
        n_l1_pass += sum(1 for x in res if x)
        results["l1_spots"].append({
            "n": list(nt), "gdeg": [pdeg(g) for g in gs],
            "n_chi": len(res), "all_pass": all(res) if res else True})

    # ---- worked examples (K3241 README regression) ----
    we = []
    ex1 = Case((2, 4), [0b11, 1]); ex1.build(); ex1.compute_gT()
    we.append({"case": "(2,4),(x+1,1)", "expected": "0b101",
               "got": bin(ex1.gT), "pass": ex1.gT == 0b101})
    g13 = 1
    for _ in range(13):
        g13 = pmul(g13, 3)
    ex2 = Case((2, 16), [1, g13]); ex2.build(); ex2.compute_gT()
    we.append({"case": "(2,16),(1,(x+1)^13)", "expected": "0xff",
               "got": hex(ex2.gT), "pass": ex2.gT == 0xFF})
    ex3 = Case((2, 24), [0b11, 1]); ex3.build(); ex3.compute_gT()
    we.append({"case": "(2,24),(x+1,1)", "expected": "0x1001",
               "got": hex(ex3.gT), "pass": ex3.gT == ((1 << 12) | 1)})
    results["worked_examples"] = we
    we_all = all(w["pass"] for w in we)

    elapsed = time.time() - t0
    results["census"]["e_histogram"] = e_hist
    results["aggregate"] = {
        "cases": n_cases, "cases_pass": n_pass,
        "support_checks": n_support, "e_pi_checks": n_e_checks,
        "semisimple_checks": n_semi, "jump_checks": n_jump,
        "jordan_pi_checks": n_jordan,
        "l1_chi_checks": n_l1, "l1_chi_pass": n_l1_pass,
        "tight_e_count": n_tight, "below_e_count": n_below,
        "worked_examples_pass": we_all,
        "elapsed_seconds": round(elapsed, 3),
    }
    all_pass = (n_pass == n_cases and n_l1 == n_l1_pass and we_all
                and not results["failed_cases"])
    results["all_pass"] = all_pass

    out_path = sys.argv[1] if len(sys.argv) > 1 else "grid_jordan_verify.json"
    with open(out_path, "w") as f:
        json.dump(results, f, sort_keys=True, indent=1)
    print("cases=%d pass=%d fail=%d jordan_pi=%d e_pi=%d l1=%d/%d worked=%s"
          % (n_cases, n_pass, len(results["failed_cases"]), n_jordan,
             n_e_checks, n_l1_pass, n_l1, we_all))
    if not all_pass:
        print("FAILED (first 12):")
        for fc in results["failed_cases"][:12]:
            print("  ", fc)
        for s in results["l1_spots"]:
            if not s["all_pass"]:
                print("  L1:", s)
    print("RESULT: %s" % ("ALL PASS" if all_pass else "FAIL"))
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())
