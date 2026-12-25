#!/usr/bin/env python3
"""grid_kernel_orbit_generators_complement_verify.py -- K3245 kit verifier.

Claims verified (all universal, any k >= 2, any parity, any divisors g_r).
Setting (K3238/K3239): ns = (n_1..n_k), N = prod n_r, C_r = cyclic_{n_r}(g_r),
cof_r = (x^n_r+1)/g_r, h_r = (x^N+1)/(x^n_r+1), W_r = deg cof_r,
M = C_1 x ... x C_k (coefficient model: a in F2[x]/(cof_r) represents a*g_r),
mu: M -> F2[x]/(x^N+1), (a_r) |-> sum_r a_r g_r h_r, K = ker mu, tau = x.

  ORB  (tau-orbit census of K, resolves K3239 open "orbit structure")
       For c in K with annihilator (A(c)), A(c) | H = ann(K):
         |orbit_tau(c)| = ord(x mod A(c)).
       The annihilator-exact counts factor per irreducible phi:
         N(A) = prod_phi N_phi(a_phi),  N_phi(0) = 1,
         N_phi(a) = 2^(deg phi * sum_i min(a-1, c_i))
                    * (2^(deg phi * #{i: c_i >= a}) - 1)   (a >= 1),
       where (c_i) = invariant factors of K^phi = the multiset
       {v_phi,r} with one maximum removed (K3239), zeros dropped.
       Hence the full cycle type of the permutation tau|_K is
         #{cycles of length ord(x mod A)} = N(A) / ord(x mod A)
       for every divisor A of H.  Corollaries (all checked):
         sum_A N(A) = 2^(dim K);
         N(A) = 0 mod ord(x mod A)  (integrality);
         #orbits = sum_A N(A)/ord(x mod A) = Burnside average;
         tau = id on K  <=>  all cycles length 1  <=>  H | x+1.

  GEN  (minimal generator count + explicit construction, resolves
        K3239 open "generators")
       min #generators of K as F2[x]-module
         = max_phi max(0, #{r : v_{phi,r} > 0} - 1).
       Explicit generators (per phi, r != r*(phi), v_{phi,r} > 0):
         k_{phi,r} has coefficient vector
           a_r     = e_phi(r)   (CRT idempotent of F2[x]/(cof_r)),
           a_{r*}  = e_phi(r*) * t,
           t = u_r * phi^(v_{r*}-v_r) * u_{r*}^{-1}  mod phi^{v_{r*}},
         u_r = unit part of g_r h_r = (x^N+1)/cof_r at phi
               (u_r = (g_r h_r)/phi^{M_phi - v_r} mod phi^{v_r}).
       These k_{phi,r} generate K^phi; batching across phi by index
       (g_j = XOR of the j-th per-phi generators) gives exactly
       max_phi n_phi global generators.  Minimality by Nakayama:
       dim_{F2} K^phi / phi K^phi = deg phi * n_phi.

  SPL  (tau-invariant complement / equivariant section, resolves
        K3239 open "tau-invariant complement")
       Let L = lcm(cof_r), u = (x^N+1)/L, G = im mu = ideal(u).
       The "argmax selector" m in M with
         a_r = XOR of e_phi(r) over {phi : r*(phi) = r}  (phi | L)
       satisfies mu(m) = w with gcd(w, x^N+1) = u, ann(m) = (L) =
       ann(w).  Hence sigma: G -> M, x^i w |-> x^i m is a well-defined
       F2[x]-module map (tau-equivariant section) with mu o sigma = id;
       P = im sigma is tau-invariant, M = K (+) P (internal direct
       sum), P = F2[x]/(L) = G as modules, and mu|_P : P -> G is an
       F2[x]-module isomorphism.  The extension 0 -> K -> M -> G -> 0
       therefore always splits x-equivariantly; the splitting is
       parametrized by the argmax choice r*(phi) per phi (non-canonical,
       mirroring K3239 Lemma B).

Regressions: K3238 T2 dim (3 routes), K3239 order spectrum + cyclic
criterion (mg = 1 iff dim K = deg H) + tau=id boundary, k=2 always
mg <= 1, worked examples (E_3 x E_3 census {1:1, 3:1}, (4,4) g=1
census {1:2, 2:1, 4:3}, (3,6) collapse {1:2}, (6,6,6) K3244 gem,
coprime all-ones collapse, (2,4) g=1 with L = x^N+1), and the
K3243/K3244 core case space (same 221 tuples, same sampling).

Deterministic: re-run produces byte-identical JSON (elapsed aside).
stdlib only.
"""

import json
import sys
import time
from collections import Counter, defaultdict

# ------------------------------------------------------------ F2[x] as ints


def pdeg(p):
    return p.bit_length() - 1


def pmul(a, b):
    out = 0
    i = 0
    while a:
        if a & 1:
            out ^= b << i
        a >>= 1
        i += 1
    return out


def pmod(a, m):
    if m == 1:
        return 0
    dm = pdeg(m)
    while True:
        da = pdeg(a)
        if da < dm or a == 0:
            return a
        a ^= m << (da - dm)


def pdivmod(a, b):
    q = 0
    dm = pdeg(b)
    while True:
        da = pdeg(a)
        if da < dm or a == 0:
            return q, a
        q |= 1 << (da - dm)
        a ^= b << (da - dm)


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def ppow_x_mod(s, m):
    """x^s mod m."""
    if m == 1:
        return 0
    r = 1
    b = pmod(2, m)
    while s:
        if s & 1:
            r = pmod(pmul(r, b), m)
        if s > 1:
            b = pmod(pmul(b, b), m)
        s >>= 1
    return r


def ppow(p, e):
    out = 1
    for _ in range(e):
        out = pmul(out, p)
    return out


def plcm(a, b):
    if a == 1:
        return b
    if b == 1:
        return a
    g = pgcd(a, b)
    q, r = pdivmod(a, g)
    assert r == 0
    return pmul(q, b)


