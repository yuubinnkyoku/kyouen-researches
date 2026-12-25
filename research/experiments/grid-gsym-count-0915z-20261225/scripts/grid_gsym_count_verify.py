#!/usr/bin/env python3
"""grid_gsym_count_verify.py -- K3251 kit verifier.

Complete count of the coordinate-symmetry-invariant x-equivariant
sections.  Resolves the K3250 open question "swap 不変セクションの個数
2^{dim(K ∩ Fix)} の (n_r, g_r) からの直接閉形式" and generalizes it from
the coordinate swap (1 2) to an arbitrary subgroup Gamma of the case
automorphism group Aut(ns, gs) (coordinate permutations preserving the
(n_r, g_r) list).

Setting (K3250 kit section 1, identical notation):
  n_r (r = 0..k-1) cycle lengths, g_r | x^n_r + 1, cof_r := (x^n_r+1)/g_r,
  N := prod n_r, XN1 := x^N + 1, gh_r := XN1/cof_r,
  M := direct-sum_r F2[x]/(cof_r), W := sum_r deg cof_r,
  mu: M -> F2[x]/(XN1), (a_r) |-> XOR_r a_r*gh_r mod XN1,
  K := ker mu, L := lcm_r cof_r, u := XN1/L, uR := u mod XN1,
  G := im mu = ideal(u) ~= F2[x]/(L), S := mu^{-1}(u) (the fiber; the set
  of all x-equivariant sections, K3250 SPL-CLASS).

Claims verified (universal statements, proved in the kit README; this
script verifies them by exhaustive linear algebra on the census):

  GSYM-ORBIT  Fix(Gamma) depends only on the orbit partition P of Gamma
              on {0..k-1}; P refines the (n,g)-classes, and every
              class-refining partition arises from some Gamma <= Aut.
              => verifying all class-refining partitions = verifying
              all subgroups Gamma.
  GSYM-DECOMP K cap Fix(P) ~= (direct-sum over even orbits O of
              F2[x]/(cof_O)) + K_E  as F2[x]-modules, where
              E := odd orbits, K_E := ker(mu_E),
              mu_E: direct-sum_{O in E} F2[x]/(cof_O) -> F2[x]/(XN1),
              (a_O) |-> XOR_O a_O*gh_O.  (Even orbits cancel in mu.)
  GSYM-DIM    dim(K cap Fix(P)) = sum_{O even} deg cof_O
              + sum_{O in E} deg cof_O - deg L_E,
              L_E := lcm(cof_O : O in E) (= 1 if E empty).
              rank(mu_E) = deg L_E  (im mu_E = ideal(XN1/L_E)).
  GSYM-PHI    per-phi invariant factors:
              (K cap Fix(P))^phi ~= direct-sum over even O of
              F2[x]/(phi^{v_phi(cof_O)})  +  K_E^phi, and
              K_E^phi ~= direct-sum_{O in E, O != O*} F2[x]/(phi^{s_O}),
              s_O := v_phi(cof_O), O* := one argmax over E
              (K3239 restricted to the odd-orbit subsystem with the same
              target XN1).  Verified through the full profile
              dim phi^j (K cap Fix(P))^phi for all j.
  GSYM-EXIST  S cap Fix(P) != empty  <=>  L | L_E
              (<=> L = L_E <=> every phi | L attains its global argmax
              v_phi on some odd orbit).
  GSYM-COUNT  #(S cap Fix(P)) = 2^{dim(K cap Fix(P))} if it exists, else 0.
  GSYM-INV    the explicit K3239-style generators
              v_O = e_phi at O  -  phi^{s* - s_O} e_phi at O*
              satisfy mu(v_O) = 0 (construction identity).

Specializations (regression anchors):
  - P = discrete (Gamma = 1): dim = dim K, exists always,
    count = 2^{dim K} = #splittings (K3250 SPL-CLASS).
  - P = swap partition {{0,1},{2},...} on ns[0]=ns[1], gs[0]=gs[1]
    cases: reproduces K3250 SPL-SYM/SPL-SYM2 census exactly
    (sym_cases 305 = 257 core + 48 ext, sym_exists 206 = 184 + 22)
    through THREE independent routes (K3250's m0-based solve, the new
    E-subsystem nullity, the new closed form).

Determinism: byte-identical across reruns except meta.elapsed_sec.
stdlib only.
"""

import json
import sys
import time
from math import gcd
# ---------------------------------------------------------------- F2[x]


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


