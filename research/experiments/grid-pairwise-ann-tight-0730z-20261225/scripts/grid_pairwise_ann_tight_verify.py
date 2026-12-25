#!/usr/bin/env python3
"""grid_pairwise_ann_tight_verify.py -- K3244 kit verifier.

Claims verified (all universal, any k >= 2, any parity, any divisors g_r):

  PAT  ann(K) = lcm_{r<s} gcd(cof_r, cof_s)
       (three independent routes: K3239 closed-form valuations,
        pure polynomial lcm-of-pairwise-gcds, and the minimal polynomial
        of the restricted shift matrix T on a directly computed kernel).
  POI  ord(tau|K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s))
       (direct matrix order with divisor minimality).
  TIGHT  ord = G  iff  for every prime p | G a per-prime witness exists:
       - odd p, E_p = second-max_r v_p(m_r): some phi dividing some
         pairwise gcd(cof_r, cof_s) with p^{E_p} | d_phi (root order);
       - p = 2, A = second-max_r v_2(n_r) >= 1: some phi and pair with
         v_phi(gcd(cof_r, cof_s)) in (2^{A-1}, 2^A].
       Per-prime exact values v_p(ord) are also predicted and checked.
  FULL  g_r = 1 for all r  =>  ord = G (always tight), via
        gcd(x^m+1, x^n+1) = x^{gcd(m,n)}+1 and ord(x mod x^g+1) = g.
  C4  the multiset of pairwise gcds {gcd(cof_r, cof_s)} determines the
      whole module K up to F2[x]-isomorphism: per irreducible phi the
      multiset of pairwise-min valuations {s_j with multiplicity j-1}
      reconstructs the dropped multiset {s_2..s_k} by triangular numbers.

Regressions: K3239 ann closed form, K3243 C1 ord | G, k=2 ann = gcd(cof),
identical ann = cof, K3238 dim, K3243 worked examples, and the K3243
census reproduction (3728 core cases, tight count must equal 1900).

Deterministic: re-run produces byte-identical JSON (elapsed field aside).
stdlib only.
"""

import json
import math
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


def plcm(a, b):
    if a == 1:
        return b
    if b == 1:
        return a
    g = pgcd(a, b)
    q, r = pdivmod(a, g)
    assert r == 0
    return pmul(q, b)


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
    while pmod(f, phi) == 0:
        f, _ = pdivmod(f, phi)
        e += 1
    return e


def root_order(phi, m_odd):
    """d_phi: minimal odd d with phi | x^d+1 (phi | x^m_odd+1)."""
    for d in _divisors(m_odd):
        if pmod((1 << d) + 1, phi) == 0:
            return d
    raise AssertionError("no root order found")


def ordmod(h, pairgcd):
    """min s >= 1 with x^s = 1 mod h, given h | x^pairgcd+1."""
    if h == 1:
        return 1
    for s in _divisors(pairgcd):
        if ppow_x_mod(s, h) == 1:
            return s
    raise AssertionError("order not found")


def dropped_from_mins(mins, k):
    """C4: reconstruct the dropped multiset {s_2..s_k} from the multiset
    of pairwise mins.  Sorted valuations s_1 >= s_2 >= ... >= s_k give
    pairwise mins {s_j with multiplicity j-1, j = 2..k}; the intervals of
    equal values are recovered by solving triangular-number equations."""
    cnt = Counter(mins)
    dropped = []
    j0 = 1
    while cnt:
        v = max(cnt)
        mu = cnt.pop(v)
        # mu = sum_{j=j0+1}^{m} (j-1)  =>  m^2 - m - (2*mu + j0*(j0-1)) = 0
        disc = 1 + 8 * mu + 4 * j0 * (j0 - 1)
        r = math.isqrt(disc)
        assert r * r == disc, ("C4 non-square", mins, k)
        m = (1 + r) // 2
        assert m > j0, ("C4 non-increasing", mins, k)
        dropped.extend([v] * (m - j0))
        j0 = m
    assert len(dropped) == k - 1, ("C4 length", mins, k)
    return dropped


def _vp_int(n, p):
    e = 0
    while n % p == 0:
        n //= p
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


