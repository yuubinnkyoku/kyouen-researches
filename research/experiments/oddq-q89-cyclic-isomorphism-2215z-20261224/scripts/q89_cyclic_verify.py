#!/usr/bin/env python3
"""Independent verification of K_atom(q=89) ~= cyclic Y (Melas-even).

Independent path (no generator polynomial): the relabeled code Arel is
shift-invariant (cyclic), so it IS a cyclic code; compute its defining set
DIRECTLY from the words: D(Arel) = { i in 0..14 : c(alpha^i) = 0 for all
c in Arel }.  A cyclic code is determined by its defining set, so
Arel == Y  iff  D(Arel) == {0,1,2,4,8,7,14,13,11}.

Also: Melas [15,7] weight distribution, pi(A)==A direct check, atom-to-
cyclic-coordinate table, point-stabilizer orbits (2-transitivity), and
the full atom correspondence for the record.
"""
import json
import sys
import time

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel


def popcount(x):
    return bin(x).count('1')


def g16_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011
    return r & 15


def g16_pow(a, e):
    r = 1
    while e:
        if e & 1:
            r = g16_mul(r, a)
        a = g16_mul(a, a)
        e >>= 1
    return r


def katom_full(q):
    D = extract_light(q, verbose=False)
    E, pairs = build_E(D)
    h = D['h']
    Bm = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                      for i in range(1, h)]
    basis = gf2_kernel(Bm, h)
    dim = len(basis)
    pats = {}
    for j, P in enumerate(pairs):
        c = tuple((b >> j) & 1 for b in basis)
        pats.setdefault(c, []).append(P)
    nz = [p for p in pats if any(p)]
    atoms = [pats[p] for p in nz]
    words = set()
    for a in range(1 << dim):
        w = 0
        for idx, p in enumerate(nz):
            bit = 0
            for i in range(dim):
                if (a >> i) & 1 and p[i]:
                    bit ^= 1
            if bit:
                w |= 1 << idx
        words.add(w)
    return dim, atoms, words