def pegcd(a, b):
    """Return (g, s) with s*a + t*b = g = gcd(a, b)."""
    old_r, r = a, b
    old_s, s = 1, 0
    while r != 0:
        q, rem = pdivmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, old_s ^ pmul(q, s)
    return old_r, old_s


def pinv(a, m):
    """Inverse of a mod m (requires gcd(a, m) = 1)."""
    a = pmod(a, m)
    g, s = pegcd(a, m)
    assert g == 1, "pinv: a not invertible mod m"
    return pmod(s, m)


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

# ------------------------------------------------------------ case pieces


def dim_of(cof):
    """dim_{F2} F2[x]/(cof) = deg(cof) (0 for cof = 1)."""
    return pdeg(cof)


def crt_idem(cof, phi):
    """CRT idempotent of the phi-primary part of F2[x]/(cof):
    1 mod phi^v, 0 on the other primary parts (v = v_phi(cof))."""
    v = v_phi(cof, phi)
    if v == 0:
        return 0
    phv = ppow(phi, v)
    rest, r = pdivmod(cof, phv)
    assert r == 0
    if rest == 1:
        return 1
    return pmod(pmul(rest, pinv(rest, phv)), cof)


def ann_of(m, coofs):
    """ann(m) as a monic polynomial; ann(0) = 1 by convention."""
    A = 1
    for a, c in zip(m, coofs):
        if c == 1:
            continue
        g = pgcd(a, c)
        q, r = pdivmod(c, g)
        assert r == 0
        A = plcm(A, q)
    return A


def mu_of(m, gh, XN1):
    acc = 0
    for a, g in zip(m, gh):
        if a:
            acc ^= pmul(a, g)
    return pmod(acc, XN1)


def kernel_basis(gh, coofs, XN1, N, W):
    """F2-basis of ker mu as M-tuples (mu as an F2-linear map)."""
    k = len(coofs)
    dims = [dim_of(c) for c in coofs]
    offs = []
    s = 0
    for d in dims:
        offs.append(s)
        s += d
    cols = []
    for r in range(k):
        for j in range(dims[r]):
            cols.append(pmod(gh[r] << j, XN1))
    rows = []
    for i in range(N):
        rw = 0
        for j, c in enumerate(cols):
            if (c >> i) & 1:
                rw |= 1 << j
        if rw:
            rows.append(rw)
    rref = []
    piv = []
    for rw in rows:
        cur = rw
        for pc, pr in zip(piv, rref):
            if (cur >> pc) & 1:
                cur ^= pr
        if cur:
            pc = pdeg(cur)
            rref.append(cur)
            piv.append(pc)
    rank = len(piv)
    free = [j for j in range(W) if j not in set(piv)]
    order = sorted(range(rank), key=lambda i: piv[i])
    basis = []
    for f in free:
        x = 1 << f
        for i in order:
            pc = piv[i]
            pr = rref[i]
            v = 0
            for j in range(pc):
                if (pr >> j) & 1:
                    v ^= (x >> j) & 1
            if v:
                x |= 1 << pc
        mt = tuple((x >> offs[r]) & ((1 << dims[r]) - 1) for r in range(k))
        basis.append(mt)
    return basis, rank


def rank_bits(vectors, width):
    """Rank over F2 of a list of `width`-bit row vectors."""
    rref = []
    r = 0
    for v in vectors:
        cur = v
        for pv in rref:
            if (cur >> pv[0]) & 1:
                cur ^= pv[1]
        if cur:
            rref.append((pdeg(cur), cur))
            r += 1
    return r


def solve_xor(images, target, width):
    """Find x with XOR_i x_i * images[i] == target (F2, `width` bits).
    Return (exists, n_free) where n_free = dim of the solution space."""
    if target == 0 and all(im == 0 for im in images):
        return True, len(images)
    rows = [(im, 1 << i) for i, im in enumerate(images)]
    # augmented Gaussian elimination: track which x-bits each row uses
    rref = []  # (pivot, row_im, row_x)
    for im, xb in rows:
        cim, cx = im, xb
        for pv, rim, rx in rref:
            if (cim >> pv) & 1:
                cim ^= rim
                cx ^= rx
        if cim:
            rref.append((pdeg(cim), cim, cx))
    # reduce target
    ct = target
    for pv, rim, rx in rref:
        if (ct >> pv) & 1:
            ct ^= rim
    if ct != 0:
        return False, 0
    n_free = len(images) - len(rref)
    return True, n_free



# ------------------------------------------------------------- lin solve


