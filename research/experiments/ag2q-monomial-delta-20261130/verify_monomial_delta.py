#!/usr/bin/env python3
"""K1453 independent verifier for the monomial-hyperoval delta closed forms.

Independent from probe_monomial_delta.py in:
  * GF construction: irreducible polynomial found by search (x^{2^h}=x test),
    second irreducible (different from probe's), generator found by order search.
  * delta construction: diagonal points by Gaussian elimination on 2x3 systems,
    delta line = cross(X, Zp)  (probe uses cross(X, Y)).
  * closed-form verification: full-space evaluation over GF(16)^4 / GF(32)^3 /
    GF(32)^2 / GF(128)^2, using per-variable degree bounds < field size, so a
    vanishing result is a rigorous polynomial-identity proof. The line identity
    is tested as dot(F, X) = dot(F, Y) = 0 (F is the line through both diagonal
    points X, Y).
  * counting: independent enumerations vs the same declared constants.

Check families:
  V1* : field sanity (4 fields).
  V2* : hyperoval validity, 16 configs, 6-term determinant formula.
  V3* : par4 exact identity dl == F over GF(16)^4 (d=4,6).
  V4* : par3N / par3INF line identity over GF(32)^3 (d=4,6,8).
  V5* : par2 line identity over GF(32)^2 (d=4,8) and GF(128)^2 (d=16,32).
  V6* : Theorem V' + class/perline counts q=32, (h,d)=(5,4),(5,6), Gaussian-elim delta.
  V7* : Theorem P2 par2 bijection data.
  V8* : q=128 light categories (d=2,4,6,8) independent enumeration.
  V9* : q=128 par4 heavy sweeps (d=4,6,64) independent implementation.
"""
import json, sys
from itertools import combinations
from collections import Counter

# ---------------- GF construction: search second irreducible poly ----------------
PDIV = {3: (3,), 4: (2,), 5: (5,), 6: (2, 3), 7: (7,)}

