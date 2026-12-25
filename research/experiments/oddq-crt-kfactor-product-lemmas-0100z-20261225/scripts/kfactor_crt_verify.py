#!/usr/bin/env python3
"""CRT K-FACTOR PRODUCT LEMMAS - consolidated finite verification.

Two companion lemmas for k >= 2 pairwise-coprime odd-length cyclic
factors (both PROVED in the K item; this script verifies every
computable consequence on exhaustive finite ground).  K3227 is the
k = 2 case; the all-(x+1) specialization is K3223.

LEMMA A_k (grid / outer-sum product).
  ns = (n_1, ..., n_k) odd, pairwise coprime, N = prod n_r.
  C_r = cyclic_{n_r}(g_r), g_r | x^{n_r}+1 monic.  Grid code
      G = { x(i_1..i_k) = XOR_r a_r(i_r) : a_r in C_r },
  CRT-relabelled (i_1..i_k) -> t (t = i_r mod n_r for all r).  Then
      G = cyclic_N( gcd(g_1 h_1, ..., g_k h_k, x^N+1) ),
          h_r = (x^N+1)/(x^{n_r}+1),
  in particular G is cyclic, with
      dim G = sum_r dim C_r - (k-1) + sum_r e_r - prod_r e_r,
          e_r = [ (x+1) | g_r ],
  and zero exponent set (alpha_N primitive N-th root, beta_r =
  alpha_N^{N/n_r}, s_r(t) = t * (N/n_r)^{-1} mod n_r, Z_r = zero set
  of g_r w.r.t. beta_r):
      Z(G) = { t : for all r, (N/n_r) | t  =>  s_r(t) in Z_r }.
  Counting form:  |Z(G)| = N - 1 - sum(n_r - 1) + sum(deg g_r - e_r)
                  + prod e_r.
  Proof: the coordinate-r lift of a in C_r is exactly a(x)*h_r(x)
  (exponents i + m*n_r, m < N/n_r, cover the CRT class t = i mod n_r
  once), so the relabelled grid = ideal (g_1 h_1) + ... + (g_k h_k)
  = (gcd(...)) in F_2[x]/(x^N+1); the zero set is read off the
  CRT coordinate pattern (t has >= 2 nonzero coords -> no constraint;
  exactly one nonzero coord r -> s_r(t) in Z_r; t = 0 -> all e_r = 1).

LEMMA B_k (tensor product).
  T = C_1 (x) ... (x) C_k = span{ a_1 (x) ... (x) a_k }, relabelled
  the same way.  Then T is cyclic with dim T = prod_r dim C_r and
      Z(T) = { t : exists r, s_r(t) in Z_r }.
  Proof: flatness of vector spaces gives dim T = prod dim_r; the
  diagonal shift preserves rank-1 tensors; the CRT character
  chi_t(i_1..i_k) = prod_r beta_r^{s_r(t) i_r} factors, so the
  Fourier transform of a rank-1 tensor factors and vanishes iff one
  factor's transform vanishes.

E-REDUCTION (K3223).  For all g_r = x + 1 (Z_r = {0}, e_r = 1):
      Z(G) = {0} u { t != 0 : #zero residues <= k-2 },
      dim G = sum_r (n_r - 1),
  exactly K3223's defining set S and dimension; and
      Z(T) = { t : exists r, n_r | t }.

Verified here (all FINITE, exhaustive over ALL generator k-tuples,
including the zero code g_r = x^{n_r}+1 and the full code g_r = 1):
  Ak1. shift-invariance of the relabelled grid (span membership),
  Ak2. grid generator closed form gcd(g_1 h_1, ..., g_k h_k, x^N+1)
       and dim grid = N - deg,
  Ak3. grid dim formula sum dim_r - (k-1) + sum e_r - prod e_r,
  Ak4. grid zero-set prediction (independent GF(2^M) route,
       M = ord_N(2) <= 20 tuples),
  Bk1. shift-invariance of the relabelled tensor,
  Bk2. dim T = prod dim_r and g_T = gcd(x^N+1, tensor basis words),
  Bk3. tensor zero-set prediction (GF(2^M) route),
  Ered. on the all-(x+1) combo of every field tuple: K3223 set S,
       tensor set, and dim sum(n_r-1) all match.

Tuples: k=2 regression (5,3),(3,7); k=3 (3,5,7),(3,5,11),(3,5,13),
(3,7,13),(5,7,9); k=4 (3,5,7,13),(3,5,7,11) - the last without a
GF(2^M) field (ord_1155(2) = 60 > 20, so Ak1-Ak3/Bk1-Bk2 only).

Usage: python3 kfactor_crt_verify.py
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUTPUTS = os.path.join(KIT, 'outputs')

# ---------------------------------------------------------------- GF(2)[x])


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


def crt_masks_k(ns):
    """masks[r][i] = bitset of { t in Z_N : t = i mod n_r }."""
    N = 1
    for n in ns:
        N *= n
    masks = [[0] * n for n in ns]
    for t in range(N):
        for r, n in enumerate(ns):
            masks[r][t % n] |= 1 << t
    return masks


_FACT_CACHE = {}


def factor_xn1(n, field):
    """Irreducible factors of x^n+1 keyed by cyclotomic coset reps
    (mod n).  Uses GF(2^M) with primitive alpha; beta = alpha^((2^M-1)/n)
    is a primitive n-th root (requires n | 2^M-1)."""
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
        gamma = pw(beta, c[0])
        # minimal polynomial of gamma over F_2
        conj = gamma
        roots = []
        seenr = set()
        while conj not in seenr:
            seenr.add(conj)
            roots.append(conj)
            conj = mul(conj, conj)
        coeffs = [0] * (len(roots) + 1)
        coeffs[0] = 1
        plen = 1
        for rt in roots:
            new = [0] * (len(roots) + 1)
            for kk in range(plen):
                new[kk + 1] ^= coeffs[kk]          # * x
                new[kk] ^= mul(coeffs[kk], rt)     # * rt
            coeffs = new
            plen += 1
        out = 0
        for kk, cc in enumerate(coeffs[:plen]):
            assert cc in (0, 1), 'minpoly coeff not in F_2'
            if cc:
                out |= 1 << kk
        facs[c[0]] = out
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


def field_for(N):
    """GF(2^M) with M = ord_N(2), if M <= 20, else None."""
    m = 1
    while pow(2, m, N) != 1:
        m += 1
        if m > 20:
            return None
    return build_gf(m)


# --------------------------------------------------------------- main check
def check_combo(ns, gs, field=None, label=''):
    k = len(ns)
    assert k >= 2
    N = 1
    for n in ns:
        assert n % 2 == 1
        N *= n
    FN = (1 << N) | 1
    Bs, dims, es, hrs = [], [], [], []
    for n, g in zip(ns, gs):
        f = (1 << n) | 1
        assert pmod(f, g) == 0
        B, d = cyc_code_basis(g, n)
        Bs.append(B)
        dims.append(d)
        es.append(1 if peval_at_1(g) == 0 else 0)
        hrs.append(pdivmod(FN, f)[0])
        assert pmul(hrs[-1], f) == FN
    masks = crt_masks_k(ns)

    def lift(a, r):
        w = 0
        i = 0
        while a:
            if a & 1:
                w |= masks[r][i]
            a >>= 1
            i += 1
        return w

    lifted = [[lift(b, r) for b in Bs[r]] for r in range(k)]

    # ---- grid
    gbasis = [w for L in lifted for w in L]
    grank, grows = rank_gf2(gbasis)
    eprod = 1
    for e in es:
        eprod *= e
    dim_formula = sum(dims) - (k - 1) + sum(es) - eprod
    okA1 = all(in_span(shift_word(w, N), grows) for w in gbasis)
    gA = FN
    for g, h in zip(gs, hrs):
        gA = pgcd(gA, pmul(g, h))
    degA = gA.bit_length() - 1
    okA2a = all(pmod(w, gA) == 0 for w in gbasis)
    okA2b = (N - degA == grank)
    okA3 = (grank == dim_formula)

    # ---- tensor (all rank-1 products of basis words)
    tbasis = []

    def build(idx, acc):
        if idx == k:
            tbasis.append(acc)
            return
        for w in lifted[idx]:
            build(idx + 1, acc & w)

    proddims = 1
    for d in dims:
        proddims *= d
    if proddims > 0:
        build(0, (1 << N) - 1)
    else:
        tbasis = []          # some factor is the zero code; T = {0}
    trank, trows = rank_gf2(tbasis)
    okB1 = all(in_span(shift_word(w, N), trows) for w in tbasis)
    gT = FN
    for w in tbasis:
        gT = pgcd(gT, w)
        if gT == 1:
            break
    degT = gT.bit_length() - 1
    okB2a = all(pmod(w, gT) == 0 for w in tbasis)
    okB2b = (N - degT == trank == proddims)

    res = {
        'label': label, 'ns': list(ns),
        'gs': [hex(g) for g in gs],
        'Ak1_shift': okA1,
        'Ak2_gcd_form': bool(okA2a and okA2b),
        'Ak3_dim': okA3,
        'Bk1_shift': okB1,
        'Bk2_gcd_dim': bool(okB2a and okB2b),
        'dim_grid': grank, 'dim_formula': dim_formula,
        'dim_tensor': trank,
        'gA': hex(gA), 'gT': hex(gT),
    }

    # ---- field-based zero-set prediction (Ak4 / Bk3)
    if field is not None:
        mul, pw, alog, M, q = field
        alpha_N = pw(2, q // N)
        assert pw(alpha_N, N) == 1
        for p in factor_int(N):
            assert pw(alpha_N, N // p) != 1, 'alpha_N not primitive'
        Zrs = []
        for n, g in zip(ns, gs):
            beta = pw(alpha_N, N // n)
            pws = [pw(beta, s) for s in range(n)]
            Zr = set(s for s in range(n)
                     if poly_eval_gf2(g, pws[s], mul) == 0)
            assert len(Zr) == g.bit_length() - 1
            Zrs.append(Zr)
        invs = [inv_mod((N // n) % n, n) for n in ns]
        Tg = set()
        Tt = set()
        for t in range(N):
            ing = True
            int_ = False
            for r, n in enumerate(ns):
                s = (t * invs[r]) % n
                if t % (N // n) == 0 and s not in Zrs[r]:
                    ing = False
                if s in Zrs[r]:
                    int_ = True
            if ing:
                Tg.add(t)
            if int_:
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
        res['Ak4_zeroset'] = (gpredA == gA)
        res['Bk3_zeroset'] = (gpredT == gT)
        res['Tg_size'] = len(Tg)
        res['Tt_size'] = len(Tt)

        # ---- E-reduction to K3223 (all factors x+1)
        if all(g == 3 for g in gs):
            S_k3223 = {0}
            for t in range(1, N):
                zr = sum(1 for n in ns if t % n == 0)
                if zr <= k - 2:
                    S_k3223.add(t)
            res['Ered_grid_S_match'] = (Tg == S_k3223)
            Tt_k3223 = set(t for t in range(N)
                           if any(t % n == 0 for n in ns))
            res['Ered_tensor_match'] = (Tt == Tt_k3223)
            res['Ered_dim_match'] = (grank == sum(n - 1 for n in ns))
    return res


def main():
    t0 = time.time()
    results = []

    tuples = [(5, 3), (3, 7),
              (3, 5, 7), (3, 5, 11), (3, 5, 13), (3, 7, 13), (5, 7, 9),
              (3, 5, 7, 13), (3, 5, 7, 11)]
    for ns in tuples:
        N = 1
        for n in ns:
            N *= n
        fld = field_for(N)
        divs = []
        for n in ns:
            if fld:
                facs, _ = factor_xn1(n, fld)
                divs.append(all_divisors(facs))
            else:
                divs.append(trial_divisors((1 << n) | 1))
        ncombos = 1
        for d in divs:
            ncombos *= len(d)
        print(f"tuple {list(ns)}: {ncombos} generator combos, "
              f"M={fld[3] if fld else 'none'}", flush=True)

        def rec(idx, acc):
            if idx == len(ns):
                r = check_combo(ns, acc, field=fld, label=str(list(ns)))
                results.append(r)
                ok = (r['Ak1_shift'] and r['Ak2_gcd_form'] and r['Ak3_dim']
                      and r['Bk1_shift'] and r['Bk2_gcd_dim']
                      and r.get('Ak4_zeroset', True)
                      and r.get('Bk3_zeroset', True)
                      and r.get('Ered_grid_S_match', True)
                      and r.get('Ered_tensor_match', True)
                      and r.get('Ered_dim_match', True))
                if not ok:
                    print('FAIL:', json.dumps(r), flush=True)
                    print('ABORT', flush=True)
                    sys.exit(1)
                return
            for g in divs[idx]:
                rec(idx + 1, acc + [g])

        rec(0, [])

    # ---------------- summary
    n = len(results)
    fldres = [r for r in results if 'Ak4_zeroset' in r]
    ered = [r for r in results if 'Ered_grid_S_match' in r]
    summary = {
        'combos_checked': n,
        'Ak1_grid_shift': f"{sum(1 for r in results if r['Ak1_shift'])}/{n}",
        'Ak2_grid_gcd_form': f"{sum(1 for r in results if r['Ak2_gcd_form'])}/{n}",
        'Ak3_grid_dim_formula': f"{sum(1 for r in results if r['Ak3_dim'])}/{n}",
        'Bk1_tensor_shift': f"{sum(1 for r in results if r['Bk1_shift'])}/{n}",
        'Bk2_tensor_gcd_dim': f"{sum(1 for r in results if r['Bk2_gcd_dim'])}/{n}",
        'Ak4_grid_zeroset': f"{sum(1 for r in fldres if r['Ak4_zeroset'])}/{len(fldres)}",
        'Bk3_tensor_zeroset': f"{sum(1 for r in fldres if r['Bk3_zeroset'])}/{len(fldres)}",
        'Ered_k3223_S': f"{sum(1 for r in ered if r['Ered_grid_S_match'])}/{len(ered)}",
        'Ered_k3223_tensor': f"{sum(1 for r in ered if r['Ered_tensor_match'])}/{len(ered)}",
        'Ered_k3223_dim': f"{sum(1 for r in ered if r['Ered_dim_match'])}/{len(ered)}",
        'time_s': round(time.time() - t0, 1),
    }
    print(json.dumps(summary, indent=1))
    bytuple = {}
    for r in results:
        key = str(r['ns'])
        b = bytuple.setdefault(key, {'ns': r['ns'], 'combos': 0,
                                     'field_checks': 0, 'all_ok': True})
        b['combos'] += 1
        ok = (r['Ak1_shift'] and r['Ak2_gcd_form'] and r['Ak3_dim']
              and r['Bk1_shift'] and r['Bk2_gcd_dim']
              and r.get('Ak4_zeroset', True) and r.get('Bk3_zeroset', True)
              and r.get('Ered_grid_S_match', True)
              and r.get('Ered_tensor_match', True)
              and r.get('Ered_dim_match', True))
        if 'Ak4_zeroset' in r:
            b['field_checks'] += 1
        b['all_ok'] = b['all_ok'] and ok
    for b in bytuple.values():
        assert b['all_ok'], b
    out = {'summary': summary,
           'tuples': list(bytuple.values())}
    with open(os.path.join(OUTPUTS, 'kfactor_crt_verify.json'), 'w') as f:
        json.dump(out, f, indent=1)
    frac_ok = all(summary[key].split('/')[0] == summary[key].split('/')[1]
                  for key in ['Ak1_grid_shift', 'Ak2_grid_gcd_form',
                              'Ak3_grid_dim_formula', 'Bk1_tensor_shift',
                              'Bk2_tensor_gcd_dim', 'Ak4_grid_zeroset',
                              'Bk3_tensor_zeroset', 'Ered_k3223_S',
                              'Ered_k3223_tensor', 'Ered_k3223_dim'])
    print('ALL:', 'PASS' if frac_ok else 'FAIL')
    return 0 if frac_ok else 1


if __name__ == '__main__':
    sys.exit(main())