def lin_solve(images, target, width):
    """Solve XOR_i x_i * images[i] == target over F2 (images and target
    are `width`-bit row vectors, x is a bitmask over range(len(images))).
    Full RREF with identity tracking (the [A | I] trick): returns
    (exists, n_free, particular, kernel_basis) where kernel_basis is a
    list of x-bitmasks spanning {x : XOR_i x_i*images[i] == 0}.
    """
    m = len(images)
    rref = []          # [a_part, id_part, pivot]
    left_null = []     # x-bitmasks with zero image
    for i, im in enumerate(images):
        ca, cid = im, 1 << i
        for ra, rid, pv in rref:
            if (ca >> pv) & 1:
                ca ^= ra
                cid ^= rid
        if ca == 0:
            left_null.append(cid)
            continue
        pv = pdeg(ca)
        for r in rref:
            if (r[0] >> pv) & 1:
                r[0] ^= ca
                r[1] ^= cid
        rref.append([ca, cid, pv])
    ct, cxs = target, 0
    for ra, rid, pv in rref:
        if (ct >> pv) & 1:
            ct ^= ra
            cxs ^= rid
    if ct != 0:
        return False, len(left_null), None, left_null
    return True, len(left_null), cxs, left_null


# ------------------------------------------------------------ case data


def compute_case(ns, gs):
    k = len(ns)
    N = 1
    for n in ns:
        N *= n
    XN1 = (1 << N) + 1
    coofs = []
    for r in range(k):
        q, rem = pdivmod((1 << ns[r]) + 1, gs[r])
        assert rem == 0, "g_r does not divide x^n_r+1"
        coofs.append(q)
    gh = [pdivmod(XN1, c)[0] for c in coofs]
    L = 1
    for c in coofs:
        L = plcm(L, c)
    u = pdivmod(XN1, L)[0]
    uR = pmod(u, XN1)
    W = sum(dim_of(c) for c in coofs)
    pool = sorted(set(p for n in ns for p in factor_xn1(n)))
    vrow = {}
    cs = {}
    for phi in pool:
        vr = [v_phi(coofs[r], phi) for r in range(k)]
        vrow[phi] = vr
        vs = sorted(vr, reverse=True)
        pos = [v for v in vs[1:] if v > 0]
        if pos:
            cs[phi] = pos
    dimK_wl = W - pdeg(L)
    dimK_cf = sum(pdeg(phi) * sum(c) for phi, c in cs.items())
    basis, rank = kernel_basis(gh, coofs, XN1, N, W)
    dimK_null = len(basis)
    # argmax selector (K3245) + Bezout normalization to the fiber
    # (kept for the K3250 swap-route regression replication)
    sel = [0] * k
    for phi in pool:
        if v_phi(L, phi) == 0:
            continue
        vr = vrow[phi]
        mx = max(vr)
        tied = [r for r in range(k) if vr[r] == mx]
        rstar = tied[0]
        sel[rstar] ^= crt_idem(coofs[rstar], phi)
    m_sel = tuple(sel)
    w = mu_of(m_sel, gh, XN1)
    if w == 0:
        m0 = m_sel
    else:
        g, s = pegcd(w, XN1)
        assert g == u, "pegcd(w, XN1) != u"
        c = pmod(s, XN1)
        m0 = tuple(pmod(pmul(a, c), coofs[r])
                   for r, a in enumerate(m_sel))
    return {
        "k": k, "ns": tuple(ns), "gs": tuple(gs), "N": N, "XN1": XN1,
        "coofs": coofs, "gh": gh, "L": L, "u": u, "uR": uR, "W": W,
        "pool": pool, "vrow": vrow, "cs": cs,
        "dimK": dimK_wl, "dimK_cf": dimK_cf, "dimK_null": dimK_null,
        "basis": basis, "rank_mu": rank, "m0": m0,
    }


# --------------------------------------------------- orbit partitions


def partitions_of(items):
    """All set partitions of `items` (a list).  Each partition is a tuple
    of blocks (tuples).  Standard recursion, each partition once."""
    if not items:
        return [()]
    first, rest = items[0], items[1:]
    out = []
    for p in partitions_of(rest):
        out.append(_canon(((first,),) + p))
        for i in range(len(p)):
            out.append(_canon(p[:i] + (p[i] + (first,),) + p[i + 1:]))
    # dedupe (canonicalization can collide) keeping deterministic order
    seen = set()
    res = []
    for p in out:
        if p not in seen:
            seen.add(p)
            res.append(p)
    return res


def _canon(part):
    """Canonical form: each block sorted, blocks sorted."""
    return tuple(sorted(tuple(sorted(b)) for b in part))


