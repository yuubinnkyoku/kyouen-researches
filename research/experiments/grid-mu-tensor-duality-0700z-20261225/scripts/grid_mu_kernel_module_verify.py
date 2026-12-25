#!/usr/bin/env python3
"""K3243 (provisional): independent re-verification of K3239's kernel module
classification for the grid sum map, plus new corollary C1 (order bound) and
the mu/tensor duality dictionary data.

ATTRIBUTION: the classification of ker mu as an F2[x]-module — invariant
factors at each irreducible phi are the valuations v_phi(cof_r) with ONE
copy of the maximum dropped — is K3239 (0445z session, 0515z addendum),
proved there by induction on the truncation and verified on 33405 combos.
This script is an INDEPENDENT verifier (different proof route: per-phi
normal form with exact valuation m − u_r, injectivity of the argmax-killing
projection, dimension match; different code: spread-matrix elimination in
module coordinates).  It additionally checks the NEW corollary C1
(ord(tau|K) | lcm_{r<s} gcd(n_r, n_s)) and the semisimplicity criterion C2.

Setting (K3238): n_1..n_k >= 2 (no coprimality), N = prod n_r,
C_r = cyclic_{n_r}(g_r), g_r | x^{n_r}+1, cof_r = (x^{n_r}+1)/g_r,
mu: C_1 x ... x C_k -> F2[x]/(x^N+1),  (a_r) |-> sum_r a_r h_r,
h_r = (x^N+1)/(x^{n_r}+1)  (a_r h_r = spread of a_r, c_r = N/n_r copies).

Checked per case (direct side = raw F2 linear algebra, no valuations):
  - dim K = sum deg cof_r - deg L three ways (K3238 T2 regression);
  - flags dim ker(phi(T)^j | K) = deg(phi) * sum_{r != r*} min(u_r, j)
    for every irreducible phi and all j (pins the invariant factors);
  - one-support phi: ker(phi(T)^{u_support}) = 0;
  - ann_pred(T) = 0 with ann_pred = prod_phi phi^{secondmax};
  - ord: T^ord = I, T^s != I for proper divisors, ord | lcm pairwise gcds
    (C1, polynomial side), ord computed independently as
    min{s : ann | x^s+1};
  - tau = id boundary, cyclicity, semisimplicity: matrix side vs closed
    form vs criterion, all three agreeing;
  - regressions: k=2 ann = gcd(cof_1, cof_2) (K3238 T3 / K3239), identical
    factors ann = cof (K3238 T5 / K3239).

Deterministic, stdlib only.  Rerun -> byte-identical JSON except elapsed.
"""

import json
import sys
import time
from collections import defaultdict

# ---------------------------------------------------------------- poly utils
# polynomial = int, bit i = coefficient of x^i over F2


def pdeg(p):
    return p.bit_length() - 1 if p else -1


def pmul(a, b):
    r = 0
    while b:
        low = b & (-b)
        r ^= a << (low.bit_length() - 1)
        b ^= low
    return r


def pmod(a, m):
    dm = pdeg(m)
    if dm < 0:
        raise ZeroDivisionError
    while a and pdeg(a) >= dm:
        a ^= m << (pdeg(a) - dm)
    return a


def pdivmod(a, b):
    db = pdeg(b)
    if db < 0:
        raise ZeroDivisionError
    q = 0
    while a and pdeg(a) >= db:
        s = pdeg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def ppow_x_mod(s, m):
    """x^s mod m."""
    if pdeg(m) <= 0:
        return 0
    r = 1
    base = pmod(2, m)
    while s:
        if s & 1:
            r = pmod(pmul(r, base), m)
        base = pmod(pmul(base, base), m)
        s >>= 1
    return r


def p_is_squarefree(p):
    if p == 0:
        return False
    d = 0
    for i in range(pdeg(p), 0, -1):
        if (p >> i) & 1 and i % 2 == 1:
            d |= 1 << (i - 1)
    return pgcd(p, d) in (1,)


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


# ------------------------------------------------------------ factorization


def ord2_mod(d):
    """multiplicative order of 2 mod d (d odd >= 1)."""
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
    """cyclotomic Phi_d over F2 (x^d+1 = prod_{e|d} Phi_e in char 2)."""
    if d in _PHI_CACHE:
        return _PHI_CACHE[d]
    num = (1 << d) + 1
    den = 1
    for e in _divisors(d):
        if e < d:
            den = pmul(den, phi_d(e))
    q, r = pdivmod(num, den)
    assert r == 0, ("phi_d bad division", d)
    _PHI_CACHE[d] = q
    return q


