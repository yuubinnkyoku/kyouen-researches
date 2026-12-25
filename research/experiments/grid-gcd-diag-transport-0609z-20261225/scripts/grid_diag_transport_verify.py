#!/usr/bin/env python3
"""grid-gcd diagonal transport verifier (0550z, 2026-12-25).

Theorem targets (full statements and proofs in README.md):

  T1  psi^{-1}(T) is an ideal of R = F_2[x]/(x^N+1) (a cyclic code of
      length N) and contains ker psi = ideal(x^D+1); hence
      psi^{-1}(T) = ideal(g_T) with g_T | x^D+1.
      [universal: any k>=2, any parity, any gcd]
  T2  S_D := {w in F_2[x]/(x^D+1) : theta(w) in T} is an ideal of
      F_2[x]/(x^D+1) with the SAME generator g_T; moreover
      dim psi^{-1}(T) = N - deg g_T = (N-D) + dim S_D
      and T cap im psi = theta(S_D).   [universal]
  T3  g_T = minpoly of the element X + T in A/T (Krylov route), and
      X^D = 1 in A/T.   [universal]
  T4  Semisimple (all n_r odd):
      g_T = prod of minimal polynomials of
      Lambda_bad = U_r rho_r(roots g_r) * mu_{D_{-r}},
      rho_r(zeta) = zeta^{N/n_r}, D_{-r} = lcm_{s!=r} m_s,
      m_s = n_s/gcd(n_s, N/n_s).   [closed form]
  T5  Any parity: g_char | g_T | x^D+1, where g_char is the same product
      computed with the odd parts n'_r (roots of g_r are n'_r-th roots).
  T6  k = 2 (any parity) and semisimple k >= 3:
      g_T = lcm(g^{(1)},...,g^{(k)}) where g^{(r)} generates the
      r-only constraint ideal S_r = {w : theta(w) in A x..x C_r x..x A}.
  T7  coprime regression: D = N  =>  dim psi^{-1}(T) = prod dim C_r
      (K3230 Lemma B').
  T8  edge regressions: all g_r = 1 => g_T = 1; some g_r = x^{n_r}+1
      => g_T = x^D+1 (T = 0).

Deterministic: stdlib only, fixed iteration order, no randomness.
The output JSON is byte-identical across reruns except "elapsed_seconds".
"""

import json
import sys
import time
from math import gcd

# ---------------------------------------------------------------- F_2 polys
# A polynomial over F_2 is an int, bit j = coefficient of x^j.


def pdeg(p):
    return p.bit_length() - 1 if p else -1


def pmul(a, b):
    r = 0
    i = 0
    while b >> i:
        if (b >> i) & 1:
            r ^= a << i
        i += 1
    return r


def pmod(a, m):
    dm = pdeg(m)
    if dm < 0:
        raise ValueError("mod by zero")
    while a and pdeg(a) >= dm:
        a ^= m << (pdeg(a) - dm)
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def pmonic(p):
    return p


def pdivides(a, b):
    if a == 0:
        return b == 0
    return pmod(b, a) == 0


def plcm(a, b):
    if a == 0 or b == 0:
        return 0
    return pmul(a, b) // pgcd(a, b)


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


def factor_xn1(n):
    """Monic irreducible factors of x^n + 1 over F_2 with multiplicity,
    by ascending trial division. Deterministic."""
    poly = (1 << n) | 1
    facs = []
    d = 1
    while poly != 1:
        found = None
        for c in range(0, 1 << d):
            cand = (1 << d) | c
            if cand < 2:
                continue
            if pmod(poly, cand) == 0:
                found = cand
                break
        if found is None:
            d += 1
            continue
        while pmod(poly, found) == 0:
            facs.append(found)
            # exact polynomial division over F_2
            rem = poly
            qq = 0
            while rem and pdeg(rem) >= pdeg(found):
                sh = pdeg(rem) - pdeg(found)
                qq |= 1 << sh
                rem ^= found << sh
            assert rem == 0
            poly = qq
        d = 1
    return sorted(facs)


def all_divisors_xn1(n):
    """All monic divisors of x^n+1 (as ints), sorted by (deg, value)."""
    facs = factor_xn1(n)
    divs = {1}
    for f in facs:
        divs = divs | {pmul(d, f) for d in divs}
    return sorted(divs, key=lambda p: (pdeg(p), p))


def cyclic_code_basis(n, g):
    """Basis (coefficient bitmasks of length n) of ideal(g) in
    F_2[x]/(x^n+1). Empty list means the zero code (g = x^n+1)."""
    if g == 1:
        return [1 << j for j in range(n)]
    if pdeg(g) == n:
        return []
    basis = []
    for j in range(n - pdeg(g)):
        basis.append(g << j)  # deg(g)+j <= n-1: no wraparound
    return basis


# ------------------------------------------------------- F_2 linear algebra
# Vectors are ints (bit i = coordinate i). Matrices are lists of row ints.


def rref(rows, ncols):
    """Fully reduced row echelon form.
    Returns (pivots ascending, rows aligned with pivots, rank)."""
    rows = [r for r in rows if r]
    piv = []
    red = []
    for col in range(ncols):
        sel = None
        for i, r in enumerate(rows):
            if (r >> col) & 1 and (r & ((1 << col) - 1)) == 0:
                sel = i
                break
        if sel is None:
            continue
        r0 = rows.pop(sel)
        piv.append(col)
        # eliminate col from pending rows and from already-accepted rows
        rows = [(r ^ r0) if (r >> col) & 1 else r for r in rows]
        rows = [r for r in rows if r]
        red = [(r ^ r0) if (r >> col) & 1 else r for r in red]
        red.append(r0)
        if len(piv) == ncols:
            break
    return piv, red, len(piv)


