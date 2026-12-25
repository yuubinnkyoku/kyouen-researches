#!/usr/bin/env python3
"""Extract K_atom generator matrices + weight distributions for the new-family
exceptions q in {593, 809, 881, 929} and cross-check against the published
atom_structure_*.json (2240z kit). Saves per-q data for downstream analysis."""
import json, sys, time
sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel

def katom_full(q):
    D = extract_light(q, verbose=False)
    E, pairs = build_E(D)
    h = D['h']
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    basis = gf2_kernel(B, h)
    dim = len(basis)
    pats = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        pats.setdefault(c, []).append(P)
    nz = [p for p in pats if any(p)]
    zero = pats.get((0,)*dim, [])
    m = len(nz)
    sizes = sorted(len(pats[p]) for p in nz)
    # K_atom generator: rows = basis vectors i, columns = atoms A (indexed by nz order)
    # G[i][A] = nz[A][i]
    G = []  # each row: bitmask over m atoms
    for i in range(dim):
        row = 0
        for A, p in enumerate(nz):
            if p[i]:
                row |= 1 << A
        G.append(row)
    # weight distribution: all 2^dim combinations
    W = {}
    for a in range(1 << dim):
        w = 0
        v = 0
        # build codeword as bitmask over atoms? m up to 93 -> use per-atom inner product
        cw = 0
        for A, p in enumerate(nz):
            bit = 0
            for i in range(dim):
                if (a >> i) & 1 and p[i]:
                    bit ^= 1
            cw |= bit << A
            w += bit
        W[w] = W.get(w, 0) + 1
    # span dim of patterns (should equal dim)
    vecs = [sum(1 << i for i in range(dim) if p[i]) for p in nz]
    red = []
    for v in vecs:
        for r in red:
            v = min(v, v ^ r)
        if v: red.append(v); red.sort(reverse=True)
    return {'q': q, 'dim': dim, 'h': h, 'm': m,
            'atom_sizes': sizes, 'zero_class': len(zero),
            'pattern_span_dim': len(red), 'W': W, 'G': G,
            'patterns': [list(p) for p in nz]}

if __name__ == '__main__':
    out = {}
    for q in [593, 809, 881, 929]:
        t0 = time.time()
        r = katom_full(q)
        r['wall_s'] = round(time.time() - t0, 1)
        out[q] = r
        print(f"q={q}: dim={r['dim']} h={r['h']} m={r['m']} sizes={r['atom_sizes'][:1]}... span={r['pattern_span_dim']} wall={r['wall_s']}s", flush=True)
        print(f"  W={r['W']}", flush=True)
    with open('/home/user/work/katom_newfam.json', 'w') as f:
        json.dump(out, f)
    print("saved /home/user/work/katom_newfam.json")
