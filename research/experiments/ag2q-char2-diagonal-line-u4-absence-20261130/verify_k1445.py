# K1445 independent verifier.
# GF(2^h) implemented via carry-less multiplication (bitwise, no log/exp tables)
# -- independent of the probe's exp/log implementation.
import itertools, json, sys

CLPOLY = {2:0b111, 3:0b1011, 4:0b10011, 5:0b100101, 6:0b1000011, 7:0b10001001, 8:0b100011101}

def clmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        b >>= 1
    return r

class GF2h:
    def __init__(self, h):
        self.h = h; self.n = 1 << h; self.poly = CLPOLY[h]
    def mul(self, a, b):
        r = clmul(a, b)
        # reduce mod poly (degree h)
        while r >= self.n:
            shift = r.bit_length() - (self.h + 1)
            r ^= self.poly << shift
        return r
    def inv(self, a):
        assert a != 0
        # a^(n-2) by repeated squaring
        result = 1; base = a; e = self.n - 2
        while e:
            if e & 1: result = self.mul(result, base)
            base = self.mul(base, base); e >>= 1
        assert self.mul(result, a) == 1
        return result
    def tr(self, a):
        r = 0; x = a
        for _ in range(self.h):
            r ^= x; x = self.mul(x, x)
        return r

checks = {}
def chk(name, val):
    checks[name] = bool(val)
    print(("PASS " if val else "FAIL ") + name, flush=True)

def PG(g):
    def cross(p, q):
        return (g.mul(p[1], q[2]) ^ g.mul(p[2], q[1]),
                g.mul(p[2], q[0]) ^ g.mul(p[0], q[2]),
                g.mul(p[0], q[1]) ^ g.mul(p[1], q[0]))
    def on(p, l):
        return (g.mul(l[0], p[0]) ^ g.mul(l[1], p[1]) ^ g.mul(l[2], p[2])) == 0
    return cross, on

# ---------- V1: field sanity ----------
def V1():
    ok = True
    for h in [2, 3, 4, 5, 6, 7, 8]:
        g = GF2h(h); q = g.n
        for a in range(q):
            for b in range(q):
                for c in range(0, q, 7):   # subsample third operand
                    if g.mul(g.mul(a, b), c) != g.mul(a, g.mul(b, c)): ok = False
                    if g.mul(a, b ^ c) != (g.mul(a, b) ^ g.mul(a, c)): ok = False
        for a in range(1, q):
            if g.mul(a, g.inv(a)) != 1: ok = False
    chk('V1_field_sanity', ok)
V1()

# ---------- V2: frame quadrangle (e1,e2,e3,(1,1,1)) diagonal line ----------
def V2():
    # char 2: diagonal points (1,1,0),(1,0,1),(0,1,1) lie on X+Y+Z=0
    P1, P2, P3 = (1, 1, 0), (1, 0, 1), (0, 1, 1)
    ok2 = all((x + y + z) % 2 == 0 for (x, y, z) in [P1, P2, P3])
    # odd p: on X-Y-Z? (1,1,0): 0; (1,0,1): 0; (0,1,1): -2 != 0 mod p odd
    okodd = all((x - y - z) % p != 0 for p in [3, 5, 7, 11] for (x, y, z) in [(0, 1, 1)])
    # also verify via generic projective code in GF(8) that the frame gives these diagonal points
    g = GF2h(3); cross, on = PG(g)
    S = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    def crosspts(S):
        D1 = cross(cross(S[0], S[1]), cross(S[2], S[3]))
        D2 = cross(cross(S[0], S[2]), cross(S[1], S[3]))
        D3 = cross(cross(S[0], S[3]), cross(S[1], S[2]))
        return D1, D2, D3
    D1, D2, D3 = crosspts(S)
    def norm(P):
        for i in range(3):
            if P[i] != 0:
                iv = g.inv(P[i]); return tuple(g.mul(x, iv) for x in P)
        return P
    okframe = norm(D1) == (1, 1, 0) and norm(D2) == (1, 0, 1) and norm(D3) == (0, 1, 1)
    l = cross(D1, D2)
    okcol = on(D3, l) and norm(l) == (1, 1, 1)
    chk('V2_frame_diag_line_char2', ok2 and okframe and okcol)
    chk('V2_odd_frame_noncollinear', okodd)
