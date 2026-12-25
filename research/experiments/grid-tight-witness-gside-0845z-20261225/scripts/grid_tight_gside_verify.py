#!/usr/bin/env python3
"""grid_tight_gside_verify.py -- K3248 kit verifier.

Setting of K3238/K3239/K3244/K3245 (N = prod n_r, cof_r = (x^n_r+1)/g_r,
M = direct sum F2[x]/(cof_r), K = ker mu, tau = x-action,
H = ann(K) = lcm_{r<s} gcd(cof_r, cof_s)  [K3244 PAT],
G = lcm_{r<s} gcd(n_r, n_s), ord = ord(tau|_K) = ord(x mod H) [K3244 POI]).

K3248 resolves the K3244 open question "which g_r lose a prime p"
(g-side characterization of TIGHT witness loss) by combining the K3244
per-prime witness condition with the K3247 uniform valuation lemma
  v_phi(x^n+1) = 2^{v2(n)}  whenever m_phi | n   (m_phi odd, = ord(x mod phi)),
whose point is that M_phi(n) = 2^{v2(n)} is INDEPENDENT of phi.

GID (exact per-phi pairwise identity)
  For every pair r<s and every irreducible phi | x^{gcd(n_r,n_s)}+1:
     v_phi(gcd(cof_r, cof_s))
        = min( 2^{b_r} - v_phi(g_r),  2^{b_s} - v_phi(g_s) ),
     b_r = v2(n_r).
  (Because v_phi(cof_r) = M_phi(n_r) - v_phi(g_r) exactly, and the
   pairwise gcd valuation is the min.  Machine-checked against the
   actual polynomial gcd.)

VP (exact g-side order formula; per prime p | G)
  v_2(ord)  = max over pairs r<s and phi | x^{gcd(n_r,n_s)}+1 with
              min(c_r, c_s) >= 1 of  ceil(log2 min(c_r, c_s)),
              c_r = 2^{b_r} - v_phi(g_r).
  v_p(ord)  = max over the same (p odd) of  v_p(m_phi).
  Hence ord(tau|_K) is determined by the integers (n_r, v_phi(g_r))
  alone -- no cofactor polynomial is needed.  Both are checked against
  the direct order (minimal divisor t of G with x^t = 1 mod H) and
  against the K3247 lcm route, for every prime of G in every case.

W2 / WODD (g-side TIGHT witness, the K3244 open)
  A = second-max b_r, E_p = second-max v_p(n_r).
  p = 2 (A >= 1):  tight at 2  iff  some pair with min(b_r, b_s) = A
     and some phi with m_phi | gcd(n_r, n_s) satisfy
        v_phi(g_r) <= 2^{b_r} - 2^{A-1} - 1   and
        v_phi(g_s) <= 2^{b_s} - 2^{A-1} - 1.
     (A = 0: always tight at 2.)
  p odd (E_p >= 1):  tight at p  iff  some pair with
     min(v_p(n_r), v_p(n_s)) = E_p and some phi with m_phi | gcd(n_r,n_s),
     v_p(m_phi) = E_p, survive in both coordinates:
        v_phi(g_r) <= 2^{b_r} - 1   and   v_phi(g_s) <= 2^{b_s} - 1.
  PRUNE: only pairs with min(b_r,b_s) = A (resp. min v_p = E_p) can
     witness; the criterion restricted to these "top pairs" is checked
     to coincide with the all-pairs criterion in every case.

LOSS2 (mechanism of 2-loss; necessary condition)
  If the 2-witness is lost then in EVERY top pair the phi = x+1
  candidate is killed:
     v_{x+1}(g_r) >= 2^{b_r} - 2^{A-1}  or  v_{x+1}(g_s) >= 2^{b_s} - 2^{A-1}.
  (x+1 is always a common candidate: m = 1.)  Checked for every 2-loss
  case; also census of how often x+1 alone already predicts the
  2-tightness (x1_agree vs x1_disagree).

CYC / FULL (existence side)
  For every odd d (up to cap, safe) some irreducible phi | x^d+1 has
  m_phi = d (factors of the d-th cyclotomic polynomial over F2).
  Consequently, with all g_r = 1 the witness conditions hold for every
  prime (2 via phi = x+1, odd p via the cyclotomic factor of order
  p^{E_p}), re-deriving K3244 FULL; verified on a fresh g=1 tuple space
  (full_tight / full_wit counters) plus the per-d existence check.

Anchors: same core (3728) + ext (2072) case space as K3243..K3247;
the tight census (core tight, total tight, per-prime loss histogram) is
reported for cross-checking against K3244's published census
(tight 3193/5800, core 1900, losses 2:1632 3:849 5:247 7:78 11:38 13:12).

Worked examples (hard-coded expectations):
  WE1 (2,2) g=(x+1,1): minimal untight; ord 1, G 2, 2-loss, x+1 killed.
  WE2 (6,6,6) g=(7,27,21): the K3244 "all pairs untight but globally
     tight" gem; ord 6 = G; 2 witnessed by pair (0,2) via x+1,
     3 witnessed by pair (0,1) via phi = x^2+x+1.
  WE3 (6,10,15) g=(1,1,1): FULL case; ord 30 = G.

Deterministic: byte-identical re-run except meta.elapsed_sec.
stdlib only.
"""
import json
import sys
import time
from collections import defaultdict


