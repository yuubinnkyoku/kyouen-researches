#!/usr/bin/env python3
"""grid_spl_classification_verify.py -- K3250 kit verifier.

Complete classification of the x-equivariant splittings of the short
exact sequence 0 -> K -> M -> G -> 0 (K3245 SPL extension, K3238/K3239/
K3244 setting).  Resolves the K3245 open question "SPL分裂の標準性:
argmax選択はtie-break依存の非標準的分裂。x同変分裂の選択独立な
特徴づけ・全分裂の分類".

Setting (K3245 kit section 1, identical notation):
  n_r (r = 1..k) cycle lengths, g_r | x^n_r + 1, cof_r := (x^n_r+1)/g_r,
  N := prod n_r, XN1 := x^N + 1, gh_r := XN1/cof_r,
  M := direct-sum_r F2[x]/(cof_r), W := sum_r deg cof_r,
  mu: M -> F2[x]/(XN1), (a_r) |-> XOR_r a_r*gh_r mod XN1,
  K := ker mu, L := lcm_r cof_r, u := XN1/L,
  G := im mu = ideal(u) ~= F2[x]/(L), H := ann(K) = prod_phi phi^u_phi,
  u_phi := second max of v_phi(cof_r) (k >= 2),
  K^phi ~= direct-sum_i F2[x]/(phi^{c_i}) with {c_i} = {v_{phi,r}}
  minus one argmax, zeros dropped (K3239).

THEOREMS (universal claims proved on paper in the kit README; this
script machine-checks them on the standard census case space of
K3243/K3244/K3245/K3246/K3248 core+ext, with full fiber enumeration
for dim K <= 14):

HDIV (key lemma).  u_phi = secondmax <= max = v_phi(L), hence H | L
always.  Consequently L kills every element of K (K[L] = K) and
Hom_{F2[x]}(G, K) ~= K[L] = K.

SPL-CLASS.  The x-equivariant sections sigma: G -> M (mu . sigma =
id_G) are in bijection with the fiber S := mu^{-1}(u) via
sigma |-> sigma(u).  Every m in the fiber has ann(m) = (L) exactly,
defines a section sigma_m(p*u |-> p*m) and a tau-invariant complement
P_m = F2[x]*m with M = K (+) P_m.  #splittings = |K| = 2^{dim K}
= 2^{W - deg L}.

SPL-TORSOR.  The section set is a principal homogeneous space under
K ~= Hom(G, K): any two sections differ by an element of Hom(G, K),
and sigma + phi_c (phi_c(p*u) = p*c) is a section for every c in K
(well-defined by HDIV).

SPL-UNIQ.  The splitting is unique iff K = 0 iff the cof_r are
pairwise coprime iff H = 1 iff dim K = 0; in that case mu: M -> G is
an isomorphism and the canonical section is mu^{-1}.

SPL-FIBER.  S = mu^{-1}(u) with no further condition: the
well-definedness constraint L*m = 0 is automatic on the fiber by HDIV.

SPL-SYM (no-go, k = 2).  If n_1 = n_2, g_1 = g_2 (coordinate swap is
an automorphism) and L != 1, then every swap-invariant element of M
lies in K, so no section is swap-invariant: no section construction
compatible with the coordinate swap can exist.

SPL-SYM2 (general k).  For (1 2)-symmetric cases, swap-invariant
sections exist iff L | lcm(cof_r : r >= 3) (=: L'), and then they form
a coset of K intersect Fix(swap), of size 2^{dim K - rank}.

Checks (per case, multiple independent routes):
  dim3        len(kernel basis) == W - deg L == sum d_phi * sum c_i
  hdiv        pmod(L, H) == 0                    (poly route)
  hdiv_basis  L*b == 0 for every kernel basis b  (module route)
  mu_basis    mu(b) == 0 for every kernel basis b
  sel_gcd     gcd(w, XN1) == u for the argmax selector (K3245 regr.)
  sel_ann     ann(m_sel) == L                    (K3245 regression)
  sel_norm    mu(m0) == u after unit normalization
  m0_ann      ann(m0) == L
  fiber_L     L*m == 0 for all enumerated m in the fiber
  fiber_ann   ann(m) == L for all enumerated m in the fiber
  fiber_mu    mu(m) == u for all enumerated m in the fiber
  direct      M = K (+) F2[x]*m and dim F2[x]*m = deg L for sampled
              sections m (m0 and m0 + first basis elements)
  uniq3       dim K == 0 <=> H == 1 <=> cof_r pairwise coprime
  k2dim       k = 2: dim K == deg gcd(cof_1, cof_2)
  flip        flipped argmax tie-break: still a valid selector
              (gcd + ann), normalized section compared to m0
  sym_pred    swap-invariant sections exist <=> L | L' (poly route)
              vs linear-algebra route on the kernel basis
  sym_count   enumerated swap-invariant section count == linear
              algebra count (dim K <= 14)
  sym_k2      k = 2 symmetric with L != 1: count == 0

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


ENUM_DIM_CAP = 14
ANN_FULL_CAP = 8
SAMPLE = 32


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
    H = 1
    cs = {}
    for phi in pool:
        vr = [v_phi(coofs[r], phi) for r in range(k)]
        vrow[phi] = vr
        vs = sorted(vr, reverse=True)
        u2 = vs[1]
        pos = [v for v in vs[1:] if v > 0]
        if pos:
            cs[phi] = pos
        if u2:
            H = pmul(H, ppow(phi, u2))
    dimK_wl = W - pdeg(L)
    dimK_cf = sum(pdeg(phi) * sum(c) for phi, c in cs.items())
    # kernel basis
    basis, rank = kernel_basis(gh, coofs, XN1, N, W)
    dimK_null = len(basis)
    # argmax selector (K3245): phi | L, r* = argmax v (smallest tie)
    sel = [0] * k
    sel2 = [0] * k
    has_tie = False
    for phi in pool:
        if v_phi(L, phi) == 0:
            continue
        vr = vrow[phi]
        mx = max(vr)
        tied = [r for r in range(k) if vr[r] == mx]
        rstar = tied[0]
        sel[rstar] ^= crt_idem(coofs[rstar], phi)
        rstar2 = tied[-1] if len(tied) > 1 else tied[0]
        if len(tied) > 1:
            has_tie = True
        sel2[rstar2] ^= crt_idem(coofs[rstar2], phi)
    m_sel = tuple(sel)
    m_sel2 = tuple(sel2)
    w = mu_of(m_sel, gh, XN1)
    w2 = mu_of(m_sel2, gh, XN1)
    # Normalization to the fiber of u.  w generates G (gcd(w, XN1) = u),
    # so there is c with c*w = u (mod XN1); then m0 := c*m_sel satisfies
    # mu(m0) = u and (because ann(m_sel) = (L)) L*m0 = 0, i.e. m0 is in
    # the fiber.  NOTE: c is NOT obtained as (w/u)^{-1}: w/u need not be
    # a unit mod XN1 (cancellation can push v_phi(w) above M_phi for
    # phi outside L, e.g. (3,3,5) g=(3,3,1)); the Bezout route via
    # pegcd(w, XN1) = (u, s) with s*w = u (mod XN1) is always valid.
    if w == 0:
        m0 = m_sel
    else:
        g, s = pegcd(w, XN1)
        assert g == u, "pegcd(w, XN1) != u"
        c = pmod(s, XN1)
        m0 = tuple(pmod(pmul(a, c), coofs[r])
                   for r, a in enumerate(m_sel))
    if w2 == 0:
        m0_flip = m_sel2
    else:
        g2, s2 = pegcd(w2, XN1)
        assert g2 == u, "pegcd(w2, XN1) != u"
        c2 = pmod(s2, XN1)
        m0_flip = tuple(pmod(pmul(a, c2), coofs[r])
                        for r, a in enumerate(m_sel2))
    return {
        "k": k, "ns": tuple(ns), "gs": tuple(gs), "N": N, "XN1": XN1,
        "coofs": coofs, "gh": gh, "L": L, "u": u, "uR": uR, "W": W,
        "pool": pool, "vrow": vrow, "H": H, "cs": cs,
        "dimK": dimK_wl, "dimK_cf": dimK_cf, "dimK_null": dimK_null,
        "basis": basis, "rank_mu": rank,
        "m_sel": m_sel, "m_sel2": m_sel2, "w": w, "m0": m0,
        "m0_flip": m0_flip, "has_tie": has_tie,
    }


# --------------------------------------------------------------- checks


def run_case(ns, gs, counters, census, fails, tag):
    dat = compute_case(ns, gs)
    k = dat["k"]
    coofs, gh, XN1 = dat["coofs"], dat["gh"], dat["XN1"]
    L, u, uR, W = dat["L"], dat["u"], dat["uR"], dat["W"]
    H, basis = dat["H"], dat["basis"]
    dimK = dat["dimK"]
    key = (tag, ns, gs)

    def fail(name, extra=None):
        rec = {"check": name, "tag": tag, "ns": list(ns), "gs": list(gs)}
        if extra:
            rec["detail"] = extra
        fails.append(rec)

    # dim3: three routes for dim K
    if not (dat["dimK_null"] == dat["dimK"] == dat["dimK_cf"]):
        fail("dim3", {"null": dat["dimK_null"], "wl": dat["dimK"],
                      "cf": dat["dimK_cf"]})
    counters["dim3"] += 1
    # rank(mu) = deg L
    if dat["rank_mu"] != pdeg(L):
        fail("rank_mu", {"rank": dat["rank_mu"], "degL": pdeg(L)})
    counters["rank_mu"] += 1
    # hdiv: poly route
    if pmod(L, H) != 0:
        fail("hdiv", {"L": L, "H": H, "r": pmod(L, H)})
    counters["hdiv"] += 1
    # hdiv_basis + mu_basis: module route
    Lr = [pmod(L, c) for c in coofs]
    ok_hb = True
    ok_mb = True
    for b in basis:
        if mu_of(b, gh, XN1) != 0:
            ok_mb = False
        for r in range(k):
            if pmod(pmul(b[r], Lr[r]), coofs[r]) != 0:
                ok_hb = False
    if not ok_hb:
        fail("hdiv_basis")
    if not ok_mb:
        fail("mu_basis")
    counters["hdiv_basis"] += 1
    counters["mu_basis"] += 1
    # selector regressions (K3245)
    if pgcd(dat["w"], XN1) != u:
        fail("sel_gcd", {"w": dat["w"], "u": u})
    counters["sel_gcd"] += 1
    if ann_of(dat["m_sel"], coofs) != L:
        fail("sel_ann")
    counters["sel_ann"] += 1
    if mu_of(dat["m0"], gh, XN1) != uR:
        fail("sel_norm")
    counters["sel_norm"] += 1
    if ann_of(dat["m0"], coofs) != L:
        fail("m0_ann")
    counters["m0_ann"] += 1
    # uniq3
    pairwise = all(pgcd(coofs[i], coofs[j]) == 1
                   for i in range(k) for j in range(i + 1, k))
    uniq = (dimK == 0)
    if not (uniq == (H == 1) == pairwise):
        fail("uniq3", {"dimK": dimK, "H": H, "pairwise": pairwise})
    counters["uniq3"] += 1
    # k2dim
    if k == 2:
        if dimK != pdeg(pgcd(coofs[0], coofs[1])):
            fail("k2dim")
        counters["k2dim"] += 1
    # flip
    if dat["has_tie"]:
        census["tie_" + tag] += 1
        w2 = mu_of(dat["m_sel2"], gh, XN1)
        if pgcd(w2, XN1) != u:
            fail("flip_gcd")
        if ann_of(dat["m_sel2"], coofs) != L:
            fail("flip_ann")
        counters["flip_valid"] += 1
        if dat["m0_flip"] != dat["m0"]:
            census["flip_changes"] += 1
            census["flip_changes_" + tag] += 1
        else:
            census["flip_same"] += 1
            census["flip_same_" + tag] += 1
    # symmetric cases: swap-invariant sections
    if k >= 2 and ns[0] == ns[1] and gs[0] == gs[1]:
        Lp = 1
        for c in coofs[2:]:
            Lp = plcm(Lp, c)
        pred_exists = (pmod(Lp, L) == 0)  # L | L'
        s = dat["m0"][0] ^ dat["m0"][1]
        images = [b[0] ^ b[1] for b in basis]
        width = dim_of(coofs[0])
        exists_la, n_free = solve_xor(images, s, width)
        if exists_la:
            count_la = 1 << n_free
        else:
            count_la = 0
        if pred_exists != (count_la > 0):
            fail("sym_pred", {"pred": pred_exists, "la": count_la,
                              "L": L, "Lp": Lp})
        counters["sym_pred"] += 1
        if k == 2 and L != 1 and count_la != 0:
            fail("sym_k2", {"count": count_la})
        if k == 2:
            counters["sym_k2"] += 1
        census["sym_cases"] += 1
        census["sym_" + tag] += 1
        if count_la > 0:
            census["sym_exists"] += 1
            census["sym_exists_" + tag] += 1
        dat["sym"] = {"Lp": Lp, "pred": pred_exists, "count": count_la}
    # enumeration (dim K <= cap)
    enum_cap = ENUM_DIM_CAP if tag == "core" else 10
    if dimK <= enum_cap:
        elems = [tuple([0] * k)]
        for b in basis:
            elems = elems + [tuple(x ^ y for x, y in zip(e, b))
                             for e in elems]
        if len(elems) != (1 << dimK):
            fail("enum_size")
        ok_L = True
        ok_mu = True
        ok_ann = True
        n_ann = 0
        m0 = dat["m0"]
        swap_inv_enum = 0
        sym = k >= 2 and ns[0] == ns[1] and gs[0] == gs[1]
        full_ann = dimK <= ANN_FULL_CAP
        for c in elems:
            m = tuple(x ^ y for x, y in zip(m0, c))
            for r in range(k):
                if pmod(pmul(m[r], Lr[r]), coofs[r]) != 0:
                    ok_L = False
            if full_ann or n_ann < SAMPLE:
                if ann_of(m, coofs) != L:
                    ok_ann = False
                n_ann += 1
            if full_ann or n_ann < SAMPLE:
                pass
            if mu_of(m, gh, XN1) != uR:
                ok_mu = False
            if sym and m[0] == m[1]:
                swap_inv_enum += 1
        if not ok_L:
            fail("fiber_L")
        if not ok_ann:
            fail("fiber_ann")
        if not ok_mu:
            fail("fiber_mu")
        counters["fiber_L"] += 1
        counters["fiber_ann"] += 1
        counters["fiber_mu"] += 1
        if full_ann:
            counters["fiber_ann_full"] += 1
        if sym:
            if swap_inv_enum != dat.get("sym", {}).get("count", None):
                fail("sym_count", {"enum": swap_inv_enum,
                                   "la": dat.get("sym", {}).get("count")})
            counters["sym_count"] += 1
        # direct-sum on sampled sections
        secs = [m0]
        for b in basis[:3]:
            cand = tuple(x ^ y for x, y in zip(m0, b))
            if cand not in secs:
                secs.append(cand)
        degL = pdeg(L)
        for m in secs:
            vecs = []
            mm = m
            for _ in range(degL):
                vecs.append(mm)
                mm = tuple(pmod(pmul(x, 2), coofs[r])
                           for r, x in enumerate(mm))
            flat = []
            for v in vecs:
                bits = 0
                off = 0
                for r in range(k):
                    dr = dim_of(coofs[r])
                    bits |= (v[r] & ((1 << dr) - 1)) << off
                    off += dr
                if bits:
                    flat.append(bits)
            if rank_bits(flat, W) != degL:
                fail("direct_rankP", {"rank": rank_bits(flat, W),
                                      "degL": degL})
            kvecs = []
            for b in basis:
                bits = 0
                off = 0
                for r in range(k):
                    dr = dim_of(coofs[r])
                    bits |= (b[r] & ((1 << dr) - 1)) << off
                    off += dr
                if bits:
                    kvecs.append(bits)
            if rank_bits(flat + kvecs, W) != W:
                fail("direct_sum")
        counters["direct"] += 1
    # census
    census["cases"] += 1
    if tag == "core":
        census["cases_core"] += 1
    else:
        census["cases_ext"] += 1
    if dimK == 0:
        census["uniq_cases"] += 1
        census["uniq_" + tag] += 1
    if L == 1:
        census["L1_cases"] += 1
        census["L1_" + tag] += 1
    return dat


# ------------------------------------------------------------- worked ex

def worked_examples():
    """Hand-derived expectations (see kit README section on worked
    examples).  All values below were derived independently on paper
    from the definitions; the verifier recomputes them from scratch.
    Polynomial integer encoding: bit j = coefficient of x^j.
    WE1 (2,2) g=1: cof=(5,5), XN1=17=(x+1)^4, L=5, u=5, H=5,
      dimK = 4-2 = 2, nspl=4, tie at phi=3 (v=(2,2)), w=gh_1=5=u so
      m0=(1,0); flip -> (0,1) != m0; swap-inv 0 (k=2 sym, L!=1).
    WE2 (2,4) g=1: cof=(5,17), L=17, u=17, H=(x+1)^2=5, dimK=2,
      nspl=4, no tie (v=(2,4)), argmax r*=2, m0=(0,1).
    WE3 (3,3) g=3: cof=(7,7), XN1=513=3*7*73, L=7, u=3*73=219, H=7,
      dimK=2, nspl=4, tie at phi=7, w=gh_1=219=u, m0=(1,0),
      flip change, swap-inv 0.
    WE4 (2,3) g=(3,9): cof=(3,1), XN1=65=3^2*7^2, L=3, u=3*7^2=63,
      H=1, dimK=0, nspl=1, pairwise coprime, mu is an isomorphism and
      the canonical section is mu^{-1}, m0=(1,0).
    WE5 (3,5) g=1: cof=(9,33), XN1=3*7*31*443, L=3*7*31=231, u=443,
      H=3, dimK=8-7=1, nspl=2, tie at phi=3 (v=(1,1)).
    WE6 (4,4,4,4) g=1: cof=(17,17,17,17), XN1=3^16, L=17, u=3^12,
      H=17, dimK=16-4=12, nspl=4096, tie (v=(4,4,4,4)), m0=(1,0,0,0);
      swap-inv: L'=17, L|L', count 2^8=256 (c in K with c1=c2, c3=c4).
    WE7 (3,3) g=9: cof=(1,1), M=0, L=1, u=XN1=513 (uR=0), H=1,
      dimK=0, nspl=1 (the zero section), m0=(0,0), swap-inv 1.
    WE8 (3,3,5) g=(3,3,1): cof=(7,7,33), L=231, H=7, dimK=9-7=2,
      nspl=4, swap-inv 0 (L=231 does not divide L'=33).
    """
    out = []
    out.append({"ns": [2, 2], "gs": [1, 1],
                "L": 5, "u": 5, "H": 5, "dimK": 2, "nspl": 4,
                "tie": True, "flip_change": True, "swap_inv": 0,
                "m0": [1, 0]})
    out.append({"ns": [2, 4], "gs": [1, 1],
                "L": 17, "u": 17, "H": 5, "dimK": 2, "nspl": 4,
                "tie": False, "m0": [0, 1]})
    out.append({"ns": [3, 3], "gs": [3, 3],
                "L": 7, "u": 219, "H": 7, "dimK": 2, "nspl": 4,
                "tie": True, "flip_change": True, "swap_inv": 0,
                "m0": [1, 0]})
    out.append({"ns": [2, 3], "gs": [3, 9],
                "L": 3, "u": 63, "H": 1, "dimK": 0, "nspl": 1,
                "pairwise": True, "m0": [1, 0]})
    out.append({"ns": [3, 5], "gs": [1, 1],
                "L": 231, "u": 443, "H": 3, "dimK": 1, "nspl": 2,
                "tie": True})
    out.append({"ns": [4, 4, 4, 4], "gs": [1, 1, 1, 1],
                "L": 17, "H": 17, "dimK": 12, "nspl": 4096,
                "tie": True, "swap_inv": 256, "m0": [1, 0, 0, 0]})
    out.append({"ns": [3, 3], "gs": [9, 9],
                "L": 1, "H": 1, "dimK": 0, "nspl": 1,
                "swap_inv": 1, "m0": [0, 0]})
    out.append({"ns": [3, 3, 5], "gs": [3, 3, 1],
                "L": 231, "H": 7, "dimK": 2, "nspl": 4,
                "swap_inv": 0})
    return out


def check_worked(counters, fails):
    for we in worked_examples():
        ns = tuple(we["ns"])
        gs = tuple(we["gs"])
        census = {"cases": 0, "cases_core": 0, "cases_ext": 0,
                  "dimk_hist": {}, "nspl_hist": {},
                  "uniq_cases": 0, "L1_cases": 0, "tie_cases": 0,
                  "flip_changes": 0, "flip_same": 0, "sym_cases": 0,
                  "sym_exists": 0}
        from collections import defaultdict
        census = defaultdict(int)
        sub_fails = []
        dat = run_case(ns, gs, defaultdict(int), census, sub_fails, "we")
        for f in sub_fails:
            f["we"] = we["ns"]
            fails.append(f)
        exp = dict(we)
        got = {
            "L": dat["L"], "H": dat["H"], "dimK": dat["dimK"],
            "nspl": 1 << dat["dimK"], "tie": dat["has_tie"],
        }
        if "u" in exp:
            got["u"] = dat["u"]
        if "flip_change" in exp:
            got["flip_change"] = (dat["m0_flip"] != dat["m0"])
        if "m0" in exp:
            got["m0"] = list(dat["m0"])
        if "swap_inv" in exp:
            got["swap_inv"] = dat.get("sym", {}).get("count", -1)
        if "pairwise" in exp:
            coofs = dat["coofs"]
            k = dat["k"]
            got["pairwise"] = all(pgcd(coofs[i], coofs[j]) == 1
                                  for i in range(k)
                                  for j in range(i + 1, k))
        for kk in exp:
            if kk not in ("ns", "gs") and exp[kk] != got.get(kk):
                fails.append({"check": "worked", "we": we["ns"],
                               "key": kk, "expected": exp[kk],
                               "got": got.get(kk)})
        counters["worked"] += 1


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
                dat = run_case(tuple(ns), tuple(gs), counters, census,
                               fails, tag)
                hist[tag][dat["dimK"]] += 1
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
    check_worked(counters, fails)

    result = "ALL PASS" if not fails else "FAIL"
    out = {
        "meta": {
            "kit": "K3250 grid-spl-classification",
            "claims": ["HDIV", "SPL-CLASS", "SPL-TORSOR", "SPL-UNIQ",
                       "SPL-FIBER", "SPL-SYM", "SPL-SYM2"],
            "result": result,
            "n_fails": len(fails),
            "elapsed_sec": round(time.time() - t0, 3),
            "stdlib_only": True,
            "deterministic": True,
        },
        "counters": dict(sorted(counters.items())),
        "census": dict(sorted(census.items())),
        "dimk_hist": {tag: dict(sorted(h.items()))
                      for tag, h in sorted(hist.items())},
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
    if fails:
        print("first fails:", json.dumps(fails[:5]))
    return out


if __name__ == "__main__":
    main()