def case_partitions(ns, gs):
    """All partitions of {0..k-1} refining the (n,g)-classes."""
    k = len(ns)
    classes = {}
    for r in range(k):
        classes.setdefault((ns[r], gs[r]), []).append(r)
    per_class = [partitions_of(cls)
                 for cls in sorted(classes.values())]
    out = []
    seen = set()
    def rec(ci, acc):
        if ci == len(per_class):
            p = _canon(tuple(acc))   # re-canonicalize across classes
            if p not in seen:
                seen.add(p)
                out.append(p)
            return
        for part in per_class[ci]:
            rec(ci + 1, acc + list(part))
    rec(0, [])
    return out


# ------------------------------------------------------ per-partition


PROFILE_J_CAP = 16
ENUM_DIM_CAP = 6
ENUM_PARTS_PER_CASE = 4


def lift_a_to_m(a_by_block, blocks, k, coofs):
    """Lift block-coordinates (list of polynomial ints, one per block,
    already reduced mod cof_O) to an M-tuple.  `blocks` is the list of
    block dicts (key "blk" = index tuple)."""
    m = [0] * k
    for b, a in zip(blocks, a_by_block):
        for r in b["blk"]:
            m[r] = a
    return tuple(m)


def flatten(mt, coofs):
    bits = 0
    off = 0
    for r, a in enumerate(mt):
        bits |= (a & ((1 << dim_of(coofs[r])) - 1)) << off
        off += dim_of(coofs[r])
    return bits


def apply_poly(mt, p, coofs):
    return tuple(pmod(pmul(a, p), coofs[r]) for r, a in enumerate(mt))


