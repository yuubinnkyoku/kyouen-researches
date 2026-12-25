#!/usr/bin/env python3
"""grid_pairwise_c4_dual_verify.py -- K3246 kit verifier.

Claims verified (universal where stated; setting of K3238/K3239/K3244).

C4D  (C4 dual / inverse, resolves K3244 open "C4 inverse map")
  Per irreducible phi, with k = number of cyclic factors and cs_phi =
  the positive invariant factors of K^phi (K3239: the valuations
  v_phi(cof_r) with one maximum removed, zeros dropped):

  (a) INVERSE (new, constructive): the multiset of pairwise minima
        P_phi = { min(v_phi(cof_r), v_phi(cof_s)) : r < s }
      is reconstructed from (k, cs_phi) alone:
        z = (k-1) - |cs_phi|            # zeros among s_2..s_k
        D = cs_phi + [0]*z, sorted descending:  t_1 >= ... >= t_{k-1}
        P_phi = { t_i with multiplicity i : i = 1..k-1 }.
      Proof: sorted profile s_1 >= ... >= s_k has cs_phi = positive
      part of {s_2..s_k} (K3239), so D = {s_2..s_k} exactly, and the
      pairwise-minimum multiset of a sorted profile is {s_j : mult j-1}
      (K3244 C4 lemma L2).  s_1 never occurs as a minimum.

  (b) FORWARD (K3244 C4, re-verified independently here): from P_phi
      alone, (k, cs_phi) is reconstructed by triangular solving:
      k from |P_phi| = k(k-1)/2; processing values in descending order,
      the cumulative multiplicity after the block of value v equals
      T(j-1) = (j-1)j/2 at each block end j, strictly increasing in j,
      so the block structure (positions j0..j1 sharing value v) is
      unique.  cs_phi = positive values of s_2..s_k with multiplicities.

      Hence per phi: (k, cs_phi) <-> P_phi is a constructive
      BIJECTION.  The pairwise-gcd multiset determines K (K3244 C4)
      and, given k, K determines the per-phi pairwise-minimum
      multisets -- but nothing more.

  (c) JOINT FAILURE (new): the multiset of pairwise-gcd POLYNOMIALS
        { gcd(cof_r, cof_s) : r < s }
      is NOT determined by (k, K).  Explicit counterexample
      (k = 3, n = (12,12,12), x^12+1 = (x+1)^4 * psi^4 with
      psi = x^2+x+1):
        A: g = ((x+1)^2 psi^3, (x+1)^3 psi^3, x^12+1)
           cof = ((x+1)^2 psi, (x+1) psi, 1)
           v_x+1 = (2,1,0), v_psi = (1,1,0)
        B: g = ((x+1)^2 psi^3, (x+1)^3 psi^4, (x+1)^4 psi^3)
           cof = ((x+1)^2 psi, (x+1), psi)
           v_x+1 = (2,1,0), v_psi = (1,0,1)
      A and B have identical per-phi cs ([1] for both x+1 and psi),
      identical H = (x+1) psi, identical dim K = 3 (both routes), so
      K_A = K_B as F2[x]-modules with tau (K3239).  But
        P_A = { (x+1)psi, 1, 1 }   !=   P_B = { x+1, psi, 1 }.
      So the map "pairwise-gcd multiset -> K" (K3244 C4) is genuinely
      one-directional: not injective.  The per-phi information is all
      that K retains.

CENSUS (finite data): over the K3243/K3244/K3245 core case space,
group cases by the module key (k, {(phi, cs_phi)}); within a class,
count distinct pairwise-gcd polynomial multisets.  Classes with >= 2
distinct multisets measure the joint information loss.

Regressions: per-phi round trip (forward o inverse = id and
inverse o forward = id) on every phi of every core and ext case;
K3244 C4 census reproduction (same case space).

Deterministic: re-run is byte-identical except meta.elapsed_sec.
stdlib only.
"""

import json
import sys
import time
from collections import defaultdict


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


# ------------------------------------------------- C4 dual: both directions

def c4_inverse(k, cs):
    """(k, positive invariant factors) -> pairwise-min multiset (desc list)."""
    z = (k - 1) - len(cs)
    assert z >= 0
    D = sorted(cs, reverse=True) + [0] * z
    out = []
    for i, t in enumerate(D, start=1):
        out.extend([t] * i)
    return sorted(out, reverse=True)