_IRR_CACHE = {}


def irreducibles_deg(m):
    """all monic irreducible polynomials of degree m over F2 (cached)."""
    if m in _IRR_CACHE:
        return _IRR_CACHE[m]
    out = []
    for p in range(1 << m, 1 << (m + 1)):
        ok = True
        for i in range(1, m // 2 + 1):
            # gcd(p, x^{2^i}+x mod p) != 1  =>  p has a factor of degree | i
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
    """{irreducible: exponent} for x^n+1 over F2.  Raises if a cyclotomic
    piece would need enumerating more than 1024 candidate polynomials.
    Fast path: Phi_d is itself irreducible iff euler_phi(d) == ord_d(2)."""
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
            raise ValueError("ord too large for n=%d (d=%d, ord=%d)"
                             % (n, d, m))
        got = []
        for irr in irreducibles_deg(m):
            if pmod(ph, irr) == 0:
                got.append(irr)
        chk = 1
        for irr in got:
            chk = pmul(chk, irr)
        assert chk == ph, ("phi_d split failed", n, d)
        for irr in got:
            fac[irr] = 2 ** b
        prod = pmul(prod, ph)
    assert prod == (1 << nn) + 1, ("phi product mismatch", n)
    _XN1_CACHE[n] = fac
    return fac


def v_phi(f, phi):
    """multiplicity of phi in f (f != 0)."""
    e = 0
    while pmod(f, phi) == 0:
        f, _ = pdivmod(f, phi)
        e += 1
    return e


# ------------------------------------------------------------ matrix utils
# d x d matrix over F2: list of d row ints (bit j = column j)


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
    """evaluate polynomial p (int bitmask) at square matrix T."""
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


# ------------------------------------------------------------- spread masks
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


# ------------------------------------------------------------- core: one case


def run_case(ns, gs, counters, detail=None):
    """Returns None on pass, a failure record on mismatch.
    If detail is a dict, per-case module data is stored in it."""
    k = len(ns)
    N = 1
    for n in ns:
        N *= n
    facs = [factor_xn1(n) for n in ns]
    coofs = []
    for r in range(k):
        xn1 = (1 << ns[r]) + 1
        q, rem = pdivmod(xn1, gs[r])
        assert rem == 0
        coofs.append(q)
    Ws = [pdeg(c) for c in coofs]
    offs = []
    o = 0
    for w in Ws:
        offs.append(o)
        o += w
    W = o

    # ---- direct side: kernel of mu in module coordinates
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
    counters["cases"] += 1

    # ---- closed-form side: valuations
    pool = []
    seen = set()
    for r in range(k):
        for phi in sorted(facs[r]):
            if phi not in seen:
                seen.add(phi)
                pool.append(phi)
    uvals = {phi: [v_phi(coofs[r], phi) for r in range(k)] for phi in pool}
    degL = sum(pdeg(phi) * max(us) for phi, us in uvals.items())
    if d != W - degL:
        counters["fail"] += 1
        return ("dim mismatch", list(ns), list(gs), d, W - degL)
    counters["X1_dimK"] += 1

    pred = {}
    ann_pred = 1
    for phi in pool:
        us = uvals[phi]
        s = sorted(us, reverse=True)
        dropped = s[1:]
        second = dropped[0] if dropped else 0
        flags = {j: pdeg(phi) * sum(min(u, j) for u in dropped)
                 for j in range(1, second + 2)}
        pred[phi] = {"dropped": dropped, "second": second, "flags": flags}
        for _ in range(second):
            ann_pred = pmul(ann_pred, phi)

    # ---- restriction T of tau to K (RREF back-substitution)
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
            # reduce w with the same elimination rule; invariant:
            #   rem + sum_j acc_j * kbasis_j == w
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
            counters["tau_stability"] += 1
            T.append(acc)

    # ---- flag verification
    for phi in pool:
        info = pred[phi]
        if d == 0:
            for j, dim in info["flags"].items():
                if dim != 0:
                    counters["fail"] += 1
                    return ("nonzero flag at d=0", list(ns), list(gs))
            continue
        phiT = mat_poly_eval(phi, T)
        if info["second"] == 0:
            J = max(uvals[phi])
            acc = list(phiT)
            for _ in range(1, J):
                acc = mat_mul(acc, phiT)
            if mat_nullity(acc) != 0:
                counters["fail"] += 1
                return ("1-support phi torsion", list(ns), list(gs))
            counters["flag_1support"] += 1
            continue
        P = mat_eye(d)
        for j in range(1, info["second"] + 2):
            P = mat_mul(P, phiT)
            act = mat_nullity(P)
            if act != info["flags"][j]:
                counters["fail"] += 1
                return ("flag mismatch", list(ns), list(gs), phi, j, act,
                        info["flags"][j])
            counters["flag_checks"] += 1

    # ---- annihilator: ann_pred(T) == 0 (exactness follows from the flags)
    if d:
        if any(v != 0 for v in mat_poly_eval(ann_pred, T)):
            counters["fail"] += 1
            return ("ann(T) != 0", list(ns), list(gs))
    else:
        if ann_pred != 1:
            counters["fail"] += 1
            return ("ann != 1 at d=0", list(ns), list(gs))
    counters["ann_zero"] += 1

    # ---- order
    G = 1
    for r in range(k):
        for s in range(r + 1, k):
            g = gcd_int(ns[r], ns[s])
            G = G * g // gcd_int(G, g)
    if ann_pred == 1:
        ord_pred = 1
    else:
        ord_pred = None
        for s in range(1, 2049):
            if ppow_x_mod(s, ann_pred) == 1:
                ord_pred = s
                break
    if ord_pred is None:
        counters["ord_skip"] += 1
    else:
        if pmod((1 << G) + 1, ann_pred) != 0:
            counters["fail"] += 1
            return ("ord not dividing lcm of pairwise gcds", list(ns),
                    list(gs), G)
        counters["ord_divisibility"] += 1
        if d:
            if mat_pow(T, ord_pred) != mat_eye(d):
                counters["fail"] += 1
                return ("T^ord != I", list(ns), list(gs), ord_pred)
            counters["ord_matrix"] += 1
            if ord_pred <= 64:
                for s in _divisors(ord_pred)[:-1]:
                    if mat_pow(T, s) == mat_eye(d):
                        counters["fail"] += 1
                        return ("T^s == I for proper divisor", list(ns),
                                list(gs), s)
                counters["ord_minimal"] += 1

    # ---- tau = id boundary
    tau_id_actual = (d == 0) or mat_is_eye(T)
    tau_id_pred = ann_pred in (1, 3)  # ann | x+1  (ann in {1, x+1})
    crit = True
    for phi in pool:
        supp = sum(1 for u in uvals[phi] if u > 0)
        if phi == 3:
            if pred[phi]["second"] > 1:
                crit = False
        elif supp > 1:
            crit = False
    if not (tau_id_actual == tau_id_pred == crit):
        counters["fail"] += 1
        return ("tau-id boundary mismatch", list(ns), list(gs),
                tau_id_actual, tau_id_pred, crit)
    counters["tau_id_boundary"] += 1

    # ---- cyclic
    cyclic_actual = (pdeg(ann_pred) == d)
    cyclic_crit = all(
        sum(1 for u in info["dropped"] if u > 0) <= 1 for info in pred.values())
    if cyclic_actual != cyclic_crit:
        counters["fail"] += 1
        return ("cyclic mismatch", list(ns), list(gs), cyclic_actual,
                cyclic_crit)
    counters["cyclic"] += 1
    if k == 2:
        if pgcd(coofs[0], coofs[1]) != ann_pred:
            counters["fail"] += 1
            return ("k=2 ann != gcd(cof)", list(ns), list(gs))
        counters["k2_ann_gcd"] += 1
    if all((ns[r], gs[r]) == (ns[0], gs[0]) for r in range(k)):
        if ann_pred != coofs[0]:
            counters["fail"] += 1
            return ("identical ann != cof", list(ns), list(gs))
        counters["identical_ann"] += 1

    # ---- semisimple
    ss_pred = p_is_squarefree(ann_pred)
    ss_crit = all(info["second"] <= 1 for info in pred.values())
    ss_actual = True
    if d:
        for phi in pool:
            if pred[phi]["second"] == 0:
                continue
            phiT = mat_poly_eval(phi, T)
            n1 = mat_nullity(phiT)
            n2 = mat_nullity(mat_mul(phiT, phiT))
            if n1 != n2:
                ss_actual = False
    if not (ss_pred == ss_crit == ss_actual):
        counters["fail"] += 1
        return ("semisimple mismatch", list(ns), list(gs), ss_pred, ss_crit,
                ss_actual)
    counters["semisimple"] += 1

    if detail is not None:
        detail["dimK"] = d
        detail["ann"] = ann_pred
        detail["ann_deg"] = pdeg(ann_pred)
        detail["ord"] = ord_pred
        detail["ord_tight"] = (ord_pred == G)
        detail["tau_id"] = tau_id_actual
        detail["cyclic"] = cyclic_actual
        detail["semisimple"] = ss_pred
        detail["inv"] = {phi: sorted(info["dropped"], reverse=True)
                         for phi, info in pred.items()
                         if info["second"] > 0}
    return None


# ------------------------------------------------------------- case assembly


def safe_n(n):
    nn = n
    while nn % 2 == 0:
        nn //= 2
    for d in _divisors(nn):
        if d > 1 and euler_phi(d) != ord2_mod(d) \
                and 2 ** ord2_mod(d) > 1024:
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
    # k=2 regression core (K3238 T3) + stress
    (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9),
    (2, 10), (2, 12), (2, 14), (2, 15), (2, 16), (2, 18), (2, 20),
    (2, 24), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9),
    (3, 10), (3, 12), (3, 15), (3, 16), (3, 20), (3, 21), (4, 4),
    (4, 5), (4, 6), (4, 7), (4, 8), (4, 10), (4, 12), (4, 16), (4, 20),
    (5, 5), (5, 6), (5, 7), (5, 10), (5, 15), (5, 20), (6, 6), (6, 8),
    (6, 9), (6, 10), (6, 12), (6, 15), (6, 18), (7, 7), (7, 14),
    (7, 21), (8, 8), (8, 12), (8, 16), (8, 24), (9, 12), (9, 15),
    (10, 10), (10, 20), (12, 12), (12, 16), (12, 24), (15, 15), (16, 16),
    # k=3
    (2, 2, 2), (2, 2, 3), (2, 2, 4), (2, 2, 6), (2, 2, 8), (2, 3, 3),
    (2, 3, 4), (2, 3, 6), (2, 4, 4), (2, 4, 8), (2, 5, 10), (2, 6, 6),
    (2, 6, 12), (3, 3, 3), (3, 3, 5), (3, 3, 6), (3, 3, 9), (3, 3, 15),
    (3, 4, 4), (3, 5, 5), (3, 5, 15), (3, 6, 6), (3, 6, 9), (3, 7, 21),
    (3, 9, 9), (4, 4, 4), (4, 4, 8), (4, 4, 16), (4, 6, 12), (4, 8, 8),
    (5, 5, 5), (5, 5, 15), (5, 15, 15), (6, 6, 6), (6, 6, 12),
    (6, 10, 15), (6, 12, 12), (8, 8, 8), (9, 9, 9), (2, 2, 16),
    (3, 3, 12), (2, 8, 8), (2, 4, 16),
    # k=4
    (2, 2, 2, 2), (2, 2, 3, 3), (2, 2, 4, 4), (2, 3, 4, 6), (3, 3, 3, 3),
    (3, 3, 5, 5), (2, 2, 2, 4), (4, 4, 4, 4), (2, 4, 4, 4), (3, 3, 3, 9),
    (2, 2, 6, 6), (2, 2, 8, 8),
    # k=5
    (2, 2, 2, 2, 2), (3, 3, 3, 3, 3), (2, 2, 2, 3, 3), (2, 2, 4, 4, 4),
    (2, 3, 3, 5, 5), (2, 2, 2, 2, 4), (3, 3, 3, 3, 9), (2, 2, 2, 2, 8),
    (2, 2, 2, 2, 3), (2, 2, 2, 2, 5), (2, 2, 2, 2, 7), (2, 2, 3, 3, 5),
    (2, 3, 3, 3, 3), (2, 2, 2, 3, 5), (2, 5, 5, 5, 5), (2, 2, 5, 5, 5),
    # k=6
    (2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 3, 3), (2, 2, 3, 3, 3, 3),
    # higher-degree irreducibles (Phi_d irreducible: 9, 11, 13, 17, 19)
    # and split cases (Phi_7, Phi_15, Phi_21, Phi_31, Phi_33)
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