def find_irreducible(h, skip):
    """smallest irreducible degree-h poly (constant term 1) not equal to skip"""
    def polymod(a, m):
        dm = m.bit_length() - 1
        while a.bit_length() - 1 >= dm and a:
            i = a.bit_length() - 1 - dm
            a ^= m << i
        return a
    def polmul(a, b, m):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
        return polymod(r, m)
    def powmod_x(m, e):
        r = 1
        base = 2
        while e:
            if e & 1: r = polmul(r, base, m)
            base = polmul(base, base, m); e >>= 1
        return r
    def gcd(a, b):
        while b:
            a, b = b, polymod(a, b)
        return a
    def is_irred(p):
        if powmod_x(p, 1 << h) != 2:
            return False
        for r in PDIV[h]:
            t = powmod_x(p, 1 << (h // r)) ^ 2  # x^{2^{h/r}} + x
            if gcd(p, t) != 1:
                return False
        return True
    for p in range((1 << h) | 1, 1 << (h + 1), 2):
        if p != skip and is_irred(p):
            return p
    raise RuntimeError('no irreducible found h=%d' % h)

def build_gf(h, skip=None):
    poly = find_irreducible(h, skip if skip is not None else -1)
    q = 1 << h
    def mul0(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a.bit_length() > h:
                i = a.bit_length() - 1 - h
                a ^= poly << i
        return r
    gen = None
    for g in range(2, q):
        x, o = g, 1
        while x != 1:
            x = mul0(x, g); o += 1
        if o == q - 1:
            gen = g; break
    assert gen is not None, 'no generator h=%d poly=%d' % (h, poly)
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

# ---------------- Gaussian elimination: diagonal point of 2 lines ----------------
def meet_gauss(gf, l1, l2):
    """point = meet of two lines, via 2x3 homogeneous Gaussian elimination"""
    M = gf['M']; INV = gf['INV']
    rows = [list(l1), list(l2)]
    piv = []
    r = 0
    for col in range(3):
        pr = None
        for rr in range(r, 2):
            if rows[rr][col]:
                pr = rr; break
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        iv = INV[rows[r][col]]
        rows[r] = [M[v][iv] for v in rows[r]]
        for rr in range(2):
            if rr != r and rows[rr][col]:
                f = rows[rr][col]
                rows[rr] = [rows[rr][k] ^ M[f][rows[r][k]] for k in range(3)]
        piv.append(col)
        r += 1
        if r == 2:
            break
    if r < 2:
        return None  # coincident lines (degenerate)
    free = [c for c in range(3) if c not in piv]
    x = [0, 0, 0]
    x[free[0]] = 1
    for i, col in enumerate(piv):
        # rows[i]: x[col] + sum(free) coeff*x[free] = 0
        x[col] = M[rows[i][free[0]]][x[free[0]]]
    return tuple(x)

def cross(gf, u, v):
    M = gf['M']
    return (M[u[1]][v[2]] ^ M[u[2]][v[1]],
            M[u[2]][v[0]] ^ M[u[0]][v[2]],
            M[u[0]][v[1]] ^ M[u[1]][v[0]])

def delta_gauss(gf, S):
    """delta line via Gaussian-elimination diagonal points, then cross(X, Zp)"""
    A, B, C, D = S
    lab = cross(gf, A, B); lcd = cross(gf, C, D)
    lac = cross(gf, A, C); lbd = cross(gf, B, D)
    lad = cross(gf, A, D); lbc = cross(gf, B, C)
    X = meet_gauss(gf, lab, lcd)
    Y = meet_gauss(gf, lac, lbd)
    Zp = meet_gauss(gf, lad, lbc)
    if X is None or Y is None or Zp is None:
        return None
    return cross(gf, X, Zp)

def norm_line(gf, l):
    M = gf['M']; INV = gf['INV']
    if l[0]:
        iv = INV[l[0]]
        return (1, M[l[1]][iv], M[l[2]][iv])
    if l[1]:
        iv = INV[l[1]]
        return (0, 1, M[l[2]][iv])
    return (0, 0, 1)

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

def det3(gf, a, b, c):
    """6-term Sarrus determinant (different formula than probe's cross-based det)"""
    M = gf['M']
    s = (M[M[a[0]][b[1]]][c[2]] ^ M[M[a[1]][b[2]]][c[0]] ^ M[M[a[2]][b[0]]][c[1]]
         ^ M[M[a[0]][b[2]]][c[1]] ^ M[M[a[2]][b[1]]][c[0]] ^ M[M[a[1]][b[0]]][c[2]])
    return s

def hyperoval_ok(gf, d):
    q = gf['q']
    P = [(fpow(gf, t, d), t, 1) for t in range(q)]
    H = P + [(1, 0, 0), (0, 1, 0)]
    for a, b, c in combinations(H, 3):
        if det3(gf, a, b, c) == 0:
            return False
    return True

# ---------------- closed forms (numeric evaluation) ----------------
def powtab(gf, n):
    return [fpow(gf, t, n) for t in range(gf['q'])]

def eval_par4_F(gf, d, a, b, c, e, pt2d, pt2, pt1, pt_d, pt_d1):
    """returns (F0,F1,F2) of the par4 closed form at (a,b,c,e)"""
    M = gf['M']
    vs = (a, b, c, e)
    f0 = f1 = f2 = 0
    for wi in range(4):
        w = vs[wi]
        rest = [vs[j] for j in range(4) if j != wi]
        x, y, z = rest
        p3 = M[M[x ^ y][x ^ z]][y ^ z]
        b1 = (M[M[x][x]][pt_d[y] ^ pt_d[z]] ^ M[M[y][y]][pt_d[x] ^ pt_d[z]]
              ^ M[M[z][z]][pt_d[x] ^ pt_d[y]])
        b2 = (M[M[x][x]][pt_d1[y] ^ pt_d1[z]] ^ M[M[y][y]][pt_d1[x] ^ pt_d1[z]]
              ^ M[M[z][z]][pt_d1[x] ^ pt_d1[y]])
        w2d = pt2d[w]
        f0 ^= M[w2d][p3]
        f1 ^= M[w2d][b1]
        f2 ^= M[w2d][b2]
    return (f0, f1, f2)

def eval_par3N_F(gf, d, a, b, c, pt2d, pt_d, pt_d1):
    M = gf['M']
    vs = (a, b, c)
    f0 = f1 = f2 = 0
    for x in vs:
        for y in vs:
            if x != y:
                f0 ^= M[x][pt2d[y]]
                f1 ^= M[pt_d[x]][pt2d[y]]
                f2 ^= M[pt_d1[x]][pt2d[y]]
    return (f0, f1, f2)

def eval_par3INF_F(gf, d, a, b, c, pt2, pt_d, pt_d1):
    M = gf['M']
    vs = (a, b, c)
    f0 = f1 = f2 = 0
    for x in vs:
        for y in vs:
            if x != y:
                f0 ^= M[x][pt2[y]]
                f1 ^= M[M[x][x]][pt_d[y]]
                f2 ^= M[M[x][x]][pt_d1[y]]
    return (f0, f1, f2)

def eval_par2_F(gf, d, a, b, pt_d, pt_d1):
    return (a ^ b, pt_d[a] ^ pt_d[b], pt_d1[a] ^ pt_d1[b])

def dot(gf, F, P):
    M = gf['M']
    return M[F[0]][P[0]] ^ M[F[1]][P[1]] ^ M[F[2]][P[2]]

# ---------------- enumerations (independent: delta via delta_gauss) ----------------
def cat_stats(gf, d, Ss):
    q = gf['q']; M = gf['M']
    powd = [fpow(gf, t, d) for t in range(q)]
    per = {}
    cls_hist = Counter()
    S_hit = 0; total = 0; dz = 0
    ccache = {}
    for S in Ss:
        dl = delta_gauss(gf, S)
        total += 1
        if dl is None or dl == (0, 0, 0):
            dz += 1
            continue
        nl = norm_line(gf, dl)
        per[nl] = per.get(nl, 0) + 1
        cl = ccache.get(nl)
        if cl is None:
            cl = line_class(gf, dl, powd); ccache[nl] = cl
        cls_hist[cl] += 1
        if any(dot(gf, dl, p) == 0 for p in S):
            S_hit += 1
    return {'total': total, 'delta_zero': dz, 'S_hit': S_hit,
            'class_hist': dict(cls_hist), 'distinct': len(per),
            'perline_hist': dict(Counter(per.values()))}

def pts(gf, d):
    q = gf['q']
    powd = [fpow(gf, t, d) for t in range(q)]
    P = [(powd[t], t, 1) for t in range(q)]
    return P, (1, 0, 0), (0, 1, 0), powd

def all_par2(gf, d):
    P, INF, N, _ = pts(gf, d)
    for s in range(gf['q']):
        for t in range(s + 1, gf['q']):
            yield [P[s], P[t], INF, N]
def all_par3(gf, d, which):
    P, INF, N, _ = pts(gf, d)
    extra = INF if which == 'INF' else N
    for idx in combinations(range(gf['q']), 3):
        yield [P[i] for i in idx] + [extra]
def all_par4(gf, d):
    P, _, _, _ = pts(gf, d)
    for idx in combinations(range(gf['q']), 4):
        yield [P[i] for i in idx]

def heavy_par4(gf, d):
    """independent optimized sweep (different code path than probe's heavy_par4):
    line lists built per anchor, delta from (X, Zp)."""
    q = gf['q']; M = gf['M']; INV = gf['INV']
    powd = [fpow(gf, t, d) for t in range(q)]
    L0 = [[0] * q for _ in range(q)]
    L1 = [[0] * q for _ in range(q)]
    L2 = [[0] * q for _ in range(q)]
    for u in range(q):
        for v in range(u + 1, q):
            l0 = u ^ v; l1 = powd[u] ^ powd[v]; l2 = M[powd[u]][v] ^ M[u][powd[v]]
            L0[u][v] = L0[v][u] = l0
            L1[u][v] = L1[v][u] = l1
            L2[u][v] = L2[v][u] = l2
    per = {}
    INF_on = N_on = total = 0
    for a in range(q):
        A0 = L0[a]; A1 = L1[a]; A2 = L2[a]
        for b in range(a + 1, q):
            ab0 = A0[b]; ab1 = A1[b]; ab2 = A2[b]
            for c in range(b + 1, q):
                ac0 = A0[c]; ac1 = A1[c]; ac2 = A2[c]
                bc0 = L0[b][c]; bc1 = L1[b][c]; bc2 = L2[b][c]
                for e in range(c + 1, q):
                    total += 1
                    ce0 = L0[c][e]; ce1 = L1[c][e]; ce2 = L2[c][e]
                    be0 = L0[b][e]; be1 = L1[b][e]; be2 = L2[b][e]
                    de0 = L0[a][e]; de1 = L1[a][e]; de2 = L2[a][e]
                    X0 = M[ab1][ce2] ^ M[ab2][ce1]
                    X1 = M[ab2][ce0] ^ M[ab0][ce2]
                    X2 = M[ab0][ce1] ^ M[ab1][ce0]
                    Zp0 = M[de1][bc2] ^ M[de2][bc1]
                    Zp1 = M[de2][bc0] ^ M[de0][bc2]
                    Zp2 = M[de0][bc1] ^ M[de1][bc0]
                    D0 = M[X1][Zp2] ^ M[X2][Zp1]
                    D1 = M[X2][Zp0] ^ M[X0][Zp2]
                    D2 = M[X0][Zp1] ^ M[X1][Zp0]
                    if D0:
                        iv = INV[D0]; n0, n1, n2 = 1, M[D1][iv], M[D2][iv]
                    elif D1:
                        iv = INV[D1]; n0, n1, n2 = 0, 1, M[D2][iv]
                    else:
                        n0 = n1 = 0; n2 = 1
                    k = (n0, n1, n2)
                    per[k] = per.get(k, 0) + 1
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

# ---------------- main ----------------
def main():
    out = {'checks': [], 'ok': 0, 'fail': 0}
    def chk(name, cond, detail=None):
        c = {'name': name, 'pass': bool(cond)}
        if detail is not None:
            c['detail'] = detail
        out['checks'].append(c)
        out['ok' if cond else 'fail'] += 1
        if not cond:
            print('FAIL:', name)
    # V1: field sanity. probe polys: h3:0b1011 h4:0b10011 h5:0b100101 h7:0b10000011
    fields = {}
    for h, skip in [(3, 0b1011), (4, 0b10011), (5, 0b100101), (7, 0b10000011)]:
        gf = build_gf(h, skip)
        fields[h] = gf
        q = gf['q']
        chk('V1-field-h%d' % h, gf['poly'] != skip and gf['gen'] is not None,
            {'poly': gf['poly'], 'gen': gf['gen']})
    # V2: hyperoval validity, 16 configs
    for (h, d) in [(3, 2), (3, 4), (3, 6), (4, 8), (5, 2), (5, 4), (5, 6), (5, 8), (5, 16),
                   (7, 2), (7, 4), (7, 6), (7, 8), (7, 16), (7, 32), (7, 64)]:
        chk('V2-hyperoval-h%d-d%d' % (h, d), hyperoval_ok(fields[h], d))
    # V3: par4 exact identity over GF(16)^4 (d=4,6)
    gf16 = fields[3] if fields[3]['q'] == 16 else None
    # need a GF(16): use h=4 field
    gf16 = fields[4]
    for d in (4, 6):
        q = 16
        pt2d = [fpow(gf16, t, 2 * d) for t in range(q)]
        pt_d = [fpow(gf16, t, d) for t in range(q)]
        pt_d1 = [fpow(gf16, t, d + 1) for t in range(q)]
        M = gf16['M']
        # precompute chord lines
        L0 = [[0] * q for _ in range(q)]
        L1 = [[0] * q for _ in range(q)]
        L2 = [[0] * q for _ in range(q)]
        for u in range(q):
            for v in range(u + 1, q):
                L0[u][v] = L0[v][u] = u ^ v
                L1[u][v] = L1[v][u] = pt_d[u] ^ pt_d[v]
                L2[u][v] = L2[v][u] = M[pt_d[u]][v] ^ M[u][pt_d[v]]
        bad = 0; n = 0
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    Lb0 = L0[b]; Lb1 = L1[b]; Lb2 = L2[b]
                    for e in range(q):
                        n += 1
                        ab0 = L0[a][b]; ab1 = L1[a][b]; ab2 = L2[a][b]
                        ce0 = L0[c][e]; ce1 = L1[c][e]; ce2 = L2[c][e]
                        ac0 = L0[a][c]; ac1 = L1[a][c]; ac2 = L2[a][c]
                        be0 = Lb0[e]; be1 = Lb1[e]; be2 = Lb2[e]
                        X0 = M[ab1][ce2] ^ M[ab2][ce1]
                        X1 = M[ab2][ce0] ^ M[ab0][ce2]
                        X2 = M[ab0][ce1] ^ M[ab1][ce0]
                        Y0 = M[ac1][be2] ^ M[ac2][be1]
                        Y1 = M[ac2][be0] ^ M[ac0][be2]
                        Y2 = M[ac0][be1] ^ M[ac1][be0]
                        D0 = M[X1][Y2] ^ M[X2][Y1]
                        D1 = M[X2][Y0] ^ M[X0][Y2]
                        D2 = M[X0][Y1] ^ M[X1][Y0]
                        F = eval_par4_F(gf16, d, a, b, c, e, pt2d, None, None, pt_d, pt_d1)
                        if (D0 ^ F[0]) | (D1 ^ F[1]) | (D2 ^ F[2]):
                            bad += 1
        chk('V3-par4-identity-gf16-d%d' % d, bad == 0, {'bad': bad, 'n': n})
    # V4: par3N/par3INF line identity over GF(32)^3 (d=4,6) and GF(64)^3 (d=8)
    for d, gfv in ((4, fields[5]), (6, fields[5]), (8, build_gf(6, -1))):
        q = gfv['q']
        pt2d = [fpow(gfv, t, 2 * d) for t in range(q)]
        pt_d = [fpow(gfv, t, d) for t in range(q)]
        pt_d1 = [fpow(gfv, t, d + 1) for t in range(q)]
        pt2 = [fpow(gfv, t, 2) for t in range(q)]
        M = gfv['M']
        L0 = [[0] * q for _ in range(q)]
        L1 = [[0] * q for _ in range(q)]
        L2 = [[0] * q for _ in range(q)]
        for u in range(q):
            for v in range(u + 1, q):
                L0[u][v] = L0[v][u] = u ^ v
                L1[u][v] = L1[v][u] = pt_d[u] ^ pt_d[v]
                L2[u][v] = L2[v][u] = M[pt_d[u]][v] ^ M[u][pt_d[v]]
        badN = badI = 0; n = 0
        for a in range(q):
            for b in range(q):
                Lb0 = L0[b]; Lb1 = L1[b]; Lb2 = L2[b]
                ab0 = L0[a][b]; ab1 = L1[a][b]; ab2 = L2[a][b]
                for c in range(q):
                    n += 1
                    ac0 = L0[a][c]; ac1 = L1[a][c]; ac2 = L2[a][c]
                    bc0 = Lb0[c]; bc1 = Lb1[c]; bc2 = Lb2[c]
                    # par3+N: X = cross(l_ab, (1,0,c^d)); Y = cross(l_ac, (1,0,b^d))
                    XN0 = M[ab1][pt_d[c]]
                    XN1 = M[ab2][1] ^ M[ab0][pt_d[c]]
                    XN2 = M[ab1][1]
                    YN0 = M[ac1][pt_d[b]]
                    YN1 = M[ac2][1] ^ M[ac0][pt_d[b]]
                    YN2 = M[ac1][1]
                    FN = eval_par3N_F(gfv, d, a, b, c, pt2d, pt_d, pt_d1)
                    dX = M[FN[0]][XN0] ^ M[FN[1]][XN1] ^ M[FN[2]][XN2]
                    dY = M[FN[0]][YN0] ^ M[FN[1]][YN1] ^ M[FN[2]][YN2]
                    if dX | dY:
                        badN += 1
                    # par3+INF: X = cross(l_ab, (0,1,c)); Y = cross(l_ac, (0,1,b))
                    XI0 = M[ab1][c] ^ M[ab2][1]
                    XI1 = M[ab0][c]
                    XI2 = M[ab0][1]
                    YI0 = M[ac1][b] ^ M[ac2][1]
                    YI1 = M[ac0][b]
                    YI2 = M[ac0][1]
                    FI = eval_par3INF_F(gfv, d, a, b, c, pt2, pt_d, pt_d1)
                    dX2 = M[FI[0]][XI0] ^ M[FI[1]][XI1] ^ M[FI[2]][XI2]
                    dY2 = M[FI[0]][YI0] ^ M[FI[1]][YI1] ^ M[FI[2]][YI2]
                    if dX2 | dY2:
                        badI += 1
        chk('V4-par3N-line-d%d' % d, badN == 0, {'bad': badN, 'n': n})
        chk('V4-par3INF-line-d%d' % d, badI == 0, {'bad': badI, 'n': n})
    # V5: par2 identity over GF(32)^2 (d=4,8) and GF(128)^2 (d=16,32)
    gf32 = fields[5]
    for d in (4, 8):
        q = 32
        pt_d = [fpow(gf32, t, d) for t in range(q)]
        pt_d1 = [fpow(gf32, t, d + 1) for t in range(q)]
        M = gf32['M']
        bad = 0
        for a in range(q):
            for b in range(q):
                F = eval_par2_F(gf32, d, a, b, pt_d, pt_d1)
                # X = cross(chord(a,b), N-P? pairs {a,INF},{b,N}: X = meet(chord(a,INF), chord(b,N))
                # chord(a,INF) = (0,1,a); chord(b,N) = (1,0,b^d)
                l1 = (0, 1, a); l2 = (1, 0, pt_d[b])
                m1 = (0, 1, b); m2 = (1, 0, pt_d[a])
                X0 = M[l1[1]][l2[2]] ^ M[l1[2]][l2[1]]
                X1 = M[l1[2]][l2[0]] ^ M[l1[0]][l2[2]]
                X2 = M[l1[0]][l2[1]] ^ M[l1[1]][l2[0]]
                Y0 = M[m1[1]][m2[2]] ^ M[m1[2]][m2[1]]
                Y1 = M[m1[2]][m2[0]] ^ M[m1[0]][m2[2]]
                Y2 = M[m1[0]][m2[1]] ^ M[m1[1]][m2[0]]
                if (M[F[0]][X0] ^ M[F[1]][X1] ^ M[F[2]][X2]) | (M[F[0]][Y0] ^ M[F[1]][Y1] ^ M[F[2]][Y2]):
                    bad += 1
        chk('V5-par2-line-gf32-d%d' % d, bad == 0, {'bad': bad})
    gf128 = fields[7]
    for d in (16, 32):
        q = 128
        pt_d = [fpow(gf128, t, d) for t in range(q)]
        pt_d1 = [fpow(gf128, t, d + 1) for t in range(q)]
        M = gf128['M']
        bad = 0
        for a in range(q):
            for b in range(q):
                F = eval_par2_F(gf128, d, a, b, pt_d, pt_d1)
                l1 = (0, 1, a); l2 = (1, 0, pt_d[b])
                m1 = (0, 1, b); m2 = (1, 0, pt_d[a])
                X0 = M[l1[1]][l2[2]] ^ M[l1[2]][l2[1]]
                X1 = M[l1[2]][l2[0]] ^ M[l1[0]][l2[2]]
                X2 = M[l1[0]][l2[1]] ^ M[l1[1]][l2[0]]
                Y0 = M[m1[1]][m2[2]] ^ M[m1[2]][m2[1]]
                Y1 = M[m1[2]][m2[0]] ^ M[m1[0]][m2[2]]
                Y2 = M[m1[0]][m2[1]] ^ M[m1[1]][m2[0]]
                if (M[F[0]][X0] ^ M[F[1]][X1] ^ M[F[2]][X2]) | (M[F[0]][Y0] ^ M[F[1]][Y1] ^ M[F[2]][Y2]):
                    bad += 1
        chk('V5-par2-line-gf128-d%d' % d, bad == 0, {'bad': bad})
    # V6: q=32 (5,4),(5,6) full enumeration with Gaussian delta
    DECL = {
        (5, 4): {
            'par2': ({'ext': 496}, 496, {'1': 496}),
            'par3INF': ({'secant2': 4960}, 496, {'10': 496}),
            'par3N': ({'secant2': 4960}, 496, {'10': 496}),
            'par4': ({'Z0': 1240, 'ext': 19840, 'secant2': 14880}, 993,
                     {'1240': 1, '40': 496, '30': 496}),
        },
        (5, 6): {
            'par2': ({'ext': 186, 'secant2': 310}, 341, {'1': 186, '2': 155}),
            'par3INF': ({'Nsec': 155, 'ext': 2480, 'secant2': 2325}, 992,
                        {'10': 31, '2': 310, '9': 155, '5': 186, '7': 155, '4': 155}),
            'par3N': ({'INFsec': 310, 'ext': 2480, 'secant2': 2170}, 837,
                      {'10': 31, '6': 155, '3': 155, '8': 155, '5': 186, '7': 155}),
            'par4': ({'ext': 19840, 'INFsec': 930, 'secant2': 14105, 'Nsec': 1085}, 1054,
                     {'37': 155, '40': 155, '30': 31, '32': 155, '35': 31, '29': 155,
                      '34': 155, '25': 186, '85': 31}),
        },
    }
    for (h, d), cats in sorted(DECL.items()):
        gf = fields[h]
        for cat in ('par2', 'par3INF', 'par3N', 'par4'):
            gen = {'par2': all_par2, 'par3INF': lambda g, dd: all_par3(g, dd, 'INF'),
                   'par3N': lambda g, dd: all_par3(g, dd, 'N'), 'par4': all_par4}[cat]
            st = cat_stats(gf, d, gen(gf, d))
            got = ({k: v for k, v in st['class_hist'].items()}, st['distinct'],
                   {str(k): v for k, v in st['perline_hist'].items()})
            want = cats[cat]
            ok = (got == (want[0], want[1], want[2])) and st['S_hit'] == 0 and st['delta_zero'] == 0
            chk('V6-h%d-d%d-%s' % (h, d, cat), ok, {'got': got, 'want': want})
    # V7: Theorem P2 par2 data
    P2DECL = [(3, 4, {'ext': 28}, 28, {'1': 28}),
              (4, 8, {'secant2': 120}, 120, {'1': 120}),
              (5, 4, {'ext': 496}, 496, {'1': 496}),
              (5, 8, {'ext': 496}, 496, {'1': 496}),
              (7, 4, {'ext': 8128}, 8128, {'1': 8128}),
              (7, 8, {'ext': 8128}, 8128, {'1': 8128}),
              (7, 16, {'ext': 8128}, 8128, {'1': 8128})]
    for (h, d, ch, dst, ph) in P2DECL:
        gf = fields[h]
        st = cat_stats(gf, d, all_par2(gf, d))
        got = ({k: v for k, v in st['class_hist'].items()}, st['distinct'],
               {str(k): v for k, v in st['perline_hist'].items()})
        chk('V7-P2-h%d-d%d-par2' % (h, d), got == (ch, dst, ph), {'got': got})
    # V8: q=128 light categories independent enumeration
    decl128_light = {
        2: {'par2': ({'ext': 8128}, 8128, {'1': 8128}),
            'par3INF': ({'Nsec': 341376}, 128, {'2667': 128}),
            'par3N': ({'ext': 341376}, 8128, {'42': 8128})},
        4: {'par2': ({'ext': 8128}, 8128, {'1': 8128}),
            'par3INF': ({'ext': 227584, 'secant2': 113792}, 16256, {'14': 8128, '28': 8128}),
            'par3N': ({'ext': 227584, 'secant2': 113792}, 16256, {'14': 8128, '28': 8128})},
        6: {'par2': ({'ext': 3683, 'secant2': 4445}, 7239, {'1': 6350, '2': 889})},
        8: {'par2': ({'ext': 8128}, 8128, {'1': 8128})},
    }
    for d, cats in sorted(decl128_light.items()):
        for cat, (ch, dst, ph) in cats.items():
            gen = {'par2': all_par2, 'par3INF': lambda g, dd: all_par3(g, dd, 'INF'),
                   'par3N': lambda g, dd: all_par3(g, dd, 'N')}[cat]
            st = cat_stats(gf128, d, gen(gf128, d))
            got = ({k: v for k, v in st['class_hist'].items()}, st['distinct'],
                   {str(k): v for k, v in st['perline_hist'].items()})
            ok = got == (ch, dst, ph) and st['S_hit'] == 0
            chk('V8-h7-d%d-%s' % (d, cat), ok, {'got': got, 'want': (ch, dst, ph)})
    # V9: q=128 par4 heavy sweeps, d=4, 6, 64
    decl128_par4 = {
        4: ({'Z0': 85344, 'INFsec': 113792, 'secant2': 5234432, 'ext': 5234432},
            {'Z0': {'85344': 1}, 'INFsec': {'889': 128}, 'secant2': {'644': 8128}, 'ext': {'644': 8128}},
            16385, 199136, 85344),
        6: ({'INFsec': 88011, 'Nsec': 83566, 'secant2': 5165979, 'ext': 5330444},
            {'INFsec': {'889': 1, '686': 127}, 'Nsec': {'658': 127},
             'ext': {'630': 1016, '658': 889, '699': 889, '686': 889, '662': 889, '620': 889,
                     '635': 889, '655': 889, '661': 889},
             'secant2': {'539': 127, '639': 889, '625': 889, '633': 889, '676': 889, '616': 889,
                         '635': 889, '628': 889, '645': 889, '637': 889}},
            16511, 88011, 83566),
        64: ({'Z0': 85344, 'INFsec': 10582656},
             {'Z0': {'85344': 1}, 'INFsec': {'82677': 128}},
             129, 10668000, 85344),
    }
    for d, (ch, percls, dst, infon, non) in sorted(decl128_par4.items()):
        per, total, INF_on, N_on = heavy_par4(gf128, d)
        cc, pc = classify_perlines(gf128, d, per)
        got = (cc, {c2: {str(k): v for k, v in hh.items()} for c2, hh in pc.items()},
               len(per), INF_on, N_on)
        want = (ch, percls, dst, infon, non)
        chk('V9-h7-d%d-par4' % d, got == want, {'got': got, 'want': want})

    out['status'] = 'ALL_PASS' if out['fail'] == 0 else 'FAIL'
    with open('out/verify_monomial_delta.json', 'w') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print('verify:', out['status'], 'ok=%d fail=%d' % (out['ok'], out['fail']))
    sys.exit(0 if out['fail'] == 0 else 1)

if __name__ == '__main__':
    main()
