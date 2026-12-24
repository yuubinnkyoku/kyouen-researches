"""Validation of the q83_light field-only path against the full pipeline.

Runs the same field-only computation as q83_light.py at small primes
(q = 5, 11, 13, 19) and compares d, h and every pair entry (P, i2, tP,
epsP) against the full-extraction JSONs written by divisor_orbits.py
(which use the 0400z core pipeline: geometry + structure + cprime_data
formulas). This is the equivalence certificate for computing tP/d
without the geometry.

Usage (from kit root): python3 scripts/verify_q83_light.py
Writes outputs/verify_q83_light.json.
"""
import sys
import json
import time

sys.path.insert(0, 'scripts')
sys.path.insert(0, '.')

from gf4_lite3 import GF4Lite3


def chi(q, x):
    x %= q
    return 0 if x == 0 else (1 if pow(x, (q - 1) // 2, q) == 1 else -1)


def light_data(q):
    F = GF4Lite3(q)
    ncls = q + 1
    h = ncls // 2
    inv2 = (q + 1) // 2
    gen = F.gen
    g2 = F._pow(gen, q * q + 1)
    Klog = {}
    x = 1
    for i in range(q * q - 1):
        Klog[x] = i
        x = F.mul(x, g2)
    assert x == 1

    def fsub(a, b):
        return sum((((a // q ** i) - (b // q ** i)) % q) * q ** i
                   for i in range(4))

    def fadd(a, b):
        return sum((((a // q ** i) + (b // q ** i)) % q) * q ** i
                   for i in range(4))

    tau = None
    for y in range(1, F.n):
        if F.frob2[y] != y:
            tau = fsub(F.frob2[y], y)
            break
    tau_K = F._pow(g2, (q + 1) // 2)
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
    d = Klog[beta] % ncls
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    chi2 = chi(q, 2)
    tP = {}
    epsP = {}
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)
    return {'q': q, 'd': d, 'h': h, 'ncls': ncls,
            'pairs': [{'P': i, 'i2': (d - i) % ncls, 'tP': tP[i],
                       'epsP': epsP[i]} for i in pair_reps]}


def main():
    out = {}
    all_ok = True
    for q in [5, 11, 13, 19]:
        t0 = time.time()
        light = light_data(q)
        with open(f'outputs/cprime_data_q{q}.json') as f:
            full = json.load(f)
        ok = (light['d'] == full['d'] and light['h'] == full['h']
              and light['pairs'] == full['pairs'])
        all_ok = all_ok and ok
        out[str(q)] = {'match': ok, 'd': light['d'],
                       'npairs': len(light['pairs']),
                       'time': round(time.time() - t0, 1)}
        print(f'q={q}: d={light["d"]} light-vs-full '
              f'{"MATCH" if ok else "MISMATCH"}', flush=True)
    out['ALL_PASS'] = all_ok
    with open('outputs/verify_q83_light.json', 'w') as f:
        json.dump(out, f, indent=1)
    print('ALL PASS' if all_ok else 'FAILURES', flush=True)


if __name__ == '__main__':
    main()