def run_partition(dat, partition, counters, census, fails, tag):
    ns, gs, k = dat["ns"], dat["gs"], dat["k"]
    coofs, gh, XN1, N = dat["coofs"], dat["gh"], dat["XN1"], dat["N"]
    L, uR, W, pool, vrow = dat["L"], dat["uR"], dat["W"], dat["pool"], dat["vrow"]
    blocks = []
    for blk in partition:
        c = coofs[blk[0]]
        blocks.append({"blk": blk, "cof": c, "gh": gh[blk[0]],
                       "par": len(blk) & 1, "deg": pdeg(c)})
    E = [b for b in blocks if b["par"] == 1]
    Ev = [b for b in blocks if b["par"] == 0]
    LE = 1
    for b in E:
        LE = plcm(LE, b["cof"])
    deg_LE = pdeg(LE)
    dim_ev = sum(b["deg"] for b in Ev)
    # closed forms
    dim_cf = dim_ev + sum(b["deg"] for b in E) - deg_LE
    exists_cf = (pmod(LE, L) == 0)          # L | L_E
    count_cf = (1 << dim_cf) if exists_cf else 0
    # linear-algebra route on the E-subsystem
    images = []
    for b in blocks:
        if b["par"] == 1:
            for j in range(b["deg"]):
                images.append(pmod(b["gh"] << j, XN1))
    exists_la, n_free, particular, kern_x = lin_solve(images, uR, N)
    dim_KE = n_free
    dim_la = dim_ev + dim_KE
    count_la = (1 << dim_la) if exists_la else 0
    rank_la = len(images) - n_free

    def fail(name, extra=None):
        rec = {"check": name, "tag": tag, "ns": list(ns), "gs": list(gs),
               "partition": [list(b) for b in partition]}
        if extra:
            rec["detail"] = extra
        fails.append(rec)

    # GSYM-DIM: closed form vs linear algebra
    if dim_la != dim_cf:
        fail("gdim", {"la": dim_la, "cf": dim_cf})
    counters["gdim"] += 1
    # rank(mu_E) = deg L_E
    if rank_la != deg_LE:
        fail("grank", {"rank": rank_la, "degLE": deg_LE})
    counters["grank"] += 1
    # GSYM-EXIST: closed form vs linear algebra
    if exists_la != exists_cf:
        fail("gexist", {"la": exists_la, "cf": exists_cf,
                        "L": L, "LE": LE})
    counters["gexist"] += 1
    # GSYM-COUNT: 2^dim if exists else 0 (coset structure)
    if exists_la and n_free != dim_KE:
        fail("gcoset")
    if count_la != count_cf:
        fail("gcount", {"la": count_la, "cf": count_cf})
    counters["gcount"] += 1

    # ---- N := K cap Fix(P) basis in M-coordinates
    n_basis = []
    for b in Ev:
        for j in range(b["deg"]):
            a_by_block = [0] * len(blocks)
            a_by_block[blocks.index(b)] = 1 << j
            n_basis.append(lift_a_to_m(a_by_block, blocks, k, coofs))
    # E kernel basis: x-bitmasks over images; images are indexed by the
    # pairs (block position in `blocks`, j) in the same order as built.
    pairs = []
    for pos, b in enumerate(blocks):
        if b["par"] == 1:
            for j in range(b["deg"]):
                pairs.append((pos, j))
    for x in kern_x:
        a_by_block = [0] * len(blocks)
        for idx, (pos, j) in enumerate(pairs):
            if (x >> idx) & 1:
                a_by_block[pos] ^= 1 << j
        n_basis.append(lift_a_to_m(a_by_block, blocks, k, coofs))
    if len(n_basis) != dim_la:
        fail("gbasis_size", {"n": len(n_basis), "dim": dim_la})
    # every basis element: in Fix (constant on blocks) and in K (mu = 0)
    ok_fix = True
    ok_mu = True
    for mt in n_basis:
        for blk in partition:
            for r in blk[1:]:
                if mt[r] != mt[blk[0]]:
                    ok_fix = False
        if mu_of(mt, gh, XN1) != 0:
            ok_mu = False
    if not ok_fix:
        fail("gbasis_fix")
    if not ok_mu:
        fail("gbasis_mu")
    counters["gbasis"] += 1

    # ---- GSYM-PHI: per-phi invariant-factor profile
    for phi in pool:
        vr = vrow[phi]
        J = max(vr) if vr else 0
        # claimed invariant factors C_phi
        svals = [v_phi(b["cof"], phi) for b in E]
        if E:
            smax = max(svals)
            ostar = svals.index(smax)      # first argmax (canonical)
            c_E = [s for i, s in enumerate(svals) if i != ostar]
        else:
            c_E = []
        C_phi = [v_phi(b["cof"], phi) for b in Ev] + c_E
        C_pos = [c for c in C_phi if c > 0]
        dphi = pdeg(phi)
        claimed_dim = dphi * sum(C_pos)
        if J == 0:
            if claimed_dim != 0:
                fail("gphi_claim0", {"phi": phi, "C": C_phi})
            continue
        # N^phi = ker(phi^J) within span(n_basis)
        phJ = ppow(phi, J)
        t_vecs = [flatten(apply_poly(mt, phJ, coofs), coofs)
                  for mt in n_basis]
        ex, nf, _, kern_combos = lin_solve(t_vecs, 0, W)
        if not ex:
            fail("gphi_ker")
        dim_Nphi = nf
        if dim_Nphi != claimed_dim:
            fail("gphi_dim", {"phi": phi, "la": dim_Nphi,
                              "cf": claimed_dim, "C": C_phi})
        counters["gphi_dim"] += 1
        if dim_Nphi == 0:
            continue
        # basis of N^phi in M-tuples
        nphi_basis = []
        for combo in kern_combos:
            mt = [0] * k
            for bi in range(len(n_basis)):
                if (combo >> bi) & 1:
                    mt = [a ^ b for a, b in zip(mt, n_basis[bi])]
            nphi_basis.append(tuple(mt))
        # profile: dim phi^j N^phi for j = 1..min(max(C), cap)
        jmax = min(max(C_pos), PROFILE_J_CAP)
        for j in range(1, jmax + 1):
            phj = ppow(phi, j)
            imgs = [flatten(apply_poly(mt, phj, coofs), coofs)
                    for mt in nphi_basis]
            dim_j = rank_bits([v for v in imgs if v], W)
            claimed_j = dphi * sum(c - j for c in C_pos if c > j)
            if dim_j != claimed_j:
                fail("gphi_profile", {"phi": phi, "j": j,
                                      "la": dim_j, "cf": claimed_j,
                                      "C": C_phi})
            counters["gphi_profile"] += 1

    # ---- GSYM-INV: explicit generator construction mu(v_O) = 0.
    # The naive generator e_phi at O + phi^{s*-s_O} e_phi at O* FAILS:
    # the unit parts h_O := gh_O / phi^{M-s_O} differ across blocks, so
    # the localized contributions phi^{M-s_O} h_O do not cancel (first
    # observed on (2,12) g=(1,27), phi = x+1: v = 7 < M = 8).  The
    # correct generator carries the unit-ratio correction
    #   c_O := h_O * h_{O*}^{-1}  mod phi^{s*},
    # which makes ann(v_O) = phi^{s_O} exact and completes the proof of
    # the invariant factors (see kit README GSYM-INV).
    if E:
        Mphi_cache = {}
        for phi in pool:
            svals = [v_phi(b["cof"], phi) for b in E]
            smax = max(svals)
            if smax == 0:
                continue
            ostar = svals.index(smax)
            Mp = v_phi(XN1, phi)
            ph_smax = ppow(phi, smax)
            h_star = pdivmod(E[ostar]["gh"], ppow(phi, Mp - smax))[0]
            for oi, b in enumerate(E):
                s_O = svals[oi]
                if oi == ostar or s_O == 0:
                    continue
                h_O = pdivmod(b["gh"], ppow(phi, Mp - s_O))[0]
                c_O = pmod(pmul(h_O, pinv(h_star, ph_smax)), ph_smax)
                v_m = [0] * k
                e_O = crt_idem(b["cof"], phi)
                e_star = crt_idem(E[ostar]["cof"], phi)
                a_star = pmod(pmul(pmul(e_star, ppow(phi, smax - s_O)),
                                   c_O), E[ostar]["cof"])
                for r in b["blk"]:
                    v_m[r] = e_O
                for r in E[ostar]["blk"]:
                    v_m[r] = a_star
                if mu_of(tuple(v_m), gh, XN1) != 0:
                    fail("ginv_mu", {"phi": phi, "O": list(b["blk"])})
                counters["ginv_mu"] += 1

    # ---- brute enumeration cross-check (small dims)
    if dim_la <= ENUM_DIM_CAP:
        census["enum_parts"] += 1
        # enumerate S cap Fix(P): particular (E-coords) + kernel + free Ev
        if exists_la:
            elems = []
            kern_list = kern_x
            for x in range(1 << len(kern_list)):
                ax = particular
                for bi in range(len(kern_list)):
                    if (x >> bi) & 1:
                        ax ^= kern_list[bi]
                for fev in range(1 << dim_ev):
                    a_by_block = [0] * len(blocks)
                    for bi, b in enumerate(blocks):
                        if b["par"] == 1:
                            a_by_block[bi] = 0
                    # E blocks: from ax (pairs order); Ev blocks: fev bits
                    for idx, (pos, j) in enumerate(pairs):
                        if (ax >> idx) & 1:
                            a_by_block[pos] ^= 1 << j
                    eb = 0
                    for b in Ev:
                        for j in range(b["deg"]):
                            if (fev >> eb) & 1:
                                a_by_block[blocks.index(b)] ^= 1 << j
                            eb += 1
                    elems.append(lift_a_to_m(a_by_block, blocks, k, coofs))
            if len(elems) != count_la:
                fail("genum_count", {"enum": len(elems), "count": count_la})
            seen = set()
            ok_mu = True
            ok_ann = True
            for mt in elems:
                if mu_of(mt, gh, XN1) != uR:
                    ok_mu = False
                if mt in seen:
                    ok_mu = False
                seen.add(mt)
                if ann_of(mt, coofs) != L:
                    ok_ann = False
            if not ok_mu:
                fail("genum_mu")
            if not ok_ann:
                fail("genum_ann")
            counters["genum"] += 1
    return {
        "dim": dim_cf, "exists": exists_cf, "count": count_cf,
        "LE": LE, "dim_la": dim_la, "exists_la": exists_la,
        "count_la": count_la,
    }


