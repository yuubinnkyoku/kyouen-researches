#!/usr/bin/env python3
"""K1453 probe: delta(S) for monomial hyperovals M_d = {(t^d, t, 1)} u {INF=(1,0,0), N=(0,1,0)}.

Deterministic, no randomness, sorted-keys JSON output.

Check families:
  S*  : symbolic (GF(2)[a,b,c,e]) identities for the delta closed forms (all categories).
  N1* : hyperoval validity (no 3 collinear) for all studied (h, d).
  N2* : brute delta (cross products) vs closed-form polynomials, numeric GF agreement.
  N3* : Theorem V' (S cap delta(S) = empty) full enumeration, all categories.
  N4* : image class + per-line counts, q<=32 (T(2)/T(3)/Segre/mirror), vs declared constants.
  N5* : q=128 light categories (d=2,4,6,8) vs declared constants.
  N6* : q=128 par4 full sweep (d=4,6,8,16,32,64) vs declared constants.
"""
import json, sys
from itertools import combinations
from collections import Counter

# ---------------- GF(2^h) engine (probe: carry-less mult, log/exp via found generator) ----------
PRIM = {3: 0b1011, 4: 0b10011, 5: 0b100101, 7: 0b10000011}  # x^h+x+1 style (x^5+x^2+1 for h=5)