WORKED = [
    ((3, 3), (3, 3),
     "E_3 x E_3 (K3238 T3 regression): K ~= A/(x^2+x+1), ord 3, tau != id"),
    ((3, 3), (1, 1),
     "full codes: K ~= A/(x^3+1) cyclic (x+1 and x^2+x+1 both tie at max)"),
    ((3, 3, 5), (1, 1, 1),
     "full: K ~= (A/(x+1))^2 + A/(x^2+x+1), ann = x^3+1, ord 3, non-cyclic"),
    ((2, 2, 2), (1, 1, 1),
     "full: K ~= (A/(x+1)^2)^2, ann = (x+1)^2, ord 2"),
    ((2, 4, 8), (1, 1, 1),
     "full: dropped {4,2} at x+1, ann = (x+1)^4, ord 4"),
    ((2, 4), (1, 15),
     "g2 = (x+1)^3: K ~= A/(x+1), tau = id on K"),
    ((3, 6), (1, 1), "full: K ~= A/(x^3+1) cyclic, ord 3"),
    ((3, 6), (7, 63),
     "K3238 collapse boundary: A* = x+1, K = {0,(1_3,1_6)}, tau = id"),
    ((3, 3, 3), (1, 1, 1),
     "identical (K3238 T5 regression): K ~= (A/(x^3+1))^2"),
    ((4, 4), (1, 1),
     "identical full (K3238): K ~= A/((x+1)^4), single Jordan block, ord 4"),
    ((6, 10, 15), (1, 1, 1),
     "full: ann deg 8, ord 30 = lcm of pairwise gcds (tight)"),
]


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    counters = defaultdict(int)
    fails = []
    combos = 0
    tuple_stats = []
    hist = {
        "k": defaultdict(int),
        "dimK": defaultdict(int),
        "ann_deg": defaultdict(int),
        "ord": defaultdict(int),
        "tau_id": defaultdict(int),
        "cyclic": defaultdict(int),
        "semisimple": defaultdict(int),
        "gcd_gt1": defaultdict(int),
        "ord_tight": defaultdict(int),
    }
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
            res = run_case(ns, tuple(gs), counters, detail=detail)
            combos += 1
            tcount += 1
            if res is None and detail:
                hist["k"][len(ns)] += 1
                hist["dimK"][detail["dimK"]] += 1
                hist["ann_deg"][detail["ann_deg"]] += 1
                hist["ord"][detail["ord"]] += 1
                hist["tau_id"][detail["tau_id"]] += 1
                hist["cyclic"][detail["cyclic"]] += 1
                hist["semisimple"][detail["semisimple"]] += 1
                gg = 0
                for r in range(len(ns)):
                    for s in range(r + 1, len(ns)):
                        if gcd_int(ns[r], ns[s]) > 1:
                            gg = 1
                hist["gcd_gt1"][gg] += 1
                if detail.get("ord_tight"):
                    hist["ord_tight"][1] += 1
                else:
                    hist["ord_tight"][0] += 1
            if res:
                fails.append(res)
                if len(fails) > 20:
                    break
        tuple_stats.append({"n": list(ns), "combos": tcount})
        if len(fails) > 20:
            break

    worked = []
    for ns, gs, note in WORKED:
        c2 = defaultdict(int)
        detail = {}
        res = run_case(tuple(ns), tuple(gs), c2, detail=detail)
        worked.append({
            "n": list(ns), "g": list(gs), "note": note, "ok": res is None,
            "dimK": detail.get("dimK"), "ann_deg": detail.get("ann_deg"),
            "ord": detail.get("ord"), "tau_id": detail.get("tau_id"),
            "cyclic": detail.get("cyclic"), "semisimple": detail.get("semisimple"),
        })

    out = {
        "meta": {
            "script": "grid_mu_kernel_module_verify.py",
            "session": "2026-12-25 0700z fastlane",
            "claims": ["R1 independent re-verification of K3239 module "
                       "classification (flags pin invariant factors)",
                       "C1 ord(tau|K) | lcm pairwise gcds (new corollary)",
                       "C2 semisimple criterion (recorded for dictionary)",
                       "M3/M4 collapse + cyclic boundaries (K3239 系4-5 "
                       "regression)",
                       "R K3238 T2/T3/T5 regressions"],
            "combos": combos,
            "fail": len(fails),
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
    print("cases=%d fail=%d flag_checks=%d flag_1support=%d ann_zero=%d "
          "tau_id=%d ord_matrix=%d RESULT: %s" % (
              combos, len(fails), counters["flag_checks"],
              counters["flag_1support"], counters["ann_zero"],
              counters["tau_id_boundary"], counters["ord_matrix"],
              out["meta"]["result"]))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
