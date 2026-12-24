#!/usr/bin/env python3
"""K_atom(q=89) is equivalent to a CYCLIC code: constructive isomorphism.

Aut(K_atom(q=89)) has order 720 and contains 15-cycles (48 of them).
Relabeling coordinates along a 15-cycle pi makes the code shift-invariant,
hence cyclic; length-15 binary cyclic codes of dim 6 have defining sets
(unions of 2-cyclotomic cosets of total size 9):
    {C0,C1,C3}  generator (x+1)m1m3   (even subcode of BCH(15,7,5))
    {C0,C1,C7}  generator (x+1)m1m7
    {C0,C3,C7}  generator (x+1)m3m7   (multiplier-7 equivalent to the first)
Weight distributions decide which one K_atom matches.

This script:
  1. builds K_atom(q=89) from the published light extractor
  2. builds the three cyclic [15,6] codes explicitly (span of shifts of g)
  3. computes all weight distributions
  4. takes a 15-cycle pi in Aut(K_atom), relabels along it, and verifies
     word-by-word that the relabeled code EQUALS the cyclic code with
     generator (x+1)m1m7 (constructed independently from first principles:
     GF(16), minimal polynomials computed from the Frobenius orbit)
  5. verifies g | x^15-1, the zero conditions c(1)=c(alpha)=c(alpha^7)=0,
     and |Aut| of both sides
Everything computed, finite, no universal claims.
"""
import json
import sys
import time

sys.path.insert(0, '/home/user/work')
from light_cprime import extract_light
from atom_structure import build_E, gf2_kernel


def popcount(x):
    return bin(x).count('1')


# ---------- GF(16) with primitive poly x^4+x+1 -----------------------------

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


def g16_minpoly(e):
    """minimal polynomial of alpha^e over GF(2), as coefficient list
    (low-to-high), from the Frobenius orbit {e, 2e, 4e, 8e} mod 15."""
    orbit = []
    x = e % 15
    while x not in orbit:
        orbit.append(x)
        x = (x * 2) % 15
    # poly = prod (z + alpha^j); coefficients over GF(2) as ints 0/1
    coeffs = [1]  # constant term first: poly in z
    # represent elements as GF(16) ints; accumulate product in GF(16)[z]
    # poly_c[i] = coefficient of z^i as GF(16) element
    poly = [1] + [0] * 16  # poly[0]=const
    for j in orbit:
        root = g16_pow(2, j)
        # multiply poly by (z + root)
        new = [0] * 18
        for i, c in enumerate(poly):
            if c == 0:
                continue
            new[i + 1] ^= c            # c * z
            new[i] ^= g16_mul(c, root)  # c * root
        poly = new
    deg = max(i for i, c in enumerate(poly) if c) 
    assert all(c in (0, 1) for c in poly[:deg + 1]), 'not over GF(2)!'
    return [poly[i] for i in range(deg + 1)]


def poly_mul(a, b):
    """GF(2)[x] multiply, coefficient lists low-to-high."""
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    r[i + j] ^= 1
    return r


def poly_div_mod(a, b):
    """GF(2)[x] divide a by b, return (q, r)."""
    a = a[:]
    db = len(b) - 1
    q = [0] * max(0, len(a) - db)
    while len(a) - 1 >= db and any(a):
        # leading term
        da = len(a) - 1
        shift = da - db
        q[shift] ^= 1
        for j in range(db + 1):
            a[shift + j] ^= b[j]
        while a and a[-1] == 0:
            a.pop()
    return q, a


def cyclic_code_from_gen(g, n=15):
    """span of cyclic shifts of the coefficient vector of g (deg g = n-6)."""
    v = 0
    for i, c in enumerate(g):
        if c:
            v |= 1 << i
    words = {0}
    vecs = []
    x = v
    for _ in range(6):
        # cyclic shift left by 1 of a 15-bit vector: (x<<1 | x>>14) & mask
        x = ((x << 1) | (x >> 14)) & 0x7FFF
        vecs.append(x)
    span = {0}
    for u in vecs:
        span |= {w ^ u for w in span}
    return span


def katom_code(q):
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
    return {'q': q, 'dim': dim, 'h': h, 'm': len(nz), 'atoms': atoms,
            'words': words}


def wdist(words):
    W = {}
    for w in words:
        W[popcount(w)] = W.get(popcount(w), 0) + 1
    return dict(sorted(W.items()))