V2()

# ---------- V3: external chart exhaustive (all c) ----------
def V3():
    res = {}
    allok_h2 = True; allok_spec = True; allok_u3 = True; allok_cnt = True
    for h in [3, 4]:
        g = GF2h(h); cross, on = PG(g); q = g.n
        for c in range(q):
            if g.tr(c) != 1: continue
            l = (1, 1, c)
            pts = [(g.mul(t, t), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]
            hist = {}; held2 = 0; u4 = 0; held3 = 0; u3bad = 0; ubad = 0
            casehist = {}
            for S in itertools.combinations(range(len(pts)), 4):
                P = [pts[i] for i in S]
                D1 = cross(cross(P[0], P[1]), cross(P[2], P[3]))
                D2 = cross(cross(P[0], P[2]), cross(P[1], P[3]))
                D3 = cross(cross(P[0], P[3]), cross(P[1], P[2]))
                held = sum(1 for D in (D1, D2, D3) if on(D, l))
                hist[held] = hist.get(held, 0) + 1
                if held == 2: held2 += 1
                if held == 3:
                    held3 += 1
                    dl = cross(D1, D2)
                    # dl proportional to l
                    if cross(dl, l) != (0, 0, 0): u3bad += 1
                # u by distinct directions
                dirs = set()
                for i, j in itertools.combinations(range(4), 2):
                    pt = cross(cross(P[i], P[j]), l)
                    assert pt != (0, 0, 0)
                    k = next(t for t in range(3) if pt[t] != 0)
                    iv = g.inv(pt[k])
                    dirs.add(tuple(g.mul(x, iv) for x in pt))
                if len(dirs) != 6 - held: ubad += 1
                if len(dirs) == 4: u4 += 1
                # case spectra
                kind = tuple('f' if pts[i][2] == 1 else ('I' if pts[i] == (1, 0, 0) else 'N') for i in S)
                key = ''.join(sorted(kind))
                casehist.setdefault(key, {})
                casehist[key][held] = casehist[key].get(held, 0) + 1
            cnt_ok = (held3 == ((q + 1) // 3)) if h % 2 == 1 else (held3 == 0)
            res[f'q{q}_c{c}'] = dict(hist=hist, held2=held2, u4=u4, held3=held3,
                                    u3bad=u3bad, ubad=ubad, case=casehist, cnt_ok=cnt_ok)
            allok_h2 &= (held2 == 0 and u4 == 0 and ubad == 0)
            allok_u3 &= (u3bad == 0)
            allok_cnt &= cnt_ok
            for key, hh in casehist.items():
                allowed = {'ffff': {0, 1}, 'Ifff': {0, 1}, 'Nfff': {0, 1, 3}, 'INff': {0, 1, 3}}[''.join(sorted(key))]
                if not set(hh) <= allowed: allok_spec = False
    chk('V3_external_held2_u4_zero', allok_h2)
    chk('V3_external_case_spectra', allok_spec)
    chk('V3_u3_iff_diagline', allok_u3)
    chk('V3_count3_closed_form', allok_cnt)
    return res
V3res = V3()

# ---------- V4: lambda labels vs diagonal points ----------
def V4():
    bad = 0
    for h in [3, 4]:
        g = GF2h(h); cross, on = PG(g); q = g.n
        for c in range(q):
            if g.tr(c) != 1: continue
            l = (1, 1, c)
            F = [(g.mul(t, t), t, 1) for t in range(q)]
            INF = (1, 0, 0); N = (0, 1, 0)
            pts = F + [INF, N]
            def lab(p, qq):
                fin_p = p in F; fin_q = qq in F
                if fin_p and fin_q:
                    s = p[1]; t = qq[1]; den = s ^ t ^ 1
                    if den == 0: return 'INF'
                    return g.mul(g.mul(s, t) ^ c, g.inv(den))
                if (fin_p and qq == N) or (fin_q and p == N):
                    s = p[1] if fin_p else qq[1]
                    return g.mul(s, s) ^ c
                if (fin_p and qq == INF) or (fin_q and p == INF):
                    return p[1] if fin_p else qq[1]
                return 'INF'  # INF-N
            for S in itertools.combinations(range(len(pts)), 4):
                P = [pts[i] for i in S]
                D = [cross(cross(P[0], P[1]), cross(P[2], P[3])),
                     cross(cross(P[0], P[2]), cross(P[1], P[3])),
                     cross(cross(P[0], P[3]), cross(P[1], P[2]))]
                heldD = sum(1 for d in D if on(d, l))
                L = {}
                for i, j in itertools.combinations(range(4), 2):
                    L[(i, j)] = lab(P[i], P[j])
                heldL = sum(1 for (i1, j1), (i2, j2) in
                            [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
                            if L[(i1, j1)] == L[(i2, j2)])
                if heldD != heldL: bad += 1
    chk('V4_label_equiv_diagonal', bad == 0)
V4()

# ---------- V5: full deterministic ffff sum identity, all tuples q=8 ----------
def V5():
    g = GF2h(3); q = g.n
    bad = 0
    for a in range(q):
        for b in range(q):
            for d in range(q):
                for e in range(q):
                    for c in range(q):
                        E1 = g.mul(g.mul(a, b) ^ c, d ^ e ^ 1) ^ g.mul(g.mul(d, e) ^ c, a ^ b ^ 1)
                        E2 = g.mul(g.mul(a, d) ^ c, b ^ e ^ 1) ^ g.mul(g.mul(b, e) ^ c, a ^ d ^ 1)
                        if (E1 ^ E2) != g.mul(a ^ e, b ^ d): bad += 1
    chk('V5_ffff_sum_identity_full_q8', bad == 0)
V5()

# ---------- V6: odd characteristic exhaustive, p=5,7 ----------
def V6():
    res = {}
    ok_nc = True; ok_u4 = True
    for p in [5, 7]:
        def m(a, b): return a * b % p
        def cross2(u, v):
            return ((m(u[1], v[2]) - m(u[2], v[1])) % p,
                    (m(u[2], v[0]) - m(u[0], v[2])) % p,
                    (m(u[0], v[1]) - m(u[1], v[0])) % p)
        def on2(pt, l):
            return (m(l[0], pt[0]) + m(l[1], pt[1]) + m(l[2], pt[2])) % p == 0
        allpts = [(x, y, z) for x in range(p) for y in range(p) for z in range(p) if (x, y, z) != (0, 0, 0)]
        # normalize duplicates
        seen = set(); pts = []
        for P in allpts:
            for i in range(3):
                if P[i]:
                    iv = pow(P[i], p - 2, p)
                    Q = tuple(m(x, iv) for x in P)
                    if Q not in seen:
                        seen.add(Q); pts.append(Q)
                    break
        lines = [(a, b, cc) for a in range(p) for b in range(p) for cc in range(p) if (a, b, cc) != (0, 0, 0)]
        seenl = set(); lns = []
        for L in lines:
            for i in range(3):
                if L[i]:
                    iv = pow(L[i], p - 2, p)
                    M = tuple(m(x, iv) for x in L)
                    if M not in seenl:
                        seenl.add(M); lns.append(M)
                    break
        col = 0; quadr = 0; u4 = 0; witness = None
        for S in itertools.combinations(pts, 4):
            bad = False
            for (i, j, k) in itertools.combinations(range(4), 3):
                if on2(S[i], cross2(S[j], S[k])): bad = True; break
            if bad: continue
            D1 = cross2(cross2(S[0], S[1]), cross2(S[2], S[3]))
            D2 = cross2(cross2(S[0], S[2]), cross2(S[1], S[3]))
            D3 = cross2(cross2(S[0], S[3]), cross2(S[1], S[2]))
            if (0, 0, 0) in (D1, D2, D3): continue
            quadr += 1
            if on2(D3, cross2(D1, D2)): col += 1
            for l in lns:
                if any(on2(s, l) for s in S): continue
                held = sum(1 for D in (D1, D2, D3) if on2(D, l))
                if held == 2:
                    u4 += 1
                    if witness is None: witness = (S, l)
        res[p] = dict(quadrangles=quadr, collinear_diag=col, u4_configs=u4, witness=witness)
        ok_nc &= (col == 0 and quadr > 0)
        ok_u4 &= (u4 > 0 and witness is not None)
    chk('V6_odd_diag_never_collinear_exhaustive', ok_nc)
    chk('V6_odd_u4_exists_exhaustive', ok_u4)
    return res
V6res = V6()

# ---------- V8: universal u=5 witness {P(0),P(c),INF,N} for external h even ----------
def V8():
    ok = True
    for h in [2, 4, 6, 8]:
        g = GF2h(h); cross, on = PG(g); q = g.n
        assert h % 2 == 0
        c = next(cc for cc in range(q) if g.tr(cc) == 1)
        # proof-side conditions
        ok &= (c != 0) and (c != 1) and (g.mul(c, c) ^ c) != 0 and (c != 1)
        S = [(0, 0, 1), (g.mul(c, c), c, 1), (1, 0, 0), (0, 1, 0)]
        l = (1, 1, c)
        D1 = cross(cross(S[0], S[1]), cross(S[2], S[3]))
        D2 = cross(cross(S[0], S[2]), cross(S[1], S[3]))
        D3 = cross(cross(S[0], S[3]), cross(S[1], S[2]))
        held = sum(1 for D in (D1, D2, D3) if on(D, l))
        ok &= (held == 1)
    # h=2 exhaustive external charts: held2=0 and minDet=5 (max_u(4)=q-4=0)
    g = GF2h(2); cross, on = PG(g); q = 4
    for c in range(q):
        if g.tr(c) != 1: continue
        l = (1, 1, c)
        pts = [(g.mul(t, t), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]
        h2 = 0; mx = 0
        for S in itertools.combinations(pts, 4):
            D1 = cross(cross(S[0], S[1]), cross(S[2], S[3]))
            D2 = cross(cross(S[0], S[2]), cross(S[1], S[3]))
            D3 = cross(cross(S[0], S[3]), cross(S[1], S[2]))
            held = sum(1 for D in (D1, D2, D3) if on(D, l))
            h2 += (held == 2); mx = max(mx, held)
        ok &= (h2 == 0 and (6 - mx) == 5)  # minDet=5 -> max_u(4)=q+1-5=0=q-4
    chk('V8_external_heven_u5_witness_and_q4_exhaustive', ok)
V8()

# ---------- V7: cross-check probe JSON (deterministic parts) ----------
def V7():
    probe = json.load(open('out/probe_k1445.json'))
    ok = True
    # P3 exhaustive q=8,16 all c
    for k, v in probe['data']['P3'].items():
        if k == 'q32_first_c': continue
        if k not in V3res: ok = False; continue
        w = V3res[k]
        wh = {str(a_): b_ for a_, b_ in w['hist'].items()}
        if w['held2'] != v['held2'] or w['u4'] != v['u4'] or w['held3'] != v['held3'] or wh != v['hist']:
            ok = False
    # P7 secant/tangent deterministic: verifier recomputes q=8,16 and compares hist
    g = GF2h(3); cross, on = PG(g); q = 8
    F = [(g.mul(t, t), t, 1) for t in range(q)]
    pts = F + [(1, 0, 0), (0, 1, 0)]
    def chart_held(l):
        chart = [p for p in pts if not on(p, l)]
        hist = {}
        for S in itertools.combinations(chart, 4):
            D1 = cross(cross(S[0], S[1]), cross(S[2], S[3]))
            D2 = cross(cross(S[0], S[2]), cross(S[1], S[3]))
            D3 = cross(cross(S[0], S[3]), cross(S[1], S[2]))
            held = sum(1 for D in (D1, D2, D3) if on(D, l))
            hist[held] = hist.get(held, 0) + 1
        return hist
    ph = probe['data']['P7']['q8_secant']['hist']
    ok &= ({str(a_): b_ for a_, b_ in chart_held((1, 1, 0)).items()} == ph)
    pk = [k for k in probe['data']['P7'] if k.startswith('q8_tangent')]
    for k in pk:
        l = probe['data']['P7'][k]['line']
        ok &= ({str(a_): b_ for a_, b_ in chart_held(tuple(l)).items()} == probe['data']['P7'][k]['hist'])
    # checks all true in probe
    ok &= all(probe['checks'].values()) and probe['all_ok']
    chk('V7_probe_crosscheck', ok)
V7()

summary = dict(checks=checks, all_ok=all(checks.values()),
               V3=V3res, V6=V6res)
import os
os.makedirs('out', exist_ok=True)
json.dump(summary, open('out/verify_k1445.json', 'w'), indent=1)
print('ALL_OK=', all(checks.values()))
sys.exit(0 if all(checks.values()) else 1)
