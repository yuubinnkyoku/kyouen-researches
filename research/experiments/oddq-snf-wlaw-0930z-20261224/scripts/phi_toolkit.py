"""Verify the phi-lemma toolkit (0930z) on explicit GF(q^2) charts.

Lemmas (proved from the chart formula det(g_a,g_b) = g2^{a+b}(zeta^a - zeta^b)/(g2-g2^q)):
  CHART-FORM: det(g_a,g_b) = g2^{a+b}(zeta^a-zeta^b)/(g2-g2^q)  [GF(q)-valued]
  DET-SHIFT:  det(g_{a+h},g_{b+h}) = -eta * det(g_a,g_b),  eta = g2^{q+1}
  DET-CROSS:  det(g_{a+h},g_b) = -det(g_a,g_{b+h})
  CHI-ETA:    eta = g2^{q+1} generates GF(q)*  => chi_q(eta) = -1
  PHI-PROD:   phi(a+h,b)*phi(a,b+h) = chi(-1)   (phi = chi(det))
Also: u_P constancy check from extraction data (expected: NOT constant for q>=7).

Outputs: outputs/phi_toolkit.json
"""
import json
import random

def build_K(q):
    # GF(q^2) = GF(q)[X]/(irreducible quadratic)
    def is_square(x):
        return x != 0 and pow(x, (q-1)//2, q) == 1
    irr = None
    for b in range(q):
        for c in range(q):
            disc = (b*b - 4*c) % q
            if disc == 0: continue
            if not is_square(disc):
                irr = (b, c); break
        if irr: break
    b, c = irr
    def mul(x, y):
        x0, x1 = x; y0, y1 = y
        w2_0 = (-c * x1 * y1) % q
        w2_1 = (-b * x1 * y1) % q
        return ((x0*y0 + w2_0) % q, (x0*y1 + x1*y0 + w2_1) % q)
    def frob(x):
        x0, x1 = x
        return ((x0 - b * x1) % q, (-x1) % q)
    def powe(x, n):
        r = (1, 0); base = x
        while n:
            if n & 1: r = mul(r, base)
            base = mul(base, base); n >>= 1
        return r
    return mul, frob, powe, (b, c)

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

results = {'toolkit': {}, 'u_P': {}}
ok_all = True
for q in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
    mul, frob, powe, irr = build_K(q)
    order = q*q - 1
    g2 = None
    for a in range(1, q):
        for bb in range(1, q):
            cand = (a, bb)
            if powe(cand, order) == (1, 0) and powe(cand, order // 2) != (1, 0):
                n = order; o = order; isgen = True; d = 2
                while d*d <= n:
                    while n % d == 0:
                        if powe(cand, o // d) == (1, 0): isgen = False; break
                        n //= d
                    if not isgen: break
                    d += 1
                if n > 1 and isgen:
                    if powe(cand, o // n) == (1, 0): isgen = False
                if isgen:
                    g2 = cand; break
        if g2: break
    assert g2, q
    h = (q+1)//2
    zeta = powe(g2, q-1)
    eta = powe(g2, q+1)
    g2q = frob(g2)

    def kdet(x, y):
        # (x^q y - x y^q)/(g2 - g2^q)   [GF(q)-valued chart determinant]
        xq = frob(x); yq = frob(y)
        num0 = (mul(xq, y)[0] - mul(x, yq)[0]) % q
        num1 = (mul(xq, y)[1] - mul(x, yq)[1]) % q
        den = ((g2[0]-g2q[0]) % q, (g2[1]-g2q[1]) % q)
        den_conj = frob(den)
        den_norm = mul(den, den_conj)[0] % q
        inv_den = ((den_conj[0] * pow(den_norm, q-2, q)) % q,
                   (den_conj[1] * pow(den_norm, q-2, q)) % q)
        return mul((num0, num1), inv_den)

    fails = {'chart_form': 0, 'gf_valued': 0, 'det_shift': 0, 'det_cross': 0, 'phi_prod': 0}
    chi_eta_ok = (eta[1] == 0 and chi(q, eta[0]) == -1)
    if not chi_eta_ok: ok_all = False
    random.seed(q)
    nsamp = 0
    for _ in range(200):
        a = random.randrange(q+1); b = random.randrange(q+1)
        if a % (q+1) == b % (q+1): continue
        nsamp += 1
        ga = powe(g2, a); gb = powe(g2, b)
        D_ab = kdet(ga, gb)
        # CHART-FORM
        za = powe(zeta, a); zb = powe(zeta, b)
        diff = ((za[0]-zb[0]) % q, (za[1]-zb[1]) % q)
        lhs = mul(powe(g2, a+b), diff)
        den = ((g2[0]-g2q[0]) % q, (g2[1]-g2q[1]) % q)
        den_conj = frob(den); den_norm = mul(den, den_conj)[0] % q
        inv_den = ((den_conj[0]*pow(den_norm, q-2, q)) % q, (den_conj[1]*pow(den_norm, q-2, q)) % q)
        rhs = mul(lhs, inv_den)
        if D_ab != rhs: fails['chart_form'] += 1
        if D_ab[1] != 0: fails['gf_valued'] += 1
        # DET-SHIFT
        Dahbh = kdet(powe(g2, a+h), powe(g2, b+h))
        neg_eta = ((-eta[0]) % q, 0)
        if Dahbh != mul(neg_eta, D_ab): fails['det_shift'] += 1
        # DET-CROSS
        Dahb = kdet(powe(g2, a+h), gb)
        Dab_h = kdet(ga, powe(g2, b+h))
        if Dahb != ((-Dab_h[0]) % q, (-Dab_h[1]) % q): fails['det_cross'] += 1
        # PHI-PROD
        if a % (q+1) == (b+h) % (q+1): continue
        phi1 = chi(q, Dahb[0]); phi2 = chi(q, Dab_h[0])
        if phi1 * phi2 != chi(q, q-1): fails['phi_prod'] += 1
    if any(fails.values()): ok_all = False
    results['toolkit'][str(q)] = {'samples': nsamp, 'chi_eta_ok': chi_eta_ok, **fails}
    print(f"q={q}: {fails} chi_eta_ok={chi_eta_ok}")

# u_P constancy (expected: NOT constant for q >= 7)
for fn in ['cprime_small.json', 'cprime_big.json', 'cprime_q37.json']:
    for D in json.load(open('outputs/' + fn)):
        u = {}
        for r in D['rows']:
            D1, D2 = r['tang_D']
            u[r['tau']] = D1 * D2
        vals = sorted(set(u.values()))
        results['u_P'][str(D['q'])] = vals
        print(f"q={D['q']}: distinct u_P values = {vals}")

results['all_pass'] = ok_all
json.dump(results, open('outputs/phi_toolkit.json', 'w'), indent=1)
print('ALL PASS' if ok_all else 'FAILURES')