def main():
    t0 = time.time()
    prev = json.load(open('/home/user/work/q89_cyclic.json'))
    pi15 = prev['pi15']
    dim, atoms, A = katom_full(89)
    assert dim == 6 and len(atoms) == 15

    # direct check pi(A) == A
    img = set()
    for w in A:
        w2 = 0
        for p in range(15):
            if (w >> p) & 1:
                w2 |= 1 << pi15[p]
        img.add(w2)
    pi_direct_ok = (img == A)
    print('direct pi(A)==A:', pi_direct_ok, flush=True)

    # relabel along the cycle
    order = []
    p = 0
    for _ in range(15):
        order.append(p)
        p = pi15[p]
    relabel = [0] * 15
    for i, old in enumerate(order):
        relabel[old] = i
    Arel = set()
    for w in A:
        w2 = 0
        for p in range(15):
            if (w >> p) & 1:
                w2 |= 1 << relabel[p]
        Arel.add(w2)

    def shift(w):
        return ((w << 1) | (w >> 14)) & 0x7FFF

    shift_ok = all(shift(w) in Arel for w in Arel)
    print('Arel shift-invariant:', shift_ok, flush=True)

    # defining set computed directly from the words
    Dset = []
    for i in range(15):
        ok = True
        for w in Arel:
            v = 0
            for j in range(15):
                if (w >> j) & 1:
                    v ^= g16_pow(2, (i * j) % 15)
            if v != 0:
                ok = False
                break
        if ok:
            Dset.append(i)
    print('defining set of Arel (computed from words):', sorted(Dset),
          flush=True)
    target = sorted([0, 1, 2, 4, 8, 7, 14, 13, 11])
    print('== {0}+C1+C7 (=C1+(-C1)+0, Melas-even):', sorted(Dset) == target,
          flush=True)

    # Melas [15,7] weight distribution (zeros C1 u C7, no parity)
    melas = set()
    for c in range(1 << 15):
        v1 = 0
        v7 = 0
        for j in range(15):
            if (c >> j) & 1:
                v1 ^= g16_pow(2, j)
                v7 ^= g16_pow(2, (7 * j) % 15)
        if v1 == 0 and v7 == 0:
            melas.add(c)
    Wm = {}
    for w in melas:
        Wm[popcount(w)] = Wm.get(popcount(w), 0) + 1
    print('Melas[15,7] (zeros C1 u C7): size=%d W=%s' %
          (len(melas), dict(sorted(Wm.items()))), flush=True)
    # Y = Melas even part
    melas_even = {w for w in melas if popcount(w) % 2 == 0}
    print('Melas-even == Arel:', melas_even == Arel, flush=True)

    # atom -> cyclic coordinate table
    atom_map = []
    for ai, atom in enumerate(atoms):
        atom_map.append({'atom_idx': ai, 'cyclic_coord': relabel[ai],
                         'pairs': atom})
    atom_map.sort(key=lambda r: r['cyclic_coord'])
    for r in atom_map:
        print('cyc %2d <- atom %2d = pairs %s' %
              (r['cyclic_coord'], r['atom_idx'], r['pairs']), flush=True)

    # point stabilizer orbits (2-transitivity of Aut)
    # collect all automorphisms again
    def ordered_basis(words):
        by_w = {}
        for w in words:
            by_w.setdefault(popcount(w), []).append(w)
        basis = []
        while len(basis) < 6:
            added = False
            for target in sorted(by_w, key=lambda t: (len(by_w[t]), t)):
                cur = {0}
                for b in basis:
                    cur |= {x ^ b for x in cur}
                for w in by_w[target]:
                    if w not in cur:
                        basis.append(w)
                        added = True
                        break
            if not added:
                break
        return basis

    bA = ordered_basis(A)
    subA = [0]
    for b in bA:
        subA += [x ^ b for x in subA]
    wA = [popcount(x) for x in subA]
    by_w = {}
    for w in A:
        by_w.setdefault(popcount(w), []).append(w)
    pis = []

    def rec(i, imgs, pm, pw):
        if i == 6:
            # extract pi
            T = {}
            for mask in range(64):
                w = 0
                im = 0
                for t in range(6):
                    if (mask >> t) & 1:
                        w ^= bA[t]
                        im ^= imgs[t]
                T[w] = im
            cand = [[p2 for p2 in range(15)
                     if all(((w >> p) & 1) == ((T[w] >> p2) & 1)
                            for w in A)] for p in range(15)]
            used = set()
            perm = [None] * 15

            def bt(p):
                if p == 15:
                    return True
                for c in cand[p]:
                    if c not in used:
                        used.add(c)
                        perm[p] = c
                        if bt(p + 1):
                            return True
                        used.discard(c)
                        perm[p] = None
                return False
            if bt(0):
                pis.append(list(perm))
            return
        for c2 in by_w.get(wA[1 << i], []):
            if all(popcount(w ^ c2) == wA[m | (1 << i)]
                   for (m, w) in zip(pm, pw)):
                rec(i + 1, imgs + [c2], pm + [1 << i], pw + [c2])
    rec(0, [], [], [])
    print('|Aut| =', len(pis), flush=True)
    stab = [pi for pi in pis if pi[0] == 0]
    print('point stabilizer order:', len(stab), flush=True)
    orbs = {}
    for pi in stab:
        for p in range(1, 15):
            orbs.setdefault(p, set()).add(pi[p])
    sizes = sorted({frozenset(v) for v in orbs.values()}, key=len)
    print('stabilizer orbit sizes on remaining points:',
          [len(s) for s in sizes], flush=True)
    two_trans = all(len(o) == 14 for o in
                    [set().union(*[set(pi[1:]) for pi in stab])]) and \
        len(sizes) == 1 and len(sizes[0]) == 14
    print('2-transitive:', two_trans, flush=True)

    out = {
        'pi_direct_ok': pi_direct_ok,
        'shift_ok': shift_ok,
        'defining_set_from_words': sorted(Dset),
        'defining_set_is_melas_even': sorted(Dset) == target,
        'melas_W': dict(sorted(Wm.items())),
        'melas_even_equals_Arel': melas_even == Arel,
        'atom_map': atom_map,
        'aut_order': len(pis),
        'stabilizer_order': len(stab),
        'stabilizer_orbits': [sorted(s) for s in sizes],
        'two_transitive': two_trans,
        'time_s': round(time.time() - t0, 1),
    }
    json.dump(out, open('/home/user/work/q89_cyclic_verify.json', 'w'),
              indent=1)
    print('-> /home/user/work/q89_cyclic_verify.json (%.1fs)'
          % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