def pinv_mod(u, m):
    """Inverse of u modulo m in F2[x] (gcd(u, m) = 1)."""
    assert u != 0
    r0, r1 = m, u
    s0, s1 = 0, 1
    while r1:
        q, rem = pdivmod(r0, r1)
        r0, r1 = r1, rem
        s0, s1 = s1, s0 ^ pmul(q, s1)
    assert r0 == 1, ("not coprime", u, m)
    return pmod(s0, m)


def crt_idem(cof, phi, v):
    """Idempotent of F2[x]/(cof): 1 mod phi^v, 0 mod cof/phi^v."""
    if v == 0:
        return 0
    phv = ppow(phi, v)
    other, rem = pdivmod(cof, phv)
    assert rem == 0
    iv = pinv_mod(pmod(other, phv), phv)
    return pmod(pmul(other, iv), cof)


def _divisors(n):
    out = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            out.append(i)
            if i * i != n:
                out.append(n // i)
        i += 1
    return sorted(out)


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm_int(a, b):
    return a * b // gcd_int(a, b)


def ord2_mod(d):
    if d == 1:
        return 1
    t = 1
    cur = 2 % d
    while cur != 1:
        cur = (cur * 2) % d
        t += 1
        if t > 64:
            return 10 ** 9
    return t


_PHI_CACHE = {}


def phi_d(d):
    if d in _PHI_CACHE:
        return _PHI_CACHE[d]
    num = (1 << d) + 1
    den = 1
    for e in _divisors(d):
        if e < d:
            den = pmul(den, phi_d(e))
    q, r = pdivmod(num, den)
    assert r == 0
    _PHI_CACHE[d] = q
    return q


_IRR_CACHE = {}


def irreducibles_deg(m):
    if m in _IRR_CACHE:
        return _IRR_CACHE[m]
    out = []
    for p in range(1 << m, 1 << (m + 1)):
        ok = True
        for i in range(1, m // 2 + 1):
            t = ppow_x_mod(1 << i, p) ^ 2
            if pgcd(p, t) != 1:
                ok = False
                break
        if ok:
            out.append(p)
    _IRR_CACHE[m] = out
    return out


def euler_phi(n):
    result = n
    nn = n
    p = 2
    while p * p <= nn:
        if nn % p == 0:
            while nn % p == 0:
                nn //= p
            result -= result // p
        p += 1
    if nn > 1:
        result -= result // nn
    return result


_XN1_CACHE = {}


def factor_xn1(n):
    if n in _XN1_CACHE:
        return _XN1_CACHE[n]
    b = 0
    nn = n
    while nn % 2 == 0:
        nn //= 2
        b += 1
    fac = {}
    prod = 1
    for d in _divisors(nn):
        ph = phi_d(d)
        m = ord2_mod(d)
        if euler_phi(d) == m:
            fac[ph] = 2 ** b
            prod = pmul(prod, ph)
            continue
        if 2 ** m > 1024:
            raise ValueError("ord too large for n=%d (d=%d)" % (n, d))
        got = []
        for irr in irreducibles_deg(m):
            if pmod(ph, irr) == 0:
                got.append(irr)
        chk = 1
        for irr in got:
            chk = pmul(chk, irr)
        assert chk == ph
        for irr in got:
            fac[irr] = 2 ** b
        prod = pmul(prod, ph)
    assert prod == (1 << nn) + 1
    _XN1_CACHE[n] = fac
    return fac


def v_phi(f, phi):
    e = 0
    while f and pmod(f, phi) == 0:
        q, r = pdivmod(f, phi)
        assert r == 0
        f = q
        e += 1
    return e


# ------------------------------------------------------------ matrix utils


def mat_mul(A, B):
    out = []
    for a in A:
        c = 0
        j = 0
        while a:
            if a & 1:
                c ^= B[j]
            a >>= 1
            j += 1
        out.append(c)
    return out


def mat_vec(v, T):
    c = 0
    j = 0
    while v:
        if v & 1:
            c ^= T[j]
        v >>= 1
        j += 1
    return c


def mat_eye(d):
    return [1 << i for i in range(d)]


def mat_add(A, B):
    return [a ^ b for a, b in zip(A, B)]


def mat_poly_eval(p, T):
    d = len(T)
    if d == 0:
        return []
    acc = [0] * d
    eye = mat_eye(d)
    for i in range(pdeg(p), -1, -1):
        acc = mat_mul(acc, T)
        if (p >> i) & 1:
            acc = mat_add(acc, eye)
    return acc


def mat_rank(M):
    piv = {}
    for r in M:
        while r:
            hb = r.bit_length() - 1
            if hb in piv:
                r ^= piv[hb]
            else:
                piv[hb] = r
                break
    return len(piv)


def mat_nullity(M):
    return len(M) - mat_rank(M)


def mat_pow(T, s):
    d = len(T)
    if d == 0:
        return []
    R = mat_eye(d)
    P = list(T)
    while s:
        if s & 1:
            R = mat_mul(R, P)
        if s > 1:
            P = mat_mul(P, P)
        s >>= 1
    return R


def mat_is_eye(T):
    return all(T[i] == (1 << i) for i in range(len(T)))


def rank_rows(rows):
    return mat_rank(rows)


# ------------------------------------------------------------- case assembly


def safe_n(n):
    nn = n
    while nn % 2 == 0:
        nn //= 2
    for d in _divisors(nn):
        if d > 1:
            m = ord2_mod(d)
            if m > 10 and euler_phi(d) != m:
                return False
    return True


_DIVS_CACHE = {}


def divisor_list(n, cap=8):
    key = (n, cap)
    if key in _DIVS_CACHE:
        return _DIVS_CACHE[key]
    fac = factor_xn1(n)
    phis = sorted(fac.keys())
    exps = [fac[p] for p in phis]
    total = 1
    for e in exps:
        total *= e + 1
    if total <= cap:
        idxs = list(range(total))
    else:
        idxs = sorted(set(int(round(i * (total - 1) / (cap - 1)))
                          for i in range(cap)))
    divs = []
    for t in idxs:
        v = 1
        tt = t
        for i, e in enumerate(exps):
            rem = tt % (e + 1)
            tt //= e + 1
            for _ in range(rem):
                v = pmul(v, phis[i])
        divs.append(v)
    _DIVS_CACHE[key] = divs
    return divs


TUPLES = [
    # identical to the K3243/K3244 kits (census comparability)
    (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9),
    (2, 10), (2, 12), (2, 14), (2, 15), (2, 16), (2, 18), (2, 20),
    (2, 24), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9),
    (3, 10), (3, 12), (3, 15), (3, 16), (3, 20), (3, 21), (4, 4),
    (4, 5), (4, 6), (4, 7), (4, 8), (4, 10), (4, 12), (4, 16), (4, 20),
    (5, 5), (5, 6), (5, 7), (5, 10), (5, 15), (5, 20), (6, 6), (6, 8),
    (6, 9), (6, 10), (6, 12), (6, 15), (6, 18), (7, 7), (7, 14),
    (7, 21), (8, 8), (8, 12), (8, 16), (8, 24), (9, 12), (9, 15),
    (10, 10), (10, 20), (12, 12), (12, 16), (12, 24), (15, 15), (16, 16),
    (2, 2, 2), (2, 2, 3), (2, 2, 4), (2, 2, 6), (2, 2, 8), (2, 3, 3),
    (2, 3, 4), (2, 3, 6), (2, 4, 4), (2, 4, 8), (2, 5, 10), (2, 6, 6),
    (2, 6, 12), (3, 3, 3), (3, 3, 5), (3, 3, 6), (3, 3, 9), (3, 3, 15),
    (3, 4, 4), (3, 5, 5), (3, 5, 15), (3, 6, 6), (3, 6, 9), (3, 7, 21),
    (3, 9, 9), (4, 4, 4), (4, 4, 8), (4, 4, 16), (4, 6, 12), (4, 8, 8),
    (5, 5, 5), (5, 5, 15), (5, 15, 15), (6, 6, 6), (6, 6, 12),
    (6, 10, 15), (6, 12, 12), (8, 8, 8), (9, 9, 9), (2, 2, 16),
    (3, 3, 12), (2, 8, 8), (2, 4, 16),
    (2, 2, 2, 2), (2, 2, 3, 3), (2, 2, 4, 4), (2, 3, 4, 6), (3, 3, 3, 3),
    (3, 3, 5, 5), (2, 2, 2, 4), (4, 4, 4, 4), (2, 4, 4, 4), (3, 3, 3, 9),
    (2, 2, 6, 6), (2, 2, 8, 8),
    (2, 2, 2, 2, 2), (3, 3, 3, 3, 3), (2, 2, 2, 3, 3), (2, 2, 4, 4, 4),
    (2, 3, 3, 5, 5), (2, 2, 2, 2, 4), (3, 3, 3, 3, 9), (2, 2, 2, 2, 8),
    (2, 2, 2, 2, 3), (2, 2, 2, 2, 5), (2, 2, 2, 2, 7), (2, 2, 3, 3, 5),
    (2, 3, 3, 3, 3), (2, 2, 2, 3, 5), (2, 5, 5, 5, 5), (2, 2, 5, 5, 5),
    (2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 3, 3), (2, 2, 3, 3, 3, 3),
    (2, 9), (4, 9), (8, 9), (9, 10), (9, 12), (9, 16), (9, 20), (9, 24),
    (9, 9), (9, 15), (9, 21), (9, 18), (2, 18), (3, 18), (4, 18),
    (6, 18), (8, 18), (12, 18), (2, 2, 9), (2, 9, 9), (3, 9, 9),
    (9, 3, 3), (9, 9, 3), (3, 3, 9), (2, 6, 18),
    (2, 11), (3, 11), (4, 11), (5, 11), (6, 11), (8, 11), (10, 11),
    (11, 12), (11, 22), (11, 11), (2, 2, 11), (3, 3, 11), (2, 3, 11),
    (2, 11, 11), (11, 3, 3), (2, 5, 11), (2, 7, 11), (2, 2, 2, 11),
    (2, 3, 3, 11),
    (2, 13), (3, 13), (4, 13), (5, 13), (6, 13), (7, 13), (8, 13),
    (12, 13), (13, 14), (13, 15), (13, 16), (13, 18), (13, 13),
    (2, 2, 13), (3, 3, 13), (2, 3, 13), (13, 3, 3), (3, 5, 13),
    (2, 2, 2, 13), (2, 3, 3, 13),
    (2, 17), (3, 17), (4, 17), (17, 12), (17, 14), (2, 2, 17),
    (2, 19), (3, 19), (4, 19), (6, 19), (2, 2, 19),
    (2, 33), (3, 33), (6, 33), (2, 21), (3, 21), (2, 31), (3, 31),
    (5, 7), (2, 5, 7), (5, 5, 7), (2, 7, 7), (3, 7, 7), (2, 2, 7, 7),
    (2, 3, 3, 7), (2, 2, 3, 5), (2, 3, 5, 7), (3, 3, 3, 5), (2, 5, 5, 5),
    (2, 2, 5, 5), (2, 4, 5, 5),
]

# extra tuples for the extended census (poly-only)
EXT_TUPLES = []
for m in range(2, 41):
    for n in range(m, 41):
        if m * n <= 256 and (m, n) not in TUPLES:
            EXT_TUPLES.append((m, n))
for a in range(2, 11):
    for b in range(a, 11):
        for c in range(b, 11):
            t = (a, b, c)
            if a * b * c <= 256 and t not in TUPLES:
                EXT_TUPLES.append(t)

# full-case census tuples (g_r = 1; poly-only)
FULL_TUPLES = []
for m in range(2, 101):
    for n in range(m, 101):
        FULL_TUPLES.append((m, n))
for a in range(2, 21):
    for b in range(a, 21):
        for c in range(b, 21):
            if a * b * c <= 8000:
                FULL_TUPLES.append((a, b, c))
for a in range(2, 7):
    for b in range(a, 7):
        for c in range(b, 7):
            for d in range(c, 7):
                FULL_TUPLES.append((a, b, c, d))
FULL_TUPLES.extend([(2, 2, 2, 2, 2), (3, 3, 3, 3, 3), (2, 2, 3, 3, 3),
                    (2, 2, 2, 3, 3), (2, 2, 2, 2, 2, 2), (2, 2, 3, 3, 3, 3),
                    (2, 3, 5, 7, 11), (3, 5, 7, 11, 13)])
FULL_TUPLES.extend([t for t in TUPLES if t not in FULL_TUPLES])

FULL_ENUM_DIM = 8      # full per-element annihilator census up to dim K <= 8
LEN_ENUM_DIM = 14      # orbit-length-only census up to dim K <= 14
BURN_ORD_CAP = 40      # Burnside cross-check when ord(tau|K) <= 40 ...
BURN_BIG_KEEP = 24     # ... plus the first 24 cases with larger order
DIVISOR_CAP = 20000    # skip census if #divisors of H exceeds this


# ------------------------------------------------------------- core: one case


class Case(object):
    def __init__(self, ns, gs):
        self.ns = tuple(ns)
        self.gs = tuple(gs)
        k = len(ns)
        self.k = k
        N = 1
        for n in ns:
            N *= n
        self.N = N
        self.XN1 = (1 << N) | 1
        self.facs = [factor_xn1(n) for n in ns]
        coofs = []
        for r in range(k):
            q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
            assert rem == 0
            coofs.append(q)
        self.coofs = coofs
        self.Ws = [pdeg(c) for c in coofs]
        offs = []
        o = 0
        for w in self.Ws:
            offs.append(o)
            o += w
        self.offs = offs
        self.W = o
        # g_r h_r = (x^N+1)/cof_r
        self.ghs = []
        for r in range(k):
            q, rem = pdivmod(self.XN1, coofs[r])
            assert rem == 0
            self.ghs.append(q)
        # phi pool and valuations
        pool = sorted(set(p for f in self.facs for p in f))
        self.pool = pool
        self.uvals = {phi: [v_phi(coofs[r], phi) for r in range(k)]
                      for phi in pool}
        self.Mphi = {phi: v_phi(self.XN1, phi) for phi in pool}
        # L, H, invariant factors
        L = 1
        for c in coofs:
            L = plcm(L, c)
        self.L = L
        self.degL = pdeg(L)
        self.us = {}
        self.cs = {}
        H = 1
        for phi in pool:
            s = sorted(self.uvals[phi], reverse=True)
            u = s[1] if k > 1 else 0
            self.us[phi] = u
            self.cs[phi] = [v for v in s[1:] if v > 0]
            for _ in range(u):
                H = pmul(H, phi)
        self.H = H
        self.dimK = self.W - self.degL
        # G = lcm of pairwise gcd(n_r, n_s) (order bound for H)
        G = 1
        for r in range(k):
            for s in range(r + 1, k):
                G = lcm_int(G, gcd_int(ns[r], ns[s]))
        self.G = G
        # ord(x mod H), cached (H = 1 gives order 1)
        self.ordH = None
        if H == 1:
            self.ordH = 1
        else:
            for s in _divisors(G):
                if ppow_x_mod(s, H) == 1:
                    self.ordH = s
                    break
        if self.ordH is None:
            raise AssertionError("ord(x mod H) not found")
        # ---- direct linear algebra: kernel basis and restricted shift
        rows = []
        for r in range(k):
            for j in range(self.Ws[r]):
                rowv = pmod(self.ghs[r] << j, self.XN1)
                rows.append((rowv, 1 << (offs[r] + j)))
        piv = {}
        kbasis = []
        for rowv, coeff in rows:
            rr = rowv
            c = coeff
            while rr:
                hb = rr.bit_length() - 1
                if hb in piv:
                    pr, pc = piv[hb]
                    rr ^= pr
                    c ^= pc
                else:
                    piv[hb] = (rr, c)
                    break
            else:
                kbasis.append(c)
        self.kbasis = kbasis
        self.d = len(kbasis)
        # tau on the ambient coefficient space
        self._tau_masks = [(self.Ws[r], coofs[r], offs[r])
                           for r in range(k)]

        def tau_amb(v):
            out = 0
            for (w, cof, off) in self._tau_masks:
                if w == 0:
                    continue
                b = (v >> off) & ((1 << w) - 1)
                t = b << 1
                if (t >> w) & 1:
                    t ^= cof
                out |= t << off
            return out

        self.tau_amb = tau_amb
        # restricted shift T over the kernel basis
        T = []
        if self.d:
            aug = [(kbasis[i], 1 << i) for i in range(self.d)]
            piv2 = {}
            for rowv, tr in aug:
                rr = rowv
                t = tr
                while rr:
                    lb = (rr & (-rr)).bit_length() - 1
                    if lb in piv2:
                        pr, pt = piv2[lb]
                        rr ^= pr
                        t ^= pt
                    else:
                        piv2[lb] = (rr, t)
                        break
            for i in range(self.d):
                w = tau_amb(kbasis[i])
                rem = w
                acc = 0
                while rem:
                    lb = (rem & (-rem)).bit_length() - 1
                    if lb not in piv2:
                        raise AssertionError("tau instability")
                    pr, pt = piv2[lb]
                    rem ^= pr
                    acc ^= pt
                T.append(acc)
        self.T = T
        # order of tau|K (direct, independent of K3244 POI)
        self.ordtau = 1
        if self.d:
            for s in _divisors(N):
                if mat_is_eye(mat_pow(T, s)):
                    self.ordtau = s
                    break
            else:
                raise AssertionError("order not found")

    # -- helpers ---------------------------------------------------------

    def mu(self, vec):
        out = 0
        for r in range(self.k):
            if self.Ws[r] == 0:
                continue
            a = (vec >> self.offs[r]) & ((1 << self.Ws[r]) - 1)
            if a:
                out ^= pmod(pmul(a, self.ghs[r]), self.XN1)
        return out

    def ord_mod_A(self, A):
        """ord(x mod A) for A | H; divides ord(x mod H) = ordH."""
        if A == 1:
            return 1
        for s in _divisors(self.ordH):
            if ppow_x_mod(s, A) == 1:
                return s
        raise AssertionError("ord(x mod A) not found")

    def census_prediction(self):
        """dict A -> (N(A), ord(x mod A)) over divisors A of H."""
        phis = [p for p in self.pool if self.us[p] >= 1]
        exps = [self.us[p] for p in phis]
        total = 1
        for e in exps:
            total *= e + 1
        if total > DIVISOR_CAP:
            return None
        nphi = {}
        for p in phis:
            dp = pdeg(p)
            cs = self.cs[p]
            vals = [1]  # N_phi(0) = 1
            for a in range(1, self.us[p] + 1):
                lo = dp * sum(min(a - 1, c) for c in cs)
                hi = dp * sum(1 for c in cs if c >= a)
                vals.append((1 << lo) * ((1 << hi) - 1))
            nphi[p] = vals
        out = {}
        for t in range(total):
            tt = t
            A = 1
            NA = 1
            for i, p in enumerate(phis):
                a = tt % (exps[i] + 1)
                tt //= exps[i] + 1
                if a:
                    A = pmul(A, ppow(p, a))
                NA *= nphi[p][a]
            out[A] = (NA, self.ord_mod_A(A))
        return out


def run_case(ns, gs, counters, detail=None):
    """Returns None on pass, a failure record otherwise."""
    case = Case(ns, gs)
    k = case.k
    d = case.d
    counters["cases"] += 1
    if detail is not None:
        detail["dimK"] = d
        detail["ordtau"] = case.ordtau

    # ---- regression: dim K (K3238 T2, three routes)
    dim_phi = sum(pdeg(p) * sum(case.cs[p]) for p in case.pool)
    if d != case.dimK or d != dim_phi:
        counters["fail"] += 1
        return ("dim mismatch", list(ns), list(gs), d, case.dimK, dim_phi)
    counters["dim"] += 1

    # ---- K3239 order spectrum anchor: nullity(phi^j(T)) formula
    for p in case.pool:
        if case.us[p] == 0 or d == 0:
            continue
        dp = pdeg(p)
        cs = case.cs[p]
        phT = mat_poly_eval(p, case.T)
        P = mat_eye(d)
        for j in range(1, case.us[p] + 2):
            P = mat_mul(P, phT)
            pred = dp * sum(min(j, c) for c in cs)
            if mat_nullity(P) != pred:
                counters["fail"] += 1
                return ("order spectrum", list(ns), list(gs), p, j)
        counters["spectrum"] += 1

    # ---- ORB: census prediction, identities, divisibility
    pred = case.census_prediction()
    if pred is None:
        counters["census_skip"] += 1
    else:
        tot = 0
        orbits_pred = 0
        by_len = Counter()
        for A in sorted(pred):
            NA, oA = pred[A]
            tot += NA
            if NA:
                if NA % oA:
                    counters["fail"] += 1
                    return ("integrality", list(ns), list(gs), A, NA, oA)
                orbits_pred += NA // oA
                by_len[oA] += NA // oA
            counters["divis"] += 1
        if tot != (1 << d):
            counters["fail"] += 1
            return ("sum N(A) != 2^d", list(ns), list(gs), tot, d)
        counters["sumN"] += 1
        if detail is not None:
            detail["census"] = {str(l): c for l, c in sorted(by_len.items())}
            detail["orbits"] = orbits_pred

        # ---- ORB brute force: full per-element annihilator census
        if 0 < d <= FULL_ENUM_DIM:
            phis = [p for p in case.pool if case.us[p] >= 1]
            phT = {p: mat_poly_eval(p, case.T) for p in phis}
            prT = {p: mat_poly_eval(crt_idem(case.H, p, case.us[p]),
                                    case.T) for p in phis}
            seen = set()
            n_act = Counter()
            o_act = Counter()
            for v in range(1 << d):
                if v in seen:
                    continue
                orb = []
                w = v
                while w not in seen:
                    seen.add(w)
                    orb.append(w)
                    w = mat_vec(w, case.T)
                # annihilator of every element (must be orbit-constant);
                # per phi the phi-primary component is projected out
                # first (phi is a unit on the other primary parts)
                A = None
                for u in orb:
                    AA = 1
                    for p in phis:
                        ww = mat_vec(u, prT[p])
                        a = 0
                        while ww != 0:
                            ww = mat_vec(ww, phT[p])
                            a += 1
                        if a:
                            AA = pmul(AA, ppow(p, a))
                    if A is None:
                        A = AA
                    elif AA != A:
                        counters["fail"] += 1
                        return ("ann varies in orbit", list(ns), list(gs))
                    n_act[AA] += 1
                o_act[A] += 1
                # orbit length equals ord(x mod A)
                if len(orb) != case.ord_mod_A(A):
                    counters["fail"] += 1
                    return ("orbit length != ord(x mod A)",
                            list(ns), list(gs), A, len(orb))
            for A in sorted(pred):
                NA, oA = pred[A]
                if n_act.get(A, 0) != NA:
                    counters["fail"] += 1
                    return ("N(A) mismatch", list(ns), list(gs), A,
                            n_act.get(A, 0), NA)
                if o_act.get(A, 0) != (NA // oA if NA else 0):
                    counters["fail"] += 1
                    return ("orbit count mismatch", list(ns), list(gs),
                            A, o_act.get(A, 0), NA // oA if NA else 0)
            counters["enum_full"] += 1
        elif FULL_ENUM_DIM < d <= LEN_ENUM_DIM:
            seen = set()
            lens_act = Counter()
            for v in range(1 << d):
                if v in seen:
                    continue
                w = v
                ln = 0
                while w not in seen:
                    seen.add(w)
                    ln += 1
                    w = mat_vec(w, case.T)
                lens_act[ln] += 1
            if dict(lens_act) != dict(by_len):
                counters["fail"] += 1
                return ("length census mismatch", list(ns), list(gs),
                        dict(lens_act), dict(by_len))
            counters["enum_len"] += 1

        # ---- ORB Burnside cross-check
        do_burn = (case.ordtau <= BURN_ORD_CAP) or \
            (counters["burn_big"] < BURN_BIG_KEEP)
        if do_burn and d:
            if case.ordtau > BURN_ORD_CAP:
                counters["burn_big"] += 1
            s = 0
            P = mat_eye(d)
            for _ in range(case.ordtau):
                s += 1 << mat_nullity(mat_add(P, mat_eye(d)))
                P = mat_mul(P, case.T)
            if s != orbits_pred * case.ordtau:
                counters["fail"] += 1
                return ("Burnside mismatch", list(ns), list(gs),
                        s, orbits_pred * case.ordtau)
            counters["burnside"] += 1

    # ---- GEN: minimal generator count and explicit construction
    nphis = {}
    for p in case.pool:
        npos = sum(1 for r in range(k) if case.uvals[p][r] > 0)
        nphis[p] = max(0, npos - 1)
    mg = max([0] + [nphis[p] for p in case.pool])
    if detail is not None:
        detail["mg"] = mg
    perphi = {}
    for p in case.pool:
        if nphis[p] == 0:
            continue
        vs = case.uvals[p]
        rstar = max(range(k), key=lambda r: (vs[r], -r))
        vstar = vs[rstar]
        phvstar = ppow(p, vstar)
        ustar = pmod(pdivmod(case.ghs[rstar],
                             ppow(p, case.Mphi[p] - vstar))[0], phvstar)
        gens_p = []
        for r in range(k):
            v = vs[r]
            if v == 0 or r == rstar:
                continue
            phv = ppow(p, v)
            e_r = crt_idem(case.coofs[r], p, v)
            u_r = pmod(pdivmod(case.ghs[r],
                                ppow(p, case.Mphi[p] - v))[0], phv)
            t = pmod(pmul(pmul(u_r, ppow(p, vstar - v)),
                          pinv_mod(ustar, phvstar)), phvstar)
            e_rs = crt_idem(case.coofs[rstar], p, vstar)
            a_rs = pmod(pmul(e_rs, t), case.coofs[rstar])
            vec = (e_r << case.offs[r]) | (a_rs << case.offs[rstar])
            if case.mu(vec) != 0:
                counters["fail"] += 1
                return ("k_{phi,r} not in K", list(ns), list(gs), p, r)
            gens_p.append(vec)
        if len(gens_p) != nphis[p]:
            counters["fail"] += 1
            return ("per-phi gen count", list(ns), list(gs), p)
        perphi[p] = gens_p
        counters["gen_phi"] += 1
    gens = []
    for j in range(mg):
        vec = 0
        for p in sorted(perphi):
            gp = perphi[p]
            if j < len(gp):
                vec ^= gp[j]
        gens.append(vec)
    if len(gens) != mg:
        counters["fail"] += 1
        return ("gen count", list(ns), list(gs))
    for g in gens:
        if case.mu(g) != 0:
            counters["fail"] += 1
            return ("generator not in K", list(ns), list(gs))
    if d:
        rows = []
        for g in gens:
            v = g
            for _ in range(d):
                rows.append(v)
                v = case.tau_amb(v)
        if rank_rows(rows) != d:
            counters["fail"] += 1
            return ("generators do not span K", list(ns), list(gs))
    counters["gen_span"] += 1
    # Nakayama anchor: dim K^phi / phi K^phi = deg phi * n_phi
    for p in case.pool:
        if case.us[p] == 0 or d == 0:
            continue
        EH = crt_idem(case.H, p, case.us[p])
        dimKphi = mat_nullity(mat_poly_eval(pmod(EH ^ 1, case.H), case.T))
        dimphiK = mat_rank(mat_poly_eval(pmul(p, EH), case.T))
        pred = pdeg(p) * nphis[p]
        if dimKphi - dimphiK != pred:
            counters["fail"] += 1
            return ("Nakayama dim", list(ns), list(gs), p,
                    dimKphi - dimphiK, pred)
        if dimKphi != pdeg(p) * sum(case.cs[p]):
            counters["fail"] += 1
            return ("dim K^phi", list(ns), list(gs), p)
        counters["nakayama"] += 1
    # regression: cyclic <=> mg == 1 (K3239 criterion 4)
    if d:
        cyc = (d == pdeg(case.H))
        if cyc != (mg == 1):
            counters["fail"] += 1
            return ("cyclic/mg mismatch", list(ns), list(gs), cyc, mg)
        counters["cyc_reg"] += 1
    # regression: k=2 always mg <= 1
    if k == 2 and mg > 1:
        counters["fail"] += 1
        return ("k=2 mg > 1", list(ns), list(gs))
    counters["k2_reg"] += 1

    # ---- SPL: argmax-selector section and tau-invariant complement
    if case.degL:
        a_s = [0] * k
        for p in case.pool:
            vs = case.uvals[p]
            vmax = max(vs)
            if vmax == 0:
                continue
            rstar = max(range(k), key=lambda r: (vs[r], -r))
            e = crt_idem(case.coofs[rstar], p, vmax)
            a_s[rstar] = pmod(a_s[rstar] ^ e, case.coofs[rstar])
        mvec = 0
        for r in range(k):
            mvec |= a_s[r] << case.offs[r]
        w = case.mu(mvec)
        u_t, rem = pdivmod(case.XN1, case.L)
        assert rem == 0
        if pgcd(w, case.XN1) != u_t:
            counters["fail"] += 1
            return ("gcd(w, XN1) != u", list(ns), list(gs))
        counters["spl_w"] += 1
        for r in range(k):
            if pmod(pmul(case.L, a_s[r]), case.coofs[r]) != 0:
                counters["fail"] += 1
                return ("L m != 0", list(ns), list(gs), r)
        rows = []
        v = mvec
        for _ in range(case.degL):
            rows.append(v)
            v = case.tau_amb(v)
        if rank_rows(rows) != case.degL:
            counters["fail"] += 1
            return ("dim F2[x]m != deg L", list(ns), list(gs))
        nxt = case.tau_amb(rows[-1])
        if nxt and rank_rows(rows + [nxt]) != case.degL:
            counters["fail"] += 1
            return ("P not tau-stable", list(ns), list(gs))
        counters["spl_P"] += 1
        if pmod(pmul(case.L, w), case.XN1) != 0:
            counters["fail"] += 1
            return ("L w != 0", list(ns), list(gs))
        wrows = []
        ww = w
        for _ in range(case.degL):
            wrows.append(ww)
            ww = pmod(ww << 1, case.XN1)
        if rank_rows(wrows) != case.degL:
            counters["fail"] += 1
            return ("dim F2[x]w != deg L", list(ns), list(gs))
        counters["spl_annw"] += 1
        if rank_rows(list(case.kbasis) + rows) != d + case.degL:
            counters["fail"] += 1
            return ("K cap P != 0", list(ns), list(gs))
        if d + case.degL != case.W:
            counters["fail"] += 1
            return ("dims do not add", list(ns), list(gs))
        counters["spl_direct"] += 1
        for c in list(case.kbasis) + [mvec]:
            if case.mu(case.tau_amb(c)) != pmod(case.mu(c) << 1, case.XN1):
                counters["fail"] += 1
                return ("mu not equivariant", list(ns), list(gs))
        counters["spl_equiv"] += 1
        if rank_rows([case.mu(rv) for rv in rows]) != case.degL:
            counters["fail"] += 1
            return ("mu|_P not injective", list(ns), list(gs))
        counters["spl_iso"] += 1
        if detail is not None:
            detail["spl"] = {"degL": case.degL, "u_deg": pdeg(u_t)}
    else:
        if d != case.W:
            counters["fail"] += 1
            return ("L=1 but K != M", list(ns), list(gs))
        counters["spl_trivial"] += 1

    # ---- ORB regression: tau = id boundary (H | x+1)
    if detail is not None:
        detail["tau_id"] = (case.ordtau == 1)
    if (case.ordtau == 1) != (pmod(3, case.H) == 0):
        counters["fail"] += 1
        return ("tau=id boundary", list(ns), list(gs))
    counters["tauid_reg"] += 1

    return None


# ------------------------------------------------------------- poly-only case


def run_case_poly(ns, gs, counters):
    """Poly-only checks: sum N(A) = 2^dimK, divisibility N(A) by
    ord(x mod A).  No matrices; broadens the integrality corollary."""
    k = len(ns)
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        assert rem == 0
        coofs.append(q)
    facs = [factor_xn1(n) for n in ns]
    pool = sorted(set(p for f in facs for p in f))
    uvals = {phi: [v_phi(coofs[r], phi) for r in range(k)] for phi in pool}
    L = 1
    for c in coofs:
        L = plcm(L, c)
    degL = pdeg(L)
    W = sum(pdeg(c) for c in coofs)
    dimK = W - degL
    G = 1
    for r in range(k):
        for s in range(r + 1, k):
            G = lcm_int(G, gcd_int(ns[r], ns[s]))
    phis = []
    us = {}
    cs = {}
    H = 1
    for p in pool:
        s = sorted(uvals[p], reverse=True)
        u = s[1] if k > 1 else 0
        if u:
            phis.append(p)
            us[p] = u
            cs[p] = [v for v in s[1:] if v > 0]
            H = pmul(H, ppow(p, u))
    total = 1
    for p in phis:
        total *= us[p] + 1
    if total > DIVISOR_CAP:
        counters["poly_skip"] += 1
        return None
    ordH = None
    for s in _divisors(G):
        if ppow_x_mod(s, H) == 1:
            ordH = s
            break
    if H != 1 and ordH is None:
        raise AssertionError("ord(x mod H) not found (poly)")
    ordH = ordH or 1
    divs_ordH = _divisors(ordH)
    tot = 0
    for t in range(total):
        tt = t
        A = 1
        NA = 1
        for p in phis:
            a = tt % (us[p] + 1)
            tt //= us[p] + 1
            if a:
                A = pmul(A, ppow(p, a))
                dp = pdeg(p)
                cc = cs[p]
                lo = dp * sum(min(a - 1, c) for c in cc)
                hi = dp * sum(1 for c in cc if c >= a)
                NA *= (1 << lo) * ((1 << hi) - 1)
        tot += NA
        if NA == 0:
            continue
        if A == 1:
            oA = 1
        else:
            oA = None
            for s in divs_ordH:
                if ppow_x_mod(s, A) == 1:
                    oA = s
                    break
            if oA is None:
                raise AssertionError("ord(x mod A) not found (poly)")
        if NA % oA:
            counters["fail"] += 1
            return ("poly integrality", list(ns), list(gs), A, NA, oA)
        counters["poly_divis"] += 1
    if tot != (1 << dimK):
        counters["fail"] += 1
        return ("poly sumN", list(ns), list(gs), tot, dimK)
    counters["poly_sumN"] += 1
    return None


# ------------------------------------------------------------- main


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    hist = {
        "mg": defaultdict(int),
        "ordtau": defaultdict(int),
        "tau_id": 0,
        "census_len_hist": defaultdict(int),
    }
    tuple_stats = []
    worked = []

    # ---- CORE: identical case space to the K3243/K3244 kits
    for ns in TUPLES:
        N = 1
        for n in ns:
            N *= n
        if N > 256:
            continue
        if not all(safe_n(n) for n in ns):
            continue
        dlists = [divisor_list(n, cap=12) for n in ns]
        tot = 1
        for dl in dlists:
            tot *= len(dl)
        cap_c = 20 if len(ns) == 2 else (16 if len(ns) == 3
                                         else (12 if len(ns) == 4 else 8))
        if tot <= cap_c:
            idxs = list(range(tot))
        else:
            idxs = sorted(set(int(round(i * (tot - 1) / (cap_c - 1)))
                              for i in range(cap_c)))
        tcount = 0
        for t in idxs:
            gs = []
            tt = t
            for dl in dlists:
                gs.append(dl[tt % len(dl)])
                tt //= len(dl)
            detail = {}
            res = run_case(tuple(ns), tuple(gs), counters, detail=detail)
            tcount += 1
            if res is None and detail:
                hist["mg"][detail["mg"]] += 1
                hist["ordtau"][detail["ordtau"]] += 1
                if detail.get("tau_id"):
                    hist["tau_id"] += 1
                if detail.get("census"):
                    for l, c in detail["census"].items():
                        hist["census_len_hist"][l] += c
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        tuple_stats.append({"n": list(ns), "combos": tcount, "set": "core"})
        if len(fails) > 20:
            break
    core_cases = counters["cases"]

    # ---- worked examples (separate counters; explicit expectations)
    def record_worked(tag, ns, gs, expect_census=None):
        wc = defaultdict(int)
        detail = {}
        res = run_case(tuple(ns), tuple(gs), wc, detail=detail)
        if res:
            fails.append(("worked " + tag,) + res)
            return
        if expect_census is not None and detail.get("census") != expect_census:
            fails.append(("worked " + tag + " census",
                          detail.get("census"), expect_census))
            return
        worked.append({
            "tag": tag,
            "ns": list(ns),
            "gs": [str(g) for g in gs],
            "dimK": detail.get("dimK"),
            "mg": detail.get("mg"),
            "ordtau": detail.get("ordtau"),
            "census": detail.get("census"),
            "orbits": detail.get("orbits"),
            "spl": detail.get("spl"),
        })

    record_worked("E3xE3", (3, 3), (3, 3), {"1": 1, "3": 1})
    record_worked("4x4_g1", (4, 4), (1, 1), {"1": 2, "2": 1, "4": 3})
    record_worked("3x6_collapse", (3, 6), (7, 21), {"1": 2})
    record_worked("6x6x6_gem", (6, 6, 6), (7, 27, 21))
    record_worked("3x5_coprime", (3, 5), (1, 1), {"1": 2})
    record_worked("2x4_g1_fullL", (2, 4), (1, 1))

    # ---- EXT: extra tuples, poly-only
    ext_cases = 0
    for ns in EXT_TUPLES:
        N = 1
        for n in ns:
            N *= n
        if N > 256:
            continue
        if not all(safe_n(n) for n in ns):
            continue
        dlists = [divisor_list(n, cap=6) for n in ns]
        tot = 1
        for dl in dlists:
            tot *= len(dl)
        cap_c = 8
        if tot <= cap_c:
            idxs = list(range(tot))
        else:
            idxs = sorted(set(int(round(i * (tot - 1) / (cap_c - 1)))
                              for i in range(cap_c)))
        for t in idxs:
            gs = []
            tt = t
            for dl in dlists:
                gs.append(dl[tt % len(dl)])
                tt //= len(dl)
            ext_cases += 1
            res = run_case_poly(tuple(ns), tuple(gs), counters)
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        if len(fails) > 20:
            break

    # ---- FULL: g_r = 1 tuples, poly-only
    full_cases = 0
    for ns in FULL_TUPLES:
        if not all(safe_n(n) for n in ns):
            continue
        full_cases += 1
        gs = tuple(1 for _ in ns)
        res = run_case_poly(tuple(ns), gs, counters)
        if res:
            fails.append(res)
            if len(fails) > 20:
                break

    elapsed = time.time() - t0
    result = {
        "meta": {
            "core_cases": core_cases,
            "ext_cases": ext_cases,
            "full_cases": full_cases,
            "worked_examples": len(worked),
            "fails": len(fails),
            "elapsed_sec": round(elapsed, 3),
            "deterministic_note": "byte-identical on re-run except "
                                   "elapsed_sec",
        },
        "check_counter": dict(sorted(counters.items())),
        "histograms": {
            "mg": dict(sorted(hist["mg"].items())),
            "ordtau": dict(sorted(hist["ordtau"].items())),
            "tau_id_cases": hist["tau_id"],
            "census_len_total": dict(sorted(hist["census_len_hist"].items())),
        },
        "tuple_stats": tuple_stats,
        "worked_examples": worked,
        "fails": fails,
    }
    js = json.dumps(result, indent=1, sort_keys=False)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js)
        print("core=%d ext=%d full=%d fail=%d" %
              (core_cases, ext_cases, full_cases, len(fails)))
        for key in sorted(counters):
            print("  %-14s %d" % (key, counters[key]))
        print("RESULT: " + ("ALL PASS" if not fails else "FAIL"))
    else:
        print(js)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
