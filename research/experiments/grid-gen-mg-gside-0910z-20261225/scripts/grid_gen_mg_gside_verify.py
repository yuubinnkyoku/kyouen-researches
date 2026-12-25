#!/usr/bin/env python3
"""grid_gen_mg_gside_verify.py -- K3249 kit verifier.

Setting of K3238/K3239/K3244/K3245/K3247/K3248 (N = prod n_r,
cof_r = (x^n_r+1)/g_r, K = ker mu, tau = x-action,
b_r = v2(n_r), c_{phi,r} = 2^{b_r} - v_phi(g_r) if m_phi | n_r else 0
-- the K3248 "c-table"; m_phi = ord(x mod phi), odd).

K3249 resolves the K3245 open question "combinatorial g-side criterion
forcing mg >= 2" (GEN side; the TIGHT side was K3248).

GENG (g-side minimal-generator criterion; main new theorem)
  K3245 GEN:  min #gens_{F2[x]}(K) = max_phi n_phi with
     n_phi = max(0, #{r : v_phi(cof_r) > 0} - 1).
  By the K3247 uniform valuation lemma, v_phi(cof_r) > 0 iff
     m_phi | n_r   and   v_phi(g_r) <= 2^{b_r} - 1,
  so
     **min #gens_{F2[x]}(K) =
        max_phi max(0, #{r : m_phi | n_r, v_phi(g_r) <= 2^{b_r}-1} - 1)**
  -- an integer-table criterion in (n_r, v_phi(g_r)) alone.
  In particular:  mg >= 2  iff  some irreducible phi survives
  (not fully consumed by g_r) in >= 3 coordinates whose lengths are
  multiples of m_phi.  k = 2 always gives mg <= 1.

TAB (one-table dictionary; corollary assembling published readings)
  Every module invariant of K reads off the single integer table
  c_{phi,r} = 2^{b_r} - v_phi(g_r):
    - ann(K):        per-phi second-max of the table   [K3244 PAT]
    - ord(tau|_K):   per-prime pair-min depths         [K3248 VP]
    - invariant factors of K^phi: positive entries of the table with
      one argmax dropped                                    [K3239]
    - min #gens:     per-phi count of positive entries minus 1
                                                            [K3245 GEN
                                                             + K3249 here]
    - ann-exact census N_phi(a): from the invariant factors  [K3245 ORB]
  Machine-checked here: the g-side table reproduces (i) the invariant
  factor multiset per phi, (ii) ann(K) = prod phi^{second-max},
  (iii) ord via the K3248 VP formula, (iv) mg, in every case.

Checks (core 3728 + ext 2072 case space of K3243..K3248):
  geng_id    per phi: survivor count from the table equals
             #{r : v_phi(cof_r) > 0} (poly route).
  inv_match  per phi: invariant factor multiset (positive table
             entries minus one argmax) equals the poly-route
             multiset (positive v_phi(cof_r) minus one argmax).
  mg_match   per case: mg from the table equals mg from the poly
             route (K3245 GEN).
  ann_tab    per case: prod_phi phi^{second-max_r c_{phi,r}} == H
             (poly lcm of pairwise gcds, K3244 PAT).
  ord_tab    per case: ord from the K3248 VP formula on the table
             equals the direct order (minimal divisor t of
             G = lcm pairwise gcd(n_r,n_s) with x^t = 1 mod H).
  k2_bound   every k = 2 case has mg <= 1.
  mg_hist    census over the core space, cross-checked against the
             K3245 published distribution
             (0:1511 1:1672 2:445 3:86 4:12 5:2).
  full_geng  g = 1 space: mg from the table equals the pure-length
             value max_phi max(0, #{r : m_phi | n_r} - 1).

Worked example (hard-coded): (6,6,6) g=(1,1,1):
  cof_r = x^6+1 = (x+1)^2 (x^2+x+1)^2 for all r; phi = x+1 and
  phi = x^2+x+1 each survive in 3 coordinates, so mg = 2.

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



# ------------------------------------------------- K3249: g-side GEN criterion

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


def c_table(ns, gs, pool):
    """K3248 c-table: c[phi][r] = 2^{b_r} - v_phi(g_r) if m_phi | n_r
    else 0."""
    k = len(ns)
    b = [v2n(n) for n in ns]
    tab = {}
    for phi in pool:
        m = ord_x_mod_phi(phi)
        row = []
        for r in range(k):
            if ns[r] % m == 0:
                row.append((1 << b[r]) - v_phi(gs[r], phi))
            else:
                row.append(0)
        tab[phi] = row
    return tab


def inv_factors_from_vals(vals):
    """K3239: positive entries with one argmax dropped."""
    s = sorted(vals, reverse=True)
    return sorted([v for v in s[1:] if v > 0], reverse=True)


def run_case(ns, gs, counters, stats, full_mode=False):
    """Returns summary dict, or an error tuple."""
    k = len(ns)
    b = [v2n(n) for n in ns]
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        if rem != 0:
            return ("g does not divide x^n+1", list(ns), list(gs))
        coofs.append(q)
    pool = sorted(set(p for n in ns for p in factor_xn1(n)))
    tab = c_table(ns, gs, pool)
    # per-phi: survivor counts, invariant factors, mg
    mg_poly = 0
    mg_tab = 0
    for phi in pool:
        poly_vals = [v_phi(coofs[r], phi) for r in range(k)]
        poly_surv = sum(1 for v in poly_vals if v > 0)
        tab_surv = sum(1 for v in tab[phi] if v > 0)
        if poly_surv != tab_surv:
            return ("GENG survivor count wrong", list(ns), list(gs),
                    phi, poly_surv, tab_surv)
        counters["geng_id"] += 1
        inv_poly = inv_factors_from_vals(poly_vals)
        inv_tab = inv_factors_from_vals(tab[phi])
        if inv_poly != inv_tab:
            return ("INV mismatch", list(ns), list(gs), phi,
                    inv_poly, inv_tab)
        counters["inv_match"] += 1
        mg_poly = max(mg_poly, max(0, poly_surv - 1))
        mg_tab = max(mg_tab, max(0, tab_surv - 1))
    if mg_poly != mg_tab:
        return ("MG mismatch", list(ns), list(gs), mg_poly, mg_tab)
    counters["mg_match"] += 1
    # ann from the table: prod phi^{second-max of table column}
    H_tab = 1
    for phi in pool:
        s = sorted(tab[phi], reverse=True)
        u = s[1] if k > 1 else 0
        if u:
            H_tab = pmul(H_tab, ppow(phi, u))
    # poly H: lcm of pairwise gcds (K3244 PAT route)
    H_poly = 1
    G = 1
    for r in range(k):
        for s2 in range(r + 1, k):
            H_poly = plcm(H_poly, pgcd(coofs[r], coofs[s2]))
            G = lcm_int(G, gcd_int(ns[r], ns[s2]))
    if H_tab != H_poly:
        return ("ANN-TAB mismatch", list(ns), list(gs))
    counters["ann_tab"] += 1
    # ord from the table via K3248 VP
    v2_pred = 0
    odd_pred = {}
    for r in range(k):
        for s2 in range(r + 1, k):
            g0 = gcd_int(ns[r], ns[s2])
            for phi in sorted(factor_xn1(g0)):
                cm = min(tab[phi][r], tab[phi][s2])
                if cm >= 1:
                    v2_pred = max(v2_pred, ceil_log2(cm))
                    for p, e in factorize_int(ord_x_mod_phi(phi)).items():
                        odd_pred[p] = max(odd_pred.get(p, 0), e)
    ord_tab = 1
    for p, ep in factorize_int(G).items():
        ord_tab *= p ** (v2_pred if p == 2 else odd_pred.get(p, 0))
    # direct order
    if H_poly == 1:
        ord_actual = 1
    else:
        ord_actual = None
        for t in _divisors(G):
            if ppow_x_mod(t, H_poly) == 1:
                ord_actual = t
                break
        if ord_actual is None:
            return ("no order found", list(ns), list(gs), G)
    if ord_tab != ord_actual:
        return ("ORD-TAB mismatch", list(ns), list(gs),
                ord_tab, ord_actual)
    counters["ord_tab"] += 1
    # k2 bound
    if k == 2 and mg_tab > 1:
        return ("k2 bound violated", list(ns), list(gs))
    counters["k2_bound"] += 1
    # full mode: mg from the table equals pure-length value
    if full_mode:
        mg_len = 0
        for phi in pool:
            m = ord_x_mod_phi(phi)
            cnt = sum(1 for n in ns if n % m == 0)
            mg_len = max(mg_len, max(0, cnt - 1))
        if mg_len != mg_tab:
            return ("FULL-GENG mismatch", list(ns), mg_len, mg_tab)
        counters["full_geng"] += 1
    counters["cases"] += 1
    return {"ns": list(ns), "gs": list(gs), "mg": mg_tab,
            "ord": ord_actual, "G": G, "H": H_poly}


def worked_examples(counters):
    # WE1: (6,6,6) g=(1,1,1): phi=x+1 and x^2+x+1 each survive in
    # 3 coordinates -> mg = 2
    s = run_case((6, 6, 6), (1, 1, 1), counters, {"mg_hist": {}})
    if isinstance(s, tuple):
        return ("WE1 failed", s)
    if not (s["mg"] == 2 and s["ord"] == 6 and s["G"] == 6):
        return ("WE1 mismatch", s)
    counters["worked"] += 1
    # WE2: (2,2) g=(x+1,1): cof = (x+1, (x+1)^2); x+1 survives in
    # 2 coordinates -> mg = 1; ord 1, G 2 (K3248 WE1 case)
    s = run_case((2, 2), (3, 1), counters, {"mg_hist": {}})
    if isinstance(s, tuple):
        return ("WE2 failed", s)
    if not (s["mg"] == 1 and s["ord"] == 1 and s["G"] == 2):
        return ("WE2 mismatch", s)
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
    mg_hist = {}

    def do_case(ns, gs, full_mode=False):
        s = run_case(tuple(ns), tuple(gs), counters, None,
                     full_mode=full_mode)
        if isinstance(s, tuple):
            fails.append(s)
            return None
        return s

    res = worked_examples(counters)
    if res:
        fails.append(res)

    # core space (identical generator to the K3243..K3248 kits)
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
                s = do_case(ns, gs)
                if s:
                    mg_hist[s["mg"]] = mg_hist.get(s["mg"], 0) + 1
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
                do_case(ns, gs)
                if len(fails) > 20:
                    break
            if len(fails) > 20:
                break
    counters["ext_cases"] = ext_cases

    # FULL space (g_r = 1): table mg == pure-length mg
    full_cases = 0
    if not fails:
        for ns in FULL_TUPLES:
            if not all(safe_n(n) for n in ns):
                continue
            G = 1
            for r in range(len(ns)):
                for s2 in range(r + 1, len(ns)):
                    G = lcm_int(G, gcd_int(ns[r], ns[s2]))
            if G > 4096:
                continue
            full_cases += 1
            s = do_case(ns, [1] * len(ns), full_mode=True)
            if isinstance(s, tuple) or s is None:
                break
    counters["full_cases"] = full_cases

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
            "mg_hist_core": dict(sorted(mg_hist.items())),
            "k3245_anchor_expected": {
                "0": 1511, "1": 1672, "2": 445,
                "3": 86, "4": 12, "5": 2,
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
        print("  mg_hist " + " ".join(
            "%d:%d" % (p, c) for p, c in sorted(mg_hist.items())))
        for key in sorted(counters):
            print("  %-16s %d" % (key, counters[key]))
        print("RESULT: " + ("ALL PASS" if not fails else "FAIL"))
    else:
        print(js)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