def c4_forward(P):
    """pairwise-min multiset (desc list) -> (k, cs positive list desc)."""
    total = len(P)
    # k from k(k-1)/2 = total
    k = 1
    while k * (k - 1) // 2 < total:
        k += 1
    assert k * (k - 1) // 2 == total, "not a pairwise count"
    # blocks: process values descending; cumulative multiplicity at
    # each block end equals T(j-1) = (j-1)j/2, j = block end position.
    cnt = defaultdict(int)
    for v in P:
        cnt[v] += 1
    cs = []
    j = 1  # last position filled (positions are 2..k)
    cum = 0
    for v in sorted(cnt.keys(), reverse=True):
        m = cnt[v]
        # find block end j1 > j with T(j1-1) - T(j-1)... cumulative:
        # after this block, cumulative = T(j1 - 1)
        target = cum + m
        # solve (x-1)x/2 = target for x = j1
        x = 1
        while (x - 1) * x // 2 < target:
            x += 1
        assert (x - 1) * x // 2 == target, ("triangular solve", v, m, target)
        j1 = x
        nblock = j1 - j  # positions j+1 .. j1 hold value v
        assert nblock >= 1
        if v > 0:
            cs.extend([v] * nblock)
        j = j1
        cum = target
    assert j == k, ("blocks do not reach k", j, k)
    return k, sorted(cs, reverse=True)


def case_data(ns, gs):
    """cof_r, pool, uvals, cs, H, dimK (2 routes) for explicit (ns, gs)."""
    k = len(ns)
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        assert rem == 0, "g_r does not divide x^n_r+1"
        coofs.append(q)
    pool = sorted(set(p for n in ns for p in factor_xn1(n)))
    uvals = {p: [v_phi(coofs[r], p) for r in range(k)] for p in pool}
    cs = {}
    H = 1
    for p in pool:
        s = sorted(uvals[p], reverse=True)
        u = s[1] if k > 1 else 0
        c = [v for v in s[1:] if v > 0]
        if c:
            cs[p] = sorted(c, reverse=True)
        if u:
            H = pmul(H, ppow(p, u))
    L = 1
    for c in coofs:
        L = plcm(L, c)
    W = sum(pdeg(c) for c in coofs)
    dimK = W - pdeg(L)
    dim_phi = sum(pdeg(p) * sum(c) for p, c in cs.items())
    return {
        "k": k, "coofs": coofs, "pool": pool, "uvals": uvals,
        "cs": cs, "H": H, "dimK": dimK, "dim_phi": dim_phi,
    }


def pairwise_min_multiset(uvals_row):
    """sorted desc list of min(v_r, v_s) over r < s."""
    k = len(uvals_row)
    out = []
    for r in range(k):
        for s in range(r + 1, k):
            out.append(min(uvals_row[r], uvals_row[s]))
    return sorted(out, reverse=True)


def pairwise_gcd_multiset(coofs):
    """sorted tuple of gcd(cof_r, cof_s) polynomials over r < s."""
    k = len(coofs)
    out = []
    for r in range(k):
        for s in range(r + 1, k):
            out.append(pgcd(coofs[r], coofs[s]))
    return tuple(sorted(out))


def module_key(dat):
    """iso key of (K, tau) per K3239: k + per-phi invariant factors."""
    items = tuple(sorted((p, tuple(c)) for p, c in dat["cs"].items()))
    return (dat["k"], items)