# --------------------------------------------------------------- checks


def run_case(ns, gs, counters, census, fails, hist, tag):
    dat = compute_case(ns, gs)
    k, coofs, L = dat["k"], dat["coofs"], dat["L"]
    parts = case_partitions(ns, gs)
    if len(parts) > 256:
        fail_rec = {"check": "too_many_parts", "tag": tag,
                    "ns": list(ns), "gs": list(gs), "n": len(parts)}
        fails.append(fail_rec)
        return dat
    census["partitions"] += len(parts)
    census["partitions_" + tag] += len(parts)
    census["partitions_k%d" % k] += len(parts)
    if len(parts) > 1:
        census["sym_cases_any"] += 1
    swap_here = (k >= 2 and ns[0] == ns[1] and gs[0] == gs[1])
    swap_partition = None
    if swap_here:
        swap_partition = ((0, 1),) + tuple((r,) for r in range(2, k))
        if swap_partition not in parts:
            fails.append({"check": "swap_missing", "tag": tag,
                          "ns": list(ns), "gs": list(gs)})
    discrete = tuple((r,) for r in range(k))
    for part in parts:
        res = run_partition(dat, part, counters, census, fails, tag)
        if part == discrete:
            # regression: dim == dimK (3 routes), exists always,
            # count == 2^dimK (SPL-CLASS)
            if not (res["dim"] == dat["dimK"] == dat["dimK_null"]
                    == dat["dimK_cf"]):
                fails.append({"check": "discrete_dim", "tag": tag,
                              "ns": list(ns), "gs": list(gs),
                              "detail": {"dim": res["dim"],
                                         "dimK": dat["dimK"],
                                         "null": dat["dimK_null"],
                                         "cf": dat["dimK_cf"]}})
            counters["discrete_dim"] += 1
            if not res["exists"]:
                fails.append({"check": "discrete_exists", "tag": tag,
                              "ns": list(ns), "gs": list(gs)})
            counters["discrete_exists"] += 1
            if res["count"] != (1 << dat["dimK"]):
                fails.append({"check": "discrete_count", "tag": tag,
                              "ns": list(ns), "gs": list(gs)})
            counters["discrete_count"] += 1
            hist[tag][dat["dimK"]] += 1
        if part == swap_partition:
            # K3250 route replication: solve c in K with c[0]^c[1] = s
            s = dat["m0"][0] ^ dat["m0"][1]
            images2 = [b[0] ^ b[1] for b in dat["basis"]]
            width2 = dim_of(coofs[0])
            ex2, nf2, _, _ = lin_solve(images2, s, width2)
            count_k3250 = (1 << nf2) if ex2 else 0
            if ex2 != res["exists"]:
                fails.append({"check": "swap_exist_routes", "tag": tag,
                              "ns": list(ns), "gs": list(gs),
                              "detail": {"k3250": ex2, "cf": res["exists"]}})
            if count_k3250 != res["count"]:
                fails.append({"check": "swap_count_routes", "tag": tag,
                              "ns": list(ns), "gs": list(gs),
                              "detail": {"k3250": count_k3250,
                                         "cf": res["count"]}})
            counters["swap_routes"] += 1
            census["sym_cases"] += 1
            census["sym_" + tag] += 1
            if res["exists"]:
                census["sym_exists"] += 1
                census["sym_exists_" + tag] += 1
            if k == 2 and L != 1 and res["count"] != 0:
                fails.append({"check": "sym_k2", "tag": tag,
                              "ns": list(ns), "gs": list(gs)})
            counters["sym_k2_pred"] += 1
    # census
    census["cases"] += 1
    census["cases_" + tag] += 1
    if L == 1:
        census["L1_cases"] += 1
        census["L1_" + tag] += 1
    if dat["dimK"] == 0:
        census["uniq_cases"] += 1
        census["uniq_" + tag] += 1
    return dat


