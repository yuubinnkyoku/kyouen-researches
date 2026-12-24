#!/usr/bin/env python3
"""Atom-pattern structure analysis for the shadow exceptions.

For each exception q: the kernel basis of B(E_q) gives each column (pair P)
a pattern c(P) in GF(2)^dim. The atoms are the classes of the finest
partition by pattern (nonzero patterns only). We record:
  - m (number of nonzero-pattern classes), uniformity (all sizes equal)
  - whether the pattern set is closed under xor (subspace structure)
  - dim of span of patterns, and the full pattern multiset
"""
import json
import sys

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light


def gf2_kernel(B, ncols):
    rows = [sum(1 << c for c in range(ncols) if r[c]) for r in B]
    pivots = []
    r0 = 0
    for c in range(ncols):
        mask = 1 << c
        p = None
        for i in range(r0, len(rows)):
            if rows[i] & mask:
                p = i
                break
        if p is None:
            continue
        rows[r0], rows[p] = rows[p], rows[r0]
        for i in range(len(rows)):
            if i != r0 and rows[i] & mask:
                rows[i] ^= rows[r0]
        pivots.append(c)
        r0 += 1
        if r0 == len(rows):
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for ridx, c in enumerate(pivots):
            if (rows[ridx] >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return basis


def build_E(D):
    h = D['h']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    sec = D['sec']
    row_of_tau = {r['tau']: r for r in rows}
    u = {P: row_of_tau[P]['tang_D'][0] * row_of_tau[P]['tang_D'][1]
         for P in pairs}
    E = []
    for r in rows:
        j, tau = r['j'], r['tau']
        d1 = r['tang_D'][0]
        E.append([d1 if P == tau else
                  sec[f'{j}_{P}'][1] * (1 if sec[f'{j}_{P}'][0] == 1 else u[P])
                  for P in pairs])
    return E, pairs


def analyze(q):
    D = extract_light(q, verbose=False)
    E, pairs = build_E(D)
    h = D['h']
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    basis = gf2_kernel(B, h)
    dim = len(basis)
    if dim == 0:
        return None
    # patterns
    pats = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        pats.setdefault(c, []).append(P)
    nz = {p: v for p, v in pats.items() if any(p)}
    zero = pats.get((0,) * dim, [])
    sizes = sorted(len(v) for v in nz.values())
    uniform = len(set(sizes)) == 1
    m = len(nz)
    # xor-closure of the pattern set
    plist = list(nz.keys())
    pset = set(plist)
    closed = all((tuple(a[i] ^ b[i] for i in range(dim)) in pset)
                 for a in plist for b in plist)
    # subspace: closed and contains 0? (zero pattern class may or may not
    # exist as a column class; the pattern SET closure is what matters)
    xor0 = (0,) * dim
    contains0 = xor0 in pset
    # span dim of patterns
    vecs = [sum(1 << i for i in range(dim) if p[i]) for p in plist]
    piv = []
    r0 = 0
    for c in range(dim):
        mask = 1 << c
        p = None
        for i in range(r0, len(vecs)):
            if vecs[i] & mask:
                p = i
                break
        if p is None:
            continue
        vecs[r0], vecs[p] = vecs[p], vecs[r0]
        for i in range(len(vecs)):
            if i != r0 and vecs[i] & mask:
                vecs[i] ^= vecs[r0]
        piv.append(c)
        r0 += 1
    span_dim = r0
    return {'q': q, 'dim': dim, 'h': h, 'm': m,
            'uniform': uniform, 'size': sizes[0] if uniform else sizes,
            'zero_class_size': len(zero), 'xor_closed': closed,
            'contains_zero_pattern': contains0,
            'pattern_span_dim': span_dim,
            'patterns': sorted(sorted(v) for v in nz.values())}


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [11, 17, 41, 59, 83, 89]
    out = []
    for q in qs:
        r = analyze(q)
        if r is None:
            print(f"q={q}: dim 0")
            continue
        out.append(r)
        print(f"q={q}: dim={r['dim']} h={r['h']} m={r['m']} "
              f"uniform={r['uniform']} size={r['size']} "
              f"zero_class={r['zero_class_size']} xor_closed={r['xor_closed']} "
              f"has0pat={r['contains_zero_pattern']} span_dim={r['pattern_span_dim']}")
    print(json.dumps(out))
