#!/usr/bin/env python3
"""CRT K-FACTOR ANY-PARITY PRODUCT LEMMAS - consolidated finite verification.

Completes the (factor count) x (parity) matrix of the CRT product
framework:
  K3227: k=2, general cyclic factors, ODD only (full formulas),
  K3225: k=2, E-factors, ANY parity (generators, E_2 collapse),
  K3229: k>=2, general cyclic factors, ODD only (full formulas),
  THIS (K3230): k>=2, general cyclic factors, ANY parity.

LEMMA A' (grid product, any parity) - PROVED.
  ns = (n_1..n_k) pairwise coprime (any parity), N = prod n_r.
  C_r = cyclic_{n_r}(g_r), g_r | x^{n_r}+1 monic.  Grid code
      G = { x(i_1..i_k) = XOR_r a_r(i_r) : a_r in C_r },
  CRT-relabelled.  Then G = cyclic_N( gcd(g_1 h_1, ..., g_k h_k,
  x^N+1) ),  h_r = (x^N+1)/(x^{n_r}+1) - in particular G is cyclic,
  and dim G = N - deg gcd.  Proof: over GF(2),
  (y+1) * sum_{m<q} y^m = y^q + 1 for EVERY q (no oddness needed),
  so lift_r(a)(x) = a(x) h_r(x) exactly; the relabelled grid is the
  image of the ideal (g_1 h_1) + ... + (g_k h_k) = (gcd) in
  F_2[x]/(x^N+1); the image of (d), d | x^N+1, has F_2-dimension
  N - deg d for ANY parity (repeated roots allowed).

LEMMA B' (tensor product, any parity) - PROVED.
  T = C_1 (x) ... (x) C_k is cyclic with dim T = prod_r dim C_r
  (flatness; no parity input).

BOUNDARY (vs K3229) - the ODD-only dim formula
      dim G = sum dim_r - (k-1) + sum e_r - prod e_r
  is NOT valid for mixed parity.  Explicit counterexample (verified
  here by direct rank computation):
      grid( cyclic_3(x^2+x+1), cyclic_4((x+1)^2) ):
      formula predicts 1+2-1+0+1-0 = 3, actual dim = 2.
  (The zero-set counting behind the formula needs x^N+1 squarefree,
  i.e. N odd; with even factors the root multiplicities make the
  count wrong.  The formula may still hold accidentally, e.g.
  grid(E_3, full_4) has dim 6 = formula value.)

E_2 COLLAPSE COROLLARY (subsumes K3225's E_2 x E_n) - PROVED.
  If one factor is E_2 = cyclic_2(x+1) and the rest have product
  N_r = N/2, then the E_2 coordinate is constant on slices, so
      grid(E_2, rest) = D( grid(rest) + span{1} ),
  D(u)(t) = u(t mod N_r) the doubling map, D(u)(x) = u(x)(x^{N_r}+1).
  Since grid(rest) = cyclic_{N_r}(g_rest) (gcd closed form, or the
  factor itself for k=1) and grid(rest)+span{1} =
  cyclic_{N_r}( gcd(g_rest, (x^{N_r}+1)/(x+1)) ),
      grid(E_2, rest) = cyclic_{2N_r}( (x^{N_r}+1) *
                                      gcd(g_rest, (x^{N_r}+1)/(x+1)) ).
  For a single odd factor E_n this is K3225's generator x^n+1
  (n odd: E_n + span{1} = full), for even n it is (x^n+1)(x+1)
  (1_n in E_n).  Similarly for the zero factor cyclic_2(x^2+1):
      grid(zero_2, rest) = cyclic_{2N_r}( g_rest * (x^{N_r}+1) ).

Verified here (all FINITE, exhaustive over ALL generator k-tuples of
the listed mixed-parity tuples, zero and full codes included):
  Ap1. shift-invariance of the relabelled grid (span membership),
  Ap2. generator closed form gcd(g_r h_r, x^N+1) + dim = N - deg,
  Ap3. K3229 dim-formula match/mismatch recorded (boundary data;
       the exhibited counterexample asserted to mismatch),
  Bp1. shift-invariance of the relabelled tensor,
  Bp2. dim T = prod dim_r and g_T = gcd(x^N+1, tensor words),
  E2c. E_2-collapse closed form vs direct gA (all E_2 combos),
  Z2c. zero-2-collapse closed form vs direct gA (all zero-2 combos).

Tuples (pairwise coprime, >=1 even factor): (3,2),(5,2),(7,2),(9,2),
(5,4),(3,4),(3,2,5),(3,2,7),(5,4,3),(3,2,5,7).

Usage: python3 kfactor_anyparity_verify.py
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
    return bin(g).count('1') % 2


def cyc_code_basis(g, n):
    f = (1 << n) | 1
    assert pmod(f, g) == 0
    dim = n - (g.bit_length() - 1)
    out = []
    for i in range(dim):
        out.append(pmod(pmul(g, 1 << i), f))
    return out, dim


def rank_gf2(vecs):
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
    return (w >> 1) | ((w & 1) << (n - 1))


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


# ------------------------------------------------------------------ setup
def crt_masks_k(ns):
    N = 1
    for n in ns:
        N *= n
    masks = [[0] * n for n in ns]
    for t in range(N):
        for r, n in enumerate(ns):
            masks[r][t % n] |= 1 << t
    return masks


def grid_generator(ns, gs):
    """gcd closed form for the relabelled grid code (any parity, k>=1)."""
    N = 1
    for n in ns:
        N *= n
    FN = (1 << N) | 1
    g = FN
    for n, gg in zip(ns, gs):
        f = (1 << n) | 1
        h = pdivmod(FN, f)[0]
        assert pmul(h, f) == FN
        g = pgcd(g, pmul(gg, h))
    return g


# --------------------------------------------------------------- main check
def check_combo(ns, gs, label=''):
    k = len(ns)
    assert k >= 2
    N = 1
    for n in ns:
        N *= n
    FN = (1 << N) | 1
    Bs, dims, es = [], [], []
    for n, g in zip(ns, gs):
        f = (1 << n) | 1
        assert pmod(f, g) == 0
        B, d = cyc_code_basis(g, n)
        Bs.append(B)
        dims.append(d)
        es.append(1 if peval_at_1(g) == 0 else 0)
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
    okA1 = all(in_span(shift_word(w, N), grows) for w in gbasis)
    gA = grid_generator(ns, gs)
    degA = gA.bit_length() - 1
    okA2a = all(pmod(w, gA) == 0 for w in gbasis)
    okA2b = (N - degA == grank)
    eprod = 1
    for e in es:
        eprod *= e
    dim_formula = sum(dims) - (k - 1) + sum(es) - eprod
    dim_match = (grank == dim_formula)

    # ---- tensor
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
        'Ap1_shift': okA1,
        'Ap2_gcd_form': bool(okA2a and okA2b),
        'Bp1_shift': okB1,
        'Bp2_gcd_dim': bool(okB2a and okB2b),
        'dim_grid': grank, 'dim_formula_k3229': dim_formula,
        'dim_formula_match': dim_match,
        'dim_tensor': trank,
        'gA': hex(gA), 'gT': hex(gT),
    }

    # ---- collapse closed forms for a length-2 factor
    idx2 = [r for r, n in enumerate(ns) if n == 2]
    if idx2:
        r2 = idx2[0]
        rest_ns = [n for r, n in enumerate(ns) if r != r2]
        rest_gs = [g for r, g in enumerate(gs) if r != r2]
        Nr = 1
        for n in rest_ns:
            Nr *= n
        assert 2 * Nr == N
        g_rest = grid_generator(rest_ns, rest_gs)
        if gs[r2] == 3:  # E_2 = cyclic_2(x+1)
            gslice = pgcd(g_rest, pdivmod((1 << Nr) | 1, 3)[0])
            gpred = pmul(gslice, (1 << Nr) | 1)
            res['E2_collapse_match'] = (gpred == gA)
        elif gs[r2] == 5:  # zero code cyclic_2(x^2+1)
            gpred = pmul(g_rest, (1 << Nr) | 1)
            res['Z2_collapse_match'] = (gpred == gA)
    return res


def main():
    t0 = time.time()
    results = []

    tuples = [(3, 2), (5, 2), (7, 2), (9, 2), (5, 4), (3, 4),
              (3, 2, 5), (3, 2, 7), (5, 4, 3), (3, 2, 5, 7)]
    for ns in tuples:
        N = 1
        for n in ns:
            N *= n
        divs = [trial_divisors((1 << n) | 1) for n in ns]
        ncombos = 1
        for d in divs:
            ncombos *= len(d)
        print(f"tuple {list(ns)}: {ncombos} generator combos, N={N}",
              flush=True)

        def rec(idx, acc):
            if idx == len(ns):
                r = check_combo(ns, acc, label=str(list(ns)))
                results.append(r)
                ok = (r['Ap1_shift'] and r['Ap2_gcd_form']
                      and r['Bp1_shift'] and r['Bp2_gcd_dim']
                      and r.get('E2_collapse_match', True)
                      and r.get('Z2_collapse_match', True))
                if not ok:
                    print('FAIL:', json.dumps(r), flush=True)
                    print('ABORT', flush=True)
                    sys.exit(1)
                return
            for g in divs[idx]:
                rec(idx + 1, acc + [g])

        rec(0, [])

    # ---------------- exhibited boundary counterexample (asserted)
    ce = check_combo((3, 4), [0b111, 0b101],
                     label='boundary-counterexample')
    assert ce['dim_formula_match'] is False, ce
    assert ce['dim_grid'] == 2 and ce['dim_formula_k3229'] == 3, ce
    assert ce['Ap2_gcd_form'] and ce['Bp2_gcd_dim'], ce

    # ---------------- summary
    n = len(results)
    mism = [r for r in results if not r['dim_formula_match']]
    e2c = [r for r in results if 'E2_collapse_match' in r]
    z2c = [r for r in results if 'Z2_collapse_match' in r]
    summary = {
        'combos_checked': n,
        'Ap1_grid_shift': f"{sum(1 for r in results if r['Ap1_shift'])}/{n}",
        'Ap2_grid_gcd_form': f"{sum(1 for r in results if r['Ap2_gcd_form'])}/{n}",
        'Bp1_tensor_shift': f"{sum(1 for r in results if r['Bp1_shift'])}/{n}",
        'Bp2_tensor_gcd_dim': f"{sum(1 for r in results if r['Bp2_gcd_dim'])}/{n}",
        'dim_formula_k3229_matches': f"{n - len(mism)}/{n}",
        'dim_formula_k3229_mismatches': len(mism),
        'E2_collapse': f"{sum(1 for r in e2c if r['E2_collapse_match'])}/{len(e2c)}",
        'Z2_collapse': f"{sum(1 for r in z2c if r['Z2_collapse_match'])}/{len(z2c)}",
        'boundary_counterexample': {
            'ns': [3, 4],
            'gs': ['0x7', '0x5'],
            'dim_actual': ce['dim_grid'],
            'dim_formula_k3229': ce['dim_formula_k3229'],
            'gA': ce['gA'],
        },
        'time_s': round(time.time() - t0, 1),
    }
    print(json.dumps(summary, indent=1))
    bytuple = {}
    for r in results:
        key = str(r['ns'])
        b = bytuple.setdefault(key, {'ns': r['ns'], 'combos': 0,
                                     'dim_mismatch': 0, 'all_ok': True})
        b['combos'] += 1
        if not r['dim_formula_match']:
            b['dim_mismatch'] += 1
        ok = (r['Ap1_shift'] and r['Ap2_gcd_form']
              and r['Bp1_shift'] and r['Bp2_gcd_dim']
              and r.get('E2_collapse_match', True)
              and r.get('Z2_collapse_match', True))
        b['all_ok'] = b['all_ok'] and ok
    for b in bytuple.values():
        assert b['all_ok'], b
    out = {'summary': summary,
           'tuples': list(bytuple.values())}
    with open(os.path.join(OUTPUTS, 'kfactor_anyparity_verify.json'), 'w') as f:
        json.dump(out, f, indent=1)
    frac_ok = all(summary[key].split('/')[0] == summary[key].split('/')[1]
                  for key in ['Ap1_grid_shift', 'Ap2_grid_gcd_form',
                              'Bp1_tensor_shift', 'Bp2_tensor_gcd_dim',
                              'E2_collapse', 'Z2_collapse'])
    print('ALL:', 'PASS' if frac_ok else 'FAIL')
    return 0 if frac_ok else 1


if __name__ == '__main__':
    sys.exit(main())