# ------------------------------------------------------------ F2[x] as ints
# (arithmetic core inherited from the K3245/K3246 kits)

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


# ------------------------------------------------------- order computations

_M_CACHE = {}


def ord_x_mod_phi(phi):
    """m = ord(x mod phi): minimal t >= 1 with phi | x^t+1."""
    if phi in _M_CACHE:
        return _M_CACHE[phi]
    d = pdeg(phi)
    # m | 2^d - 1 (roots in F_{2^d}); enumerate divisors.
    cand = _divisors((1 << d) - 1)
    m = None
    for t in cand:
        if ppow_x_mod(t, phi) == 1:
            m = t
            break
    assert m is not None, ("no order found", phi)
    _M_CACHE[phi] = m
    return m


def ceil_log2(a):
    e = 0
    while (1 << e) < a:
        e += 1
    return e


def ord_x_mod_phi_a(phi, a):
    """Predicted ord(x mod phi^a) = m * 2^ceil(log2 a)."""
    return ord_x_mod_phi(phi) * (1 << ceil_log2(a))



# ------------------------------------------------- K3248: g-side TIGHT witness

def v2n(n):
    b = 0
    while n % 2 == 0:
        n //= 2
        b += 1
    return b


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm_int(a, b):
    return a * b // gcd_int(a, b)


def factorize_int(n):
    out = {}
    nn = n
    p = 2
    while p * p <= nn:
        while nn % p == 0:
            out[p] = out.get(p, 0) + 1
            nn //= p
        p += 1
    if nn > 1:
        out[nn] = out.get(nn, 0) + 1
    return out


_MUNI_CHECKED = set()


def m_uniform_check(n, phi, counters):
    """v_phi(x^n+1) == 2^v2(n) for phi | x^n+1 (uniformity in phi)."""
    key = (n, phi)
    if key in _MUNI_CHECKED:
        return None
    _MUNI_CHECKED.add(key)
    val = v_phi((1 << n) + 1, phi)
    if val != (1 << v2n(n)):
        return ("m_uniform violated", n, phi, val)
    counters["m_uniform"] += 1
    return None