def reduce_mod(v, piv, red):
    """Reduce v against a reduced echelon basis (one pass suffices)."""
    for col, r in zip(piv, red):
        if (v >> col) & 1:
            v ^= r
    return v


def in_span(v, piv, red):
    return reduce_mod(v, piv, red) == 0


def nullspace(rows, ncols):
    """Basis of the nullspace of the matrix with the given rows."""
    piv, red, rank = rref(rows, ncols)
    pivset = set(piv)
    basis = []
    for f in range(ncols):
        if f in pivset:
            continue
        v = 1 << f
        for col, r in zip(piv, red):
            if (r >> f) & 1:
                v |= 1 << col
        basis.append(v)
    return basis


# ------------------------------------------------------------------ GF(2^m)
class GF:
    """GF(2^m) with elements as ints and a deterministic modulus
    (the smallest monic irreducible of degree m passing the Rabin test)."""

    def __init__(self, m):
        self.m = m
        self.mod = self._irreducible(m)
        self.size = 1 << m

    @staticmethod
    def _irreducible(m):
        if m == 1:
            return 0b11  # x + 1

        def powmod_x(e, modpoly):
            r, b = 1, 2  # 1, x
            while e:
                if e & 1:
                    r = pmod(pmul(r, b), modpoly)
                b = pmod(pmul(b, b), modpoly)
                e >>= 1
            return r

        for c in range(1, 1 << m):
            cand = (1 << m) | c
            if cand % 2 == 0:
                continue
            if pmod(cand, 0b11) == 0:
                continue
            if powmod_x(1 << m, cand) != 2:
                continue
            ok = True
            for p in prime_factors(m):
                if powmod_x(1 << (m // p), cand) == 2:
                    ok = False
                    break
            if ok:
                return cand
        raise RuntimeError("no irreducible of degree %d" % m)

    def mul(self, a, b):
        return pmod(pmul(a, b), self.mod)

    def pow(self, a, e):
        r, base = 1, a
        while e:
            if e & 1:
                r = self.mul(r, base)
            base = self.mul(base, base)
            e >>= 1
        return r

    def generator(self):
        order = self.size - 1
        if order == 1:
            return 1
        facs = prime_factors(order)
        for a in range(2, self.size):
            if all(self.pow(a, order // p) != 1 for p in facs):
                return a
        raise RuntimeError("no generator")

    def roots_of_unity(self, n):
        """All n-th roots of unity (requires n | 2^m - 1)."""
        assert (self.size - 1) % n == 0
        g = self.generator()
        w = self.pow(g, (self.size - 1) // n)
        out = []
        x = 1
        for _ in range(n):
            out.append(x)
            x = self.mul(x, w)
        return out

    def eval_poly(self, coeffs, x):
        r = 0
        for j in range(pdeg(coeffs) + 1):
            if (coeffs >> j) & 1:
                r ^= self.pow(x, j)
        return r

    def minpoly_f2(self, a):
        """Minimal polynomial over F_2 of a (as an int poly)."""
        orbit = [a]
        x = self.mul(a, a)
        while x != a:
            orbit.append(x)
            x = self.mul(x, x)
        poly_gf = [a, 1]  # a + t  (ascending coefficients)
        for o in orbit[1:]:
            new = [0] * (len(poly_gf) + 1)
            for i, cf in enumerate(poly_gf):
                new[i + 1] ^= cf
                new[i] ^= self.mul(cf, o)
            poly_gf = new
        res = 0
        for i, cf in enumerate(poly_gf):
            if cf not in (0, 1):
                raise RuntimeError("minpoly coefficient not in F_2")
            if cf:
                res |= 1 << i
        return res


def mult_order(a, n):
    """Multiplicative order of a mod n (n = 1 -> 1)."""
    if n == 1:
        return 1
    o = 1
    x = a % n
    while x != 1:
        x = (x * a) % n
        o += 1
    return o


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


# ------------------------------------------------------------------ helpers
def mixed_flat(n_tuple, coords):
    idx = 0
    for n, c in zip(n_tuple, coords):
        idx = idx * n + c
    return idx


def mixed_unflat(n_tuple, idx):
    coords = []
    for n in reversed(n_tuple):
        coords.append(idx % n)
        idx //= n
    return list(reversed(coords))


def tuple_data(n_tuple):
    N = 1
    for n in n_tuple:
        N *= n
    m = [n // gcd(n, N // n) for n in n_tuple]
    D = 1
    for v in m:
        D = D * v // gcd(D, v)
    return N, m, D


def diag_pi(c, j):
    return [(-1)]  # unused


def pdiv(a, b):
    """Polynomial division over F_2; returns (quotient, remainder)."""
    db = b.bit_length() - 1
    r = a
    q = 0
    while r and r.bit_length() - 1 >= db:
        s = r.bit_length() - 1 - db
        q |= 1 << s
        r ^= b << s
    return q, r


def poly_multiplicity(pi, f):
    """v_pi(f): multiplicity of irreducible pi in f (f != 0)."""
    e = 0
    v = f
    while v:
        q, r = pdiv(v, pi)
        if r == 0:
            v = q
            e += 1
        else:
            break
    return e


def sqfree_part(f, n):
    """Product of the distinct irreducible factors of f, where the
    factor pool is the irreducible factorization of x^n + 1 (f | x^n+1)."""
    out = 1
    for pi in sorted(set(factor_xn1(n))):
        if pdivides(pi, f):
            out = pmul(out, pi)
    return out


# --------------------------------------------------------------------- case
def run_case(n_tuple, g_list, res, stats):
    k = len(n_tuple)
    N, m, D = tuple_data(n_tuple)
    c = [N // n for n in n_tuple]
    coprime = all(gcd(a, b) == 1
                  for i, a in enumerate(n_tuple) for b in n_tuple[i + 1:])
    semisimple = all(n % 2 == 1 for n in n_tuple)

    cbasis = [cyclic_code_basis(n, g) for n, g in zip(n_tuple, g_list)]
    dimC = [len(b) for b in cbasis]
    dimT = 1
    for d in dimC:
        dimT *= d

    # --- flat-index basis of T = C_1 x ... x C_k inside F_2^N
    stride = [1] * k
    acc = 1
    for i in range(k - 1, -1, -1):
        stride[i] = acc
        acc *= n_tuple[i]
    tb = []

    def outer(ri, partial):
        if ri == k:
            tb.append(partial)
            return
        n_r = n_tuple[ri]
        for v in cbasis[ri]:
            new = 0
            for i in range(n_r):
                if (v >> i) & 1:
                    new |= partial << (i * stride[ri])
            outer(ri + 1, new)

    outer(0, 1)
    assert len(tb) == dimT

    pivT, redT, rankT = rref(tb, N)

    # annihilator basis of T (rowspace) in F_2^N:
    # v in rowspace(T)  <=>  <v, u> = 0 for all u in nullspace(tb)
    annT = nullspace(tb, N)

    # line positions: flat index of pi(j) for j in Z_D, and the lifts
    pos_line = [mixed_flat(n_tuple, [j * cr % n for n, cr in zip(n_tuple, c)])
                for j in range(D)]

    # --- psi^{-1}(T): {p : psi(p) in T}; psi(p) is supported on the line
    #     with (psi p)_{pos_line[j mod D]} = sum of p over the class.
    rows = []
    for u in annT:
        r = 0
        for j in range(N):
            if (u >> pos_line[j % D]) & 1:
                r |= 1 << j
        if r:
            rows.append(r)
    psi_inv = nullspace(rows, N)
    dim_psi_inv = len(psi_inv)

    # T1a: x-stability of psi^{-1}(T)
    stab_ok = True
    pivS, redS, _ = rref(psi_inv, N)
    maskN = (1 << N) - 1
    for b in psi_inv:
        sh = ((b << 1) | (b >> (N - 1))) & maskN
        if sh and not in_span(sh, pivS, redS):
            stab_ok = False

    # T1b: g_T = gcd of the basis polynomials
    gt = 0
    for b in psi_inv:
        gt = pgcd(gt, b) if gt else b
    if psi_inv:
        gt = pmonic(pgcd(gt, (1 << N) | 1))
    else:
        gt = (1 << N) | 1  # psi^{-1}(T) = {0} only if T impossible; guard
    xDp1 = (1 << D) | 1
    xNp1 = (1 << N) | 1
    div_ok = pdivides(gt, xDp1) and pdivides(gt, xNp1)
    dim_ok = dim_psi_inv == N - pdeg(gt)

    # --- S_D (T2)
    rowsD = []
    for u in annT:
        r = 0
        for j in range(D):
            if (u >> pos_line[j]) & 1:
                r |= 1 << j
        if r:
            rowsD.append(r)
    SD = nullspace(rowsD, D)
    dim_SD = len(SD)
    pivD, redD, _ = rref(SD, D)
    sd_ideal_ok = True
    maskD = (1 << D) - 1
    for b in SD:
        sh = ((b << 1) | (b >> (D - 1))) & maskD
        if sh and not in_span(sh, pivD, redD):
            sd_ideal_ok = False
    gp = 0
    for b in SD:
        gp = pgcd(gp, b) if gp else b
    gp = pmonic(pgcd(gp, xDp1)) if SD else xDp1
    gp_ok = gp == gt
    dim_id_ok = (dim_psi_inv == (N - D) + dim_SD
                 and dim_SD == D - pdeg(gt))

    # --- T cap im psi = theta(S_D): inclusion + independent dimension check
    im_psi_basis = []
    for j in range(D):
        coords = [j * cr % n for n, cr in zip(n_tuple, c)]
        im_psi_basis.append(1 << mixed_flat(n_tuple, coords))
    cap_ok = True
    for a in SD:
        v = 0
        for j in range(D):
            if (a >> j) & 1:
                v |= im_psi_basis[j]
        if not in_span(v, pivT, redT):
            cap_ok = False
    comb = tb + im_psi_basis
    _, _, rank_comb = rref(comb, N)
    dim_cap = dimT + D - rank_comb
    cap_ok = cap_ok and dim_cap == dim_SD

    # --- Krylov route (T3): minpoly of X + T in A/T
    def mulX(v):
        out = 0
        for i in range(N):
            if (v >> i) & 1:
                coords = mixed_unflat(n_tuple, i)
                coords = [(cc + cr) % n
                          for cc, n, cr in zip(coords, n_tuple, c)]
                out |= 1 << mixed_flat(n_tuple, coords)
        return out

    kry = []
    pivK, redK = [], []
    v = reduce_mod(1, pivT, redT)  # e_0 mod T
    minpoly = None
    if v == 0:
        minpoly = 1  # A/T is the zero algebra (T = A)
    else:
        kry.append(v)
        pivK, redK, _ = rref(kry, N)
        for t in range(1, D + 1):
            v = reduce_mod(mulX(v), pivT, redT)
            if v == 0 or in_span(v, pivK, redK):
                minpoly = _relation_poly(kry, v, N, t)
                break
            kry.append(v)
            pivK, redK, _ = rref(kry, N)
        if minpoly is None:
            minpoly = -1  # sentinel: no relation found up to D (must not happen)
    krylov_ok = minpoly == gt
    # X^D = 1 in A/T  (the reduced coset returns to the identity coset)
    v0 = reduce_mod(1, pivT, redT)
    vv = v0
    for _ in range(D):
        vv = reduce_mod(mulX(vv), pivT, redT)
    xD_ok = vv == v0

    # --- coprime regression (T7)
    cop_ok = True
    if coprime:
        expect = 1
        for d in dimC:
            expect *= d
        cop_ok = dim_psi_inv == expect

    # --- edge regressions (T8)
    edge_ok = True
    if all(g == 1 for g in g_list):
        edge_ok = gt == 1
    if any(pdeg(g) == n for n, g in zip(n_tuple, g_list)):
        edge_ok = edge_ok and gt == xDp1 and dim_psi_inv == N - D

    # --- per-coordinate constraint ideals (T6)
    # Universal (any k, any parity): by the tensor intersection Lemma
    # (U1 x U2) cap (V1 x V2) = (U1 cap V1) x (U2 cap V2), induction gives
    # T = cap_r E_r, hence S = cap_r S_r and g_T = lcm_r g^(r).
    # Direct subspace check: dim(cap_r E_r) == dim T (T subset E_r trivial).
    Ebases = []
    for r in range(k):
        Er = []
        for v in cbasis[r]:
            for others in _enum_others(n_tuple, r):
                w = 0
                for i in range(n_tuple[r]):
                    if (v >> i) & 1:
                        coords = others[:]
                        coords.insert(r, i)
                        w |= 1 << mixed_flat(n_tuple, coords)
                if w:
                    Er.append(w)
        Ebases.append(Er)
    # dim of iterated intersection via rank of stacked bases
    inter_rows = list(Ebases[0])
    dim_inter = len(Ebases[0])
    for r in range(1, k):
        _, _, rk = rref(inter_rows + Ebases[r], N)
        # dim(U cap V) = dimU + dimV - rank(U_b + V_b); iterate:
        # recompute intersection basis properly: use annihilators
        # ann(U cap V) is NOT span(ann U + ann V); instead compute
        # intersection by the parametrized nullspace route.
        inter_rows = _intersect_basis(inter_rows, Ebases[r], N)
        dim_inter = len(inter_rows)
    tcap_ok = dim_inter == dimT
    lcm_ok = None
    gcoods = []
    for r in range(k):
        annE = nullspace(Ebases[r], N)
        rowsE = []
        for u in annE:
            rw = 0
            for j in range(D):
                if (u >> pos_line[j]) & 1:
                    rw |= 1 << j
            if rw:
                rowsE.append(rw)
        Sr = nullspace(rowsE, D)
        gr = 0
        for b in Sr:
            gr = pgcd(gr, b) if gr else b
        gr = pmonic(pgcd(gr, xDp1)) if Sr else xDp1
        gcoods.append(gr)
    l = 1
    for g in gcoods:
        l = plcm(l, g)
    lcm_ok = (pmonic(l) == gt)

    # --- character formula (T4 semisimple / T5 bound otherwise)
    g_char = None
    char_ok = None
    bound_ok = None
    n_odd = [odd_part(n) for n in n_tuple]
    Lp = 1
    for nn in n_odd:
        Lp = Lp * nn // gcd(Lp, nn)
    if Lp >= 1:
        mo = mult_order(2, Lp) if Lp > 1 else 1
        gf = GF(mo)
        m_odd = [nn // gcd(nn, cr) for nn, cr in zip(n_odd, c)]
        polys = set()
        for r in range(k):
            roots = [z for z in gf.roots_of_unity(n_odd[r])
                     if gf.eval_poly(g_list[r], z) == 0]
            Dm = 1
            for s in range(k):
                if s != r:
                    Dm = Dm * m_odd[s] // gcd(Dm, m_odd[s])
            mus = gf.roots_of_unity(Dm)
            for z in roots:
                eta = gf.pow(z, c[r])
                for mu in mus:
                    polys.add(gf.minpoly_f2(gf.mul(eta, mu)))
        g_char = 1
        for p in sorted(polys):
            g_char = pmul(g_char, p)
        if semisimple:
            char_ok = (g_char == gt)
        else:
            bound_ok = pdivides(g_char, gt)

    # --- T9 (universal, any parity): rad(g_T) = rad(g_char).
    #     Since g_char is squarefree and supp(g_char) = supp(g_T),
    #     this is the identity g_char = squarefree part of g_T.
    rad_ok = (g_char is not None and sqfree_part(gt, D) == g_char)

    # --- T10 (universal): per-character composition-factor multiplicity
    #     mult_{A/T}(chi) = 2^B - prod_r (2^{b_r} - v_{pi_r}(g_r)),
    #     B = sum v_2(n_r), pi_r = minpoly(zeta_r).  Verified against an
    #     independent linear-algebra computation of the pi-primary part
    #     dim {v : pi(X)^L v in T} - dim T for every irreducible pi | x^D+1.
    mult_ok = None
    if g_char is not None and N <= 64 and mo <= 16:
        B_pow = 1
        b_pow = []
        for n in n_tuple:
            b = 0
            nn = n
            while nn % 2 == 0:
                nn //= 2
                b += 1
            B_pow <<= b
            b_pow.append(1 << b)
        # per-r root data: minpoly and v_{pi}(g_r) for each odd root
        root_mp = []
        root_v = []
        for r in range(k):
            mps, vs = [], []
            for z in gf.roots_of_unity(n_odd[r]):
                pi = gf.minpoly_f2(z)
                mps.append(pi)
                vs.append(min(poly_multiplicity(pi, g_list[r]), b_pow[r]))
            root_mp.append(mps)
            root_v.append(vs)
        # expected pi-primary dim of A/T via character enumeration.
        # Composition factors of the F_2[X]-module A/T are simples
        # S_pi = F_2[x]/(pi); for each tuple of irreducibles
        # (pi_r | x^{n'_r}+1) and each root tuple chi = (zeta_r) (all
        # roots are odd-order: mu_{2^a} = {1} in Fbar_2), the number of
        # S_{pi(lambda)}-factors contributed to A/T is
        #   [2^B - prod_r (2^{b_r} - v_{pi_r}(g_r))] / deg pi(lambda),
        # where lambda = prod zeta_r^{c_r}, B = sum v_2(n_r).  Each has
        # dim deg pi(lambda), so the DIM contributed per root tuple is
        # exactly the bracket.  (Each Frobenius-diagonal orbit of root
        # tuples has size lcm_r deg pi_r and realizes
        # lcm/deg pi(lambda) copies, giving bracket per tuple.)
        exp_dim = {}
        import itertools as _it
        for combo in _it.product(*[range(len(root_mp[r])) for r in range(k)]):
            prod = 1
            for r, t in enumerate(combo):
                prod *= (b_pow[r] - root_v[r][t])
            mult = B_pow - prod
            if mult == 0:
                continue
            lam = 1
            for r, t in enumerate(combo):
                z = gf.roots_of_unity(n_odd[r])[t]
                lam = gf.mul(lam, gf.pow(z, c[r]))
            pi_lam = gf.minpoly_f2(lam)
            exp_dim[pi_lam] = exp_dim.get(pi_lam, 0) + mult
        # actual: linear algebra per irreducible pi | x^D+1
        # sigma: X acts on flat coordinates as i -> sigma(i)
        def sigma_of(i):
            coords = mixed_unflat(n_tuple, i)
            coords = [(cc + cr) % n
                      for cc, n, cr in zip(coords, n_tuple, c)]
            return mixed_flat(n_tuple, coords)

        sig = [sigma_of(i) for i in range(N)]
        # X^j permutation tables
        perms = [list(range(N))]
        for j in range(1, D):
            prev = perms[-1]
            perms.append([sig[prev[i]] for i in range(N)])
        L2 = 1
        DD = D
        while DD % 2 == 0:
            DD //= 2
            L2 *= 2
        mult_ok = True
        for pi in sorted(set(factor_xn1(D))):
            op = 1
            for _ in range(L2):
                op = pmul(op, pi)
            bits = [j for j in range(pdeg(op) + 1) if (op >> j) & 1]
            # W e_i for each i
            wcols = []
            for i in range(N):
                w = 0
                for j in bits:
                    w ^= 1 << perms[j % D][i]
                wcols.append(w)
            rows = []
            for u in annT:
                r = 0
                for i in range(N):
                    if bin(u & wcols[i]).count("1") & 1:
                        r |= 1 << i
                if r:
                    rows.append(r)
            P = nullspace(rows, N)
            actual = len(P) - dimT
            expected = exp_dim.get(pi, 0)
            if actual != expected:
                mult_ok = False

    rec = {
        "n": list(n_tuple),
        "g": [hex(g) for g in g_list],
        "N": N,
        "D": D,
        "m": m,
        "coprime": coprime,
        "semisimple": semisimple,
        "dimC": dimC,
        "dimT": dimT,
        "g_T": hex(gt),
        "deg_gT": pdeg(gt),
        "dim_psi_inv": dim_psi_inv,
        "dim_SD": dim_SD,
        "g_char": hex(g_char) if g_char is not None else None,
        "g_percoord": [hex(g) for g in gcoods],
        "checks": {
            "x_stable": stab_ok,
            "gt_divides_xDp1_xNp1": div_ok,
            "dim_identity": dim_ok,
            "SD_ideal": sd_ideal_ok,
            "gp_equals_gt": gp_ok,
            "dim_decomposition": dim_id_ok,
            "cap_thetaSD": cap_ok,
            "krylov_minpoly": krylov_ok,
            "XD_eq_1_in_AT": xD_ok,
            "coprime_regression": cop_ok,
            "edge_regression": edge_ok,
            "tensor_intersection_T_cap_E": tcap_ok,
            "lcm_decomposition": lcm_ok,
            "char_formula": char_ok,
            "char_bound": bound_ok,
            "rad_equality": rad_ok,
            "char_multiplicity": mult_ok,
        },
    }
    res.append(rec)
    vals = [v for v in rec["checks"].values() if v is not None]
    if all(vals):
        stats["pass"] += 1
    else:
        stats["fail"] += 1
        stats["failed_cases"].append({"n": rec["n"], "g": rec["g"],
                                      "checks": rec["checks"]})


def _relation_poly(kry, v, N, t):
    """Recover the unique relation v = sum a_i kry_i (i < t) and return
    x^t + sum a_i x^i (monic)."""
    tk = len(kry)
    assert tk == t
    eqs = []
    for j in range(N):
        row = 0
        for i, b in enumerate(kry):
            if (b >> j) & 1:
                row |= 1 << i
        rhs = (v >> j) & 1
        if row or rhs:
            eqs.append((row, rhs))
    mat = [(row << 1) | rhs for row, rhs in eqs]
    piv = []
    red = []
    for col in range(tk):
        sel = None
        for i, r in enumerate(mat):
            # bit 0 is the rhs; unknown i lives at bit i+1
            if (r >> (col + 1)) & 1 and (r & ((1 << (col + 1)) - 2)) == 0:
                sel = i
                break
        if sel is None:
            continue
        r0 = mat.pop(sel)
        piv.append(col)
        red.append(r0)
        mat = [(r ^ r0) if (r >> (col + 1)) & 1 else r for r in mat]
        mat = [r for r in mat if r]
    a = 0
    for col, r in zip(reversed(piv), reversed(red)):
        s = r & 1
        for c2, r2 in zip(piv, red):
            if c2 > col and (r >> (c2 + 1)) & 1 and (a >> c2) & 1:
                s ^= 1
        if s:
            a |= 1 << col
    mp = 1 << t
    for i in range(t):
        if (a >> i) & 1:
            mp |= 1 << i
    return mp


def _enum_others(n_tuple, r):
    k = len(n_tuple)

    def rec(i, acc):
        if i == k:
            yield acc[:]
            return
        if i == r:
            yield from rec(i + 1, acc)
        else:
            for v in range(n_tuple[i]):
                acc.append(v)
                yield from rec(i + 1, acc)
                acc.pop()

    yield from rec(0, [])


def _intersect_basis(bu, bv, ncols):
    """Basis of span(bu) cap span(bv) (spanning sets as row int lists)."""
    annU = nullspace(bu, ncols)
    rows = []
    for u in annU:
        r = 0
        for i, v in enumerate(bv):
            # dot product <u, v> = parity of popcount(u & v)
            if bin(u & v).count("1") % 2 == 1:
                r |= 1 << i
        if r:
            rows.append(r)
    coeffs = nullspace(rows, len(bv))
    out = []
    for a in coeffs:
        v = 0
        for i, b in enumerate(bv):
            if (a >> i) & 1:
                v ^= b
        if v:
            out.append(v)
    return out


def lemma_check():
    """Spot-check the tensor intersection Lemma
    (U1 x U2) cap (V1 x V2) = (U1 cap V1) x (U2 cap V2)
    on deterministic subspace configurations."""
    results = []

    def make_sub(dim_space, mask_bits, offset):
        # span of vectors built deterministically from bit patterns
        basis = []
        for i in range(mask_bits):
            v = 0
            for j in range(dim_space):
                if ((i + j + offset) * 2654435761 + j * 40503) % (1 << 20) < (1 << 19):
                    v |= 1 << j
            if v:
                basis.append(v)
        return basis

    configs = []
    for d1, d2 in [(3, 3), (4, 3), (4, 4), (5, 4)]:
        for o in range(3):
            U1 = make_sub(d1, 2, o)
            V1 = make_sub(d1, 2, o + 7)
            U2 = make_sub(d2, 2, o + 13)
            V2 = make_sub(d2, 2, o + 29)
            # ensure nonzero subspaces
            if not U1 or not V1 or not U2 or not V2:
                continue
            configs.append((d1, d2, U1, V1, U2, V2))
    for d1, d2, U1, V1, U2, V2 in configs:
        # U1 x U2 basis; flat bitmask of a (x) b spreads a's bit i to
        # position i*d2 and ORs in b (correct Kronecker embedding).
        def tens(b1, b2, d2):
            out = []
            for a in b1:
                for b in b2:
                    v = 0
                    aa, i = a, 0
                    while aa:
                        if aa & 1:
                            v |= b << (i * d2)
                        aa >>= 1
                        i += 1
                    out.append(v)
            return out
        A = tens(U1, U2, d2)
        B = tens(V1, V2, d2)
        inter = _intersect_basis(A, B, d1 * d2)
        # expected: (U1 cap V1) x (U2 cap V2)
        W1 = _intersect_basis(U1, V1, d1)
        W2 = _intersect_basis(U2, V2, d2)
        exp = tens(W1, W2, d2) if W1 and W2 else []
        # compare as subspaces: dim equality + containment of exp in inter
        pivI, redI, rI = rref(inter, d1 * d2)
        ok = (len(inter) == len(exp))
        for v in exp:
            if not in_span(v, pivI, redI):
                ok = False
        # and inter subset exp
        pivE, redE, rE = rref(exp, d1 * d2) if exp else ([], [], 0)
        for v in inter:
            if exp and not in_span(v, pivE, redE):
                ok = False
            if not exp and v:
                ok = False
        results.append({"d": [d1, d2], "dims": [len(U1), len(V1), len(U2), len(V2)],
                        "dim_inter": len(inter), "dim_expected": len(exp), "ok": ok})
    return results


# --------------------------------------------------------------------- main
def pick_codes(n, cap=6):
    divs = all_divisors_xn1(n)
    if len(divs) <= cap:
        return divs
    out = []
    step = (len(divs) - 1) / (cap - 1)
    for i in range(cap):
        out.append(divs[int(round(i * step))])
    return sorted(set(out))


def lemma_brute_check():
    """Exhaustive brute-force verification of the tensor intersection
    Lemma, independent of _intersect_basis: subspaces are handled as
    explicit vector sets (all sums enumerated), intersections as set
    intersections, and tensor products via the correct bit-spread
    embedding. Configurations: (2,2) with all spanning sets of size
    <= 2 over {1,2,3} (6561 configs), and all 1-dim subspaces for
    (3,2) and (2,3) (441 each)."""
    def span_set(basis):
        out = set()
        n = len(basis)
        for m in range(1 << n):
            v = 0
            for i in range(n):
                if (m >> i) & 1:
                    v ^= basis[i]
            out.add(v)
        return out

    def tens_set(s1, s2, d2):
        gen = []
        for a in s1:
            if not a:
                continue
            for b in s2:
                if not b:
                    continue
                v = 0
                aa, i = a, 0
                while aa:
                    if aa & 1:
                        v |= b << (i * d2)
                    aa >>= 1
                    i += 1
                gen.append(v)
        return span_set(gen) if gen else {0}

    def one(d1, d2, U1, V1, U2, V2):
        A = tens_set(span_set(U1), span_set(U2), d2)
        B = tens_set(span_set(V1), span_set(V2), d2)
        inter = A & B
        W1 = span_set(U1) & span_set(V1)
        W2 = span_set(U2) & span_set(V2)
        exp = tens_set(W1, W2, d2)
        return inter == exp

    import itertools
    n_cases = 0
    n_fail = 0
    vecs2 = [1, 2, 3]
    spans2 = [list(c)
             for r in (1, 2)
             for c in itertools.combinations_with_replacement(vecs2, r)]
    for U1 in spans2:
        for V1 in spans2:
            for U2 in spans2:
                for V2 in spans2:
                    n_cases += 1
                    if not one(2, 2, U1, V1, U2, V2):
                        n_fail += 1
    for d1, d2 in [(3, 2), (2, 3)]:
        l1 = [[v] for v in range(1, 1 << d1)]
        l2 = [[v] for v in range(1, 1 << d2)]
        for U1 in l1:
            for V1 in l1:
                for U2 in l2:
                    for V2 in l2:
                        n_cases += 1
                        if not one(d1, d2, U1, V1, U2, V2):
                            n_fail += 1
    return {"n_cases": n_cases, "n_fail": n_fail}


def main():
    t0 = time.time()
    tuples = [
        # coprime (regression T7, mixed parity)
        (3, 5), (3, 7), (5, 7), (2, 3), (4, 5), (2, 9), (8, 3),
        (3, 5, 7), (2, 3, 5), (4, 9), (2, 25), (3, 25), (7, 9),
        (5, 9), (2, 27), (4, 15), (8, 9), (11, 3), (13, 3),
        (4, 3, 5), (2, 3, 7), (8, 3, 5), (5, 21), (9, 10),
        # semisimple non-coprime (closed form T4)
        (3, 3), (3, 9), (5, 5), (5, 15), (3, 15), (7, 7), (9, 9),
        (3, 3, 3), (3, 3, 5), (5, 5, 3), (3, 5, 5), (9, 3, 3),
        (15, 3, 5), (5, 3, 9), (3, 3, 3, 3), (5, 5, 5),
        (7, 3, 3), (7, 21), (9, 15), (15, 15), (3, 3, 9),
        (5, 15, 3), (21, 3), (9, 5, 5), (3, 5, 15), (3, 3, 3, 5),
        (5, 5, 3, 3), (11, 11), (3, 7, 7), (5, 5, 9),
        # even non-coprime (bound T5 + census)
        (2, 2), (2, 4), (2, 6), (4, 4), (2, 8), (4, 6), (6, 6),
        (2, 12), (4, 8), (2, 2, 2), (2, 4, 4), (3, 6), (2, 16),
        (4, 4, 4), (6, 4, 2), (2, 3, 6), (4, 12), (8, 8),
        (2, 2, 4), (2, 10), (10, 4), (6, 12), (2, 6, 6), (4, 4, 2),
        (2, 2, 2, 2), (2, 2, 6), (3, 3, 6), (6, 6, 3), (2, 4, 2),
        (12, 12), (4, 16), (2, 24), (8, 12), (2, 2, 2, 4),
        (4, 6, 2), (10, 6), (2, 18), (2, 2, 16), (3, 6, 2),
        (6, 6, 6), (2, 4, 6), (9, 6), (3, 12), (2, 14), (14, 4),
        (2, 2, 3, 6), (2, 2, 2, 2, 2), (4, 4, 4, 2), (2, 8, 8),
        (16, 16), (6, 3, 2), (4, 4, 3), (2, 2, 2, 2, 4),
    ]
    res = []
    stats = {"pass": 0, "fail": 0, "failed_cases": []}
    ncases = 0
    for nt in tuples:
        N = 1
        for n in nt:
            N *= n
        if N > 256:
            continue
        opts = [pick_codes(n, cap=6) for n in nt]
        total = 1
        for o in opts:
            total *= len(o)
        combos = []
        if total <= 8:
            def rec(i, acc):
                if i == len(opts):
                    combos.append(acc[:])
                    return
                for g in opts[i]:
                    acc.append(g)
                    rec(i + 1, acc)
                    acc.pop()

            rec(0, [])
        else:
            base = [o[0] for o in opts]
            combos.append(base[:])
            for i, o in enumerate(opts):
                for g in o[1:]:
                    cc = base[:]
                    cc[i] = g
                    combos.append(cc)
        for gs in combos:
            dT = 1
            for n, g in zip(nt, gs):
                dT *= max(n - pdeg(g), 0)
            if dT > 256:
                continue
            run_case(nt, gs, res, stats)
            ncases += 1

    lemma_results = lemma_check()
    lemma_fail = sum(1 for r in lemma_results if not r["ok"])
    lemma_brute = lemma_brute_check()

    # --- census of the even (non-semisimple, non-coprime) cases:
    #     where does deg g_T strictly exceed deg g_char (the "jump")?
    census = {"n_even_cases": 0, "n_jump_cases": 0,
              "jump_deg_histogram": {}, "rad_equality_fail": 0,
              "char_multiplicity_fail": 0, "showcase": []}
    for c in res:
        if c["semisimple"] or c["coprime"]:
            continue
        census["n_even_cases"] += 1
        dg = c["deg_gT"] - pdeg(int(c["g_char"], 16))
        if dg > 0:
            census["n_jump_cases"] += 1
            census["jump_deg_histogram"][str(dg)] = \
                census["jump_deg_histogram"].get(str(dg), 0) + 1
        if c["checks"].get("rad_equality") is False:
            census["rad_equality_fail"] += 1
        if c["checks"].get("char_multiplicity") is False:
            census["char_multiplicity_fail"] += 1
    # showcase: distinct (n, g) with the largest jumps, prefer small n
    jumps = sorted(
        [(c["deg_gT"] - pdeg(int(c["g_char"], 16)), sum(c["n"]), c)
         for c in res
         if not c["semisimple"] and not c["coprime"]
         and c["deg_gT"] - pdeg(int(c["g_char"], 16)) > 0],
        key=lambda t: (-t[0], t[1]))
    seen = set()
    for dg, _, c in jumps:
        key = (tuple(c["n"]), tuple(c["g"]))
        if key in seen:
            continue
        seen.add(key)
        census["showcase"].append({
            "n": c["n"], "g": c["g"], "g_char": c["g_char"],
            "g_T": c["g_T"], "jump_deg": dg, "D": c["D"]})
        if len(census["showcase"]) >= 10:
            break

    # Per-case records are kept out of the JSON to keep the artifact
    # compact and byte-regenerable; the full check runs on every case and
    # any failure aborts with exit 1 and is listed in stats.failed_cases.
    # Recorded per-case: the even (non-semisimple, non-coprime) cases where
    # deg g_T strictly exceeds deg g_char (the "jump" cases), slimmed.
    CHECK_KEYS = ["x_stable", "gt_divides_xDp1_xNp1", "dim_identity",
                  "SD_ideal", "gp_equals_gt", "dim_decomposition",
                  "cap_thetaSD", "krylov_minpoly", "XD_eq_1_in_AT",
                  "coprime_regression", "edge_regression",
                  "tensor_intersection_T_cap_E", "lcm_decomposition",
                  "char_formula", "char_bound", "rad_equality",
                  "char_multiplicity"]

    def ck_mask(checks):
        m = 0
        for i, key in enumerate(CHECK_KEYS):
            v = checks.get(key)
            if v is True:
                m |= 1 << i
            elif v is False:
                pass
            # None (not applicable) -> bit stays 0; see check_keys_skip
        return m

    jump_cases = []
    for c in res:
        dg = c["deg_gT"] - pdeg(int(c["g_char"], 16))
        if not c["semisimple"] and not c["coprime"] and dg > 0:
            jump_cases.append({
                "n": c["n"], "g": c["g"], "D": c["D"], "dimT": c["dimT"],
                "g_T": c["g_T"], "g_char": c["g_char"],
                "g_percoord": c["g_percoord"], "jump_deg": dg,
                "dim_psi_inv": c["dim_psi_inv"], "dim_SD": c["dim_SD"],
                "ck": ck_mask(c["checks"])})

    # per-length-tuple rollups (all cases, any class)
    rollups = []
    idx = 0
    while idx < len(res):
        nt = res[idx]["n"]
        j = idx
        n_c = n_p = 0
        while j < len(res) and res[j]["n"] == nt:
            n_c += 1
            vals = [v for v in res[j]["checks"].values() if v is not None]
            if all(vals):
                n_p += 1
            j += 1
        rollups.append({"n": nt, "cases": n_c, "pass": n_p})
        idx = j

    out = {
        "theorem_targets": {
            "T1": "psi^-1(T) ideal of R, g_T | x^D+1 (universal)",
            "T2": "S_D ideal of F_2[x]/(x^D+1), same generator, dim identities (universal)",
            "T3": "g_T = minpoly of X+T in A/T; X^D=1 in A/T (universal)",
            "T4": "semisimple closed form g_T = prod minpoly(Lambda_bad) (all n_r odd)",
            "T5": "g_char | g_T | x^D+1 (any parity, odd-part character set)",
            "T6": "tensor intersection Lemma; T = cap_r E_r; g_T = lcm(g^(r)) (universal)",
            "T7": "coprime: dim psi^-1(T) = prod dim C_r (K3230 B')",
            "T8": "edge regressions (full codes / zero code)",
            "T9": "universal: chi in Lambda_bad iff some g_r(zeta_r)=0; rad(g_T)=rad(g_char); g_char=sqfree(g_T)",
            "T10": "universal: mult_{A/T}(chi) = 2^B - prod_r (2^{b_r} - v_{pi_r}(g_r)) (composition factors)",
            "L": "tensor intersection Lemma spot checks (deterministic configs)",
            "LB": "tensor intersection Lemma exhaustive brute force (2x2 all, 3x2/2x3 lines)",
        },
        "check_keys": CHECK_KEYS,
        "check_keys_note": "ck bitmask per recorded case: bit i set iff check i is True; a check that is not applicable for the case (None) leaves the bit 0 - applicability is determined by the case class (coprime/semisimple flags recorded per tuple in rollups)",
        "n_cases": ncases,
        "stats": {"pass": stats["pass"], "fail": stats["fail"],
                  "failed_cases": stats["failed_cases"]},
        "tuple_rollups": rollups,
        "lemma_checks": lemma_results,
        "lemma_brute": lemma_brute,
        "census": census,
        "jump_cases": jump_cases,
        "elapsed_seconds": round(time.time() - t0, 3),
    }
    path = sys.argv[1] if len(sys.argv) > 1 else "grid_diag_transport_verify.json"
    with open(path, "w") as f:
        json.dump(out, f, sort_keys=True, separators=(",", ":"))
    print(f"cases={ncases} pass={stats['pass']} fail={stats['fail']} "
          f"lemma={len(lemma_results)}/{len(lemma_results) - lemma_fail} "
          f"lemma_brute={lemma_brute['n_cases']}/{lemma_brute['n_cases'] - lemma_brute['n_fail']} "
          f"elapsed={out['elapsed_seconds']}s")
    print("RESULT:", "ALL PASS" if stats["fail"] == 0 and lemma_fail == 0
          and lemma_brute["n_fail"] == 0 else "FAIL")
    sys.exit(0 if stats["fail"] == 0 and lemma_fail == 0
             and lemma_brute["n_fail"] == 0 else 1)


if __name__ == "__main__":
    main()
