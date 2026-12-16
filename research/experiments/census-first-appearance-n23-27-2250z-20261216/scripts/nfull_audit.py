#!/usr/bin/env python3
"""n_full audit: min-over-primitive-classes full bbox for every published minq value.

Background
----------
K2543/K2544 published, for each center denominator q0 (1..64, 62 values with a
minq), an n_full column computed from ONE witness class (the class reported in
the `center`/`points` fields of xr-minq-ext-1e8.json).  The 2250z census
extension (n=23..27) showed first(26)=26 while the published n_full(26)=28,
because the minimal M=123250 has another primitive class (u=(1,23), 5 reps,
full bbox 24x26) strictly tighter than the witness class (u=(7,13), 6 reps,
bbox 27x28).

This script recomputes, for every q0 in the published table, the invariant

    nfull_star(q0) := min over primitive classes u mod q0 (gcd(u1,u2,q0)=1)
                      with >=5 representations z of M=minM(q0)
                      of the full-class bbox side  max(w,h)

where the class points are P=(z+w0)/q0, w0=(-u) mod q0 componentwise
(K2543 RC parametrisation; center w0/q0, radius^2 M/q0^2).

Method: representations of M are generated from its Gaussian factorisation
(M has only 2^s (s in {0,1}) and primes =1 mod 4 as factors, by INERT/TWO),
z = unit * (1+i)^s * prod pi_i^{k_i} * pibar_i^{e_i-k_i}.  This enumerates
every z with |z|^2 = M exactly once per (unit, k-vector) and is exhaustive.

Outputs (stdout JSON):
  results: per q0: minM, published n_full, witness-class bbox check,
           nfull_star, argmin classes (all classes achieving the min),
           per-class table (class, size, bbox w x h), mismatch flag
  summary: counts of matches/mismatches, list of mismatches
  allPass: witness bbox == published n_full for all 62 AND per-class
           size>=5 set == published 'classes' set (when present)
"""
import json
import sys
from math import isqrt

REF = sys.argv[1] if len(sys.argv) > 1 else 'output/xr-minq-ext-1e8-ref.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'output/nfull-audit.json'


