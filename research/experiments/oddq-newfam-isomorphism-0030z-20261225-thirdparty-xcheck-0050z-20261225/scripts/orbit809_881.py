#!/usr/bin/env python3
"""Thirdparty xcheck part 2: q=809 and q=881 (K3226 claims 1-2).

q=809: anchored orbit search for a 15-cycle in Aut(K_atom(809)),
anchored on the cyclic [15,6,6] class with defining set {C0,C1,C7}.
q=881: anchored orbit search for a 21-cycle, class cyclic [21,8]
with defining set {0,1,5} (= E_3 x E_7 grid, K3222 CRT product:
S = units(21) u {(0,0)}).
Pipeline sanity: q=593 with the known labeling (iso593_orbit.json).
"""
import json, time, sys
exec(open('orbit_anchor.py').read().split('# ============ sanity')[0])

GF_POLY[4] = 0b10011    # x^4 + x + 1  (primitive, ord_15(2)=4)
GF_POLY[6] = 0b1000011  # x^6 + x + 1  (primitive, ord_21(2)=6)

def class_words(n, reps):
    L = 1
    while pow(2, L, n) != 1: L += 1
    mul, gpow = make_gf(L)
    cs = cosets(n)
    used = [next(c for c in cs if c[0] == r) for r in reps]
    g = gen_from_cosets(used, n, L, mul, gpow)
    C = set(cyclic_words(g, n))
    return C, len(g) - 1, L

def katom_words(q):
    katom = json.load(open('/home/user/work/katom_newfam.json'))[q]
    dim, m, GK = katom['dim'], katom['m'], katom['G']
    K = set()
    for a in range(1 << dim):
        w = 0
        for i in range(dim):
            if (a >> i) & 1: w ^= GK[i]
        K.add(w)
    return K, m, katom['W']

def Wof(words):
    return dict(sorted(Counter(bin(w).count('1') for w in words).items()))

def run_case(q, n, reps, name):
    # build class with explicit n
    L = 1
    while pow(2, L, n) != 1: L += 1
    mul, gpow = make_gf(L)
    cs = cosets(n)
    used = [next(c for c in cs if c[0] == r) for r in reps]
    g = gen_from_cosets(used, n, L, mul, gpow)
    C = set(cyclic_words(g, n))
    K, m, Wpub = katom_words(q)
    WC, WK = Wof(C), Wof(K)
    print(f'--- {name}: n={n} L={L} class gen deg {len(g)-1} (dim {n-len(g)+1}) ---')
    print(f'class |C|={len(C)}  K_atom |K|={len(K)}')
    print('class W == K_atom W:', WC == WK, WC)
    if WC != WK:
        return None
    t0 = time.time()
    found = None
    for v0 in range(m):
        sols = anchored_search(K, C, n, v0=v0, max_solutions=1)
        if sols:
            ok = verify_full(K, C, sols[0], n)
            print(f'v0={v0}: orbit found, full word-by-word verify: {ok}')
            if ok:
                found = sols[0]
                break
        if time.time() - t0 > 120:
            print('time budget hit at v0=', v0); break
    print('time %.1fs' % (time.time() - t0))
    return found

def main():
    results = {}
    ok_all = True
    # pipeline sanity: 593 known labeling
    orbit593 = json.load(open('/home/user/work/iso593_orbit.json'))['orbit']
    K593, m593, _ = katom_words('593')
    C33, _, _ = None, None, None
    L = 1
    n = 33
    while pow(2, L, n) != 1: L += 1
    mul, gpow = make_gf(L)
    cs = cosets(n)
    used = [next(c for c in cs if c[0] == r) for r in [0, 1, 3]]
    g = gen_from_cosets(used, n, L, mul, gpow)
    C33 = set(cyclic_words(g, n))
    t0 = time.time()
    sols = anchored_search(K593, C33, n, v0=orbit593[0], max_solutions=1)
    ok = bool(sols) and verify_full(K593, C33, sols[0], n)
    print(f'sanity 593 (v0={orbit593[0]}): found={bool(sols)} verify={ok} time %.1fs' % (time.time() - t0))
    ok_all &= ok
    results['sanity593'] = {'ok': ok}

    # q=809 (claim 1): class cyclic [15,6,6] defining set {C0,C1,C7}
    orb = run_case('809', 15, [0, 1, 7], '809')
    ok = orb is not None
    ok_all &= ok
    results['809'] = {'ok': ok, 'orbit': orb}

    # q=881 (claim 2): class cyclic [21,8] defining set {0,1,5} (E_3 x E_7 grid)
    orb = run_case('881', 21, [0, 1, 5], '881')
    ok = orb is not None
    ok_all &= ok
    results['881'] = {'ok': ok, 'orbit': orb}

    json.dump(results, open('/home/user/work/orbit809_881.json', 'w'))
    print('RESULT:', 'ALL PASS' if ok_all else 'FAIL')
    sys.exit(0 if ok_all else 1)

main()
