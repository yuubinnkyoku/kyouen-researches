#!/usr/bin/env python3
"""Reduced-code (K_atom) identification for the new 251-400 shadow exceptions.

For each exception q: build the kernel basis of B(E_q), the atom partition of
the h columns, and the reduced code
  K_atom = span of the basis vectors restricted to the m atoms
         (each basis vector is constant on each atom, by definition).
Record the full weight enumerator of K_atom (dim <= 12 here, so exhaustive),
the dual code dimension, and a family guess:
  - E_{2k+1}:  K_atom = full even-weight code on m = 2k+1 atoms
               (weight dist = C(m, 2j), dim m-1 = 2k)
  - (E_3)^k:   convolution of k copies of {0:1, 2:3}
  - other:     recorded verbatim for manual identification
Also records oneM_in_ker (from the census) for cross-reference.
"""
import json
import sys
from itertools import combinations

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from census_light import gf2_kernel


def build_B(D):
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
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    return E, B


def weight_dist(basis_rows, m):
    """exhaustive weight enumerator of the span of basis_rows (length m)."""
    dist = {}
    vecs = set()
    n = len(basis_rows)
    for mask in range(1 << n):
        v = 0
        mm = mask
        idx = 0
        while mm:
            if mm & 1:
                v ^= basis_rows[idx]
            mm >>= 1
            idx += 1
        vecs.add(v)
    for v in vecs:
        w = bin(v).count('1')
        dist[w] = dist.get(w, 0) + 1
    return {str(k): dist[k] for k in sorted(dist)}


def dual_dim(basis_rows, m, dim):
    """dimension of the dual of the code spanned by basis_rows."""
    # rows as masks over m coords; compute rank of (basis_rows + e_i) approach:
    # dual dim = m - rank(basis). rank via gf2 elimination.
    rows = [r for r in basis_rows if r]
    piv = []
    r0 = 0
    for c in range(m):
        mask = 1 << (m - 1 - c)  # arbitrary pivot order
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
        piv.append(c)
        r0 += 1
    return m - r0


def even_dist(m):
    return {str(2 * j): len(list(combinations(range(m), 2 * j)))
            for j in range(0, m // 2 + 1) if 2 * j <= m}


def conv3(k):
    dist = {0: 1}
    for _ in range(k):
        nd = {}
        for w, c in dist.items():
            nd[w] = nd.get(w, 0) + c
            nd[w + 2] = nd.get(w + 2, 0) + 3 * c
        dist = nd
    return {str(kk): v for kk, v in sorted(dist.items())}


def analyze(q, oneM):
    D = extract_light(q, verbose=False)
    h = D['h']
    E, B = build_B(D)
    basis = gf2_kernel(B, h)  # bigint masks over h columns
    dim = len(basis)
    if dim == 0:
        return None
    pairs = [p['P'] for p in D['pairs']]
    # atom partition by column pattern
    cols = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        cols.setdefault(c, []).append(P)
    zero = [v for c, v in cols.items() if not any(c)]
    nz = [(c, v) for c, v in cols.items() if any(c)]
    m = len(nz)
    sizes = sorted(len(v) for c, v in nz)
    uniform = len(set(sizes)) == 1
    # reduced code: basis vector i restricted to atoms -> bit mask over m atoms
    atom_cols = [v[0] for c, v in nz]  # representative column index? need P->col idx
    col_of_P = {P: i for i, P in enumerate(pairs)}
    atom_col_idxs = sorted(col_of_P[v[0]] for c, v in nz)
    red_rows = []
    for b in basis:
        r = 0
        for ai, ci in enumerate(atom_col_idxs):
            if (b >> ci) & 1:
                r |= 1 << (m - 1 - ai)
        red_rows.append(r)
    # sanity: each basis vector constant on atoms
    for b in basis:
        for c, v in nz:
            bits = {(b >> col_of_P[P]) & 1 for P in v}
            assert len(bits) == 1, f"q={q}: basis not constant on atom"
    k = dim // 2
    dist = weight_dist(red_rows, m)
    dd = dual_dim(red_rows, m, dim)
    fam = None
    if m == 2 * k + 1 and dist == even_dist(m):
        fam = f"E_{m} (even-weight on {m} atoms)"
    elif m == 3 * k and dist == conv3(k):
        fam = f"(E_3)^{k}"
    else:
        fam = f"other (m={m}, k={k})"
    return {
        'q': q, 'h': h, 'dim': dim, 'k': k, 'm': m,
        'atom_size': sizes[0] if uniform else sizes,
        'uniform': uniform, 'zero_class_size': len(zero) if zero else 0,
        'K_atom_weight_dist': dist,
        'K_atom_dual_dim': dd,
        'family': fam,
        'oneM_in_ker': oneM,
        'atoms': sorted(sorted(v) for c, v in nz) if m <= 40 else None,
    }


if __name__ == '__main__':
    census = {r['q']: r for r in json.load(open(sys.argv[1]))}
    qs = [int(x) for x in sys.argv[2:-1]]
    out = []
    for q in qs:
        r = analyze(q, census[q]['oneM_in_ker'])
        out.append(r)
        print(f"q={q}: dim={r['dim']} k={r['k']} m={r['m']} "
              f"size={r['atom_size']} uniform={r['uniform']} "
              f"zero_class={r['zero_class_size']} dual_dim={r['K_atom_dual_dim']} "
              f"family={r['family']}\n  dist={r['K_atom_weight_dist']}")
    with open(sys.argv[-1], 'w') as f:
        json.dump(out, f, indent=1)