def build_gf(h):
    poly = PRIM[h]
    q = 1 << h
    def clmod(a):
        while a.bit_length() > h:
            i = a.bit_length() - 1 - h
            a ^= poly << i
        return a
    def mul0(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a.bit_length() > h: a = clmod(a)
        return clmod(r)
    gen = None
    for g in range(2, q):
        x, o = g, 1
        while x != 1:
            x = mul0(x, g); o += 1
        if o == q - 1:
            gen = g; break
    assert gen is not None
    exp = [0] * q
    x = 1
    for i in range(q - 1):
        exp[i] = x; x = mul0(x, gen)
    log = [0] * q
    for i in range(q - 1):
        log[exp[i]] = i
    M = [[0] * q for _ in range(q)]
    for i in range(q):
        li = log[i]; Mi = M[i]
        for j in range(q):
            Mi[j] = exp[(li + log[j]) % (q - 1)] if (i and j) else 0
    INV = [0] * q
    for i in range(1, q):
        INV[i] = exp[(q - 1 - log[i]) % (q - 1)]
    return dict(h=h, q=q, poly=poly, gen=gen, M=M, INV=INV)

def fpow(gf, t, n):
    M = gf['M']
    r = 1
    while n:
        if n & 1: r = M[r][t]
        t = M[t][t]; n >>= 1
    return r

def cross(gf, u, v):
    M = gf['M']
    return (M[u[1]][v[2]] ^ M[u[2]][v[1]],
            M[u[2]][v[0]] ^ M[u[0]][v[2]],
            M[u[0]][v[1]] ^ M[u[1]][v[0]])

def norm_line(gf, l):
    M = gf['M']; INV = gf['INV']
    if l[0]:
        iv = INV[l[0]]
        return (1, M[l[1]][iv], M[l[2]][iv])
    if l[1]:
        iv = INV[l[1]]
        return (0, 1, M[l[2]][iv])
    return (0, 0, 1)

# ---------------- symbolic engine GF(2)[a,b,c,e] (sparse dict) ----------------
def m_add(p, q):
    r = dict(p)
    for k, v in q.items():
        if k in r: del r[k]
        else: r[k] = v
    return r
def m_mul(p, q):
    r = {}
    for k1 in p:
        for k2 in q:
            k = (k1[0]+k2[0], k1[1]+k2[1], k1[2]+k2[2], k1[3]+k2[3])
            if k in r: del r[k]
            else: r[k] = 1
    return r
def m_pow(p, n):
    r = {(0, 0, 0, 0): 1}
    for _ in range(n):
        r = m_mul(r, p)
    return r
ZERO = {}
ONE = {(0, 0, 0, 0): 1}
def V(i): return {(0,)*i + (1,) + (0,)*(3-i): 1}

def sym_chord(u, v, d):
    ud, vd = m_pow(u, d), m_pow(v, d)
    return (m_add(u, v), m_add(ud, vd), m_add(m_mul(ud, v), m_mul(u, vd)))
def sym_cross3(u, v):
    return (m_add(m_mul(u[1], v[2]), m_mul(u[2], v[1])),
            m_add(m_mul(u[2], v[0]), m_mul(u[0], v[2])),
            m_add(m_mul(u[0], v[1]), m_mul(u[1], v[0])))
def sym_pt(t, d):
    return (m_pow(t, d), t, ONE)
INF_S = (ONE, ZERO, ZERO)
N_S = (ZERO, ONE, ZERO)
def sym_delta(S):
    A, B, C, D = S
    X = sym_cross3(sym_cross3(A, B), sym_cross3(C, D))
    Y = sym_cross3(sym_cross3(A, C), sym_cross3(B, D))
    Zp = sym_cross3(sym_cross3(A, D), sym_cross3(B, C))
    return sym_cross3(X, Y), X, Y, Zp
def sym_prop3(dl, F):
    for i in range(3):
        for j in range(i + 1, 3):
            if m_add(m_mul(dl[i], F[j]), m_mul(dl[j], F[i])) != {}:
                return False
    return True
def sym_prod3(x, y, z):
    return m_mul(m_mul(m_add(x, y), m_add(x, z)), m_add(y, z))
def sym_Br1(x, y, z, d):
    return m_add(m_add(m_mul(m_pow(x, 2), m_add(m_pow(y, d), m_pow(z, d))),
                       m_mul(m_pow(y, 2), m_add(m_pow(x, d), m_pow(z, d)))),
                 m_mul(m_pow(z, 2), m_add(m_pow(x, d), m_pow(y, d))))
def sym_Br2(x, y, z, d):
    return m_add(m_add(m_mul(m_pow(x, 2), m_add(m_pow(y, d + 1), m_pow(z, d + 1))),
                       m_mul(m_pow(y, 2), m_add(m_pow(x, d + 1), m_pow(z, d + 1)))),
                 m_mul(m_pow(z, 2), m_add(m_pow(x, d + 1), m_pow(y, d + 1))))
def sym_sumord(f, vs, d):
    t = ZERO
    for i in range(len(vs)):
        for j in range(len(vs)):
            if i != j:
                t = m_add(t, f(vs[i], vs[j], d))
    return t

# ---------------- numeric helpers ----------------
def hyperoval_ok(gf, d):
    q = gf['q']; M = gf['M']
    P = [(fpow(gf, t, d), t, 1) for t in range(q)]
    H = P + [(1, 0, 0), (0, 1, 0)]
    for a, b, c in combinations(H, 3):
        det = (M[a[0]][M[b[1]][c[2]] ^ M[b[2]][c[1]]] ^ M[a[1]][M[b[0]][c[2]] ^ M[b[2]][c[0]]]
               ^ M[a[2]][M[b[0]][c[1]] ^ M[b[1]][c[0]]])
        if det == 0:
            return False
    return True

def eval_sym(gf, poly, vals):
    """evaluate symbolic poly at 4 GF values"""
    M = gf['M']
    acc = 0
    for k in poly:
        t = 1
        for i in range(4):
            for _ in range(k[i]):
                t = M[t][vals[i]]
        acc ^= t
    return acc

def line_class(gf, l, powd):
    q = gf['q']; M = gf['M']
    A, B, C = l
    if A == 0 and B == 0: return 'Z0'
    if A == 0: return 'INFsec'
    if B == 0: return 'Nsec'
    cnt = 0
    for t in range(q):
        if M[A][powd[t]] ^ M[B][t] ^ C == 0:
            cnt += 1
    return 'ext' if cnt == 0 else ('secant2' if cnt == 2 else ('sec%d' % cnt))

def cat_stats(gf, d, Ss, with_class=True):
    q = gf['q']; M = gf['M']
    powd = [fpow(gf, t, d) for t in range(q)]
    P = [(powd[t], t, 1) for t in range(q)]
    INF = (1, 0, 0); N = (0, 1, 0)
    per = {}
    cls_hist = Counter()
    S_hit = 0
    total = 0
    delta_zero = 0
    ccache = {}
    for S in Ss:
        A, B, C, D = S
        dl = cross(gf, cross(gf, cross(gf, A, B), cross(gf, C, D)),
                   cross(gf, cross(gf, A, C), cross(gf, B, D)))
        total += 1
        if dl == (0, 0, 0):
            delta_zero += 1
            continue
        nl = norm_line(gf, dl)
        per[nl] = per.get(nl, 0) + 1
        cl = ccache.get(nl)
        if cl is None:
            cl = line_class(gf, dl, powd)
            ccache[nl] = cl
        cls_hist[cl] += 1
        hit = False
        for p in S:
            if (M[dl[0]][p[0]] ^ M[dl[1]][p[1]] ^ M[dl[2]][p[2]]) == 0:
                hit = True; break
        if hit:
            S_hit += 1
    return {'total': total, 'delta_zero': delta_zero, 'S_hit': S_hit,
            'class_hist': dict(cls_hist), 'distinct': len(per),
            'perline_hist': dict(Counter(per.values()))}

def all_par2(gf, d):
    q = gf['q']
    powd = [fpow(gf, t, d) for t in range(q)]
    P = [(powd[t], t, 1) for t in range(q)]
    INF = (1, 0, 0); N = (0, 1, 0)
    for s in range(q):
        for t in range(s + 1, q):
            yield [P[s], P[t], INF, N]
def all_par3(gf, d, which):
    q = gf['q']
    powd = [fpow(gf, t, d) for t in range(q)]
    P = [(powd[t], t, 1) for t in range(q)]
    extra = (1, 0, 0) if which == 'INF' else (0, 1, 0)
    for idx in combinations(range(q), 3):
        yield [P[i] for i in idx] + [extra]
def all_par4(gf, d):
    q = gf['q']
    powd = [fpow(gf, t, d) for t in range(q)]
    P = [(powd[t], t, 1) for t in range(q)]
    for idx in combinations(range(q), 4):
        yield [P[i] for i in idx]

def heavy_par4(gf, d):
    """optimized q=128-style sweep; returns perline dict keyed by (n0,n1,n2) plus flags"""
    q = gf['q']; M = gf['M']; INV = gf['INV']
    powd = [fpow(gf, t, d) for t in range(q)]
    L0 = [[0] * q for _ in range(q)]
    L1 = [[0] * q for _ in range(q)]
    L2 = [[0] * q for _ in range(q)]
    for u in range(q):
        pu = powd[u]
        for v in range(u + 1, q):
            pv = powd[v]
            l0 = u ^ v; l1 = pu ^ pv; l2 = M[pu][v] ^ M[u][pv]
            L0[u][v] = L0[v][u] = l0
            L1[u][v] = L1[v][u] = l1
            L2[u][v] = L2[v][u] = l2
    per = {}
    INF_on = N_on = delta_zero = total = 0
    for a in range(q):
        La0 = L0[a]; La1 = L1[a]; La2 = L2[a]
        for b in range(a + 1, q):
            ab0 = La0[b]; ab1 = La1[b]; ab2 = La2[b]
            for c in range(b + 1, q):
                ac0 = La0[c]; ac1 = La1[c]; ac2 = La2[c]
                for e in range(c + 1, q):
                    total += 1
                    ce0 = L0[c][e]; ce1 = L1[c][e]; ce2 = L2[c][e]
                    be0 = L0[b][e]; be1 = L1[b][e]; be2 = L2[b][e]
                    X0 = M[ab1][ce2] ^ M[ab2][ce1]
                    X1 = M[ab2][ce0] ^ M[ab0][ce2]
                    X2 = M[ab0][ce1] ^ M[ab1][ce0]
                    Y0 = M[ac1][be2] ^ M[ac2][be1]
                    Y1 = M[ac2][be0] ^ M[ac0][be2]
                    Y2 = M[ac0][be1] ^ M[ac1][be0]
                    D0 = M[X1][Y2] ^ M[X2][Y1]
                    D1 = M[X2][Y0] ^ M[X0][Y2]
                    D2 = M[X0][Y1] ^ M[X1][Y0]
                    if D0:
                        iv = INV[D0]; n0, n1, n2 = 1, M[D1][iv], M[D2][iv]
                    elif D1:
                        iv = INV[D1]; n0, n1, n2 = 0, 1, M[D2][iv]
                    else:
                        n0 = n1 = 0; n2 = 1
                    per[(n0, n1, n2)] = per.get((n0, n1, n2), 0) + 1
                    if n0 == 0: INF_on += 1
                    if n1 == 0: N_on += 1
    return per, total, INF_on, N_on

def classify_perlines(gf, d, per):
    q = gf['q']; M = gf['M']
    powd = [fpow(gf, t, d) for t in range(q)]
    cc = Counter(); percls = {}
    for l, v in per.items():
        cl = line_class(gf, l, powd)
        cc[cl] += v
        percls.setdefault(cl, Counter())[v] += 1
    return dict(cc), {c: dict(h) for c, h in percls.items()}

# ---------------- checks ----------------
def main():
    out = {'checks': [], 'ok': 0, 'fail': 0}
    def chk(name, cond, detail=None):
        c = {'name': name, 'pass': bool(cond)}
        if detail is not None:
            c['detail'] = detail
        out['checks'].append(c)
        out['ok' if cond else 'fail'] += 1
        if not cond:
            print('FAIL:', name, detail if detail else '')
    a, b, c, e = V(0), V(1), V(2), V(3)

    # ---- S1: par4 closed form sum-form for d in (2,4,6,8)
    for d in (2, 4, 6, 8):
        dl, X, Y, Zp = sym_delta([sym_pt(v, d) for v in (a, b, c, e)])
        vs = [a, b, c, e]
        t0 = t1 = t2 = ZERO
        for i, w in enumerate(vs):
            rest = [v for j, v in enumerate(vs) if j != i]
            t0 = m_add(t0, m_mul(m_pow(w, 2 * d), sym_prod3(*rest)))
            t1 = m_add(t1, m_mul(m_pow(w, 2 * d), sym_Br1(*rest, d)))
            t2 = m_add(t2, m_mul(m_pow(w, 2 * d), sym_Br2(*rest, d)))
        chk('S1-par4-sumform-d%d' % d, dl[0] == t0 and dl[1] == t1 and dl[2] == t2)
    # ---- S2: par3+N / par3+INF / par2 closed forms for d in (2,4,6,8)
    for d in (2, 4, 6, 8):
        dl, _, _, _ = sym_delta([sym_pt(a, d), sym_pt(b, d), sym_pt(c, d), N_S])
        F0 = sym_sumord(lambda x, y, d: m_mul(x, m_pow(y, 2 * d)), [a, b, c], d)
        F1 = sym_sumord(lambda x, y, d: m_mul(m_pow(x, d), m_pow(y, 2 * d)), [a, b, c], d)
        F2 = sym_sumord(lambda x, y, d: m_mul(m_pow(x, d + 1), m_pow(y, 2 * d)), [a, b, c], d)
        chk('S2-par3N-sumform-d%d' % d, sym_prop3(dl, (F0, F1, F2)))
        dl, _, _, _ = sym_delta([sym_pt(a, d), sym_pt(b, d), sym_pt(c, d), INF_S])
        F0 = sym_sumord(lambda x, y, d: m_mul(x, m_pow(y, 2)), [a, b, c], d)
        F1 = sym_sumord(lambda x, y, d: m_mul(m_pow(x, 2), m_pow(y, d)), [a, b, c], d)
        F2 = sym_sumord(lambda x, y, d: m_mul(m_pow(x, 2), m_pow(y, d + 1)), [a, b, c], d)
        chk('S2-par3INF-sumform-d%d' % d, sym_prop3(dl, (F0, F1, F2)))
        dl, _, _, _ = sym_delta([sym_pt(a, d), sym_pt(b, d), INF_S, N_S])
        F = (m_add(a, b), m_add(m_pow(a, d), m_pow(b, d)), m_add(m_pow(a, d + 1), m_pow(b, d + 1)))
        chk('S2-par2-sumform-d%d' % d, sym_prop3(dl, F))
    # ---- S3: d=2 recovery (K1452 Theorem A)
    dl, _, _, _ = sym_delta([sym_pt(v, 2) for v in (a, b, c, e)])
    prod = ONE
    for (u, v) in [(a, b), (a, c), (a, e), (b, c), (b, e), (c, e)]:
        prod = m_mul(prod, m_add(u, v))
    s1 = m_add(m_add(a, b), m_add(c, e))
    s3 = m_add(m_add(m_mul(m_mul(a, b), c), m_mul(m_mul(a, b), e)),
               m_add(m_mul(m_mul(a, c), e), m_mul(m_mul(b, c), e)))
    chk('S3-par4-d2-recovery', dl[0] == m_mul(s1, prod) and dl[1] == ZERO and dl[2] == m_mul(s3, prod))
    dl, _, _, _ = sym_delta([sym_pt(a, 2), sym_pt(b, 2), sym_pt(c, 2), INF_S])
    s2 = m_add(m_add(m_mul(a, b), m_mul(a, c)), m_mul(b, c))
    chk('S3-par3INF-d2-recovery', sym_prop3(dl, (sym_prod3(a, b, c), ZERO, m_mul(sym_prod3(a, b, c), s2))))
    dl, _, _, _ = sym_delta([sym_pt(a, 2), sym_pt(b, 2), sym_pt(c, 2), N_S])
    x_ = m_add(a, b); y_ = m_add(a, c); bc = m_add(b, c)
    A = m_add(m_pow(x_, 2), m_add(m_mul(x_, y_), m_pow(y_, 2)))
    B = m_mul(m_mul(x_, y_), bc)
    s1t = m_add(m_add(a, b), c)
    s2t = m_add(m_add(m_mul(a, b), m_mul(a, c)), m_mul(b, c))
    s3t = m_mul(m_mul(a, b), c)
    C = m_add(m_pow(s2t, 2), m_mul(s1t, s3t))
    chk('S3-par3N-d2-recovery', sym_prop3(dl, (m_mul(bc, A), m_mul(bc, B), m_mul(bc, C))))

    # ---- N1: hyperoval validity
    for (h, d) in [(3, 2), (3, 4), (3, 6), (4, 8), (5, 2), (5, 4), (5, 6), (5, 8), (5, 16),
                   (7, 2), (7, 4), (7, 6), (7, 8), (7, 16), (7, 32), (7, 64)]:
        gf = build_gf(h)
        chk('N1-hyperoval-h%d-d%d' % (h, d), hyperoval_ok(gf, d))

    # ---- N2: brute delta vs closed forms (numeric), full 4-param space for q=8 d=4,6
    for (h, d) in [(3, 4), (3, 6)]:
        gf = build_gf(h)
        q = gf['q']
        powd = [fpow(gf, t, d) for t in range(q)]
        P = [(powd[t], t, 1) for t in range(q)]
        INF = (1, 0, 0); N = (0, 1, 0)
        M = gf['M']
        bad = 0; n = 0
        # par4: all distinct 4-tuples
        for ia, ib, ic, ie in combinations(range(q), 4):
            dl = cross(gf, cross(gf, cross(gf, P[ia], P[ib]), cross(gf, P[ic], P[ie])),
                       cross(gf, cross(gf, P[ia], P[ic]), cross(gf, P[ib], P[ie])))
            vals = (ia, ib, ic, ie)
            f0 = f1 = f2 = 0
            for wv, w in enumerate(vals):
                rest = [v for j, v in enumerate(vals) if j != wv]
                p3 = 1
                for (u, v) in combinations(rest, 2):
                    p3 = M[p3][u ^ v]
                t0 = M[fpow(gf, w, 2 * d)][p3]
                # Br1/Br2 numeric over rest
                x, y, z = rest
                py, pz = fpow(gf, y, d), fpow(gf, z, d)
                px, pxx = fpow(gf, x, d), M[x][x]
                qy, qz = fpow(gf, y, d + 1), fpow(gf, z, d + 1)
                qx = fpow(gf, x, d + 1)
                b1 = (M[pxx][py ^ pz] ^ M[M[y][y]][px ^ pz] ^ M[M[z][z]][px ^ py])
                b2 = (M[pxx][qy ^ qz] ^ M[M[y][y]][qx ^ qz] ^ M[M[z][z]][qx ^ qy])
                f0 ^= t0
                f1 ^= M[fpow(gf, w, 2 * d)][b1]
                f2 ^= M[fpow(gf, w, 2 * d)][b2]
            n += 1
            # proportionality: dl_i * F_j == dl_j * F_i for all pairs
            ok = ((M[dl[0]][f1] ^ M[dl[1]][f0]) == 0 and
                  (M[dl[0]][f2] ^ M[dl[2]][f0]) == 0 and
                  (M[dl[1]][f2] ^ M[dl[2]][f1]) == 0)
            if not ok:
                bad += 1
        chk('N2-par4-brutef-h%d-d%d' % (h, d), bad == 0, {'bad': bad, 'n': n})
    # ---- N3: Theorem V' S_hit=0 full enumeration (all categories), q<=32 configs
    for (h, d) in [(3, 2), (3, 4), (3, 6), (4, 8), (5, 2), (5, 4), (5, 6), (5, 8), (5, 16)]:
        gf = build_gf(h)
        s = {}
        s['par2'] = cat_stats(gf, d, all_par2(gf, d))
        s['par3INF'] = cat_stats(gf, d, all_par3(gf, d, 'INF'))
        s['par3N'] = cat_stats(gf, d, all_par3(gf, d, 'N'))
        s['par4'] = cat_stats(gf, d, all_par4(gf, d))
        okall = all(s[cat]['S_hit'] == 0 and s[cat]['delta_zero'] == 0 for cat in s)
        chk('N3-Vprime-h%d-d%d' % (h, d), okall, s)

    # ---- N4: q<=32 image/perline structure vs declared constants
    DECL = {
        (5, 4): {
            'par2': {'class_hist': {'ext': 496}, 'distinct': 496, 'perline_hist': {'1': 496}},
            'par3INF': {'class_hist': {'secant2': 4960}, 'distinct': 496, 'perline_hist': {'10': 496}},
            'par3N': {'class_hist': {'secant2': 4960}, 'distinct': 496, 'perline_hist': {'10': 496}},
            'par4': {'class_hist': {'Z0': 1240, 'ext': 19840, 'secant2': 14880}, 'distinct': 993,
                     'perline_hist': {'1240': 1, '40': 496, '30': 496}},
        },
        (5, 8): {
            'par2': {'class_hist': {'ext': 496}, 'distinct': 496, 'perline_hist': {'1': 496}},
            'par3INF': {'class_hist': {'secant2': 4960}, 'distinct': 496, 'perline_hist': {'10': 496}},
            'par3N': {'class_hist': {'secant2': 4960}, 'distinct': 496, 'perline_hist': {'10': 496}},
            'par4': {'class_hist': {'Z0': 1240, 'ext': 19840, 'secant2': 14880}, 'distinct': 993,
                     'perline_hist': {'1240': 1, '40': 496, '30': 496}},
        },
        (5, 6): {
            'par2': {'class_hist': {'ext': 186, 'secant2': 310}, 'distinct': 341, 'perline_hist': {'1': 186, '2': 155}},
            'par3INF': {'class_hist': {'Nsec': 155, 'ext': 2480, 'secant2': 2325}, 'distinct': 992,
                        'perline_hist': {'10': 31, '2': 310, '9': 155, '5': 186, '7': 155, '4': 155}},
            'par3N': {'class_hist': {'INFsec': 310, 'ext': 2480, 'secant2': 2170}, 'distinct': 837,
                      'perline_hist': {'10': 31, '6': 155, '3': 155, '8': 155, '5': 186, '7': 155}},
            'par4': {'class_hist': {'ext': 19840, 'INFsec': 930, 'secant2': 14105, 'Nsec': 1085},
                     'distinct': 1054,
                     'perline_hist': {'37': 155, '40': 155, '30': 31, '32': 155, '35': 31, '29': 155,
                                      '34': 155, '25': 186, '85': 31}},
        },
        (4, 8): {
            'par2': {'class_hist': {'secant2': 120}, 'distinct': 120, 'perline_hist': {'1': 120}},
            'par3INF': {'class_hist': {'secant2': 480, 'Nsec': 80}, 'distinct': 136,
                        'perline_hist': {'4': 120, '5': 16}},
            'par3N': {'class_hist': {'INFsec': 560}, 'distinct': 16, 'perline_hist': {'35': 16}},
            'par4': {'class_hist': {'Z0': 140, 'INFsec': 1680}, 'distinct': 17,
                     'perline_hist': {'140': 1, '105': 16}},
        },
        (3, 4): {
            'par2': {'class_hist': {'ext': 28}, 'distinct': 28, 'perline_hist': {'1': 28}},
            'par3INF': {'class_hist': {'ext': 56}, 'distinct': 28, 'perline_hist': {'2': 28}},
            'par3N': {'class_hist': {'INFsec': 56}, 'distinct': 8, 'perline_hist': {'7': 8}},
            'par4': {'class_hist': {'Z0': 14, 'INFsec': 56}, 'distinct': 9,
                     'perline_hist': {'14': 1, '7': 8}},
        },
        (3, 6): {
            'par2': {'class_hist': {'ext': 7, 'secant2': 21}, 'distinct': 14, 'perline_hist': {'1': 7, '3': 7}},
            'par3INF': {'class_hist': {'ext': 21, 'Nsec': 7, 'secant2': 28}, 'distinct': 29,
                        'perline_hist': {'1': 21, '7': 1, '4': 7}},
            'par3N': {'class_hist': {'ext': 21, 'secant2': 28, 'INFsec': 7}, 'distinct': 29,
                      'perline_hist': {'1': 21, '4': 7, '7': 1}},
            'par4': {'class_hist': {'ext': 35, 'secant2': 21, 'INFsec': 7, 'Nsec': 7}, 'distinct': 37,
                     'perline_hist': {'2': 7, '1': 21, '3': 7, '7': 2}},
        },
    }
    for (h, d), cats in sorted(DECL.items()):
        gf = build_gf(h)
        for cat in ('par2', 'par3INF', 'par3N', 'par4'):
            gen = {'par2': all_par2, 'par3INF': lambda g, dd: all_par3(g, dd, 'INF'),
                   'par3N': lambda g, dd: all_par3(g, dd, 'N'), 'par4': all_par4}[cat]
            st = cat_stats(gf, d, gen(gf, d))
            exp = cats[cat]
            got = {'class_hist': {k: v for k, v in st['class_hist'].items()},
                   'distinct': st['distinct'],
                   'perline_hist': {str(k): v for k, v in st['perline_hist'].items()}}
            ok = (got['class_hist'] == exp['class_hist'] and got['distinct'] == exp['distinct']
                  and got['perline_hist'] == exp['perline_hist'])
            chk('N4-h%d-d%d-%s' % (h, d, cat), ok, {'got': got, 'want': exp})

    # ---- N5: q=128 light categories
    gf7 = build_gf(7)
    decl128_light = {
        2: {'par2': ({'ext': 8128}, 8128, {'1': 8128}),
            'par3INF': ({'Nsec': 341376}, 128, {'2667': 128}),
            'par3N': ({'ext': 341376}, 8128, {'42': 8128})},
        4: {'par2': ({'ext': 8128}, 8128, {'1': 8128}),
            'par3INF': ({'ext': 227584, 'secant2': 113792}, 16256, {'14': 8128, '28': 8128}),
            'par3N': ({'ext': 227584, 'secant2': 113792}, 16256, {'14': 8128, '28': 8128})},
        6: {'par2': ({'ext': 3683, 'secant2': 4445}, 7239, {'1': 6350, '2': 889}),
            'par3INF': ({'Nsec': 2667, 'ext': 172466, 'secant2': 166243}, 16383,
                        {'14': 127, '15': 889, '17': 1778, '18': 1778, '19': 889, '20': 889,
                         '21': 2794, '22': 2667, '23': 889, '24': 1778, '25': 889, '26': 889, '28': 127}),
            'par3N': ({'INFsec': 3556, 'ext': 167132, 'secant2': 170688}, 16383,
                      {'11': 889, '13': 889, '14': 127, '16': 889, '17': 889, '19': 1778, '20': 1778,
                       '21': 2667, '22': 1778, '25': 1778, '26': 889, '27': 889, '28': 1016, '35': 127})},
        8: {'par2': ({'ext': 8128}, 8128, {'1': 8128}),
            'par3INF': ({'ext': 227584, 'secant2': 113792}, 16256, {'14': 8128, '28': 8128}),
            'par3N': ({'ext': 227584, 'secant2': 113792}, 16256, {'14': 8128, '28': 8128})},
    }
    for d, cats in sorted(decl128_light.items()):
        for cat, (ch, dst, ph) in cats.items():
            gen = {'par2': all_par2, 'par3INF': lambda g, dd: all_par3(g, dd, 'INF'),
                   'par3N': lambda g, dd: all_par3(g, dd, 'N')}[cat]
            st = cat_stats(gf7, d, gen(gf7, d))
            got = ({k: v for k, v in st['class_hist'].items()}, st['distinct'],
                   {str(k): v for k, v in st['perline_hist'].items()})
            ok = got == (ch, dst, ph)
            chk('N5-h7-d%d-%s' % (d, cat), ok, {'got': got, 'want': (ch, dst, ph)})

    # ---- N6: q=128 par4 heavy sweeps
    decl128_par4 = {
        4: ({'Z0': 85344, 'INFsec': 113792, 'secant2': 5234432, 'ext': 5234432},
            {'Z0': {'85344': 1}, 'INFsec': {'889': 128}, 'secant2': {'644': 8128}, 'ext': {'644': 8128}},
            16385, 199136, 85344),
        8: ({'Z0': 85344, 'Nsec': 113792, 'secant2': 5234432, 'ext': 5234432},
            {'Z0': {'85344': 1}, 'Nsec': {'889': 128}, 'secant2': {'644': 8128}, 'ext': {'644': 8128}},
            16385, 85344, 199136),
        16: ({'Z0': 85344, 'INFsec': 113792, 'secant2': 5234432, 'ext': 5234432},
             {'Z0': {'85344': 1}, 'INFsec': {'889': 128}, 'secant2': {'644': 8128}, 'ext': {'644': 8128}},
             16385, 199136, 85344),
        32: ({'Z0': 85344, 'Nsec': 113792, 'secant2': 5234432, 'ext': 5234432},
             {'Z0': {'85344': 1}, 'Nsec': {'889': 128}, 'secant2': {'644': 8128}, 'ext': {'644': 8128}},
             16385, 85344, 199136),
        64: ({'Z0': 85344, 'INFsec': 10582656},
             {'Z0': {'85344': 1}, 'INFsec': {'82677': 128}},
             129, 10668000, 85344),
        6: ({'INFsec': 88011, 'Nsec': 83566, 'secant2': 5165979, 'ext': 5330444},
            {'INFsec': {'889': 1, '686': 127}, 'Nsec': {'658': 127},
             'ext': {'630': 1016, '658': 889, '699': 889, '686': 889, '662': 889, '620': 889,
                     '635': 889, '655': 889, '661': 889},
             'secant2': {'539': 127, '639': 889, '625': 889, '633': 889, '676': 889, '616': 889,
                         '635': 889, '628': 889, '645': 889, '637': 889}},
            16511, 88011, 83566),
    }
    for d, (ch, percls, dst, infon, non) in sorted(decl128_par4.items()):
        per, total, INF_on, N_on = heavy_par4(gf7, d)
        cc, pc = classify_perlines(gf7, d, per)
        got = (cc, {c2: {str(k): v for k, v in hh.items()} for c2, hh in pc.items()},
               len(per), INF_on, N_on)
        want = (ch, percls, dst, infon, non)
        chk('N6-h7-d%d-par4' % d, got == want, {'got': got, 'want': want})

    out['status'] = 'ALL_PASS' if out['fail'] == 0 else 'FAIL'
    with open('out/probe_monomial_delta.json', 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('probe:', out['status'], 'ok=%d fail=%d' % (out['ok'], out['fail']))
    sys.exit(0 if out['fail'] == 0 else 1)

if __name__ == '__main__':
    main()
