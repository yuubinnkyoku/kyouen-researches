#!/usr/bin/env python3
# K1428 independent verifier (Python; no code sharing with the JS side).
# Fields: q=5,7 as integers mod q; GF(9)=GF(3)[t]/(t^2+1) as pairs (c0,c1).
# Checks:
#  V1  t-cap census (t=3,4,5) at q=5,7,9. Method: DFS to depth 4 over point ids
#      with big-int forbidden masks, then #5-caps = (sum over 4-caps of the
#      number of allowed extensions)/5. This extension-count identity is a
#      different algorithm from the JS full DFS to depth 5.
#  V2  conic census (N_0,N_1,N_2) at q=5,7,9. Criterion at q=5,7: zero-set
#      size q+1 AND no zero with vanishing gradient (no determinant used).
#      At q=9 a determinant prefilter reduces the work; every surviving form
#      is then re-decided by the same zero-set/gradient criterion (disclosed).
#  V3  multiplicity lemma on deterministic caps: m3=(q-1)^2, m4=q-2, m5=1,
#      counted by brute force over normalized forms with the V2 criterion.
#  V4  closed-form arithmetic + published anchors (K1422/K1423/K1427).
#  V5  NC witnesses from out/nc_probe_q9.json: cap property, completeness, u,
#      non-conic membership; joint structure at t=8.
# ALL_OK iff every check passes. Writes out/verify_k1428_out.json.
import json, itertools, os, sys