def run_case(ns, gs, counters, stats):
    """Returns summary dict, or an error tuple."""
    k = len(ns)
    b = [v2n(n) for n in ns]
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        if rem != 0:
            return ("g does not divide x^n+1", list(ns), list(gs))
        coofs.append(q)
    pair_gc = {}
    pair_glen = {}
    H = 1
    G = 1
    for r in range(k):
        for s in range(r + 1, k):
            pair_gc[(r, s)] = pgcd(coofs[r], coofs[s])
            H = plcm(H, pair_gc[(r, s)])
            pair_glen[(r, s)] = gcd_int(ns[r], ns[s])
            G = lcm_int(G, pair_glen[(r, s)])
    if G > 4096:
        return ("G too large", list(ns), G)
    # uniformity of M_phi on every phi actually present
    for r in range(k):
        for phi in factor_xn1(ns[r]):
            res = m_uniform_check(ns[r], phi, counters)
            if res:
                return res
    # actual order: minimal divisor t of G with x^t == 1 mod H
    if H == 1:
        ord_actual = 1
    else:
        ord_actual = None
        for t in _divisors(G):
            if ppow_x_mod(t, H) == 1:
                ord_actual = t
                break
        if ord_actual is None:
            return ("no order found", list(ns), list(gs), G)
    # route 2 (K3247 lcm route): lcm over phi | H of m*2^ceil(log2 a_phi)
    ord_route2 = 1
    pool_all = sorted(set(p for n in ns for p in factor_xn1(n)))
    for phi in pool_all:
        a = v_phi(H, phi)
        if a:
            ord_route2 = lcm_int(ord_route2, ord_x_mod_phi_a(phi, a))
    if ord_route2 != ord_actual:
        return ("ord routes differ", list(ns), list(gs),
                ord_actual, ord_route2)
    counters["ord_routes"] += 1
    # per-prime exponents of G
    Gf = factorize_int(G)
    nfac = [factorize_int(n) for n in ns]
    A = sorted(b, reverse=True)[1]
    Ep = {}
    for p in Gf:
        vals = sorted((f.get(p, 0) for f in nfac), reverse=True)
        Ep[p] = vals[1]
    # pairwise scan: exact identity + predictors + witnesses
    v2_pred = 0
    odd_pred = {}
    wit2_all = False
    wit2_top = False
    wit_odd_all = {}
    wit_odd_top = {}
    x1_top_wit = False
    top_pairs_A = [(r, s) for (r, s) in pair_glen
                   if min(b[r], b[s]) == A]
    for (r, s), g0 in pair_glen.items():
        is_top_A = (min(b[r], b[s]) == A)
        for phi in sorted(factor_xn1(g0)):
            cr = (1 << b[r]) - v_phi(gs[r], phi)
            cs_ = (1 << b[s]) - v_phi(gs[s], phi)
            actual = v_phi(pair_gc[(r, s)], phi)
            if actual != min(cr, cs_):
                return ("GID violated", list(ns), list(gs),
                        r, s, phi, actual, min(cr, cs_))
            counters["exact_id"] += 1
            cm = min(cr, cs_)
            if phi == 3:
                if A >= 1 and is_top_A and cm >= (1 << (A - 1)) + 1:
                    x1_top_wit = True
            if cm >= 1:
                v2_pred = max(v2_pred, ceil_log2(cm))
                mphi = ord_x_mod_phi(phi)
                for p, e in factorize_int(mphi).items():
                    odd_pred[p] = max(odd_pred.get(p, 0), e)
                if A >= 1 and cm >= (1 << (A - 1)) + 1:
                    wit2_all = True
                    if is_top_A:
                        wit2_top = True
                for p in Gf:
                    if p == 2 or Ep[p] < 1:
                        continue
                    if factorize_int(mphi).get(p, 0) == Ep[p]:
                        wit_odd_all[p] = True
                        if min(nfac[r].get(p, 0),
                               nfac[s].get(p, 0)) == Ep[p]:
                            wit_odd_top[p] = True
    # per-prime comparison, tightness, pruning, loss bookkeeping
    ordf = factorize_int(ord_actual)
    tight = (ord_actual == G)
    for p, ep in Gf.items():
        v_act = ordf.get(p, 0)
        if p == 2:
            v_pred = v2_pred
        else:
            v_pred = odd_pred.get(p, 0)
        if v_act != v_pred:
            return ("VP mismatch", list(ns), list(gs), p,
                    v_act, v_pred)
        counters["vp_exact"] += 1
        if ep >= 1:
            tight_p = (v_act == ep)
            if p == 2:
                if A < 1:
                    return ("A<1 but v2(G)>=1", list(ns))
                if tight_p != wit2_all:
                    return ("W2 wrong", list(ns), list(gs),
                            tight_p, wit2_all)
                if wit2_all != wit2_top:
                    return ("PRUNE2 violated", list(ns), list(gs))
                counters["prune2"] += 1
            else:
                w_all = wit_odd_all.get(p, False)
                w_top = wit_odd_top.get(p, False)
                if tight_p != w_all:
                    return ("WODD wrong", list(ns), list(gs), p,
                            tight_p, w_all)
                if w_all != w_top:
                    return ("PRUNE-odd violated", list(ns), list(gs), p)
                counters["prune_odd"] += 1
        if ep >= 1 and v_act < ep:
            stats["loss_hist"][p] = stats["loss_hist"].get(p, 0) + 1
            if p == 2:
                # LOSS2: x+1 must be killed in every top pair
                for (r, s) in top_pairs_A:
                    kr = v_phi(gs[r], 3) >= (1 << b[r]) - (1 << (A - 1))
                    ks = v_phi(gs[s], 3) >= (1 << b[s]) - (1 << (A - 1))
                    if not (kr or ks):
                        return ("LOSS2 violated", list(ns), list(gs),
                                r, s)
                counters["loss2_x1kill"] += 1
    # x1-only census (A >= 1): does x+1 alone predict 2-tightness?
    if A >= 1:
        if x1_top_wit == wit2_top:
            counters["x1_agree"] += 1
        else:
            counters["x1_disagree"] += 1
    # ord reconstruction from the g-side formula
    rec = 1
    for p in Gf:
        rec *= p ** (v2_pred if p == 2 else odd_pred.get(p, 0))
    if rec != ord_actual:
        return ("ord reconstruct failed", list(ns), list(gs),
                rec, ord_actual)
    counters["ord_reconstruct"] += 1
    counters["cases"] += 1
    return {"ns": list(ns), "gs": list(gs), "ord": ord_actual, "G": G,
            "tight": tight, "A": A, "wit2": wit2_top,
            "wit_odd": {p: wit_odd_top.get(p, False)
                        for p in Gf if p != 2 and Ep[p] >= 1},
            "H": H}