# ------------------------------------------------------------- worked ex


def worked_examples(counters, fails):
    """Hand-derived expectations (see kit README worked-examples section).
    All values below were derived independently on paper from the
    definitions; the verifier recomputes them from scratch."""
    from collections import defaultdict
    WES = [
        # (ns, gs, partition, dim, exists, count)
        ((3, 3, 3), (1, 1, 1), ((0, 1, 2),), 0, True, 1),
        ((3, 3, 3), (1, 1, 1), ((0, 1), (2,)), 3, True, 8),
        ((4, 4, 4, 4), (1, 1, 1, 1), ((0, 1), (2,), (3,)), 8, True, 256),
        ((4, 4, 4, 4), (1, 1, 1, 1), ((0, 1, 2, 3),), 4, False, 0),
        ((4, 4, 4, 4), (1, 1, 1, 1), ((0, 1, 2), (3,)), 4, True, 16),
        ((2, 2), (1, 1), ((0, 1),), 2, False, 0),
        ((2, 2, 2), (1, 1, 1), ((0, 1, 2),), 0, True, 1),
        ((2, 2, 2), (1, 1, 1), ((0, 1), (2,)), 2, True, 4),
        ((3, 3, 5), (3, 3, 1), ((0, 1), (2,)), 2, False, 0),
        ((2, 2, 2, 2), (1, 1, 1, 1), ((0, 1), (2, 3)), 4, False, 0),
        ((2, 2, 2, 2), (1, 1, 1, 1), ((0, 1), (2,), (3,)), 4, True, 16),
        ((2, 2, 2, 2), (1, 1, 1, 1), ((0, 1, 2, 3),), 2, False, 0),
    ]
    for ns, gs, part, dim, ex, cnt in WES:
        dat = compute_case(ns, gs)
        parts = case_partitions(ns, gs)
        if part not in parts:
            fails.append({"check": "we_missing", "tag": "we",
                         "ns": list(ns), "gs": list(gs),
                         "detail": {"partition": [list(b) for b in part],
                                    "all": [[list(x) for x in p]
                                            for p in parts][:8]}})
            continue
        res = run_partition(dat, part, counters, defaultdict(int), fails, "we")
        if (res["dim"] != dim or res["exists"] != ex
                or res["count"] != cnt):
            fails.append({"check": "we", "tag": "we",
                          "ns": list(ns), "gs": list(gs),
                          "detail": {"partition": [list(b) for b in part],
                                     "got": [res["dim"], res["exists"],
                                             res["count"]],
                                     "want": [dim, ex, cnt]}})
        counters["we"] += 1