def run_case(ns, gs, counters, census):
    dat = case_data(ns, gs)
    k = dat["k"]
    # per-phi round trip
    for p in dat["pool"]:
        row = dat["uvals"][p]
        if max(row) == 0 if row else True:
            pass
        P_direct = pairwise_min_multiset(row)
        cs_pos = dat["cs"].get(p, [])
        P_inv = c4_inverse(k, cs_pos)
        if P_inv != P_direct:
            return ("inverse mismatch", list(ns), list(gs), p,
                    P_inv, P_direct)
        counters["inv_phi"] += 1
        k2, cs2 = c4_forward(P_direct)
        if k2 != k or cs2 != cs_pos:
            return ("forward mismatch", list(ns), list(gs), p,
                    (k2, cs2), (k, cs_pos))
        counters["fwd_phi"] += 1
    # dim agreement (K3239 closed form vs W - deg L)
    if dat["dimK"] != dat["dim_phi"]:
        return ("dim mismatch", list(ns), list(gs), dat["dimK"], dat["dim_phi"])
    counters["dim"] += 1
    # joint census
    key = module_key(dat)
    pj = pairwise_gcd_multiset(dat["coofs"])
    census[key].add(pj)
    counters["cases"] += 1
    return None


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    census = defaultdict(set)
    tuple_stats = []

    # ---- CORE: identical case space to K3243/K3244/K3245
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
            res = run_case(tuple(ns), tuple(gs), counters, census)
            tcount += 1
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        tuple_stats.append({"n": list(ns), "combos": tcount, "set": "core"})
        if len(fails) > 20:
            break
    core_cases = counters["cases"]

    # ---- EXT: extra tuples (poly only, same checks)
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
                res = run_case(tuple(ns), tuple(gs), counters, census)
                if res:
                    fails.append(res)
                    if len(fails) > 20:
                        break
            if len(fails) > 20:
                break

    # ---- C4D counterexample: explicit A/B
    ce = {}
    if not fails:
        psi = 0b111  # x^2 + x + 1
        x1 = 0b11    # x + 1
        p2 = ppow(psi, 3)
        p4 = ppow(psi, 4)
        s2 = ppow(x1, 2)
        s3 = ppow(x1, 3)
        s4 = ppow(x1, 4)
        XN12 = (1 << 12) + 1
        gA = (pmul(s2, p2), pmul(s3, p2), XN12)
        gB = (pmul(s2, p2), pmul(s3, p4), pmul(s4, p2))
        dA = case_data((12, 12, 12), gA)
        dB = case_data((12, 12, 12), gB)
        checks = {
            "cs_equal": dA["cs"] == dB["cs"],
            "H_equal": dA["H"] == dB["H"],
            "dim_equal": dA["dimK"] == dB["dimK"],
            "dim_phi_equal": dA["dim_phi"] == dB["dim_phi"],
            "key_equal": module_key(dA) == module_key(dB),
            "P_joint_different":
                pairwise_gcd_multiset(dA["coofs"])
                != pairwise_gcd_multiset(dB["coofs"]),
            "P_joint_A": [str(x) for x in
                          pairwise_gcd_multiset(dA["coofs"])],
            "P_joint_B": [str(x) for x in
                          pairwise_gcd_multiset(dB["coofs"])],
            "cs": {str(p): c for p, c in sorted(dA["cs"].items())},
            "H": str(dA["H"]),
            "dimK": dA["dimK"],
        }
        ce = checks
        for kk in ("cs_equal", "H_equal", "dim_equal", "dim_phi_equal",
                   "key_equal", "P_joint_different"):
            if not checks[kk]:
                fails.append(("counterexample " + kk,))
            counters["ce_" + kk] = 1
        # the two cases also pass the per-phi round trip
        for tag, dat, gg in (("A", dA, gA), ("B", dB, gB)):
            res = run_case((12, 12, 12), gg, counters, census)
            if res:
                fails.append(("counterexample case " + tag,) + res)

    # ---- collision census summary
    nclasses = len(census)
    coll = [len(v) for v in census.values()]
    hist = defaultdict(int)
    for c in coll:
        hist[c] += 1
    ncoll = sum(1 for c in coll if c >= 2)
    # necessary-condition audit: joint non-determinacy needs k >= 3 and
    # >= 2 irreducibles with cs != [] (proved: k=2 has a single pair
    # gcd = prod phi^min; a phi with cs = [] has all pairwise mins 0).
    atrisk = 0
    atrisk_coll = 0
    outside = 0
    for key, v in census.items():
        risky = key[0] >= 3 and len(key[1]) >= 2
        if risky:
            atrisk += 1
        if len(v) >= 2:
            if risky:
                atrisk_coll += 1
            else:
                outside += 1
    examples = []
    for key, v in census.items():
        if len(v) >= 2:
            examples.append({
                "k": key[0],
                "cs": [[str(p), c] for p, c in key[1]],
                "distinct_P_joint": len(v),
            })
        if len(examples) >= 8:
            break

    elapsed = time.time() - t0
    result = {
        "meta": {
            "core_cases": core_cases,
            "ext_cases": ext_cases,
            "fails": len(fails),
            "elapsed_sec": round(elapsed, 3),
            "deterministic_note":
                "byte-identical on re-run except elapsed_sec",
        },
        "check_counter": dict(sorted(counters.items())),
        "census": {
            "module_classes": nclasses,
            "classes_with_multiple_P_joint": ncoll,
            "P_joint_count_hist": dict(sorted(hist.items())),
            "atrisk_classes_k3_2phi": atrisk,
            "atrisk_classes_with_collision": atrisk_coll,
            "collisions_outside_atrisk": outside,
            "example_classes": examples,
        },
        "counterexample": ce,
        "fails": fails,
    }
    js = json.dumps(result, indent=1, sort_keys=False)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js)
        print("core=%d ext=%d fail=%d" % (core_cases, ext_cases, len(fails)))
        for key in sorted(counters):
            print("  %-16s %d" % (key, counters[key]))
        print("module classes: %d, with multiple P_joint: %d"
              % (nclasses, ncoll))
        print("RESULT: " + ("ALL PASS" if not fails else "FAIL"))
    else:
        print(js)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