def factorize(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def cornacchia(p):
    """Find (a,b) with a^2+b^2=p, p prime =1 mod 4. Brute force is fine (p<=~45M)."""
    for a in range(1, isqrt(p) + 1):
        b2 = p - a * a
        b = isqrt(b2)
        if b * b == b2:
            return (a, b)
    raise AssertionError(f'no rep for {p}')


def all_reps(M):
    """All integer pairs (x,y) with x^2+y^2=M via Gaussian factorisation."""
    f = factorize(M)
    s = f.pop(2, 0)
    assert all(p % 4 == 1 for p in f), f'non-1mod4 prime factor in {M}'
    # Gaussian prime powers per rational prime
    gens = []  # list of lists of complex factors (powers of pi and pibar)
    for p, e in sorted(f.items()):
        a, b = cornacchia(p)
        pi = complex(a, b)
        pib = complex(a, -b)
        gens.append([pi, pib])  # choose k_i factors of pi, e-k_i of pibar
    reps = set()

    def rec(i, z):
        if i == len(gens):
            for u in (1, 1j, -1, -1j):
                w = u * z
                x, y = int(round(w.real)), int(round(w.imag))
                assert x * x + y * y == M
                reps.add((x, y))
            return
        p, e = sorted(f.items())[i]
        pi, pib = gens[i]
        zk = complex(1)
        for k in range(e + 1):
            # z * pi^k * pibar^(e-k)
            rec(i + 1, z * (pi ** k) * (pib ** (e - k)))
    if gens:
        # simpler: iterate over exponent tuples directly
        import itertools as it
        exps = [range(sorted(f.items())[i][1] + 1) for i in range(len(gens))]
        for tup in it.product(*exps):
            z = complex(1)
            for i, k in enumerate(tup):
                p, e = sorted(f.items())[i]
                pi, pib = gens[i]
                z *= pi ** k * pib ** (e - k)
            z *= complex(1, 1) ** s
            for u in (1, 1j, -1, -1j):
                w = u * z
                x, y = int(round(w.real)), int(round(w.imag))
                assert x * x + y * y == M
                reps.add((x, y))
    else:
        z = complex(1, 1) ** s
        for u in (1, 1j, -1, -1j):
            w = u * z
            x, y = int(round(w.real)), int(round(w.imag))
            assert x * x + y * y == M
            reps.add((x, y))
    return sorted(reps)


def gcd3(a, b, c):
    from math import gcd
    return gcd(gcd(a, b), c)


def audit_q0(q0, entry):
    M = entry['minM']
    reps = all_reps(M)
    # group by class u = z mod q0
    by_class = {}
    for (x, y) in reps:
        u = (x % q0, y % q0)
        by_class.setdefault(u, []).append((x, y))
    per_class = []
    for u, zs in sorted(by_class.items()):
        if gcd3(u[0], u[1], q0) != 1:
            continue
        if len(zs) < 5:
            continue
        w0 = ((-u[0]) % q0, (-u[1]) % q0)
        pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in zs]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        w = max(xs) - min(xs) + 1
        h = max(ys) - min(ys) + 1
        per_class.append({
            'class': list(u), 'size': len(zs), 'bbox': [w, h],
            'nfull': max(w, h),
            'points': [list(p) for p in pts],
        })
    nfull_star = min(c['nfull'] for c in per_class)
    argmin = [c['class'] for c in per_class if c['nfull'] == nfull_star]
    # witness check: published center w0 -> class u=(-w0) mod q0
    cw = entry.get('center')
    pub_nfull = entry['n_full']
    wit_ok = None
    if cw:
        u_wit = ((-cw[0]) % q0, (-cw[1]) % q0)
        wit = [c for c in per_class if tuple(c['class']) == u_wit]
        wit_ok = bool(wit) and wit[0]['nfull'] == pub_nfull
    # classes-set check against published 'classes' (primitive >=5 classes)
    pub_classes = entry.get('classes')
    cls_ok = None
    if pub_classes is not None:
        mine = sorted(tuple(c['class']) for c in per_class)
        cls_ok = mine == sorted(tuple(c) for c in pub_classes)
    return {
        'q0': q0, 'minM': M, 'pub_nfull': pub_nfull,
        'nfull_star': nfull_star, 'argmin_classes': argmin,
        'witness_bbox_ok': wit_ok, 'classes_set_ok': cls_ok,
        'mismatch': nfull_star != pub_nfull,
        'witness_m': entry.get('m'),
        'per_class': per_class,
    }


def main():
    d = json.load(open(REF))
    results = d['results']
    out = []
    for q0s in sorted(results, key=int):
        out.append(audit_q0(int(q0s), results[q0s]))
    mism = [r['q0'] for r in out if r['mismatch']]
    wit_bad = [r['q0'] for r in out if r['witness_bbox_ok'] is False]
    cls_bad = [r['q0'] for r in out if r['classes_set_ok'] is False]
    summary = {
        'n_q0': len(out),
        'n_mismatch': len(mism),
        'mismatches': mism,
        'witness_bbox_violations': wit_bad,
        'classes_set_violations': cls_bad,
        'note': 'nfull_star = min over primitive classes (>=5 reps) of '
                'full-class bbox; pub_nfull = published witness-class bbox',
    }
    all_pass = (len(mism) >= 0 and not wit_bad and not cls_bad)
    doc = {'summary': summary, 'results': out, 'allPass': all_pass}
    with open(OUT, 'w') as f:
        json.dump(doc, f, indent=1, sort_keys=True)
    # compact stdout
    print(json.dumps({
        'summary': summary,
        'allPass': all_pass,
        'mismatch_detail': [
            {'q0': r['q0'], 'minM': r['minM'], 'pub': r['pub_nfull'],
             'star': r['nfull_star'], 'argmin': r['argmin_classes'],
             'n_classes': len(r['per_class'])}
            for r in out if r['mismatch']],
    }, indent=1))


if __name__ == '__main__':
    main()
