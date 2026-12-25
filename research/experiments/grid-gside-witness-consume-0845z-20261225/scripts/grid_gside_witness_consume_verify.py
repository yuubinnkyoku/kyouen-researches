#!/usr/bin/env python3
"""grid_gside_witness_consume_verify.py -- K3247 kit verifier.

Claims verified (universal where stated; setting of K3238/K3239/K3244/
K3245; identical case space to K3243/K3244/K3245/K3246 core+ext, plus the
K3246 A/B counterexample cases).

GSIDE (g-side witness criterion; resolves K3244 open "characterize from
the g side which g-tuples lose a prime")
  Consumption/budget notation (uses only n_r and g_r, never cof_r):
    u[phi][r] := v_phi(g_r)                     (consumption)
    B[phi][r] := v_phi(x^n_r+1) = 2^v2(n_r)     (budget; d_phi odd,
                                                 phi | x^n+1 iff d_phi | n)
    w[phi][r] := B - u = v_phi(cof_r)           (retention)
  ord(x mod phi^c) = d_phi * 2^ceil(log2 c) with d_phi odd (all roots of
  an irreducible over F2 have odd order), so:
    v2(ord(x mod h)) = max_{phi^c || h} ceil(log2 c)
    v_p(ord(x mod h)) = max_{phi^c || h} v_p(d_phi)   (p odd)

  TOPPAIR (lemma): a pair (r,s) contributes v_p = v_p(G) only if it is a
  p-top pair: min(v_p(n_r), v_p(n_s)) = v_p(G) =: E_p (= second max of the
  v_p(n_r); integer max-min identity).  For odd p the contribution is
  bounded by v_p(d_phi) <= min(v_p(n_r), v_p(n_s)); for p = 2 by
  ceil(log2 min(w_r, w_s)) <= min(v2(n_r), v2(n_s)) <= A.

  GSIDE-2: with A = v2(G) >= 1:
    v2(ord(tau|K)) = A  <=>  some phi and some 2-top pair (r,s) have
    d_phi | gcd(n_r, n_s) (i.e. B[phi][r], B[phi][s] > 0) and
        min(w[phi][r], w[phi][s]) >= 2^(A-1) + 1.
  (On a 2-top pair min(w_r, w_s) <= 2^A automatically, so the condition is
  exactly ceil(log2 min) = A; on any pair min(w_r,w_s) <= 2^A and non-top
  pairs are capped at 2^(A-1).)

  GSIDE-ODD: for an odd prime p with E_p = v_p(G) >= 1:
    v_p(ord(tau|K)) = E_p  <=>  some phi with v_p(d_phi) = E_p and some
    p-top pair (r,s) have d_phi | gcd(n_r, n_s) and
        min(w[phi][r], w[phi][s]) >= 1   (phi survives in both cofactors).

  GSIDE-TIGHT: tight (ord(tau|K) = G) iff every prime p | G is witnessed
  in the g-side sense.  Decision procedure touches only (n_r, u[phi][r]).
  Per-prime exact values v_p(ord) are also predicted g-side (max over
  pairs of the u-only pair orders) and cross-checked against two cof
  routes (pairwise lcm = K3244 POI, ann = K3244 PAT/K3239 closed form).

MONO (consumption monotonicity; unifies TIGHT with GEN mg)
  If g'_r | g_r for all r (de-consumption) then
      ord(tau|K(g)) | ord(tau|K(g'))   and   mg(g) <= mg(g').
  Both the order and the minimal number of generators (K3245 GEN:
  mg = max_phi max(0, #{r: w[phi][r] >= 1} - 1)) are monotone non-
  decreasing under de-consumption: consuming g-depth can never increase
  either.  Corollaries: the tight g-tuples form a divisibility up-set
  (de-consumption preserves tightness), {mg >= t} likewise, and C1
  (ord | G) is MONO + FULL (g = 1 consumes nothing, ord(1) = G).
  Machine check: one de-consume step (remove one phi-power from the
  first admissible g_r) and one consume step per case.

CLASS-INV (resolves the K3246 open sub-question "TIGHT behavior in
P_joint collision classes")
  ord(tau|K) is an invariant of the module class (K3239 iso class), and
  G depends only on n, so tightness is a function of (module class, n):
  within a K3246 collision class (same n, same module key, different
  P_joint) ord and tightness are IDENTICAL; only the witness assignment
  (which pair carries which prime) can differ.  Across different n in
  the same module class, ord stays constant but tightness may vary
  (G changes).  Checked on the full census + the explicit A/B pair.

CENSUS (finite data): tight/untight and lost-prime histograms (K3244
regression anchors), repair-cost histograms (minimum number of
phi-powers to de-consume from g to restore each lost prime), mg vs
tight cross-tab, 2-witness carrier anatomy (x+1 vs higher phi), module
class census with K3246 collision reproduction.

Deterministic: re-run is byte-identical except meta.elapsed_sec.
stdlib only.
"""

