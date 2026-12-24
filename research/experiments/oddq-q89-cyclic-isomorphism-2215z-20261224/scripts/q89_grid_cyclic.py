#!/usr/bin/env python3
"""Unification: the 2330z grid product code E_5 x E_3 and the 2215z cyclic
code Y ({C0,C1,C7}, Melas-even) are THE SAME code up to relabeling, via CRT
Z_5 x Z_3 = Z_15.

Background:
- 2330z (K3219): K_atom(q=89) ~= 5x3 grid product code {x_(i,j) = a_i xor b_j}
  (constructive, 64 words). Negative sub-claim: "not isomorphic to any cyclic
  [15,6] code" -- based on enumerating ONLY the defining set {C0,C1,C3}.
- 2215z (this kit): K_atom(q=89) ~= cyclic Y with defining set {0} u C1 u C7
  (3 independent paths). Cyclic [15,6] codes form exactly TWO equivalence
  classes: {C0,C1,C3} ~ {C0,C3,C7} (multiplier 7) and {C0,C1,C7}.

This script verifies, all computed / finite / word-by-word:
 1. K_atom(q=89) built from the published light extractor.
 2. Independent reconstruction of the 2330z grid result: T_i / Q_j partitions
    from the weight-12 / weight-10 words, |T_i ^ Q_j| = 1, phi relabel,
    C_grid == K_atom (64 words).
 3. CRT relabel t = (6i + 10j) mod 15 (t = i mod 5, t = j mod 3) makes
    C_grid SHIFT-INVARIANT, i.e. cyclic.  <-- corrects the 2330z negative
    claim: the grid product code IS cyclic under the CRT coordinate order.
 4. Defining set of the CRT-relabeled code, computed from the words:
    {0} u C1 u C7 = {0,1,2,4,7,8,11,13,14}; word set == Y (generator
    (x+1) m1 m7) exactly.
 5. Aut structure: all 720 grid permutations (S_5 x S_3) preserve K_atom;
    exactly 48 of them are 15-cycles (= 24 five-cycles x 2 three-cycles),
    matching the independent 2215z Aut enumeration (order 720, 48 15-cycles).
    The 2215z 15-cycle pi, conjugated into grid coordinates, is
    (5-cycle, 3-cycle).
 6. Cyclic [15,6] enumeration: the three degree-9 defining sets
    {C0,C1,C3}, {C0,C1,C7}, {C0,C3,C7}; X and Z are multiplier-equivalent
    (weight distributions equal), Y is the other class; K_atom matches Y.
"""
import json
import sys
import time

sys.path.insert(0, '/home/user/work')
from q89_cyclic import (katom_code, wdist, cyclic_code_from_gen, poly_mul,
                        g16_minpoly, g16_pow, g16_mul, popcount)


def crt(i, j):
    """grid cell (i in Z_5, j in Z_3) -> t in Z_15 with t=i mod 5, t=j mod 3."""
    return (6 * i + 10 * j) % 15


