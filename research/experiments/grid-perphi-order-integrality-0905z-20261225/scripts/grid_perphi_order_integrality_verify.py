#!/usr/bin/env python3
"""grid_perphi_order_integrality_verify.py -- K3247 kit verifier.

Claims verified (universal; setting of K3238/K3239/K3244/K3245).
Resolves K3245 open "combinatorial explanation of N(A) = 0 mod
ord(x mod A)" by proving the stronger PER-PHI refinement.

ORD  (uniform order formula)
  For every irreducible phi | x^n+1 (any n) and a >= 1:
     ord(x mod phi^a) = m_phi * 2^ceil(log2 a),
     m_phi := ord(x mod phi)  (odd; roots live in odd-order groups).
  Proof ingredients, all machine-checked:
    (i)  m_phi is odd and m_phi | 2^deg(phi) - 1.
    (ii) valuation lemma: v_phi(x^t + 1) = 2^{v_2(t/m_phi)} for
         t = m_phi * s (and 0 when m_phi does not divide t), because
         x^m+1 is squarefree (m odd) and y^s'+1 at y = x^m has the
         second factor odd at y = 1.
    (iii) hence the minimal t with v_phi(x^t+1) >= a is
          m_phi * 2^ceil(log2 a).

PINT  (per-phi integrality refinement of the K3245 corollary)
  With N_phi(a) = #{c in K^phi : v_phi(ann(c)) = a} (K3245 ORB):
     N_phi(0) = 1,
     N_phi(a) = 2^(d*sum_i min(a-1, c_i)) * (2^(d*q) - 1),
       d = deg phi, q = #{i : c_i >= a}  (a >= 1),
  and N_phi(a) = 0 for a > max c_i.  Then for EVERY a >= 1:
     ord(x mod phi^a)  |  N_phi(a)      whenever N_phi(a) > 0.
  Proof: N_phi(a) > 0 needs q >= 1, i.e. max c_i >= a.
   - 2-part: v_2(N_phi(a)) = d * sum_i min(a-1, c_i) (the second
     factor is odd) >= d*(a-1) >= ceil(log2 a).
   - odd part: m_phi | 2^d - 1 (roots in F_{2^d}) hence
     m_phi | 2^(d*q) - 1.
  Corollary (K3245 global divisibility, now explained): by CRT,
     ord(x mod A) = lcm_phi ord(x mod phi^{a_phi})  |  prod_phi
     ord(x mod phi^{a_phi})  |  prod_phi N_phi(a_phi) = N(A).

Checks per case (core + ext case space of K3243..K3245):
  ord_formula   every phi in pool, a in 1..M_phi (capped):
                predicted order == direct order (x^t = 1 check +
                minimality over all proper divisors).
  val_lemma     every phi: v_phi(x^{m*2^j}+1) == 2^j (2^j <= cap),
                v_phi(x^{m*s}+1) == 1 for odd s in {3,5} (t <= cap).
  pint          every phi with cs != [], a in 1..u_phi:
                ord(x mod phi^a) | N_phi(a).
  lcm_route     every A | H (divisor cap): ord(x mod A) equals the
                lcm of per-phi orders.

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


def ord_x_mod_direct(mod):
    """Direct ord(x mod mod) via divisors of the predicted value."""
    if mod == 1:
        return 1
    # predicted upper bound: m * 2^ceil(log2 a) for each prime power is
    # not available for composite mod; use the lcm route as candidate.
    return None


def check_ord_formula(phi, a, counters):
    """Verify ord(x mod phi^a) = m*2^ceil(log2 a) by direct computation."""
    mod = ppow(phi, a)
    if mod == 1:
        return None
    pred = ord_x_mod_phi_a(phi, a)
    # x^pred = 1 mod phi^a
    if ppow_x_mod(pred, mod) != 1:
        return ("ord formula: x^pred != 1", phi, a, pred)
    # minimality over all proper divisors of pred
    for t in _divisors(pred):
        if t < pred and ppow_x_mod(t, mod) == 1:
            return ("ord formula: smaller order", phi, a, t, pred)
    counters["ord_formula"] += 1
    return None


def check_val_lemma(phi, counters, cap=4096):
    """v_phi(x^{m*2^j}+1) = 2^j; v_phi(x^{m*s}+1) = 1 for odd s."""
    m = ord_x_mod_phi(phi)
    j = 0
    while True:
        t = m << j
        if t > cap:
            break
        # compute x^t + 1 mod phi^(2^j + 1)
        mod = ppow(phi, (1 << j) + 1)
        r = ppow_x_mod(t, mod)
        val = v_phi(r ^ 1, phi)
        if val != (1 << j):
            return ("val lemma power", phi, j, val)
        counters["val_lemma_pow"] += 1
        j += 1
    for s in (3, 5):
        t = m * s
        if t <= cap:
            mod = ppow(phi, 2)
            r = ppow_x_mod(t, mod)
            val = v_phi(r ^ 1, phi)
            if val != 1:
                return ("val lemma odd", phi, s, val)
            counters["val_lemma_odd"] += 1
    return None


def case_data(ns, gs):
    k = len(ns)
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        assert rem == 0
        coofs.append(q)
    pool = sorted(set(p for n in ns for p in factor_xn1(n)))
    uvals = {p: [v_phi(coofs[r], p) for r in range(k)] for p in pool}
    cs = {}
    H = 1
    us = {}
    for p in pool:
        s = sorted(uvals[p], reverse=True)
        u = s[1] if k > 1 else 0
        us[p] = u
        c = [vv for vv in s[1:] if vv > 0]
        if c:
            cs[p] = sorted(c, reverse=True)
        if u:
            H = pmul(H, ppow(p, u))
    return {"k": k, "pool": pool, "uvals": uvals, "cs": cs,
            "H": H, "us": us}


def n_phi_formula(phi, cs, a):
    """N_phi(a) per K3245 ORB (a >= 1)."""
    d = pdeg(phi)
    q = sum(1 for c in cs if c >= a)
    if q == 0:
        return 0
    lo = d * sum(min(a - 1, c) for c in cs)
    return (1 << lo) * ((1 << (d * q)) - 1)


DIVISOR_CAP = 20000


def run_case(ns, gs, counters, ord_checked_max, val_checked):
    dat = case_data(ns, gs)
    # per-phi order formula (extend coverage whenever a case exhibits a
    # higher phi-valuation than everything checked so far) + valuation
    # lemma (once per phi globally)
    for p in dat["pool"]:
        M = max(dat["uvals"][p])
        lo = ord_checked_max.get(p, 0)
        hi = min(M, 64)
        for a in range(lo + 1, hi + 1):
            res = check_ord_formula(p, a, counters)
            if res:
                return res
        if hi > lo:
            ord_checked_max[p] = hi
        if p not in val_checked:
            res = check_val_lemma(p, counters)
            if res:
                return res
            val_checked.add(p)
    # PINT: per-phi integrality
    for p, c in dat["cs"].items():
        d = pdeg(p)
        m = ord_x_mod_phi(p)
        # sanity: m odd, m | 2^d - 1
        if m % 2 == 0:
            return ("m not odd", p, m)
        counters["m_odd"] += 1
        if ((1 << d) - 1) % m != 0:
            return ("m does not divide 2^d-1", p, m, d)
        counters["m_div"] += 1
        for a in range(1, max(c) + 1):
            N = n_phi_formula(p, c, a)
            if N == 0:
                return ("N_phi=0 inside range", p, a, c)
            ord_a = m * (1 << ceil_log2(a))
            if N % ord_a != 0:
                return ("PINT violated", list(ns), list(gs), p, a, N, ord_a)
            counters["pint"] += 1
    # lcm_route: ord(x mod A) = lcm of per-phi orders for A | H
    phis = [p for p in dat["pool"] if dat["us"][p] >= 1]
    exps = [dat["us"][p] for p in phis]
    total = 1
    for e in exps:
        total *= e + 1
    if total <= DIVISOR_CAP:
        for t in range(total):
            tt = t
            A = 1
            lcm_o = 1
            for i, p in enumerate(phis):
                a = tt % (exps[i] + 1)
                tt //= exps[i] + 1
                if a:
                    A = pmul(A, ppow(p, a))
                    o = ord_x_mod_phi_a(p, a)
                    l = 1
                    g = lcm_o
                    # integer lcm
                    while g:
                        l += 1
                        if l % g == 0 and l % o == 0:
                            break
                    # simpler: lcm via gcd
                    l = lcm_o * o // _gcd_int(lcm_o, o)
                    lcm_o = l
            if A == 1:
                oA = 1
            else:
                oA = None
                for s in _divisors(lcm_o):
                    if ppow_x_mod(s, A) == 1:
                        oA = s
                        break
                if oA is None:
                    return ("ord(x mod A) not found", list(ns),
                            list(gs), A)
            if oA != lcm_o:
                return ("lcm route mismatch", list(ns), list(gs), A,
                        oA, lcm_o)
            counters["lcm_route"] += 1
    else:
        counters["lcm_skip"] += 1
    counters["cases"] += 1
    return None


def _gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    ord_checked_max = {}
    val_checked = set()
    tuple_stats = []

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
            res = run_case(tuple(ns), tuple(gs), counters,
                            ord_checked_max, val_checked)
            tcount += 1
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        tuple_stats.append({"n": list(ns), "combos": tcount, "set": "core"})
        if len(fails) > 20:
            break
    core_cases = counters["cases"]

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
                res = run_case(tuple(ns), tuple(gs), counters,
                               ord_checked_max, val_checked)
                if res:
                    fails.append(res)
                    if len(fails) > 20:
                        break
            if len(fails) > 20:
                break

    elapsed = time.time() - t0
    result = {
        "meta": {
            "core_cases": core_cases,
            "ext_cases": ext_cases,
            "distinct_phi": len(ord_checked_max),
            "fails": len(fails),
            "elapsed_sec": round(elapsed, 3),
            "deterministic_note":
                "byte-identical on re-run except elapsed_sec",
        },
        "check_counter": dict(sorted(counters.items())),
        "fails": fails,
    }
    js = json.dumps(result, indent=1, sort_keys=False)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js)
        print("core=%d ext=%d phi=%d fail=%d"
              % (core_cases, ext_cases, len(ord_checked_max), len(fails)))
        for key in sorted(counters):
            print("  %-16s %d" % (key, counters[key]))
        print("RESULT: " + ("ALL PASS" if not fails else "FAIL"))
    else:
        print(js)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
