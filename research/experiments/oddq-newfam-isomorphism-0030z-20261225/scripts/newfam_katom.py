#!/usr/bin/env python3
"""K_atom extraction for the four new 'other' families of the 501-1000 census.

q in {593, 809, 881, 929} (classified 'other' by the 2240z atom batches).

For each q this computes (same conventions as the published katom_weights.py /
atom_structure.py, K3213/K3215):
  - the GF(2) kernel basis of B(E_q) (dim = 2k),
  - the atom partition of the h pair-columns by kernel pattern
    (nonzero patterns only; zero class must be empty = UNIFORM-ATOM LAW),
  - the contracted code K_atom on the m atoms:
        K_atom = { (<a, c(A)>)_A : a in GF(2)^dim },
    enumerated completely (2^dim words, dim <= 12),
  - the full weight distribution, the minimum weight, the dual dimension,
  - the full codeword list (as hex masks over the m atom coordinates) and
    the atom/pattern table, for downstream isomorphism work.

Everything computed, finite, no universal claims.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
    t0 = time.time()
    D = extract_light(q, verbose=False)
    E, pairs = build_E(D)
    h = D['h']
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    basis = gf2_kernel(B, h)
    dim = len(basis)
    assert dim > 0
    # patterns per column
    pats = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        pats.setdefault(c, []).append(P)
    zero = pats.get((0,) * dim, [])
    nz_pats = [p for p in pats if any(p)]
    # stable order: sort patterns lexicographically (as ints)
    nz_pats_sorted = sorted(nz_pats, key=lambda p: sum(b << i for i, b in enumerate(p)))
    atoms = [sorted(pats[p]) for p in nz_pats_sorted]
    m = len(atoms)
    sizes = [len(a) for a in atoms]
    # K_atom codewords: coordinate t (atom index) = <a, pattern_t>
    words = []
    W = {}
    for a in range(1 << dim):
        w_mask = 0
        wgt = 0
        for t, p in enumerate(nz_pats_sorted):
            bit = 0
            for i in range(dim):
                if (a >> i) & 1 and p[i]:
                    bit ^= 1
            if bit:
                w_mask |= 1 << t
                wgt += 1
        words.append(w_mask)
        W[wgt] = W.get(wgt, 0) + 1
    assert len(set(words)) == 1 << dim, "K_atom dim < dim ker B!"
    dmin = min(w for w in W if w > 0)
    out = {
        'q': q, 'h': h, 'dim': dim, 'k': dim // 2, 'm': m,
        'atom_sizes': sizes, 'uniform': len(set(sizes)) == 1,
        'zero_class_size': len(zero),
        'atoms': atoms,
        'patterns': [[p[i] for i in range(dim)] for p in nz_pats_sorted],
        'W': {str(k): v for k, v in sorted(W.items())},
        'dmin': dmin,
        'dual_dim': m - dim,
        'words_hex': [format(w, 'x') for w in words],
        'time': round(time.time() - t0, 1),
    }
    return out


if __name__ == '__main__':
    args = sys.argv[1:]
    outpath = None
    if args and args[-1].endswith('.json'):
        outpath = args[-1]
        args = args[:-1]
    qs = [int(x) for x in args] or [593, 809, 881, 929]
    res = []
    for q in qs:
        r = analyze(q)
        res.append(r)
        print(f"q={q}: dim={r['dim']} m={r['m']} uniform={r['uniform']} "
              f"atom_sizes={sorted(set(r['atom_sizes']))} "
              f"zero_class={r['zero_class_size']} dmin={r['dmin']} "
              f"dual_dim={r['dual_dim']} W={r['W']} ({r['time']}s)",
              flush=True)
    if outpath:
        with open(outpath, 'w') as f:
            json.dump(res, f, indent=1)
        print('->', outpath)
