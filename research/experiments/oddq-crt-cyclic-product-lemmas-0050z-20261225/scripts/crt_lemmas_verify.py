#!/usr/bin/env python3
"""CRT-CYCLIC PRODUCT LEMMAS - consolidated finite verification.

Two companion lemmas (both PROVED in K3227; this script verifies every
computable consequence on exhaustive finite ground):

LEMMA A (grid / outer-sum product).
  n1, n2 odd, coprime, N = n1*n2.  C_i cyclic length n_i with monic
  generator g_i | x^{n_i}+1.  Grid code
      G = { a (+) b : a in C1, b in C2 },  (a (+) b)(i,j) = a_i + b_j,
  CRT-relabelled (i,j) -> t (t = i mod n1, t = j mod n2).  Then
      G = cyclic_N( gcd(g1*h1, g2*h2, x^N+1) ),   h_i = (x^N+1)/(x^{n_i}+1),
  in particular G is cyclic, with
      dim G = dim C1 + dim C2 - 1 + e1 + e2 - e1*e2,
      e_i = [ (x+1) | g_i ].
  Proof: rowlift(a)(x) = a(x)*h1(x), collift(b)(x) = b(x)*h2(x) exactly
  (exponents i + k*n1 cover each residue class mod n1 once), so the
  relabelled grid = ideal (g1*h1) + ideal (g2*h2) = (gcd(...)) in
  F_2[x]/(x^N+1).

LEMMA B (tensor product).
  T = C1 (x) C2 = span{ a (x) b }, relabelled the same way.  Then T is
  cyclic of length N with dim T = dim C1 * dim C2 and zero exponent set
      Z(T) = { t : s1(t) in Z(C1) or s2(t) in Z(C2) },
      s1(t) = t * n2^{-1} mod n1,  s2(t) = t * n1^{-1} mod n2,
  w.r.t. the compatible primitive roots beta_i = alpha_N^{n_j}.
  Proof: the relabelled rank-1 word is the pointwise product of the row
  and column lifts, and its Fourier transform factors:
  what(t) = a^(beta1^{s1}) * b^(beta2^{s2}).

Verified here (all FINITE, exhaustive over ALL generator pairs):
  A1. shift-invariance of the relabelled grid (direct span-membership),
  A2. grid generator closed form  g = gcd(g1*h1, g2*h2, x^N+1) and
      dim grid = N - deg g,
  A3. dim formula dim1+dim2-1+e1+e2-e1e2,
  A4. zero-set prediction of the grid generator (independent GF(2^M)
      route, M = ord_N(2) <= 20 pairs),
  B1. shift-invariance of the relabelled tensor,
  B2. dim T = dim1*dim2 and g_T = gcd(x^N+1, tensor basis words),
  B3. zero-set prediction of the tensor generator (GF(2^M) route),
  APP. the published K_atom instances:
      q=809  K_atom ~ grid(E_5, E_3)          -> cyclic [15,6,6] {C0,C1,C7}
      q=881  K_atom ~ grid(E_3, E_7)          -> cyclic [21,8]
      q=929  K_atom ~ grid(E_3, C[31,10,10])  -> cyclic [93,12]
      q=269  K_atom ~ (E_5)^3 = E_5 (x) F_2^3 -> cyclic [15,12]
             g = (x+1)(x^2+x+1)
      (weight distributions compared against the published kit JSONs /
       K3215 values - permutation-invariant invariants).

Usage: python3 crt_lemmas_verify.py [--quick]
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
INPUTS = os.path.join(KIT, 'inputs')
OUTPUTS = os.path.join(KIT, 'outputs')
sys.path.insert(0, HERE)

# ---------------------------------------------------------------- GF(2)[x]
def pmul(a, b):
    r = 0
    i = 0
    while a:
        if a & 1:
            r ^= b << i
        a >>= 1
        i += 1
    return r


def pdivmod(a, b):
    assert b
    db = b.bit_length() - 1
    q = 0
    while a and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q |= 1 << s
        a ^= b << s
    return q, a


def pmod(a, m):
    return pdivmod(a, m)[1]


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def peval_at_1(g):
    """g(1) over F_2 = parity of the coefficient count."""
    return bin(g).count('1') % 2


def cyc_code_basis(g, n):
    """Basis of the cyclic code (g) in F_2[x]/(x^n+1), as n-bit words."""
    f = (1 << n) | 1
    assert pmod(f, g) == 0
    dim = n - (g.bit_length() - 1)
    out = []
    for i in range(dim):
        out.append(pmod(pmul(g, 1 << i), f))
    return out, dim


def rank_gf2(vecs):
    """Rank of a set of words over GF(2); returns (rank, echelon rows)."""
    rows = []
    for v in vecs:
        for r in rows:
            if (v >> (r.bit_length() - 1)) & 1:
                v ^= r
        if v:
            rows.append(v)
            rows.sort(reverse=True)
    return len(rows), rows


def in_span(v, rows):
    for r in rows:
        if (v >> (r.bit_length() - 1)) & 1:
            v ^= r
    return v == 0


def shift_word(w, n):
    """w'(t) = w(t-1): rotate right by one position."""
    return (w >> 1) | ((w & 1) << (n - 1))