def check_cyc_exist(counters, dmax=99):
    """For odd d: some irreducible phi | x^d+1 has m_phi = d."""
    for d in range(1, dmax + 1, 2):
        try:
            fac = factor_xn1(d)
        except ValueError:
            counters["cyc_skip"] += 1
            continue
        ok = False
        for phi in fac:
            if ord_x_mod_phi(phi) == d:
                ok = True
                break
        if not ok:
            return ("CYC failed", d)
        counters["cyc_exist"] += 1
    return None


def worked_examples(counters):
    # WE1: (2,2) g=(x+1,1): minimal untight, 2-loss, x+1 killed
    s = run_case((2, 2), (3, 1), counters, {"loss_hist": {}})
    if isinstance(s, tuple):
        return ("WE1 failed", s)
    if not (s["ord"] == 1 and s["G"] == 2 and not s["tight"]
            and s["A"] == 1 and not s["wit2"]):
        return ("WE1 mismatch", s)
    counters["worked"] += 1
    # WE2: the (6,6,6) gem; g = (x^2+x+1, x^4+x^3+x+1, (x^2+x+1)^2)
    g3 = pmul(7, 7)
    s = run_case((6, 6, 6), (7, 27, g3), counters, {"loss_hist": {}})
    if isinstance(s, tuple):
        return ("WE2 failed", s)
    if not (s["ord"] == 6 and s["G"] == 6 and s["tight"]
            and s["wit2"] and s["wit_odd"].get(3)):
        return ("WE2 mismatch", s)
    counters["worked"] += 1
    # WE3: FULL case (6,10,15), g = 1
    s = run_case((6, 10, 15), (1, 1, 1), counters, {"loss_hist": {}})
    if isinstance(s, tuple):
        return ("WE3 failed", s)
    if not (s["ord"] == 30 and s["G"] == 30 and s["tight"]):
        return ("WE3 mismatch", s)
    counters["worked"] += 1
    return None


FULL_TUPLES = []
for m in range(2, 41):
    for n in range(m, 41):
        FULL_TUPLES.append((m, n))
for a in range(2, 9):
    for bb in range(a, 9):
        for c in range(bb, 9):
            if a * bb * c <= 512:
                FULL_TUPLES.append((a, bb, c))