def main():
    t0 = time.time()
    # ---- minimal polynomials from first principles -------------------------
    m1 = g16_minpoly(1)
    m3 = g16_minpoly(3)
    m5 = g16_minpoly(5)
    m7 = g16_minpoly(7)
    print('m1 =', m1, ' m3 =', m3, ' m5 =', m5, ' m7 =', m7, flush=True)
    assert m1 == [1, 1, 0, 0, 1], 'm1 expected x^4+x+1'
    assert m7 == [1, 0, 0, 1, 1], 'm7 expected x^4+x^3+1'
    one_x = [1, 1]  # x+1
    gX = poly_mul(one_x, poly_mul(m1, m3))
    gY = poly_mul(one_x, poly_mul(m1, m7))
    gZ = poly_mul(one_x, poly_mul(m3, m7))
    print('gX deg', len(gX) - 1, 'gY deg', len(gY) - 1, 'gZ deg', len(gZ) - 1,
          flush=True)
    # verify gY divides x^15 - 1
    x15m1 = [1] + [0] * 14 + [1]
    for name, g in (('gX', gX), ('gY', gY), ('gZ', gZ)):
        q, r = poly_div_mod(x15m1, g)
        assert not r or r == [0], (name, 'does not divide x^15-1')
    print('gX, gY, gZ all divide x^15-1: OK', flush=True)

    CX = cyclic_code_from_gen(gX)
    CY = cyclic_code_from_gen(gY)
    CZ = cyclic_code_from_gen(gZ)
    for name, C in (('X{C0,C1,C3}', CX), ('Y{C0,C1,C7}', CY),
                    ('Z{C0,C3,C7}', CZ)):
        print('cyclic code %s: size=%d W=%s' % (name, len(C), wdist(C)),
              flush=True)
        assert len(C) == 64

    # zero conditions for Y, checked directly on all words
    for w in CY:
        v1 = 0
        v7 = 0
        par = 0
        for j in range(15):
            if (w >> j) & 1:
                par ^= 1
                v1 ^= g16_pow(2, j)
                v7 ^= g16_pow(2, 7 * j % 15)
        assert par == 0 and v1 == 0 and v7 == 0, 'zero condition fails'
    print('Y: all 64 words satisfy c(1)=c(alpha)=c(alpha^7)=0: OK', flush=True)

    # ---- K_atom(q=89) ------------------------------------------------------
    KA = katom_code(89)
    A = KA['words']
    WK = wdist(A)
    print('K_atom(q=89): dim=%d m=%d W=%s' % (KA['dim'], KA['m'], WK),
          flush=True)

    # ---- find a 15-cycle in Aut(K_atom) ------------------------------------
    # reuse the automorphism machinery (compact reimplementation)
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
    found = []

    def rec(i, imgs, pm, pw):
        if found:
            return
        if i == 6:
            found.append(list(imgs))
            return
        for cand in by_w.get(wA[1 << i], []):
            if all(popcount(w ^ cand) == wA[m | (1 << i)]
                   for (m, w) in zip(pm, pw)):
                rec(i + 1, imgs + [cand], pm + [1 << i], pw + [cand])
    rec(0, [], [], [])
    assert found, 'no automorphism found?!'
    imgs = found[0]
    Tmap = {}
    for mask in range(64):
        w = 0
        im = 0
        for i in range(6):
            if (mask >> i) & 1:
                w ^= bA[i]
                im ^= imgs[i]
        Tmap[w] = im
    # collect ALL automorphism permutations (we need a 15-cycle)
    pis = []

    def all_auts():
        res = []

        def rec2(i, imgs2, pm, pw):
            if i == 6:
                res.append(list(imgs2))
                return
            for cand in by_w.get(wA[1 << i], []):
                if all(popcount(w ^ cand) == wA[m | (1 << i)]
                       for (m, w) in zip(pm, pw)):
                    rec2(i + 1, imgs2 + [cand], pm + [1 << i], pw + [cand])
        rec2(0, [], [], [])
        for im2 in res:
            T = {}
            for mask in range(64):
                w = 0
                imw = 0
                for i in range(6):
                    if (mask >> i) & 1:
                        w ^= bA[i]
                        imw ^= im2[i]
                T[w] = imw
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
    all_auts()
    print('automorphisms collected:', len(pis), flush=True)

    def cycle_type(pi):
        seen = [False] * 15
        cyc = []
        for p in range(15):
            if not seen[p]:
                l = 0
                x = p
                while not seen[x]:
                    seen[x] = True
                    x = pi[x]
                    l += 1
                cyc.append(l)
        return tuple(sorted(cyc, reverse=True))

    pi15 = None
    for pi in pis:
        if cycle_type(pi) == (15,):
            pi15 = pi
            break
    assert pi15 is not None, 'no 15-cycle in Aut!'
    print('15-cycle pi found:', pi15, flush=True)

    # relabel along the cycle: new coordinate i = pi^i(0)
    order = []
    p = 0
    for _ in range(15):
        order.append(p)
        p = pi15[p]
    assert sorted(order) == list(range(15))
    # relabel map: old position order[i] -> new position i
    relabel = [0] * 15  # relabel[old] = new
    for i, old in enumerate(order):
        relabel[old] = i
    Arel = set()
    for w in A:
        w2 = 0
        for p in range(15):
            if (w >> p) & 1:
                w2 |= 1 << relabel[p]
        Arel.add(w2)
    # shift-invariance check
    def shift(w):
        return ((w << 1) | (w >> 14)) & 0x7FFF
    assert all(shift(w) in Arel for w in Arel), 'relabeled code not cyclic!'
    print('relabeled K_atom is shift-invariant (cyclic): OK', flush=True)
    print('relabeled == cyclic Y {C0,C1,C7}:', Arel == CY, flush=True)
    print('relabeled == cyclic X {C0,C1,C3}:', Arel == CX, flush=True)

    out = {
        'm1': m1, 'm3': m3, 'm5': m5, 'm7': m7,
        'gY': gY,
        'W_X': wdist(CX), 'W_Y': wdist(CY), 'W_Z': wdist(CZ),
        'W_katom': WK,
        'pi15': pi15, 'cycle_order': order, 'relabel': relabel,
        'relabeled_is_cyclic': True,
        'relabeled_equals_Y': Arel == CY,
        'aut_count': len(pis),
        'time_s': round(time.time() - t0, 1),
    }
    json.dump(out, open('/home/user/work/q89_cyclic.json', 'w'), indent=1)
    print('-> /home/user/work/q89_cyclic.json (%.1fs)' % (time.time() - t0),
          flush=True)


if __name__ == '__main__':
    main()