# K3250 published census anchors (same case space, same iteration):
K3250_ANCHOR = {
    "cases": 5800, "cases_core": 3728, "cases_ext": 2072,
    "L1_cases": 480, "L1_core": 221, "L1_ext": 259,
    "uniq_cases": 2639, "uniq_core": 1511, "uniq_ext": 1128,
    "sym_cases": 305, "sym_core": 257, "sym_ext": 48,
    "sym_exists": 206, "sym_exists_core": 184, "sym_exists_ext": 22,
}
K3250_DIMK_HIST = {
    "core": {"0": 1511, "1": 959, "10": 21, "11": 6, "12": 16, "13": 1,
             "15": 1, "16": 1, "2": 512, "3": 262, "4": 201, "5": 86,
             "6": 66, "7": 33, "8": 32, "9": 20},
    "ext": {"0": 1128, "1": 552, "10": 1, "12": 1, "14": 1, "2": 206,
            "3": 76, "4": 51, "5": 32, "6": 14, "7": 4, "8": 4, "9": 2},
}


# ------------------------------------------------------------------ main


def main():
    t0 = time.time()
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    from collections import defaultdict
    counters = defaultdict(int)
    fails = []
    census = defaultdict(int)
    hist = defaultdict(lambda: defaultdict(int))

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
                run_case(tuple(ns), tuple(gs), counters, census, fails,
                         hist, tag)
                if len(fails) > 20:
                    return
            if len(fails) > 20:
                return

    def core_cap(ns):
        return 20 if len(ns) == 2 else (16 if len(ns) == 3
                                        else (12 if len(ns) == 4 else 8))

    iter_cases("core", TUPLES, 12, core_cap)
    if not fails:
        iter_cases("ext", EXT_TUPLES, 6, lambda ns: 8)
    worked_examples(counters, fails)

    # K3250 anchors
    anchor_ok = True
    anchor_detail = {}
    for kk, vv in sorted(K3250_ANCHOR.items()):
        got = census.get(kk, 0)
        if got != vv:
            anchor_ok = False
            anchor_detail[kk] = {"got": got, "want": vv}
    hist_ser = {tag: {str(d): c for d, c in sorted(h.items())}
                for tag, h in sorted(hist.items())}
    if hist_ser != K3250_DIMK_HIST:
        anchor_ok = False
        anchor_detail["dimk_hist"] = {"got": hist_ser,
                                       "want": K3250_DIMK_HIST}
    if not anchor_ok:
        fails.append({"check": "k3250_anchor", "tag": "anchor",
                      "detail": anchor_detail})

    result = "ALL PASS" if not fails else "FAIL"
    out = {
        "meta": {
            "kit": "K3251 grid-gsym-count",
            "claims": ["GSYM-ORBIT", "GSYM-DECOMP", "GSYM-DIM",
                       "GSYM-PHI", "GSYM-EXIST", "GSYM-COUNT", "GSYM-INV"],
            "result": result,
            "n_fails": len(fails),
            "elapsed_sec": round(time.time() - t0, 3),
            "stdlib_only": True,
            "deterministic": True,
            "caps": {
                "profile_j_cap": PROFILE_J_CAP,
                "enum_dim_cap": ENUM_DIM_CAP,
                "max_partitions_per_case": 256,
            },
        },
        "counters": dict(sorted(counters.items())),
        "census": dict(sorted(census.items())),
        "dimk_hist": hist_ser,
        "k3250_anchor": "MATCH" if anchor_ok else "MISMATCH",
        "fails": fails[:20],
    }
    js = json.dumps(out, indent=1, sort_keys=True)
    if out_path:
        with open(out_path, "w") as f:
            f.write(js + "\n")
    print("RESULT: %s  fails=%d" % (result, len(fails)))
    print("counters:", json.dumps(dict(sorted(counters.items())),
                                   sort_keys=True))
    print("census:", json.dumps(dict(sorted(census.items())),
                                 sort_keys=True))
    print("k3250_anchor:", out["k3250_anchor"])
    if fails:
        print("first fails:", json.dumps(fails[:5]))
    return out


if __name__ == "__main__":
    main()