# ------------------------------------------------------- GF(2^M) machinery
def factor_int(m):
    out = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def build_gf(deg):
    """GF(2^deg) via tables; primitive element = x (=2)."""
    size1 = (1 << deg) - 1
    for c in range(1 << (deg - 1), 1 << deg):
        cand = c | (1 << deg)
        if cand & 1 == 0:
            continue
        # irreducibility: x^(2^deg) == x mod f, no subfield factors
        r = 2
        for _ in range(deg):
            r = pmod(pmul(r, r), cand)
        if r != 2:
            continue
        ok = True
        for pfac in factor_int(deg):
            r = 2
            for _ in range(deg // pfac):
                r = pmod(pmul(r, r), cand)
            if pgcd(r ^ 2, cand) != 1:
                ok = False
                break
        if not ok:
            continue
        # primitivity of x
        prim = True
        for p in factor_int(size1):
            e = size1 // p
            acc = 1
            base = 2
            ee = e
            while ee:
                if ee & 1:
                    acc = pmod(pmul(acc, base), cand)
                base = pmod(pmul(base, base), cand)
                ee >>= 1
            if acc == 1:
                prim = False
                break
        if not prim:
            continue
        f = cand
        size = 1 << deg
        log = [0] * size
        alog = [0] * size
        x = 1
        for i in range(size1):
            alog[i] = x
            log[x] = i
            x = pmod(pmul(x, 2), f)
        assert x == 1
        alog[size1] = 1

        def mul(a, b):
            if a == 0 or b == 0:
                return 0
            return alog[(log[a] + log[b]) % size1]

        def pw(a, e):
            if e == 0:
                return 1
            r = 1
            base = a
            while e:
                if e & 1:
                    r = mul(r, base)
                base = mul(base, base)
                e >>= 1
            return r

        return mul, pw, alog, deg, size1
    raise RuntimeError('no primitive poly found for deg %d' % deg)


def gf_minpoly(gamma, mul):
    """Minimal polynomial of gamma over F_2, as an int (bit i = x^i coeff)."""
    factors = []
    seen = set()
    conj = gamma
    while conj not in seen:
        seen.add(conj)
        factors.append(conj)
        conj = mul(conj, conj)
    coeffs = [0] * (len(factors) + 1)
    coeffs[0] = 1
    plen = 1
    for c in factors:
        new = [0] * (len(factors) + 1)
        for k in range(plen):
            new[k + 1] ^= coeffs[k]          # * x
            new[k] ^= mul(coeffs[k], c)      # * c
        coeffs = new
        plen += 1
    out = 0
    for k, cc in enumerate(coeffs[:plen]):
        assert cc in (0, 1), 'minpoly coeff not in F_2'
        if cc:
            out |= 1 << k
    return out


def poly_eval_gf2(g, x_elem, mul):
    """Evaluate F_2-poly g (int form) at field element x_elem (Horner)."""
    acc = 0
    for i in range(g.bit_length() - 1, -1, -1):
        acc = mul(acc, x_elem)
        if (g >> i) & 1:
            acc ^= 1
    return acc


# ------------------------------------------------------------------ setup
def inv_mod(a, m):
    a %= m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise RuntimeError


def crt_map(n1, n2):
    N = n1 * n2
    Ap = inv_mod(n2, n1)
    Bp = inv_mod(n1, n2)
    phi = [[(i * n2 * Ap + j * n1 * Bp) % N for j in range(n2)] for i in range(n1)]
    flat = [phi[i][j] for i in range(n1) for j in range(n2)]
    assert sorted(flat) == list(range(N))
    return phi, Ap, Bp


def row_col_masks(n1, n2, phi):
    rmask = []
    for i in range(n1):
        m = 0
        for j in range(n2):
            m |= 1 << phi[i][j]
        rmask.append(m)
    cmask = []
    for j in range(n2):
        m = 0
        for i in range(n1):
            m |= 1 << phi[i][j]
        cmask.append(m)
    return rmask, cmask


def lift_word(a, masks):
    w = 0
    i = 0
    while a:
        if a & 1:
            w |= masks[i]
        a >>= 1
        i += 1
    return w


_FACT_CACHE = {}


def factor_xn1(n, field):
    """Irreducible factors of x^n+1 keyed by cyclotomic coset reps (mod n).

    Uses GF(2^M) with primitive alpha; beta = alpha^((2^M-1)/n) is a
    primitive n-th root (requires n | 2^M-1)."""
    mul, pw, alog, M, q = field
    key = (n, M, q)
    if key in _FACT_CACHE:
        return _FACT_CACHE[key]
    beta = pw(2, q // n)
    assert pw(beta, n) == 1
    for p in factor_int(n):
        assert pw(beta, n // p) != 1, 'beta not primitive'
    seen = set()
    cosets = []
    for e in range(n):
        if e in seen:
            continue
        c = []
        x = e
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = (x * 2) % n
        cosets.append(c)
    facs = {}
    for c in cosets:
        facs[c[0]] = gf_minpoly(pw(beta, c[0]), mul)
    tot = 1
    for v in facs.values():
        tot = pmul(tot, v)
    assert tot == (1 << n) | 1, 'factorization failed for n=%d' % n
    _FACT_CACHE[key] = (facs, cosets)
    return facs, cosets


def all_divisors(facs):
    fl = list(facs.values())
    divs = [1]
    for f in fl:
        divs += [pmul(d, f) for d in divs]
    return sorted(set(divs))


def trial_divisors(f):
    """All monic divisors of f by trial factorization (small degree only)."""
    factors = []
    rem = f
    while rem != 1:
        d = 1
        found = False
        while not found:
            lo = 0 if d == 1 else (1 << (d - 1))
            for c in range(lo, 1 << d):
                g = c | (1 << d)
                if g & 1 == 0:
                    continue
                if g < 2:
                    continue
                qq, rr = pdivmod(rem, g)
                if rr == 0:
                    factors.append(g)
                    rem = qq
                    found = True
                    break
            if not found:
                d += 1
                if d > rem.bit_length() - 1:
                    factors.append(rem)
                    rem = 1
                    break
    divs = [1]
    for fc in factors:
        divs += [pmul(x, fc) for x in divs]
    return sorted(set(divs))


# --------------------------------------------------------------- main check
def check_pair(n1, n2, g1, g2, field=None, label=''):
    N = n1 * n2
    f1 = (1 << n1) | 1
    f2 = (1 << n2) | 1
    FN = (1 << N) | 1
    assert pmod(f1, g1) == 0 and pmod(f2, g2) == 0
    B1, d1 = cyc_code_basis(g1, n1)
    B2, d2 = cyc_code_basis(g2, n2)
    e1 = 1 if peval_at_1(g1) == 0 else 0
    e2 = 1 if peval_at_1(g2) == 0 else 0
    phi, Ap, Bp = crt_map(n1, n2)
    rmask, cmask = row_col_masks(n1, n2, phi)

    # ---- grid
    gbasis = [lift_word(a, rmask) for a in B1] + [lift_word(b, cmask) for b in B2]
    grank, grows = rank_gf2(gbasis)
    dim_formula = d1 + d2 - 1 + e1 + e2 - e1 * e2
    okA1 = all(in_span(shift_word(w, N), grows) for w in gbasis)
    h1 = pdivmod(FN, f1)[0]
    h2 = pdivmod(FN, f2)[0]
    assert pmul(h1, f1) == FN and pmul(h2, f2) == FN
    gA = pgcd(pgcd(pmul(g1, h1), pmul(g2, h2)), FN)
    degA = gA.bit_length() - 1
    okA2a = all(pmod(w, gA) == 0 for w in gbasis)
    okA2b = (N - degA == grank)
    okA3 = (grank == dim_formula)

    # ---- tensor
    tbasis = [lift_word(a, rmask) & lift_word(b, cmask) for a in B1 for b in B2]
    trank, trows = rank_gf2(tbasis)
    okB1 = all(in_span(shift_word(w, N), trows) for w in tbasis)
    gT = FN
    for w in tbasis:
        gT = pgcd(gT, w)
        if gT == 1:
            break
    degT = gT.bit_length() - 1
    okB2a = all(pmod(w, gT) == 0 for w in tbasis)
    okB2b = (N - degT == trank == d1 * d2)

    res = {
        'label': label, 'n1': n1, 'n2': n2, 'g1': hex(g1), 'g2': hex(g2),
        'A1_shift': okA1, 'A2_gcd_form': bool(okA2a and okA2b), 'A3_dim': okA3,
        'B1_shift': okB1, 'B2_gcd_dim': bool(okB2a and okB2b),
        'dim_grid': grank, 'dim_formula': dim_formula, 'dim_tensor': trank,
        'gA': hex(gA), 'gT': hex(gT),
    }

    # ---- field-based zero-set prediction
    if field is not None:
        mul, pw, alog, M, q = field
        alpha_N = pw(2, q // N)
        assert pw(alpha_N, N) == 1
        for p in factor_int(N):
            assert pw(alpha_N, N // p) != 1, 'alpha_N not primitive'
        beta1 = pw(alpha_N, n2)
        beta2 = pw(alpha_N, n1)
        pw1 = [pw(beta1, s) for s in range(n1)]
        pw2 = [pw(beta2, s) for s in range(n2)]
        Z1s = set(s for s in range(n1) if poly_eval_gf2(g1, pw1[s], mul) == 0)
        Z2s = set(s for s in range(n2) if poly_eval_gf2(g2, pw2[s], mul) == 0)
        assert len(Z1s) == g1.bit_length() - 1
        assert len(Z2s) == g2.bit_length() - 1
        Tg = set()
        Tt = set()
        for t in range(N):
            s1 = (t * Ap) % n1
            s2 = (t * Bp) % n2
            if s1 != 0 and s2 != 0:
                Tg.add(t)
            elif s2 == 0 and s1 != 0:
                if s1 in Z1s:
                    Tg.add(t)
            elif s1 == 0 and s2 != 0:
                if s2 in Z2s:
                    Tg.add(t)
            else:
                if e1 and e2:
                    Tg.add(t)
            if s1 in Z1s or s2 in Z2s:
                Tt.add(t)
        for T in (Tg, Tt):
            for t in T:
                assert (2 * t) % N in T, 'not coset-closed'
        facsN, cosetsN = factor_xn1(N, field)
        gpredA = 1
        gpredT = 1
        for c in cosetsN:
            cs = set(c)
            if cs <= Tg:
                gpredA = pmul(gpredA, facsN[c[0]])
            if cs <= Tt:
                gpredT = pmul(gpredT, facsN[c[0]])
        res['A4_zeroset'] = (gpredA == gA)
        res['B3_zeroset'] = (gpredT == gT)
        res['Tg_size'] = len(Tg)
        res['Tt_size'] = len(Tt)
    return res


def W_of(basis, n):
    """Weight distribution of the span of basis (n-bit words)."""
    dim = rank_gf2(basis)[0]
    cur = {0}
    for b in basis:
        cur = {x ^ b for x in cur} | cur
    assert len(cur) == (1 << dim), (len(cur), dim)
    W = {}
    for w in cur:
        k = bin(w).count('1')
        W[k] = W.get(k, 0) + 1
    return {str(k): v for k, v in sorted(W.items())}, len(cur)


def field_for(N):
    """GF(2^M) with M = ord_N(2), if M <= 20, else None."""
    m = 1
    while pow(2, m, N) != 1:
        m += 1
        if m > 20:
            return None
    return build_gf(m)


def main():
    t0 = time.time()
    quick = '--quick' in sys.argv
    results = []

    pairs = [(3, 5), (3, 7), (5, 7), (3, 11), (7, 9), (5, 9),
             (3, 13), (5, 13), (3, 25), (5, 21), (3, 35), (7, 13),
             (3, 31)]
    if not quick:
        pairs += [(5, 31), (7, 31), (11, 13), (9, 11), (7, 11)]
    for (n1, n2) in pairs:
        fld = field_for(n1 * n2)
        if fld:
            facs1, _ = factor_xn1(n1, fld)
            facs2, _ = factor_xn1(n2, fld)
            divs1 = all_divisors(facs1)
            divs2 = all_divisors(facs2)
        else:
            divs1 = trial_divisors((1 << n1) | 1)
            divs2 = trial_divisors((1 << n2) | 1)
        print(f"pair ({n1},{n2}): {len(divs1)} x {len(divs2)} generators, "
              f"M={fld[3] if fld else 'none'}", flush=True)
        for g1 in divs1:
            for g2 in divs2:
                r = check_pair(n1, n2, g1, g2, field=fld,
                               label=f'({n1},{n2})')
                results.append(r)
                if not (r['A1_shift'] and r['A2_gcd_form'] and r['A3_dim']
                        and r['B1_shift'] and r['B2_gcd_dim']
                        and r.get('A4_zeroset', True)
                        and r.get('B3_zeroset', True)):
                    print('FAIL:', json.dumps(r), flush=True)
                    print('ABORT', flush=True)
                    return 1

    # ---------------- applications
    print('=== applications ===', flush=True)
    app = {}
    fld15 = field_for(15)
    fld21 = field_for(21)
    fld93 = field_for(93)

    # q=809: grid(E_5, E_3)
    r = check_pair(5, 3, 0b11, 0b11, field=fld15, label='app809')
    b1, _ = cyc_code_basis(0b11, 5)
    b2, _ = cyc_code_basis(0b11, 3)
    phi, _, _ = crt_map(5, 3)
    rmask, cmask = row_col_masks(5, 3, phi)
    gb = [lift_word(a, rmask) for a in b1] + [lift_word(b, cmask) for b in b2]
    W, sz = W_of(gb, 15)
    app['q809'] = {'W_grid': W, 'g': r['gA'], 'dim': r['dim_grid'],
                   'A1': r['A1_shift'], 'A2': r['A2_gcd_form'],
                   'A4': r.get('A4_zeroset')}

    # q=881: grid(E_3, E_7)
    r = check_pair(3, 7, 0b11, 0b11, field=fld21, label='app881')
    b1, _ = cyc_code_basis(0b11, 3)
    b2, _ = cyc_code_basis(0b11, 7)
    phi, _, _ = crt_map(3, 7)
    rmask, cmask = row_col_masks(3, 7, phi)
    gb = [lift_word(a, rmask) for a in b1] + [lift_word(b, cmask) for b in b2]
    W, sz = W_of(gb, 21)
    app['q881'] = {'W_grid': W, 'g': r['gA'], 'dim': r['dim_grid'],
                   'A1': r['A1_shift'], 'A2': r['A2_gcd_form'],
                   'A4': r.get('A4_zeroset')}

    # q=929: grid(E_3, C[31,10,10]) with C = (x+1)*m1*m3*m7*m15
    facs31, cosets31 = factor_xn1(31, fld93)

    def coset_of(e):
        for c in cosets31:
            if e in c:
                return c[0]
        raise AssertionError
    gC = 0b11
    for e in (1, 3, 7, 15):
        gC = pmul(gC, facs31[coset_of(e)])
    assert gC.bit_length() - 1 == 21
    r = check_pair(3, 31, 0b11, gC, field=fld93, label='app929')
    b1, _ = cyc_code_basis(0b11, 3)
    b2, _ = cyc_code_basis(gC, 31)
    phi, _, _ = crt_map(3, 31)
    rmask, cmask = row_col_masks(3, 31, phi)
    gb = [lift_word(a, rmask) for a in b1] + [lift_word(b, cmask) for b in b2]
    W, sz = W_of(gb, 93)
    app['q929'] = {'W_grid': W, 'g': r['gA'], 'dim': r['dim_grid'],
                   'gC': hex(gC), 'A1': r['A1_shift'], 'A2': r['A2_gcd_form'],
                   'A4': r.get('A4_zeroset')}

    # q=269: tensor(E_5, F_2^3) = (E_5)^3
    r = check_pair(5, 3, 0b11, 1, field=fld15, label='app269')
    b1, _ = cyc_code_basis(0b11, 5)
    b2, _ = cyc_code_basis(1, 3)
    phi, _, _ = crt_map(5, 3)
    rmask, cmask = row_col_masks(5, 3, phi)
    tb = [lift_word(a, rmask) & lift_word(b, cmask) for a in b1 for b in b2]
    W, sz = W_of(tb, 15)
    app['q269'] = {'W_tensor': W, 'g': r['gT'], 'dim': r['dim_tensor'],
                   'B1': r['B1_shift'], 'B2': r['B2_gcd_dim'],
                   'B3': r.get('B3_zeroset')}

    # compare with published W
    pub = {}
    p1 = os.path.join(INPUTS, 'newfam_809_881.json')
    p3 = os.path.join(INPUTS, 'newfam_929.json')
    for rec in json.load(open(p1)) + json.load(open(p3)):
        pub[rec['q']] = rec['W']
    matches = {}
    for qk, Wk in [(809, app['q809']['W_grid']),
                   (881, app['q881']['W_grid']),
                   (929, app['q929']['W_grid'])]:
        matches[str(qk)] = (Wk == pub[qk])
    # 269: published W from K3215 (threefold convolution of E_5's W)
    W269_pub = {'0': 1, '2': 30, '4': 315, '6': 1300, '8': 1575,
                '10': 750, '12': 125}
    matches['269'] = (app['q269']['W_tensor'] == W269_pub)

    # ---------------- summary
    n = len(results)
    fldres = [r for r in results if 'A4_zeroset' in r]
    summary = {
        'pairs_checked': n,
        'A1_grid_shift_invariant': f"{sum(1 for r in results if r['A1_shift'])}/{n}",
        'A2_grid_gcd_closed_form': f"{sum(1 for r in results if r['A2_gcd_form'])}/{n}",
        'A3_grid_dim_formula': f"{sum(1 for r in results if r['A3_dim'])}/{n}",
        'B1_tensor_shift_invariant': f"{sum(1 for r in results if r['B1_shift'])}/{n}",
        'B2_tensor_gcd_dim': f"{sum(1 for r in results if r['B2_gcd_dim'])}/{n}",
        'A4_grid_zeroset_pred': f"{sum(1 for r in fldres if r['A4_zeroset'])}/{len(fldres)}",
        'B3_tensor_zeroset_pred': f"{sum(1 for r in fldres if r['B3_zeroset'])}/{len(fldres)}",
        'applications': app,
        'W_matches_published': matches,
        'time_s': round(time.time() - t0, 1),
    }
    print(json.dumps(summary, indent=1))
    # condensed per-pair aggregation (published); --full also emits the
    # complete per-generator-pair table (deterministically regenerable)
    bypair = {}
    for r in results:
        key = (r['n1'], r['n2'])
        b = bypair.setdefault(key, {'n1': r['n1'], 'n2': r['n2'],
                                     'gen_pairs': 0, 'field_checks': 0,
                                     'all_ok': True})
        b['gen_pairs'] += 1
        ok = (r['A1_shift'] and r['A2_gcd_form'] and r['A3_dim']
              and r['B1_shift'] and r['B2_gcd_dim'])
        if 'A4_zeroset' in r:
            b['field_checks'] += 1
            ok = ok and r['A4_zeroset'] and r['B3_zeroset']
        b['all_ok'] = b['all_ok'] and ok
    for b in bypair.values():
        assert b['all_ok']
    out = {'summary': summary, 'pairs': sorted(bypair.values(),
                                               key=lambda x: (x['n1'], x['n2']))}
    with open(os.path.join(OUTPUTS, 'crt_lemmas_verify.json'), 'w') as f:
        json.dump(out, f, indent=1)
    if '--full' in sys.argv:
        with open(os.path.join(OUTPUTS, 'crt_lemmas_verify_full.json'), 'w') as f:
            json.dump({'summary': summary, 'results': results}, f, indent=1)
    allok = (all(r['A1_shift'] and r['A2_gcd_form'] and r['A3_dim']
                 and r['B1_shift'] and r['B2_gcd_dim']
                 and r.get('A4_zeroset', True) and r.get('B3_zeroset', True)
                 for r in results)
            and all(matches.values())
            and all(v for a in app.values() for k, v in a.items()
                    if isinstance(v, bool)))
    print('ALL:', 'PASS' if allok else 'FAIL')
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