import json
import sys
import time
from collections import defaultdict
from math import gcd


# ------------------------------------------------------------ F2[x] as ints
# arithmetic core inherited verbatim from the K3243/K3244/K3245/K3246 kits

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


def ppow_x_mod(s, m):
    """x^s mod m (m != 1)."""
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


# ------------------------------------------------------- integer helpers

def ilcm(a, b):
    return a // gcd(a, b) * b


def vp_int(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def secondmax(vals):
    s = sorted(vals, reverse=True)
    return s[1]


def ceil_log2(c):
    """smallest t >= 0 with 2^t >= c; c >= 1."""
    return (c - 1).bit_length()


# --------------------------------------------------- d_phi and ord(x mod h)

_D_CACHE = {}


def d_of(phi):
    """d_phi = (odd) order of the roots of the irreducible phi.

    phi | Phi_e(x) (mod 2) iff d_phi = e, so the first odd e with
    phi | Phi_e is the order.  d_phi <= 39 in this case space.
    """
    if phi in _D_CACHE:
        return _D_CACHE[phi]
    for e in range(1, 130, 2):
        if pmod(phi_d(e), phi) == 0:
            _D_CACHE[phi] = e
            return e
    raise AssertionError("no d found for phi=%d" % phi)


def ord_x_mod(h, pool):
    """ord(x mod h) via ord(x mod phi^c) = d_phi * 2^ceil(log2 c)."""
    if h == 1:
        return 1
    o = 1
    for phi in pool:
        c = v_phi(h, phi)
        if c:
            o = ilcm(o, d_of(phi) * (1 << ceil_log2(c)))
    return o


def ord_formula_anchor(pool, cmax=8):
    """Direct check of ord(x mod phi^c) = d_phi * 2^ceil(log2 c):
    x^t = 1 mod phi^c and x^(t/q) != 1 for every prime q | t."""
    checked = 0
    for phi in sorted(pool):
        d = d_of(phi)
        for c in range(1, cmax + 1):
            m = ppow(phi, c)
            t = d * (1 << ceil_log2(c))
            if ppow_x_mod(t, m) != 1:
                return ("ord anchor x^t != 1", phi, c)
            for q in prime_factors(t):
                if ppow_x_mod(t // q, m) == 1:
                    return ("ord anchor not minimal", phi, c, q)
            checked += 1
    return checked


# ------------------------------------------------------------ case compute

def compute_case(ns, gs):
    """All quantities for one case; routes cross-checked by the caller."""
    k = len(ns)
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        assert rem == 0, "g_r does not divide x^n_r+1"
        coofs.append(q)
    pool = sorted(set(p for n in ns for p in factor_xn1(n)))
    B = {}
    U = {}
    W = {}
    for phi in pool:
        b_row = []
        u_row = []
        w_row = []
        for r in range(k):
            b = factor_xn1(ns[r]).get(phi, 0)
            u = v_phi(gs[r], phi)
            assert u <= b, "g consumes phi absent from x^n+1"
            b_row.append(b)
            u_row.append(u)
            w_row.append(b - u)
        B[phi] = b_row
        U[phi] = u_row
        W[phi] = w_row
    pairs = [(r, s) for r in range(k) for s in range(r + 1, k)]
    # pairwise route (K3244 POI)
    pair_h = []
    pair_ord = []
    for (r, s) in pairs:
        h = pgcd(coofs[r], coofs[s])
        pair_h.append(h)
        pair_ord.append(ord_x_mod(h, pool))
    ord_pw = 1
    for o in pair_ord:
        ord_pw = ilcm(ord_pw, o)
    # ann route (K3239/K3244 PAT)
    H = 1
    cs = {}
    for phi in pool:
        sm = sorted(W[phi], reverse=True)
        u2 = sm[1]
        pos = [v for v in sm[1:] if v > 0]
        if pos:
            cs[phi] = pos
        if u2:
            H = pmul(H, ppow(phi, u2))
    ord_ann = ord_x_mod(H, pool)
    # G
    G = 1
    for (r, s) in pairs:
        G = ilcm(G, gcd(ns[r], ns[s]))
    # mg (K3245 GEN)
    mg = 0
    for phi in pool:
        cnt = sum(1 for r in range(k) if W[phi][r] >= 1)
        if cnt - 1 > mg:
            mg = cnt - 1
    # g-side prediction: u-only pair orders (never constructs cof)
    def gside_pair_ord(r, s):
        o = 1
        for phi in pool:
            if B[phi][r] == 0 or B[phi][s] == 0:
                continue
            m = min(W[phi][r], W[phi][s])
            if m >= 1:
                o = ilcm(o, d_of(phi) * (1 << ceil_log2(m)))
        return o

    pair_ord_pred = [gside_pair_ord(r, s) for (r, s) in pairs]
    ord_pred = 1
    for o in pair_ord_pred:
        ord_pred = ilcm(ord_pred, o)
    return {
        "k": k, "ns": tuple(ns), "gs": tuple(gs), "coofs": coofs,
        "pool": pool, "B": B, "U": U, "W": W, "pairs": pairs,
        "pair_h": pair_h, "pair_ord": pair_ord, "ord_pw": ord_pw,
        "pair_ord_pred": pair_ord_pred, "ord_pred": ord_pred,
        "H": H, "cs": cs, "ord_ann": ord_ann, "G": G, "mg": mg,
        "ord": ord_pw, "tight": ord_pw == G,
    }


def witness_analysis(dat):
    """g-side witness flags, repair costs, per-prime predictions."""
    ns = dat["ns"]
    k = dat["k"]
    B, U, W, pool = dat["B"], dat["U"], dat["W"], dat["pool"]
    G = dat["G"]
    out = {"primes": [], "lost": []}
    for p in prime_factors(G):
        E = vp_int(G, p)
        # integer max-min identity anchor: v_p(G) = second max v_p(n_r)
        assert E == secondmax([vp_int(n, p) for n in ns])
        if p == 2:
            thr = (1 << (E - 1)) + 1
            wits = []
            for (r, s) in dat["pairs"]:
                if min(vp_int(ns[r], 2), vp_int(ns[s], 2)) != E:
                    continue
                for phi in pool:
                    if B[phi][r] == 0 or B[phi][s] == 0:
                        continue
                    if min(W[phi][r], W[phi][s]) >= thr:
                        wits.append((phi, r, s))
            actual = vp_int(dat["ord"], 2)
            if not (len(wits) > 0) == (actual == E):
                return ("witness2 mismatch", ns, dat["gs"], E,
                        len(wits), actual)
            # repair cost (only meaningful when lost); the candidate set
            # is never empty (x+1 for p=2, factors of Phi_{p^E} for odd p)
            cost = None
            if actual < E:
                cands = []
                for (r, s) in dat["pairs"]:
                    if min(vp_int(ns[r], 2), vp_int(ns[s], 2)) != E:
                        continue
                    for phi in pool:
                        if B[phi][r] == 0 or B[phi][s] == 0:
                            continue
                        cr = max(0, U[phi][r] - (B[phi][r] - thr))
                        cs_ = max(0, U[phi][s] - (B[phi][s] - thr))
                        cands.append((cr + cs_, phi, r, s, cr, cs_))
                assert cands, "empty repair candidate set (theorem violation)"
                best = min(cands)
                cost = best[0]
                cand = {"phi": best[1], "r": best[2], "s": best[3],
                        "cr": best[4], "cs": best[5]}
            else:
                cand = None
            out["primes"].append({
                "p": 2, "E": E, "witnessed": len(wits) > 0,
                "n_wits": len(wits), "actual": actual,
                "by_x1": any(w[0] == 3 for w in wits),
                "by_higher": any(w[0] != 3 for w in wits),
                "repair": cost, "repair_cand": cand,
            })
        else:
            wits = []
            for (r, s) in dat["pairs"]:
                if min(vp_int(ns[r], p), vp_int(ns[s], p)) != E:
                    continue
                for phi in pool:
                    if B[phi][r] == 0 or B[phi][s] == 0:
                        continue
                    if vp_int(d_of(phi), p) != E:
                        continue
                    if min(W[phi][r], W[phi][s]) >= 1:
                        wits.append((phi, r, s))
            actual = vp_int(dat["ord"], p)
            if not (len(wits) > 0) == (actual == E):
                return ("witnessp mismatch", ns, dat["gs"], p, E,
                        len(wits), actual)
            cost = None
            cand = None
            if actual < E:
                cands = []
                for (r, s) in dat["pairs"]:
                    if min(vp_int(ns[r], p), vp_int(ns[s], p)) != E:
                        continue
                    for phi in pool:
                        if B[phi][r] == 0 or B[phi][s] == 0:
                            continue
                        if vp_int(d_of(phi), p) != E:
                            continue
                        cr = max(0, U[phi][r] - B[phi][r] + 1)
                        cs_ = max(0, U[phi][s] - B[phi][s] + 1)
                        cands.append((cr + cs_, phi, r, s, cr, cs_))
                assert cands, "empty repair candidate set (theorem violation)"
                best = min(cands)
                cost = best[0]
                cand = {"phi": best[1], "r": best[2], "s": best[3],
                        "cr": best[4], "cs": best[5]}
            out["primes"].append({
                "p": p, "E": E, "witnessed": len(wits) > 0,
                "n_wits": len(wits), "actual": actual, "repair": cost,
                "repair_cand": cand,
            })
        if vp_int(dat["ord"], p) < E:
            out["lost"].append(p)
    # primes not dividing G cannot appear in ord (already implied by the
    # C1 divisibility check; kept as an explicit per-case assertion)
    for p in prime_factors(dat["ord"]):
        if p not in prime_factors(dat["G"]):
            return ("ord prime outside G", ns, dat["gs"], p)
    return out


def toppair_check(dat):
    """No non-top pair achieves v_p = E_p (finite check of the lemma)."""
    ns = dat["ns"]
    G = dat["G"]
    for p in prime_factors(G):
        E = vp_int(G, p)
        for (r, s), o in zip(dat["pairs"], dat["pair_ord_pred"]):
            if vp_int(o, p) == E:
                if min(vp_int(ns[r], p), vp_int(ns[s], p)) != E:
                    return ("toppair violation", ns, dat["gs"], p, r, s)
    return None


def mono_checks(dat, counters, fails):
    """One de-consume and one consume step; MONO assertions."""
    ns, gs, pool = dat["ns"], dat["gs"], dat["pool"]
    k = dat["k"]
    # de-consume: first (r, phi) with U >= 1
    target = None
    for r in range(k):
        for phi in pool:
            if dat["U"][phi][r] >= 1:
                target = (r, phi)
                break
        if target:
            break
    if target is not None:
        r, phi = target
        g2 = list(gs)
        g2[r] = pdivmod(gs[r], phi)[0]
        c2 = compute_case(ns, tuple(g2))
        ok = (c2["ord"] % dat["ord"] == 0
              and c2["mg"] >= dat["mg"]
              and (not dat["tight"] or c2["tight"]))
        counters["mono_de"] += 1
        if not ok:
            fails.append(("mono_de fail", list(ns), list(gs), target,
                          dat["ord"], c2["ord"], dat["mg"], c2["mg"]))
        else:
            counters["mono_de_ok"] += 1
    # consume: first (r, phi) with B >= 1 and U + 1 <= B
    target = None
    for r in range(k):
        for phi in pool:
            if dat["B"][phi][r] >= 1 and dat["U"][phi][r] + 1 <= dat["B"][phi][r]:
                target = (r, phi)
                break
        if target:
            break
    if target is not None:
        r, phi = target
        g2 = list(gs)
        g2[r] = pmul(gs[r], phi)
        c2 = compute_case(ns, tuple(g2))
        ok = (dat["ord"] % c2["ord"] == 0
              and dat["mg"] >= c2["mg"]
              and (not c2["tight"] or dat["tight"]))
        counters["mono_con"] += 1
        if not ok:
            fails.append(("mono_con fail", list(ns), list(gs), target,
                          dat["ord"], c2["ord"], dat["mg"], c2["mg"]))
        else:
            counters["mono_con_ok"] += 1


def module_key(dat):
    items = tuple(sorted((p, tuple(c)) for p, c in dat["cs"].items()))
    return (dat["k"], items)


def pairwise_gcd_multiset(coofs):
    out = []
    for (r, s) in [(r, s) for r in range(len(coofs))
                   for s in range(r + 1, len(coofs))]:
        out.append(pgcd(coofs[r], coofs[s]))
    return tuple(sorted(out))


def run_case(ns, gs, counters, census, fails, tag):
    dat = compute_case(ns, gs)
    # arithmetic anchors
    for r in range(dat["k"]):
        xn1 = (1 << ns[r]) + 1
        for phi in dat["pool"]:
            b = factor_xn1(ns[r]).get(phi, 0)
            if v_phi(xn1, phi) != b:
                fails.append(("budget anchor", list(ns), list(gs), r, phi))
                return None
        for phi in dat["pool"]:
            if dat["W"][phi][r] != v_phi(dat["coofs"][r], phi):
                fails.append(("retention anchor", list(ns), list(gs),
                              r, phi))
                return None
    counters["budget_anchor"] += 1
    counters["retention_anchor"] += 1
    # order routes
    if dat["ord_pw"] != dat["ord_ann"]:
        fails.append(("ord routes differ", list(ns), list(gs),
                      dat["ord_pw"], dat["ord_ann"]))
        return None
    counters["ord_routes"] += 1
    if dat["ord_pred"] != dat["ord_pw"]:
        fails.append(("gside ord mismatch", list(ns), list(gs),
                      dat["ord_pred"], dat["ord_pw"]))
        return None
    counters["ord_gside"] += 1
    if dat["G"] % dat["ord"] != 0:
        fails.append(("C1 violation", list(ns), list(gs),
                      dat["ord"], dat["G"]))
        return None
    counters["c1_reg"] += 1
    # toppair lemma
    tp = toppair_check(dat)
    if tp:
        fails.append(tp)
        return None
    counters["toppair"] += 1
    # witness analysis
    wa = witness_analysis(dat)
    if isinstance(wa, tuple):
        fails.append(wa)
        return None
    counters["witness"] += 1
    # tight prediction: every prime of G witnessed
    pred_tight = all(pr["witnessed"] for pr in wa["primes"])
    if pred_tight != dat["tight"]:
        fails.append(("tight prediction", list(ns), list(gs),
                      pred_tight, dat["tight"]))
        return None
    counters["tight_pred"] += 1
    # MONO
    mono_checks(dat, counters, fails)
    # REPAIR apply check: de-consuming the computed minimum number of
    # phi-powers on the recorded candidate restores the lost prime
    for pr in wa["primes"]:
        if pr["repair"] is None:
            continue
        cand = pr["repair_cand"]
        phi = cand["phi"]
        g2 = list(gs)
        q, rem = pdivmod(g2[cand["r"]], ppow(phi, cand["cr"]))
        assert rem == 0
        g2[cand["r"]] = q
        q, rem = pdivmod(g2[cand["s"]], ppow(phi, cand["cs"]))
        assert rem == 0
        g2[cand["s"]] = q
        c2 = compute_case(ns, tuple(g2))
        counters["repair_apply"] += 1
        if vp_int(c2["ord"], pr["p"]) != pr["E"]:
            fails.append(("repair apply fail", list(ns), list(gs),
                          pr["p"], cand, c2["ord"]))
        else:
            counters["repair_apply_ok"] += 1
    # census
    key = module_key(dat)
    pj = pairwise_gcd_multiset(dat["coofs"])
    pov = tuple(dat["pair_ord"])
    census["mod"][key]["ords"].add(dat["ord"])
    census["mod"][key]["ns"].add(tuple(ns))
    census["mod"][key]["pj"].add(pj)
    census["mod"][key]["tight_ns"].add((tuple(ns), dat["tight"]))
    if tag in ("core", "ext", "ce"):
        # K3246 reproduction census: identical case inputs
        census["modk"][key]["pj"].add(pj)
    gkey = (tuple(ns), key)
    census["grp"][gkey]["ords"].add(dat["ord"])
    census["grp"][gkey]["tight"].add(dat["tight"])
    census["grp"][gkey]["pj"].add(pj)
    census["grp"][gkey]["pov"].add(pov)
    counters["cases_" + tag] += 1
    # stats (K3244-comparable: core+ext only; ce/we cases are legitimate
    # cases but may duplicate core samples, so they are counted separately)
    if dat["tight"]:
        counters["tot_tight"] += 1
    else:
        counters["tot_untight"] += 1
    if tag in ("core", "ext"):
        if dat["tight"]:
            counters["tight"] += 1
        else:
            counters["untight"] += 1
        for p in wa["lost"]:
            counters["lost_%d" % p] += 1
        for pr in wa["primes"]:
            if pr["p"] == 2 and pr["E"] >= 1:
                if pr["witnessed"]:
                    if pr["by_x1"] and pr["by_higher"]:
                        counters["wit2_both"] += 1
                    elif pr["by_x1"]:
                        counters["wit2_x1_only"] += 1
                    else:
                        counters["wit2_higher_only"] += 1
            if pr["repair"] is not None:
                counters["repair_%d_%d" % (pr["p"], pr["repair"])] += 1
        # mg cross-tab
        if dat["tight"]:
            counters["mg%d_tight" % dat["mg"]] += 1
        else:
            counters["mg%d_untight" % dat["mg"]] += 1
    return {"dat": dat, "wa": wa}


def slim_case(rec):
    """Compact record for worked examples."""
    dat, wa = rec["dat"], rec["wa"]
    return {
        "ns": list(dat["ns"]),
        "gs": [str(g) for g in dat["gs"]],
        "cofs": [str(c) for c in dat["coofs"]],
        "ord": dat["ord"],
        "G": dat["G"],
        "tight": dat["tight"],
        "mg": dat["mg"],
        "H": str(dat["H"]),
        "pair_ord": dat["pair_ord"],
        "pair_gcds": [str(h) for h in dat["pair_h"]],
        "primes": [{"p": pr["p"], "E": pr["E"],
                    "witnessed": pr["witnessed"],
                    "n_wits": pr["n_wits"],
                    "repair": pr.get("repair")} for pr in wa["primes"]],
        "lost": wa["lost"],
    }


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    census = {"mod": defaultdict(lambda: {"ords": set(), "ns": set(),
                                          "pj": set(),
                                          "tight_ns": set()}),
              "modk": defaultdict(lambda: {"pj": set()}),
              "grp": defaultdict(lambda: {"ords": set(), "tight": set(),
                                          "pj": set(), "pov": set()})}

    # ---- ord formula anchor over the global pool of the case space
    all_pool = set()
    for ns in TUPLES + EXT_TUPLES:
        N = 1
        for n in ns:
            N *= n
        if N > 256:
            continue
        if not all(safe_n(n) for n in ns):
            continue
        for n in ns:
            all_pool |= set(factor_xn1(n).keys())
    anc = ord_formula_anchor(sorted(all_pool), cmax=8)
    if isinstance(anc, tuple):
        fails.append(anc)
    else:
        counters["ord_formula_anchor"] = anc

    def iter_cases(tag, tuples, cap_div, cap_cfn):
        for ns in tuples:
            N = 1
            for n in ns:
                N *= n
            if N > 256:
                continue
            if not all(safe_n(n) for n in ns):
                continue
            dlists = [divisor_list(n, cap=cap_div) for n in ns]
            tot = 1
            for dl in dlists:
                tot *= len(dl)
            cap_c = cap_cfn(ns)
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
                rec = run_case(tuple(ns), tuple(gs), counters, census,
                               fails, tag)
                if rec is None and fails:
                    if len(fails) > 20:
                        return
                    # run_case already recorded the failure
                    continue
            if len(fails) > 20:
                return

    # ---- CORE: identical case space to K3243/K3244/K3245/K3246
    def core_cap(ns):
        return 20 if len(ns) == 2 else (16 if len(ns) == 3
                                        else (12 if len(ns) == 4 else 8))

    iter_cases("core", TUPLES, 12, core_cap)

    # ---- EXT: extra tuples (same checks)
    if not fails:
        iter_cases("ext", EXT_TUPLES, 6, lambda ns: 8)

    # ---- K3246 counterexample cases A/B (module class collision)
    ce = {}
    if not fails:
        psi = 0b111   # x^2 + x + 1
        x1 = 0b11     # x + 1
        p2 = ppow(psi, 3)
        p4 = ppow(psi, 4)
        s2 = ppow(x1, 2)
        s3 = ppow(x1, 3)
        s4 = ppow(x1, 4)
        XN12 = (1 << 12) + 1
        gA = (pmul(s2, p2), pmul(s3, p2), XN12)
        gB = (pmul(s2, p2), pmul(s3, p4), pmul(s4, p2))
        recA = run_case((12, 12, 12), gA, counters, census, fails, "ce")
        recB = run_case((12, 12, 12), gB, counters, census, fails, "ce")
        if recA and recB:
            dA, dB = recA["dat"], recB["dat"]
            ce = {
                "key_equal": module_key(dA) == module_key(dB),
                "ord_equal": dA["ord"] == dB["ord"],
                "tight_equal": dA["tight"] == dB["tight"],
                "G_equal": dA["G"] == dB["G"],
                "pair_ord_A": dA["pair_ord"],
                "pair_ord_B": dB["pair_ord"],
                "pair_gcds_A": [str(h) for h in dA["pair_h"]],
                "pair_gcds_B": [str(h) for h in dB["pair_h"]],
                "ord": dA["ord"],
                "G": dA["G"],
                "tight": dA["tight"],
                "lost_A": recA["wa"]["lost"],
                "lost_B": recB["wa"]["lost"],
            }
            for kk in ("key_equal", "ord_equal", "tight_equal",
                       "G_equal"):
                if not ce[kk]:
                    fails.append(("counterexample " + kk,))
                counters["ce_" + kk] = 1

    # ---- worked examples
    examples = []
    if not fails:
        psi = 0b111
        x1 = 0b11
        we = [
            ((2, 2), (x1, 1)),                       # minimal 2-loss
            ((6, 10, 15), (1, 1, 1)),                 # FULL: always tight
            ((6, 6, 6), (psi, 27, ppow(psi, 2))),     # K3244 (6,6,6) gem
        ]
        for ns, gs in we:
            rec = run_case(ns, gs, counters, census, fails, "we")
            if rec:
                examples.append(slim_case(rec))
        if not fails:
            psi3 = ppow(psi, 3)
            gA = (pmul(ppow(x1, 2), psi3), pmul(ppow(x1, 3), psi3),
                  (1 << 12) + 1)
            gB = (pmul(ppow(x1, 2), psi3), pmul(ppow(x1, 3), ppow(psi, 4)),
                  pmul(ppow(x1, 4), psi3))
            for tag, gg in (("A", gA), ("B", gB)):
                rec = run_case((12, 12, 12), gg, counters, census, fails,
                               "we")
                if rec:
                    ex = slim_case(rec)
                    ex["tag"] = tag
                    examples.append(ex)

    # ---- CLASS-INV checks over the census
    class_stats = {
        "module_classes": len(census["mod"]),
        "classes_multiple_ns": 0,
        "classes_with_tight_variation": 0,
        "classes_with_multiple_P_joint": 0,
        "ns_groups": len(census["grp"]),
        "ns_groups_multiple_P_joint": 0,
        "ns_groups_multiple_pair_ord": 0,
    }
    if not fails:
        for key, v in census["mod"].items():
            if len(v["ords"]) != 1:
                fails.append(("class ord not constant", key,
                              sorted(v["ords"])))
            if len(v["ns"]) >= 2:
                class_stats["classes_multiple_ns"] += 1
                tights = set()
                for (ns_t, tight) in v["tight_ns"]:
                    tights.add(tight)
                if len(tights) >= 2:
                    class_stats["classes_with_tight_variation"] += 1
            if len(v["pj"]) >= 2:
                class_stats["classes_with_multiple_P_joint"] += 1
        # K3246 reproduction anchor (same case inputs as the K3246 kit)
        class_stats["k3246_module_classes"] = len(census["modk"])
        class_stats["k3246_classes_with_multiple_P_joint"] = sum(
            1 for v in census["modk"].values() if len(v["pj"]) >= 2)
        for gkey, v in census["grp"].items():
            if len(v["ords"]) != 1:
                fails.append(("ns-group ord not constant", gkey))
            if len(v["tight"]) != 1:
                fails.append(("ns-group tight not constant", gkey))
            if len(v["pj"]) >= 2:
                class_stats["ns_groups_multiple_P_joint"] += 1
            if len(v["pov"]) >= 2:
                class_stats["ns_groups_multiple_pair_ord"] += 1

    # ---- census roll-up
    lost_hist = {}
    for key in counters:
        if key.startswith("lost_"):
            lost_hist[int(key[5:])] = counters[key]
    repair_hist = defaultdict(dict)
    for key in counters:
        if key.startswith("repair_"):
            parts = key.split("_")
            if len(parts) == 3 and parts[1].isdigit():
                repair_hist[int(parts[1])][int(parts[2])] = counters[key]
    mg_hist = {}
    for key in counters:
        if key.startswith("mg") and ("_tight" in key or "_untight" in key):
            mg_hist[key] = counters[key]

    elapsed = time.time() - t0
    result = {
        "meta": {
            "core_cases": counters["cases_core"],
            "ext_cases": counters["cases_ext"],
            "we_cases": counters["cases_we"],
            "ce_cases": counters["cases_ce"],
            "fails": len(fails),
            "elapsed_sec": round(elapsed, 3),
            "deterministic_note":
                "byte-identical on re-run except elapsed_sec",
        },
        "check_counter": dict(sorted(counters.items())),
        "census": {
            "tight": counters["tight"],
            "untight": counters["untight"],
            "tot_tight": counters["tot_tight"],
            "tot_untight": counters["tot_untight"],
            "lost_prime_hist": dict(sorted(lost_hist.items())),
            "repair_cost_hist": {str(p): dict(sorted(v.items()))
                                 for p, v in sorted(repair_hist.items())},
            "witness2_carrier": {
                "x1_only": counters["wit2_x1_only"],
                "higher_only": counters["wit2_higher_only"],
                "both": counters["wit2_both"],
            },
            "mg_vs_tight": dict(sorted(mg_hist.items())),
            "class_stats": class_stats,
        },
        "counterexample": ce,
        "worked_examples": examples,
        "fails": fails,
    }
    js = json.dumps(result, indent=1, sort_keys=False)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js)
        print("core=%d ext=%d we=%d ce=%d fail=%d"
              % (counters["cases_core"], counters["cases_ext"],
                 counters["cases_we"], counters["cases_ce"], len(fails)))
        for key in sorted(counters):
            print("  %-24s %d" % (key, counters[key]))
        print("module classes: %d (multi-ns %d, tight-var %d, "
              "multi-P_joint %d)"
              % (class_stats["module_classes"],
                 class_stats["classes_multiple_ns"],
                 class_stats["classes_with_tight_variation"],
                 class_stats["classes_with_multiple_P_joint"]))
        print("ns-groups: %d (multi-P_joint %d, multi-pairord %d)"
              % (class_stats["ns_groups"],
                 class_stats["ns_groups_multiple_P_joint"],
                 class_stats["ns_groups_multiple_pair_ord"]))
        print("RESULT: " + ("ALL PASS" if not fails else "FAIL"))
    else:
        print(js)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
