#!/usr/bin/env python3
"""Independent verification of complete-cap witnesses.

Independence from capmin2.py:
  - GF(2^d) arithmetic via log/antilog tables (generator powers), not the
    polynomial-shift mul used in the search.
  - GF(9) via 2x2 matrices over GF(3) (alpha = [[0,2],[1,0]], alpha^2=-I).
  - GF(5) direct.
  - collinearity tested by 2x2 determinants (never via line masks).
  - cap test = all C(k,3) triples non-collinear.
  - completeness = every non-S point lies on a secant (determinant zero).
Exit 0 iff all checks pass; prints a per-witness JSON verdict.
"""
import sys, json

def gf_pow(q):
    if q == 5:
        return list(range(5)), (lambda a, b: (a + b) % 5), (lambda a, b: (a * b) % 5)
    if q in (8, 16, 32):
        d = {8: 3, 16: 4, 32: 5}[q]
        prim = {8: 0b1011, 16: 0b10011, 32: 0b100101}[q]
        order = q - 1
        g = 2
        antilog = [1]
        for i in range(1, order + 1):
            nxt = antilog[-1] * g
            while nxt >= (1 << d):
                hi = nxt.bit_length() - 1
                nxt ^= prim << (hi - d)
            antilog.append(nxt)
        assert antilog[order] == 1 and len(set(antilog[:order])) == order
        log = {v: i for i, v in enumerate(antilog[:order])}
        def mul(a, b):
            if a == 0 or b == 0: return 0
            return antilog[(log[a] + log[b]) % order]
        return list(range(q)), (lambda a, b: a ^ b), mul
    if q == 9:
        def mat(a):
            a0, a1 = a % 3, a // 3
            return ((a0 % 3, (2 * a1) % 3), (a1 % 3, a0 % 3))
        def add(a, b):
            Ma, Mb = mat(a), mat(b)
            return ((Ma[0][0] + Mb[0][0]) % 3) + 3 * ((Ma[1][0] + Mb[1][0]) % 3)
        def mul(a, b):
            Ma, Mb = mat(a), mat(b)
            c00 = (Ma[0][0] * Mb[0][0] + Ma[0][1] * Mb[1][0]) % 3
            c01 = (Ma[0][0] * Mb[0][1] + Ma[0][1] * Mb[1][1]) % 3
            c10 = (Ma[1][0] * Mb[0][0] + Ma[1][1] * Mb[1][0]) % 3
            c11 = (Ma[1][0] * Mb[0][1] + Ma[1][1] * Mb[1][1]) % 3
            assert c00 == c11 and c01 == (2 * c10) % 3
            return c00 + 3 * c10
        return list(range(9)), add, mul
    raise ValueError(q)

def main():
    data = json.load(open(sys.argv[1]))
    results = []
    all_ok = True
    for rec in data['witnesses']:
        q, k = rec['q'], rec['k']
        S = [tuple(p) for p in rec['points']]
        elems, add, mul = gf_pow(q)
        e1 = None
        for e in elems:
            if all(mul(e, x) == x for x in elems):
                e1 = e
                break
        assert e1 is not None, ('no identity', q)
        if q in (8, 16, 32):
            sub = lambda a, b: a ^ b
        elif q == 9:
            sub = lambda a, b: ((a % 3 - b % 3) % 3) + 3 * ((a // 3 - b // 3) % 3)
        else:
            sub = lambda a, b: (a - b) % 5
        assert len(set(S)) == k
        bad = 0
        for i in range(k):
            for j in range(i + 1, k):
                for l in range(j + 1, k):
                    a, b, c = S[i], S[j], S[l]
                    d1 = (sub(b[0], a[0]), sub(b[1], a[1]))
                    d2 = (sub(c[0], a[0]), sub(c[1], a[1]))
                    if sub(mul(d1[0], d2[1]), mul(d1[1], d2[0])) == 0:
                        bad += 1
        Sset = set(S)
        uncovered = []
        for x in elems:
            for y in elems:
                p = (x, y)
                if p in Sset: continue
                hit = False
                for i in range(k):
                    for j in range(i + 1, k):
                        a, b = S[i], S[j]
                        d1 = (sub(p[0], a[0]), sub(p[1], a[1]))
                        d2 = (sub(b[0], a[0]), sub(b[1], a[1]))
                        if sub(mul(d1[0], d2[1]), mul(d1[1], d2[0])) == 0:
                            hit = True
                            break
                    if hit: break
                if not hit:
                    uncovered.append([x, y])
        ok = (bad == 0) and (len(uncovered) == 0)
        all_ok = all_ok and ok
        results.append({'q': q, 'k': k, 'cap_violations': bad,
                        'uncovered_count': len(uncovered), 'PASS': ok})
    print(json.dumps({'verdict': 'PASS' if all_ok else 'FAIL',
                      'witnesses': results}, indent=1))
    sys.exit(0 if all_ok else 1)

if __name__ == '__main__':
    main()