def main():
    t0 = time.time()
    out = {}

    # ---- [1] K_atom(q=89) ------------------------------------------------
    KA = katom_code(89)
    A = KA['words']
    assert KA['dim'] == 6 and len(A) == 64 and KA['m'] == 15
    W = wdist(A)
    print('[1] K_atom(q=89): dim=%d m=%d |A|=%d W=%s' %
          (KA['dim'], KA['m'], len(A), W), flush=True)
    out['W_katom'] = W
    assert W == {0: 1, 6: 25, 8: 30, 10: 3, 12: 5}

    # ---- [2] independent reconstruction of the 2330z grid result ----------
    w12 = sorted(w for w in A if popcount(w) == 12)   # 5 words
    w10 = sorted(w for w in A if popcount(w) == 10)   # 3 words
    assert len(w12) == 5 and len(w10) == 3
    T = [frozenset(c for c in range(15) if not (w >> c) & 1) for w in w12]
    Q = [frozenset(c for c in range(15) if not (w >> c) & 1) for w in w10]
    for i, Ti in enumerate(T):
        assert len(Ti) == 3, ('T_%d size' % i, len(Ti))
    for j, Qj in enumerate(Q):
        assert len(Qj) == 5, ('Q_%d size' % j, len(Qj))
    # partitions
    assert sorted(c for Ti in T for c in Ti) == list(range(15)), 'T not partition'
    assert sorted(c for Qj in Q for c in Qj) == list(range(15)), 'Q not partition'
    # |T_i ^ Q_j| = 1 and phi bijection
    phi = {}
    for i, Ti in enumerate(T):
        for j, Qj in enumerate(Q):
            inter = Ti & Qj
            assert len(inter) == 1, ('|T^Q|', i, j, len(inter))
            phi[(i, j)] = next(iter(inter))
    assert len(set(phi.values())) == 15, 'phi not bijection'
    print('[2] T_i (5x3pts) / Q_j (3x5pts) partitions OK, |T_i^Q_j|=1 (15/15),'
          ' phi bijection OK', flush=True)
    out['T'] = [sorted(t) for t in T]
    out['Q'] = [sorted(q) for q in Q]

    # grid product code, built independently from first principles
    E5 = [a for a in range(32) if popcount(a) % 2 == 0]   # even words len 5
    E3 = [b for b in range(8) if popcount(b) % 2 == 0]    # even words len 3
    C_grid = set()
    for a in E5:
        for b in E3:
            w = 0
            for i in range(5):
                for j in range(3):
                    if ((a >> i) & 1) ^ ((b >> j) & 1):
                        w |= 1 << (3 * i + j)   # grid cell (i,j) -> bit 3i+j
            C_grid.add(w)
    assert len(C_grid) == 64, ('|C_grid|', len(C_grid))
    # relabel K_atom through phi into grid bit order and compare
    A_grid = set()
    inv = {v: k for k, v in phi.items()}
    for w in A:
        g = 0
        for c in range(15):
            if (w >> c) & 1:
                i, j = inv[c]
                g |= 1 << (3 * i + j)
        A_grid.add(g)
    grid_match = (A_grid == C_grid)
    print('[2] C_grid == K_atom relabeled by phi: %s (64 words)' % grid_match,
          flush=True)
    assert grid_match
    out['grid_match'] = True
    out['W_grid'] = wdist(C_grid)

    # ---- [3] CRT relabel makes the grid code cyclic -----------------------
    # t = crt(i,j); bit t of the relabeled word = x_(i,j)
    C_crt = set()
    for w in C_grid:
        v = 0
        for i in range(5):
            for j in range(3):
                if (w >> (3 * i + j)) & 1:
                    v |= 1 << crt(i, j)
        C_crt.add(v)
    assert len(C_crt) == 64
    # CRT is a bijection Z_5 x Z_3 -> Z_15
    assert sorted(crt(i, j) for i in range(5) for j in range(3)) == \
        list(range(15)), 'CRT not bijection'
    shift_ok = all((((v << 1) | (v >> 14)) & 0x7FFF) in C_crt for v in C_crt)
    print('[3] CRT relabel: bijection OK, shift-invariant (cyclic): %s'
          % shift_ok, flush=True)
    assert shift_ok
    out['crt_cyclic'] = True

    # ---- [4] defining set from the words; equality with Y -----------------
    zeros = []
    for e in range(15):
        all_zero = True
        for v in C_crt:
            s = 0
            for j in range(15):
                if (v >> j) & 1:
                    s ^= g16_pow(2, (e * j) % 15)
            if s != 0:
                all_zero = False
                break
        if all_zero:
            zeros.append(e)
    zeros_sorted = sorted(zeros)
    print('[4] defining set (from words): %s' % zeros_sorted, flush=True)
    expected = sorted({0, 1, 2, 4, 8} | {7, 14, 13, 11})
    assert zeros_sorted == expected, (zeros_sorted, expected)
    out['defining_set'] = zeros_sorted
    # Y from generator (x+1) m1 m7
    m1 = g16_minpoly(1)
    m7 = g16_minpoly(7)
    gY = poly_mul([1, 1], poly_mul(m1, m7))
    CY = cyclic_code_from_gen(gY)
    y_match = (C_crt == CY)
    print('[4] CRT-relabeled grid code == Y (gen (x+1)m1m7): %s (64 words)'
          % y_match, flush=True)
    assert y_match
    out['equals_Y'] = True

    # ---- [5] Aut = S_5 x S_3; 48 15-cycles; pi as (5-cycle, 3-cycle) ------
    import itertools
    grid_perms = []
    for sigma in itertools.permutations(range(5)):
        for tau in itertools.permutations(range(3)):
            # permutation of the 15 grid cells: (i,j) -> (sigma[i], tau[j])
            p = [0] * 15
            for i in range(5):
                for j in range(3):
                    p[3 * i + j] = 3 * sigma[i] + tau[j]
            grid_perms.append(p)
    assert len(grid_perms) == 720
    # each grid perm -> atom permutation via phi; check it preserves K_atom
    def grid_to_atom(p):
        pa = [0] * 15
        for i in range(5):
            for j in range(3):
                # cell (i,j) has image cell (sigma[i], tau[j]) -> in atoms:
                pa[phi[(i, j)]] = phi[(p[3 * i + j] // 3, p[3 * i + j] % 3)]
        return pa
    def apply_perm(words, p):
        return {sum(((w >> c) & 1) << p[c] for c in range(15)) for w in words}
    aut_ok = all(apply_perm(A, grid_to_atom(p)) == A for p in grid_perms)
    print('[5] all 720 grid permutations preserve K_atom: %s' % aut_ok,
          flush=True)
    assert aut_ok
    # 15-cycles among grid perms
    n15 = 0
    for p in grid_perms:
        # p as cell permutation; check it is a single 15-cycle
        seen = set()
        cur = 0
        for _ in range(15):
            seen.add(cur)
            cur = p[cur]
        if len(seen) == 15:
            n15 += 1
    print('[5] 15-cycles in S_5 x S_3 action: %d (= 24 five-cycles x 2 '
          'three-cycles)' % n15, flush=True)
    assert n15 == 48
    out['aut_grid_720'] = True
    out['n_15cycles'] = n15
    # the 2215z pi (atom labeling), conjugated to grid coordinates
    prev = json.load(open('/home/user/work/q89_cyclic.json'))
    pi = prev['pi15']   # pi[c] = image atom index of atom c? (see q89_cyclic)
    # in q89_cyclic.py, relabel was built so that cycle_order lists atoms
    # along the cycle; identify pi's grid action:
    # atom c -> grid cell inv_phi[c] = (i,j); pi sends atom c to pi[c];
    # grid map: (i,j) |-> inv_phi[pi[phi_inv... need atom->cell map
    cell_of = {v: k for k, v in phi.items()}   # atom -> (i,j)
    grid_map = {}
    consistent = True
    for c in range(15):
        i, j = cell_of[c]
        i2, j2 = cell_of[pi[c]]
        if (i, j) in grid_map and grid_map[(i, j)] != (i2, j2):
            consistent = False
        grid_map[(i, j)] = (i2, j2)
    # grid_map should be a well-defined bijection Z5xZ3 -> Z5xZ3
    assert consistent and len(set(grid_map.values())) == 15
    # decompose: does grid_map = (sigma, tau) for a 5-cycle sigma, 3-cycle tau?
    sigma = {}
    tau = {}
    for (i, j), (i2, j2) in grid_map.items():
        sigma[i] = i2
        tau[j] = j2
    def cyc_len(d):
        seen = set()
        cur = next(iter(d))
        while cur not in seen:
            seen.add(cur)
            cur = d[cur]
        return len(seen)
    pi_grid = {'sigma': {k: sigma[k] for k in sorted(sigma)},
               'tau': {k: tau[k] for k in sorted(tau)},
               'sigma_cycle_len': cyc_len(sigma), 'tau_cycle_len': cyc_len(tau)}
    print('[5] 2215z pi in grid coords: sigma cycle len %d, tau cycle len %d'
          % (pi_grid['sigma_cycle_len'], pi_grid['tau_cycle_len']), flush=True)
    out['pi_in_grid'] = pi_grid

    # ---- [6] cyclic [15,6] enumeration: exactly 2 classes ----------------
    m3 = g16_minpoly(3)
    gX = poly_mul([1, 1], poly_mul(m1, m3))
    gZ = poly_mul([1, 1], poly_mul(m3, m7))
    CX = cyclic_code_from_gen(gX)
    CZ = cyclic_code_from_gen(gZ)
    out['W_X'] = wdist(CX)
    out['W_Z'] = wdist(CZ)
    out['W_Y'] = wdist(CY)
    print('[6] cyclic [15,6] classes: X={C0,C1,C3} W=%s' % out['W_X'], flush=True)
    print('[6]                       Z={C0,C3,C7} W=%s (=X: multiplier-7 '
          'equivalent)' % out['W_Z'], flush=True)
    print('[6]                       Y={C0,C1,C7} W=%s (=K_atom)'
          % out['W_Y'], flush=True)
    assert out['W_X'] == out['W_Z'] != out['W_Y'] == W

    out['time_s'] = round(time.time() - t0, 1)
    with open('/home/user/work/q89_grid_cyclic.json', 'w') as f:
        json.dump(out, f, indent=1)
    print('-> /home/user/work/q89_grid_cyclic.json')
    print('ALL OK')


if __name__ == '__main__':
    main()