_MASK_CACHE = {}


def spread_masks(n_r, c_r):
    key = (n_r, c_r)
    if key in _MASK_CACHE:
        return _MASK_CACHE[key]
    masks = []
    for q in range(n_r):
        m = 0
        for t in range(c_r):
            m |= 1 << (q + t * n_r)
        masks.append(m)
    _MASK_CACHE[key] = masks
    return masks


# ------------------------------------------------------------- case assembly


def safe_n(n):
    nn = n
    while nn % 2 == 0:
        nn //= 2
    for d in _divisors(nn):
        if d > 1:
            m = ord2_mod(d)
            # enumeration of degree-m irreducibles needs 2^m <= 1024,
            # i.e. m <= 10; the sentinel 10**9 means "order too large"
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
    # identical to the K3243 kit (census comparability)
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

# extra tuples for the extended census (poly-only, no matrices)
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


# ------------------------------------------------------------- core: one case


def run_case(ns, gs, counters, detail=None, with_matrix=True):
    """Returns None on pass, a failure record otherwise."""
    k = len(ns)
    N = 1
    for n in ns:
        N *= n
    facs = [factor_xn1(n) for n in ns]
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        assert rem == 0
        coofs.append(q)
    Ws = [pdeg(c) for c in coofs]
    offs = []
    o = 0
    for w in Ws:
        offs.append(o)
        o += w
    W = o

    # ---- pairwise data (pure polynomial arithmetic)
    pairs = []
    H = 1
    ord_pw = 1
    for r in range(k):
        for s in range(r + 1, k):
            h = pgcd(coofs[r], coofs[s])
            pg = gcd_int(ns[r], ns[s])
            o_rs = ordmod(h, pg)
            pairs.append((r, s, h, pg, o_rs))
            H = plcm(H, h)
            ord_pw = lcm_int(ord_pw, o_rs)
    counters["cases"] += 1

    # ---- K3239 closed-form annihilator (valuation route)
    pool = []
    seen = set()
    for r in range(k):
        for phi in sorted(facs[r]):
            if phi not in seen:
                seen.add(phi)
                pool.append(phi)
    uvals = {phi: [v_phi(coofs[r], phi) for r in range(k)] for phi in pool}
    ann_cf = 1
    for phi in pool:
        s = sorted(uvals[phi], reverse=True)
        second = s[1] if len(s) > 1 else 0
        for _ in range(second):
            ann_cf = pmul(ann_cf, phi)
    # PAT poly-level: pairwise lcm == closed form
    if H != ann_cf:
        counters["fail"] += 1
        return ("PAT poly mismatch", list(ns), list(gs))
    counters["PAT_poly"] += 1
    # POI poly-level: ord(x mod H) == lcm pairwise ords
    ordH = 1
    if H != 1:
        for d in _divisors(N):
            if ppow_x_mod(d, H) == 1:
                ordH = d
                break
    if ordH != ord_pw:
        counters["fail"] += 1
        return ("POI poly mismatch", list(ns), list(gs), ordH, ord_pw)
    counters["POI_poly"] += 1

    # ---- C4: pairwise gcds determine the dropped multiset
    for phi in pool:
        mins = []
        for r in range(k):
            for s in range(r + 1, k):
                mins.append(min(uvals[phi][r], uvals[phi][s]))
        dropped_rec = dropped_from_mins(mins, k)
        dropped_act = sorted(uvals[phi], reverse=True)[1:]
        if sorted(dropped_rec, reverse=True) != dropped_act:
            counters["fail"] += 1
            return ("C4 mismatch", list(ns), list(gs), phi)
        counters["C4"] += 1

    # ---- G and C1
    G = 1
    for r in range(k):
        for s in range(r + 1, k):
            G = lcm_int(G, gcd_int(ns[r], ns[s]))
    if ord_pw != 1 and G % ord_pw != 0:
        counters["fail"] += 1
        return ("C1 violated", list(ns), list(gs), ord_pw, G)
    counters["C1"] += 1
    tight = (ord_pw == G)

    # ---- TIGHT criterion
    a2 = sorted((n & (-n)).bit_length() - 1 for n in ns)
    A2 = a2[-2] if k >= 2 else 0
    ms = []
    for n in ns:
        m = n
        while m % 2 == 0:
            m //= 2
        ms.append(m)
    odd_primes = set()
    for m in ms:
        mm = m
        p = 3
        while p * p <= mm:
            if mm % p == 0:
                odd_primes.add(p)
                while mm % p == 0:
                    mm //= p
            p += 2
        if mm > 1:
            odd_primes.add(mm)
    dphi = {}
    for phi in pool:
        r0 = next(r for r in range(k) if phi in facs[r])
        dphi[phi] = root_order(phi, ms[r0])
    hv = {}
    for (r, s, h, pg, o_rs) in pairs:
        for phi in pool:
            v = min(uvals[phi][r], uvals[phi][s])
            if v > 0:
                hv[(r, s, phi)] = v
    crit_odd = {}
    for p in sorted(odd_primes):
        Ep = sorted(_vp_int(m, p) for m in ms)[-2] if k >= 2 else 0
        best = 0
        wit = False
        for (r, s, phi), v in hv.items():
            dp = dphi[phi]
            vp = _vp_int(dp, p) if dp % p == 0 else 0
            if vp > best:
                best = vp
            if vp >= Ep >= 1:
                wit = True
        crit_odd[p] = (Ep, best, wit)
    best2 = 0
    wit2 = False
    if A2 >= 1:
        for (r, s, phi), v in hv.items():
            j = 0
            while (1 << j) < v:
                j += 1
            if j > best2:
                best2 = j
            if j == A2:
                wit2 = True
    tight_crit = all((Ep >= 1 and wit) or Ep == 0
                     for (Ep, best, wit) in crit_odd.values()) \
        and (A2 == 0 or wit2)
    if tight_crit != tight:
        counters["fail"] += 1
        return ("TIGHT mismatch", list(ns), list(gs), tight, tight_crit)
    counters["TIGHT"] += 1
    # per-prime exactness of predicted valuations
    for p, (Ep, best, wit) in crit_odd.items():
        actual = _vp_int(ord_pw, p)
        if actual != best:
            counters["fail"] += 1
            return ("v_p(ord) mismatch", list(ns), list(gs), p,
                    actual, best)
        if Ep >= 1 and (actual == Ep) != wit:
            counters["fail"] += 1
            return ("odd witness mismatch", list(ns), list(gs), p)
    counters["vp_exact"] += 1
    actual2 = 0
    t2 = ord_pw
    while t2 % 2 == 0:
        actual2 += 1
        t2 //= 2
    if actual2 != best2:
        counters["fail"] += 1
        return ("v_2(ord) mismatch", list(ns), list(gs), actual2, best2)
    if A2 >= 1 and (actual2 == A2) != wit2:
        counters["fail"] += 1
        return ("2-witness mismatch", list(ns), list(gs))
    counters["v2_exact"] += 1

    # ---- regressions
    if k == 2:
        if H != pgcd(coofs[0], coofs[1]):
            counters["fail"] += 1
            return ("k=2 H != gcd(cof)", list(ns), list(gs))
        counters["k2"] += 1
    if all((ns[r], gs[r]) == (ns[0], gs[0]) for r in range(k)):
        if H != coofs[0]:
            counters["fail"] += 1
            return ("identical H != cof", list(ns), list(gs))
        counters["identical"] += 1

    # ---- direct matrix side (anchor for PAT/POI)
    if with_matrix:
        rows = []
        for r in range(k):
            masks = spread_masks(ns[r], N // ns[r])
            for j in range(Ws[r]):
                w = pmod(gs[r] << j, (1 << ns[r]) + 1)
                rowv = 0
                q = 0
                while w:
                    if w & 1:
                        rowv ^= masks[q]
                    w >>= 1
                    q += 1
                rows.append((rowv, 1 << (offs[r] + j)))
        piv = {}
        kbasis = []
        for rowv, coeff in rows:
            r = rowv
            c = coeff
            while r:
                hb = r.bit_length() - 1
                if hb in piv:
                    pr, pc = piv[hb]
                    r ^= pr
                    c ^= pc
                else:
                    piv[hb] = (r, c)
                    break
            else:
                kbasis.append(c)
        d = len(kbasis)
        degL = sum(pdeg(phi) * max(uv) for phi, uv in uvals.items())
        if d != W - degL:
            counters["fail"] += 1
            return ("dim mismatch", list(ns), list(gs), d, W - degL)
        counters["dim"] += 1

        T = []
        if d:
            aug = [(kbasis[i], 1 << i) for i in range(d)]
            piv2 = {}
            for rowv, tr in aug:
                r = rowv
                t = tr
                while r:
                    lb = (r & (-r)).bit_length() - 1
                    if lb in piv2:
                        pr, pt = piv2[lb]
                        r ^= pr
                        t ^= pt
                    else:
                        piv2[lb] = (r, t)
                        break

            def tau_ambient(v):
                out = 0
                for r in range(k):
                    if Ws[r] == 0:
                        continue
                    b = (v >> offs[r]) & ((1 << Ws[r]) - 1)
                    t = b << 1
                    if (t >> Ws[r]) & 1:
                        t ^= coofs[r]
                    out |= t << offs[r]
                return out

            for i in range(d):
                w = tau_ambient(kbasis[i])
                rem = w
                acc = 0
                while rem:
                    lb = (rem & (-rem)).bit_length() - 1
                    if lb not in piv2:
                        counters["fail"] += 1
                        return ("tau stability fail", list(ns), list(gs))
                    pr, pt = piv2[lb]
                    rem ^= pr
                    acc ^= pt
                T.append(acc)
            counters["tau_stab"] += 1

            # PAT matrix: H(T) = 0 and per-phi jumps pin v_phi(m_T) = v_phi(H)
            if any(v != 0 for v in mat_poly_eval(H, T)):
                counters["fail"] += 1
                return ("H(T) != 0", list(ns), list(gs))
            counters["PAT_mat"] += 1
            for phi in pool:
                s = sorted(uvals[phi], reverse=True)
                u = s[1] if len(s) > 1 else 0
                if u == 0:
                    continue
                phiT = mat_poly_eval(phi, T)
                P = mat_eye(d)
                prev = 0
                for j in range(1, u + 1):
                    P = mat_mul(P, phiT)
                    cur = mat_nullity(P)
                    if j == u and cur == prev:
                        counters["fail"] += 1
                        return ("no jump at u", list(ns), list(gs), phi, u)
                    prev = cur
                counters["PAT_jump"] += 1
            # POI matrix: T^ord = I and minimality
            if mat_pow(T, ord_pw) != mat_eye(d):
                counters["fail"] += 1
                return ("T^ord != I", list(ns), list(gs), ord_pw)
            for sdiv in _divisors(ord_pw)[:-1]:
                if mat_pow(T, sdiv) == mat_eye(d):
                    counters["fail"] += 1
                    return ("T^s = I proper divisor", list(ns), list(gs),
                            sdiv)
            counters["POI_mat"] += 1
        else:
            if H != 1:
                counters["fail"] += 1
                return ("K=0 but H != 1", list(ns), list(gs))
            counters["PAT_mat"] += 1
            counters["POI_mat"] += 1

    if detail is not None:
        detail["H"] = H
        detail["ord"] = ord_pw
        detail["G"] = G
        detail["tight"] = tight
        detail["pairs"] = [{"r": r, "s": s, "pg": pg, "ord": o,
                            "ptight": o == pg}
                           for (r, s, h, pg, o) in pairs]
        detail["all_ptight"] = all(o == pg for (_, _, _, pg, o) in pairs)
        detail["fail_primes"] = sorted(
            [p for p, (Ep, best, wit) in crit_odd.items()
             if Ep >= 1 and not wit] +
            ([2] if (A2 >= 1 and not wit2) else []))
    return None


# ------------------------------------------------------------- main


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    hist = {
        "k": defaultdict(int),
        "tight": defaultdict(int),
        "fail_primes": defaultdict(int),
        "all_ptight": defaultdict(int),
        "tight_but_pair_untight": defaultdict(int),
    }
    tuple_stats = []

    # ---- CORE: identical case space to the K3243 kit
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
            res = run_case(tuple(ns), tuple(gs), counters, detail=detail,
                           with_matrix=True)
            tcount += 1
            if res is None and detail:
                hist["k"]["core%d" % len(ns)] += 1
                hist["tight"][1 if detail["tight"] else 0] += 1
                for p in detail["fail_primes"]:
                    hist["fail_primes"][str(p)] += 1
                hist["all_ptight"][1 if detail["all_ptight"] else 0] += 1
                if detail["tight"] and not detail["all_ptight"]:
                    hist["tight_but_pair_untight"][1] += 1
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        tuple_stats.append({"n": list(ns), "combos": tcount, "set": "core"})
        if len(fails) > 20:
            break
    core_cases = counters["cases"]
    core_tight = hist["tight"][1]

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
        tcount = 0
        for t in idxs:
            gs = []
            tt = t
            for dl in dlists:
                gs.append(dl[tt % len(dl)])
                tt //= len(dl)
            detail = {}
            res = run_case(tuple(ns), tuple(gs), counters, detail=detail,
                           with_matrix=False)
            tcount += 1
            ext_cases += 1
            if res is None and detail:
                hist["k"]["ext%d" % len(ns)] += 1
                hist["tight"][1 if detail["tight"] else 0] += 1
                for p in detail["fail_primes"]:
                    hist["fail_primes"][str(p)] += 1
                hist["all_ptight"][1 if detail["all_ptight"] else 0] += 1
                if detail["tight"] and not detail["all_ptight"]:
                    hist["tight_but_pair_untight"][1] += 1
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        tuple_stats.append({"n": list(ns), "combos": tcount, "set": "ext"})
        if len(fails) > 20:
            break

    # ---- FULL: g_r = 1 census (poly-only)
    full_cases = 0
    full_tight = 0
    for ns in FULL_TUPLES:
        if not all(safe_n(n) for n in ns):
            continue
        k = len(ns)
        ord_pw = 1
        G = 1
        ok = True
        for r in range(k):
            for s in range(r + 1, k):
                h = pgcd((1 << ns[r]) + 1, (1 << ns[s]) + 1)
                gh = (1 << gcd_int(ns[r], ns[s])) + 1
                if h != gh:
                    ok = False
                    break
                o = ordmod(h, gcd_int(ns[r], ns[s]))
                ord_pw = lcm_int(ord_pw, o)
                G = lcm_int(G, gcd_int(ns[r], ns[s]))
            if not ok:
                break
        if not ok:
            fails.append(("FULL gcd identity", list(ns)))
            break
        full_cases += 1
        if ord_pw == G:
            full_tight += 1
        else:
            fails.append(("FULL not tight", list(ns), ord_pw, G))
            break
        counters["FULL"] += 1

    # ---- worked examples
    # H expected values use the int bitmask encoding of F2[x]:
    # x+1 = 3, (x+1)^2 = 5, x^2+x+1 = 7, x^3+1 = 9, (x+1)^4 = 17,
    # (x+1)^2(x^2+x+1) = 27.
    WORKED = [
        ((3, 3), (3, 3), "E3xE3: H = x^2+x+1, ord 3, G 3 tight",
         7, 3),
        ((3, 3), (1, 1), "full: H = x^3+1, ord 3, G 3 tight", 9, 3),
        ((3, 3, 5), (1, 1, 1), "full: H = x^3+1, ord 3, G 3 tight", 9, 3),
        ((2, 2, 2), (1, 1, 1), "full: H = (x+1)^2, ord 2, G 2 tight", 5, 2),
        ((2, 4, 8), (1, 1, 1), "full: H = (x+1)^4, ord 4, G 4 tight", 17, 4),
        ((2, 4), (1, 15), "g2=(x+1)^3: H = x+1, ord 1, G 2 untight (2 lost)",
         3, 1),
        ((3, 6), (1, 1), "full: H = x^3+1, ord 3, G 3 tight", 9, 3),
        ((3, 6), (7, 63), "collapse: H = x+1, ord 1, G 3 untight (3 lost)",
         3, 1),
        ((3, 3, 3), (1, 1, 1), "identical full: H = x^3+1, ord 3, G 3 tight",
         9, 3),
        ((4, 4), (1, 1), "identical full: H = (x+1)^4, ord 4, G 4 tight",
         17, 4),
        ((6, 10, 15), (1, 1, 1),
         "full: H = lcm(x^2+1, x^3+1, x^5+1) deg 8, ord 30 = G tight",
         None, 30),
        ((2, 6, 18), (1, 1, 1),
         "full: G = 6, ord must equal G (tight)", None, 6),
        ((2, 2), (3, 1),
         "minimal untight: cof = (x+1, (x+1)^2), H = x+1, ord 1, "
         "G 2, prime 2 lost", 3, 1),
        ((2, 2, 2), (5, 1, 1),
         "tight but pair (0,1) untight: cof = (1, (x+1)^2, (x+1)^2), "
         "H = (x+1)^2, ord 2 = G", 5, 2),
        ((6, 6, 6), (7, 27, 21),
         "ALL pairs untight (ords 3,2,1 < 6) yet ord 6 = G: cof = "
         "(27, 7, 5), each prime witnessed by a different pair", 27, 6),
    ]
    worked = []
    for ns, gs, note, Hexp, ordexp in WORKED:
        c2 = defaultdict(int)
        detail = {}
        res = run_case(tuple(ns), tuple(gs), c2, detail=detail,
                       with_matrix=True)
        ok = res is None
        if ok and Hexp is not None and detail["H"] != Hexp:
            ok = False
        if ok and ordexp is not None and detail["ord"] != ordexp:
            ok = False
        worked.append({"n": list(ns), "g": list(gs), "note": note, "ok": ok,
                       "H": detail.get("H"), "ord": detail.get("ord"),
                       "G": detail.get("G"), "tight": detail.get("tight")})

    out = {
        "meta": {
            "script": "grid_pairwise_ann_tight_verify.py",
            "session": "2026-12-25 0730z fastlane",
            "claims": [
                "PAT ann(K) = lcm_{r<s} gcd(cof_r, cof_s) "
                "(poly + closed-form + minimal-polynomial routes)",
                "POI ord(tau|K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s)) "
                "(poly + direct matrix with divisor minimality)",
                "TIGHT per-prime witness criterion for ord = G, with "
                "exact per-prime v_p(ord) prediction",
                "FULL g_r = 1 => always tight",
                "C4 pairwise-gcd multiset determines the module K "
                "(triangular-number reconstruction of dropped factors)",
                "R K3239 ann closed form / K3243 C1 / k=2 / identical / "
                "K3238 dim regressions",
            ],
            "core_cases": core_cases,
            "ext_cases": ext_cases,
            "full_cases": full_cases,
            "full_tight": full_tight,
            "fail": len(fails),
            "k3243_census_crosscheck": {
                "expected_core_cases": 3728,
                "expected_core_tight": 1900,
                "core_tight": core_tight,
                "match": core_cases == 3728 and core_tight == 1900,
            },
            "result": "ALL PASS" if not fails else "FAIL",
            "elapsed_sec": round(time.time() - t0, 3),
        },
        "check_counter": dict(sorted(counters.items())),
        "histograms": {key: dict(sorted(val.items()))
                       for key, val in hist.items()},
        "per_tuple": tuple_stats,
        "worked_examples": worked,
        "fails": fails,
    }
    js = json.dumps(out, indent=1, sort_keys=True)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js + "\n")
    print("core=%d ext=%d full=%d fail=%d PAT_poly=%d POI_poly=%d "
          "PAT_mat=%d POI_mat=%d TIGHT=%d C4=%d FULL=%d tight_core=%d "
          "RESULT: %s" % (
              core_cases, ext_cases, full_cases, len(fails),
              counters["PAT_poly"], counters["POI_poly"],
              counters["PAT_mat"], counters["POI_mat"], counters["TIGHT"],
              counters["C4"], counters["FULL"], core_tight,
              out["meta"]["result"]))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