def make_field(q):
    if q in (5, 7):
        return dict(q=q, one=1, Z=0,
                    add=lambda a, b: (a + b) % q,
                    sub=lambda a, b: (a - b) % q,
                    mul=lambda a, b: (a * b) % q,
                    inv=lambda a: pow(a, q - 2, q),
                    elems=list(range(q)), isz=lambda a: a % q == 0,
                    enc=lambda e: e, dec=lambda v: v)
    if q == 9:
        add = lambda a, b: ((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)
        sub = lambda a, b: ((a[0] - b[0]) % 3, (a[1] - b[1]) % 3)
        mul = lambda a, b: ((a[0] * b[0] + 2 * a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3)
        inv = lambda a: ((1 if (a[0] * a[0] + a[1] * a[1]) % 3 == 1 else 2) * a[0] % 3,
                         ((1 if (a[0] * a[0] + a[1] * a[1]) % 3 == 1 else 2) * (-a[1])) % 3)
        return dict(q=q, one=(1, 0), Z=(0, 0), add=add, sub=sub, mul=mul, inv=inv,
                    elems=[(a, b) for a in range(3) for b in range(3)],
                    isz=lambda a: a == (0, 0),
                    enc=lambda e: 3 * e[0] + e[1], dec=lambda v: (v // 3, v % 3))
    raise ValueError(q)

def build_lines(F):
    q, els, add, mul = F['q'], F['elems'], F['add'], F['mul']
    lines = set()
    for m in els:
        for b in els:
            lines.add(frozenset((x, add(mul(m, x), b)) for x in els))
    for c in els:
        lines.add(frozenset((c, y) for y in els))
    assert len(lines) == q * (q + 1)
    for L in lines:
        assert len(L) == q
    return lines

# ---------------- V1 ----------------
def census_v1(F):
    q = F['q']; els = F['elems']; n = q * q
    idx = {e: i for i, e in enumerate(els)}
    lines = build_lines(F)
    lmasks = []
    pair_line = {}
    for L in lines:
        ids = [idx[y] * q + idx[x] for (x, y) in L]
        m = 0
        for i in ids: m |= 1 << i
        lmasks.append(m)
        for a, b in itertools.combinations(sorted(ids), 2):
            pair_line[(a, b)] = m
    counts = {1: n, 2: n * (n - 1) // 2 - q * (q + 1) * (q * (q - 1) // 2)}
    counts[3] = 0; counts[4] = 0; ext_sum = 0
    S = []
    def dfs(last, forb):
        nonlocal ext_sum
        depth = len(S)
        for p in range(last + 1, n):
            if (forb >> p) & 1: continue
            nf = forb
            for s in S:
                nf |= pair_line[(min(p, s), max(p, s))]
            S.append(p)
            d = len(S)
            if d == 3: counts[3] += 1
            elif d == 4:
                counts[4] += 1
                ext_sum += n - nf.bit_count()  # nf contains S and all 3-collinear points
            elif d < 4:
                pass
            if len(S) < 4:
                dfs(p, nf)
            S.pop()
    dfs(-1, 0)
    assert ext_sum % 5 == 0
    counts[5] = ext_sum // 5
    return counts

# ---------------- V2 ----------------
def projective_points(F):
    q, els, one, Z = F['q'], F['elems'], F['one'], F['Z']
    pts = [(x, y, one) for x in els for y in els] + [(t, one, Z) for t in els] + [(one, Z, Z)]
    assert len(pts) == q * q + q + 1
    return pts

def form_zeros(F, co, pts):
    add, mul, isz = F['add'], F['mul'], F['isz']
    zs = []
    for p in pts:
        x, y, z = p
        s = F['Z']
        for c, m in zip(co, [mul(x, x), mul(y, y), mul(z, z), mul(x, y), mul(x, z), mul(y, z)]):
            s = add(s, mul(c, m))
        if isz(s): zs.append(p)
    return zs

def gradient(F, co, p):
    a, b, c, d, e, f = co
    x, y, z = p
    add, mul, isz, Z, one = F['add'], F['mul'], F['isz'], F['Z'], F['one']
    TWO = add(one, one)
    def t2(v): return mul(TWO, v)
    gx = add(add(t2(mul(a, x)), mul(d, y)), mul(e, z))
    gy = add(add(t2(mul(b, y)), mul(d, x)), mul(f, z))
    gz = add(add(t2(mul(c, z)), mul(e, x)), mul(f, y))
    return (gx, gy, gz)

def is_nonsingular_conic(F, co, pts, zs=None):
    # criterion: |Z| = q+1 and no zero of the curve has vanishing gradient
    q = F['q']
    zs = form_zeros(F, co, pts) if zs is None else zs
    if len(zs) != q + 1: return False, zs
    for p in zs:
        if gradient(F, co, p) == (F['Z'], F['Z'], F['Z']): return False, zs
    return True, zs

def det3(F, co):
    add, sub, mul, inv, one = F['add'], F['sub'], F['mul'], F['inv'], F['one']
    TWO = add(one, one); i2 = inv(TWO)
    a, b, c = co[0], co[1], co[2]
    d, e, f = mul(co[3], i2), mul(co[4], i2), mul(co[5], i2)
    t1 = mul(a, sub(mul(b, c), mul(f, f)))
    t2 = mul(d, sub(mul(d, c), mul(f, e)))
    t3 = mul(e, sub(mul(d, f), mul(b, e)))
    return add(sub(t1, t2), t3)

def conic_enum_v2(F, use_det_prefilter):
    q, els, one, isz = F['q'], F['elems'], F['one'], F['isz']
    pts = projective_points(F)
    infZ = F['Z']
    nform = 0; nconic = 0; N = [0, 0, 0]; pref_rejected_conics = 0
    for co in itertools.product(els, repeat=6):
        first = next((i for i, v in enumerate(co) if not isz(v)), None)
        if first is None or co[first] != one: continue
        nform += 1
        if use_det_prefilter:
            if isz(det3(F, co)): continue
        ok, zs = is_nonsingular_conic(F, co, pts)
        if not ok:
            continue
        nconic += 1
        ninf = sum(1 for p in zs if p[2] == infZ)
        assert ninf <= 2
        N[ninf] += 1
    return nform, nconic, N

# ---------------- V3 ----------------
def multiplicity_v3(F, pts_xy, expect):
    q, els, one, isz = F['q'], F['elems'], F['one'], F['isz']
    pts3 = projective_points(F)
    cap = [(x, y, one) for (x, y) in pts_xy]
    add, mul = F['add'], F['mul']
    cnt = 0
    for co in itertools.product(els, repeat=6):
        first = next((i for i, v in enumerate(co) if not isz(v)), None)
        if first is None or co[first] != one: continue
        # early reject: vanish on all cap points
        ok = True
        for p in cap:
            x, y, z = p
            s = F['Z']
            for c, m in zip(co, [mul(x, x), mul(y, y), mul(z, z), mul(x, y), mul(x, z), mul(y, z)]):
                s = add(s, mul(c, m))
            if not isz(s): ok = False; break
        if not ok: continue
        good, zs = is_nonsingular_conic(F, co, pts3)
        if good: cnt += 1
    return cnt, cnt == expect

# ---------------- V4 ----------------
def C(n, k):
    if k < 0 or k > n: return 0
    r = 1
    for i in range(k): r = r * (n - i) // (i + 1)
    return r

def perT(q):
    return [q**3 * (q - 1)**2 // 2, q**2 * (q * q - 1), (q + 1) * q**3 * (q - 1) // 2]

def conic_count(q, t):
    N = perT(q)
    return N[0] * C(q + 1, t) + N[1] * C(q, t) + N[2] * C(q - 1, t)

# ---------------- V5 ----------------
def witness_checks(F, w_ids):
    q = F['q']
    dec = F['dec']
    pts = [(dec(p % q), dec(p // q)) for p in w_ids]
    lines = build_lines(F)
    okcap = all(sum(1 for p in pts if p in L) <= 2 for L in lines)
    # conic containment
    co = conic_through5(F, pts[:5])
    contained = None
    if co is not None:
        contained = all(is_on(F, co, p) for p in pts[5:])
    # completeness
    marked = set(pts)
    ps = set(pts)
    for L in lines:
        c = sum(1 for p in ps if p in L)
        if c >= 2: marked |= set(L)
    allpts = {(x, y) for x in F['elems'] for y in F['elems']}
    comp = allpts <= marked
    # u
    dirs = set()
    for (x1, y1), (x2, y2) in itertools.combinations(pts, 2):
        dx = F['sub'](x2, x1); dy = F['sub'](y2, y1)
        if not F['isz'](dx): dirs.add(('m', F['mul'](F['inv'](dx), dy)))
        else: dirs.add(('V',))
    u = (q + 1) - len(dirs)
    return okcap, contained, comp, u

def conic_through5(F, pts5):
    add, sub, mul, inv, isz, one, Z = F['add'], F['sub'], F['mul'], F['inv'], F['isz'], F['one'], F['Z']
    rows = [[mul(x, x), mul(y, y), one, mul(x, y), x, y] for (x, y) in pts5]
    m = [r[:] for r in rows]
    piv = []; row = 0
    for col in range(6):
        sel = next((i for i in range(row, 5) if not isz(m[i][col])), -1)
        if sel == -1: continue
        m[row], m[sel] = m[sel], m[row]
        iv = inv(m[row][col])
        m[row] = [mul(v, iv) for v in m[row]]
        for i in range(5):
            if i != row and not isz(m[i][col]):
                f = m[i][col]
                m[i] = [sub(m[i][j], mul(f, m[row][j])) for j in range(6)]
        piv.append(col); row += 1
    if len(piv) != 5: return None
    free = [c for c in range(6) if c not in piv]
    v = [Z] * 6
    v[free[0]] = one
    for r in range(len(piv) - 1, -1, -1):
        val = Z
        for fc in free: val = add(val, mul(m[r][fc], v[fc]))
        v[piv[r]] = sub(Z, val)
    return v

def is_on(F, co, p):
    add, mul, isz, one = F['add'], F['mul'], F['isz'], F['one']
    x, y = p
    s = F['Z']
    for c, m in zip(co, [mul(x, x), mul(y, y), one, mul(x, y), x, y]):
        s = add(s, mul(c, m))
    return isz(s)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = {'checks': [], 'ALL_OK': True}
    def chk(name, ok, detail=''):
        out['checks'].append({'name': name, 'ok': bool(ok), 'detail': str(detail)})
        if not ok: out['ALL_OK'] = False
        print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + str(detail) if detail else ''))

    exp = {5: {3: 2000, 4: 6500, 5: 6600},
           7: {3: 16464, 4: 127596, 5: 444528},
           9: {3: 77760, 4: 1108080, 5: 8328096}}
    js_census = json.load(open(os.path.join(here, 'out/census_caps.json')))
    for q in (5, 7, 9):
        F = make_field(q)
        counts = census_v1(F)
        for t in (3, 4, 5):
            chk(f'V1 q={q} #{t}-caps', counts[t] == exp[q][t], f'py={counts[t]} expected={exp[q][t]}')
            js = js_census['results']['q%d' % q]['counts_by_size'][str(t)]
            chk(f'V1 q={q} #{t}-caps JS match', js == counts[t], f'js={js} py={counts[t]}')
        d3 = C(q * q, 3) - q * (q + 1) * C(q, 3)
        chk(f'V1 q={q} direct-3caps', d3 == counts[3], f'{d3} vs {counts[3]}')
        print(f'-- q={q} V1 done', flush=True)

    js_conic = json.load(open(os.path.join(here, 'out/conic_enum.json')))
    for q in (5, 7, 9):
        F = make_field(q)
        prefilter = (q == 9)
        nform, nconic, N = conic_enum_v2(F, prefilter)
        Nf = perT(q)
        chk(f'V2 q={q} N_i', N == Nf, f'py={N} closedform={Nf} (prefilter={prefilter})')
        chk(f'V2 q={q} total = q^5-q^2', nconic == q**5 - q**2, f'{nconic}')
        js = js_conic['results']['q%d' % q]
        chk(f'V2 q={q} JS match', [js['N_external'], js['N_tangent'], js['N_secant']] == N)
        print(f'-- q={q} V2 done', flush=True)

    for q in (5, 7, 9):
        F = make_field(q)
        one, Z = F['one'], F['Z']
        cap3 = [(Z, Z), (one, Z), (Z, one)]
        cnt, ok = multiplicity_v3(F, cap3, (q - 1) ** 2)
        chk(f'V3 q={q} m3', ok, f'count={cnt} expected={(q-1)**2}')
        cap4 = cap3 + [(one, one)]
        cnt, ok = multiplicity_v3(F, cap4, q - 2)
        chk(f'V3 q={q} m4', ok, f'count={cnt} expected={q-2}')
        cap5 = [(x, F['mul'](x, x)) for x in F['elems'][:5]]
        cnt, ok = multiplicity_v3(F, cap5, 1)
        chk(f'V3 q={q} m5', ok, f'count={cnt} expected=1')
        print(f'-- q={q} V3 done', flush=True)

    anchors = [
        ('q=5 #5-caps = 6600 (K1423 census)', conic_count(5, 5), 6600),
        ('q=5 #6-caps = 1000 (K1423 census)', conic_count(5, 6), 1000),
        ('q=7 conic(6) = 197568 (K1427 Thm C)', conic_count(7, 6), 197568),
        ('q=7 #7-caps = 51744 (K1427 census)', conic_count(7, 7), 51744),
        ('q=7 #8-caps = 6174 (K1423/K1427)', conic_count(7, 8), 6174),
        ('q=11 #11-caps = 813120 (K1422)', conic_count(11, 11), 813120),
        ('q=11 #12-caps = 66550 (K1422)', conic_count(11, 12), 66550),
    ]
    for name, got, e in anchors:
        chk('V4 ' + name, got == e, f'{got}')
    for q in (5, 7, 9, 11):
        c3, c4 = conic_count(q, 3), conic_count(q, 4)
        chk(f'V4 q={q} 3-caps divisibility', c3 % (q - 1) ** 2 == 0, f'{c3//(q-1)**2}')
        chk(f'V4 q={q} 4-caps divisibility', c4 % (q - 2) == 0, f'{c4//(q-2)}')
    chk('V4 NC_6(7) = 263424', 460992 - conic_count(7, 6) == 263424)
    N7 = perT(7)
    chk('V4 q=7 E6+P6 = 189336', N7[0] * C(8, 6) + N7[1] * C(7, 6) == 189336,
        f'{N7[0]*C(8,6)+N7[1]*C(7,6)}')

    probe = json.load(open(os.path.join(here, 'out/nc_probe_q9.json')))
    F9 = make_field(9)
    for t in ('t6', 't7', 't8'):
        rec = probe['results'][t]
        w = rec['witness']
        okcap, contained, comp, u = witness_checks(F9, w)
        chk(f'V5 {t} witness cap', okcap)
        chk(f'V5 {t} witness nonconic', contained is False, f'contained={contained}')
        chk(f'V5 {t} witness complete', comp == rec['witness_complete']['complete'], f'py={comp} js={rec["witness_complete"]["complete"]}')
        chk(f'V5 {t} witness u', u == rec['witness_u'], f'py={u} js={rec["witness_u"]}')
    j = probe['results']['t8']['joint_nc_conic_complete_u']
    nc_keys = [k for k in j if k.startswith('NC')]
    chk('V5 t8 sampled NC 8-caps all complete u0', nc_keys == ['NC_comp1_u0'], f'{nc_keys}')

    json.dump(out, open(os.path.join(here, 'out/verify_k1428_out.json'), 'w'), indent=2)
    print('ALL_OK', out['ALL_OK'])

if __name__ == '__main__':
    main()