FULL_TUPLES.extend([
    (2, 2, 2, 2), (2, 2, 2, 3), (2, 2, 3, 3), (2, 3, 3, 3),
    (3, 3, 3, 3), (4, 4, 4, 4), (2, 2, 2, 2, 2), (2, 2, 2, 2, 3),
    (3, 3, 3, 3, 3), (2, 2, 2, 2, 2, 2), (2, 2, 2, 3, 3, 3),
])


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    stats = {"loss_hist": {}, "tight_core": 0, "tight_ext": 0,
             "tight_full": 0}

    def do_case(ns, gs):
        s = run_case(tuple(ns), tuple(gs), counters, stats)
        if isinstance(s, tuple):
            fails.append(s)
            return False
        return s["tight"]

    # worked examples first
    res = worked_examples(counters)
    if res:
        fails.append(res)

    # core space (identical generator to the K3243..K3247 kits)
    core_cases = 0
    if not fails:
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
            for t in idxs:
                gs = []
                tt = t
                for dl in dlists:
                    gs.append(dl[tt % len(dl)])
                    tt //= len(dl)
                core_cases += 1
                if do_case(ns, gs):
                    stats["tight_core"] += 1
                if len(fails) > 20:
                    break
            if len(fails) > 20:
                break
    counters["core_cases"] = core_cases

    # ext space
    ext_cases = 0
    if not fails:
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
                if do_case(ns, gs):
                    stats["tight_ext"] += 1
                if len(fails) > 20:
                    break
            if len(fails) > 20:
                break
    counters["ext_cases"] = ext_cases

    # FULL space (g_r = 1): every case must be tight with witnesses
    full_cases = 0
    if not fails:
        for ns in FULL_TUPLES:
            if not all(safe_n(n) for n in ns):
                continue
            G = 1
            for r in range(len(ns)):
                for s in range(r + 1, len(ns)):
                    G = lcm_int(G, gcd_int(ns[r], ns[s]))
            if G > 4096:
                continue
            full_cases += 1
            s = run_case(tuple(ns), tuple([1] * len(ns)),
                          counters, stats)
            if isinstance(s, tuple):
                fails.append(s)
                break
            if not s["tight"]:
                fails.append(("FULL not tight", list(ns), s["ord"], s["G"]))
                break
            counters["full_tight"] += 1
            # witness existence for every prime with exponent >= 1
            Gf = factorize_int(s["G"])
            b = [v2n(n) for n in ns]
            A = sorted(b, reverse=True)[1]
            for p, ep in Gf.items():
                if ep < 1:
                    continue
                if p == 2:
                    if A >= 1 and not s["wit2"]:
                        fails.append(("FULL 2-witness missing", list(ns)))
                        break
                else:
                    if not s["wit_odd"].get(p):
                        fails.append(("FULL odd witness missing",
                                      list(ns), p))
                        break
            counters["full_wit"] += 1
            if fails:
                break
    counters["full_cases"] = full_cases

    # cyclotomic existence
    if not fails:
        res = check_cyc_exist(counters)
        if res:
            fails.append(res)

    elapsed = time.time() - t0
    result = {
        "meta": {
            "core_cases": core_cases,
            "ext_cases": ext_cases,
            "full_cases": full_cases,
            "fails": len(fails),
            "elapsed_sec": round(elapsed, 3),
            "deterministic_note":
                "byte-identical on re-run except elapsed_sec",
        },
        "census": {
            "tight_core": stats["tight_core"],
            "tight_ext": stats["tight_ext"],
            "tight_total": stats["tight_core"] + stats["tight_ext"],
            "loss_hist": dict(sorted(stats["loss_hist"].items())),
            "k3244_anchor_expected": {
                "tight_total": 3193, "tight_core": 1900,
                "loss_hist": {"2": 1632, "3": 849, "5": 247,
                              "7": 78, "11": 38, "13": 12},
            },
        },
        "check_counter": dict(sorted(counters.items())),
        "fails": fails,
    }
    js = json.dumps(result, indent=1, sort_keys=False)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js)
        print("core=%d ext=%d full=%d fail=%d"
              % (core_cases, ext_cases, full_cases, len(fails)))
        print("  tight core=%d ext=%d total=%d"
              % (stats["tight_core"], stats["tight_ext"],
                 stats["tight_core"] + stats["tight_ext"]))
        print("  loss_hist " + " ".join(
            "%d:%d" % (p, c) for p, c in sorted(stats["loss_hist"].items())))
        for key in sorted(counters):
            print("  %-16s %d" % (key, counters[key]))
        print("RESULT: " + ("ALL PASS" if not fails else "FAIL"))
    else:
        print(js)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
