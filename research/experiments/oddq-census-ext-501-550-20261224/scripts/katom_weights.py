#!/usr/bin/env python3
"""K_atom weight distributions for all shadow exceptions (old 16 + new 9).

K_atom = { (<a, c(A)>)_A in GF(2)^m : a in GF(2)^dim }, where c(A) is the
kernel pattern of atom A.  dim K_atom = pattern span dim = dim ker B = 2k.
We enumerate all 2^dim codewords (dim <= 12) and record the weight
distribution, then compare against the classical candidates:
  - E_n (even-weight [n, n-1, 2]):  W = {2j: C(n, 2j)}
  - (E_3)^k (direct sum):          convolution of {0:1, 2:3} k times
Everything computed, finite, no universal claims.
"""
import json
import sys

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel


def katom(q):
    D = extract_light(q, verbose=False)
    E, pairs = build_E(D)
    h = D['h']
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    basis = gf2_kernel(B, h)
    dim = len(basis)
    if dim == 0:
        return None
    pats = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        pats.setdefault(c, []).append(P)
    nz = [p for p in pats if any(p)]
    m = len(nz)
    # enumerate K_atom
    W = {}
    for a in range(1 << dim):
        w = 0
        for p in nz:
            bit = 0
            for i in range(dim):
                if (a >> i) & 1 and p[i]:
                    bit ^= 1
            w += bit
        W[w] = W.get(w, 0) + 1
    return {'q': q, 'dim': dim, 'h': h, 'm': m, 'W': W}


def even_weight(n):
    return {2 * j: comb(n, 2 * j) for j in range(n // 2 + 1)}


def comb(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def e3_power(k):
    W = {0: 1}
    base = {0: 1, 2: 3}
    for _ in range(k):
        NW = {}
        for w1, c1 in W.items():
            for w2, c2 in base.items():
                NW[w1 + w2] = NW.get(w1 + w2, 0) + c1 * c2
        W = NW
    return W


def classify(q, dim, m, W):
    k = dim // 2
    cands = {}
    if m == 2 * k + 1:
        cands['E_%d' % m] = even_weight(m)
    if m == 3 * k and k >= 1:
        cands['(E_3)^%d' % k] = e3_power(k)
    # classical [15,6,6]
    if m == 15 and dim == 6:
        cands['[15,6,6]'] = {0: 1, 6: 25, 8: 30, 10: 3, 12: 5}
    return cands


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [
        11, 17, 41, 59, 83, 89, 107, 109, 113, 131, 137, 149, 167, 179,
        227, 233, 251, 257, 269, 281, 347, 353, 373, 389, 401]
    out = []
    for q in qs:
        r = katom(q)
        if r is None:
            print('q=%d: dim=0' % q)
            continue
        cands = classify(r['q'], r['dim'], r['m'], r['W'])
        match = [name for name, Wc in cands.items() if Wc == r['W']]
        tag = ('MATCH ' + ','.join(match)) if match else 'NO-MATCH'
        print('q=%d: dim=%d m=%d W=%s %s' % (q, r['dim'], r['m'], r['W'], tag),
              flush=True)
        r['candidate_matches'] = match
        out.append(r)
    with open('/home/user/work/katom_weights.json', 'w') as f:
        json.dump(out, f, indent=1)
    print('-> /home/user/work/katom_weights.json')
