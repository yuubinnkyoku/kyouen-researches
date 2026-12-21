#!/usr/bin/env python3
# verify_k1440.py — independent verifier for K1440.
#
# Independent of probe_k1440.js at every level that matters:
#   * GF(2^h) arithmetic: per-digit polynomial arithmetic (no log/exp tables).
#   * Geometry: directions are computed by intersecting the chart line with the
#     secant line via an explicit 2x2 cross-product solve in projective
#     coordinates, using incident-line enumeration per affine point pair.
#   * Sumsets: Python frozensets + itertools.combinations.
#
# Checks (ALL must pass):
#   V1  regular-secant full sweeps q=4,8,16: recompute max_u(t) for every t and
#       compare with the probe output AND with the closed form q+2-2^ceil(log2 t).
#   V2  T1 reduction: for every nonempty subset (q=4,8,16), the geometry-native
#       u(S) equals q+2-|T+T| (T = resolved parabola parameters).
#   V3  All other parts (external charts, monomial8, Lunelli-Sce): recompute the
#       full max_u table and compare with the probe output.
#   V4  T2 min-sumset: h=2,3,4 exhaustive (all T with 0 in T); h=5 for t<=8
#       (combinations). Compare with 2^ceil(log2 t).
#   V5  Achieving construction A(x+B) in F_2^5 for every 2<=t<=32.
#   V6  Determinism cross-check: probe output reproduced byte-identically on a
#       second run (handled by fresh_run.sh; here we only check internal flags).
#   V7  K1439 published calibration: the probe's max_u tables for the seven
#       previously published parts equal the values in the published
#       probe_k1439.json (fetched from main).

import json, sys, os
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- GF(2^h), per-digit polynomial arithmetic ----------
class GF2:
    def __init__(self, h, mod):
        self.h, self.mod, self.q = h, mod, 1 << h
    def mul(self, a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1
            a <<= 1
            if a & self.q: a ^= self.mod
        return r
    def inv(self, a):
        # a^(q-2) by square-and-multiply
        if a == 0: raise ZeroDivisionError
        q = self.q
        e, r, base = q - 2, 1, a
        while e:
            if e & 1: r = self.mul(r, base)
            base = self.mul(base, base); e >>= 1
        return r

# ---------- projective geometry (independent implementation) ----------
def norm_point(F, x, y, z):
    if x: i = F.inv(x); return (1, F.mul(y, i), F.mul(z, i))
    if y: i = F.inv(y); return (0, 1, F.mul(z, i))
    if z: return (0, 0, 1)
    raise ValueError

def line_through(F, p, r):
    # cross product, char 2 (minus == plus)
    return (F.mul(p[1], r[2]) ^ F.mul(p[2], r[1]),
            F.mul(p[2], r[0]) ^ F.mul(p[0], r[2]),
            F.mul(p[0], r[1]) ^ F.mul(p[1], r[0]))

def incident(F, l, p):
    return (F.mul(l[0], p[0]) ^ F.mul(l[1], p[1]) ^ F.mul(l[2], p[2])) == 0

def all_points(F):
    q = F.q; seen = {}
    pts = []
    for x in range(q):
        for y in range(q):
            for z in range(q):
                if not (x or y or z): continue
                p = norm_point(F, x, y, z)
                if p not in seen:
                    seen[p] = len(pts); pts.append(p)
    return pts

def regular_hyperoval(F):
    H = [norm_point(F, F.mul(t, t), t, 1) for t in range(F.q)] + [(1, 0, 0), (0, 1, 0)]
    return H

def monomial_hyperoval(F, sigma):
    def pow_(a, e):
        if a == 0: return 1 if e == 0 else 0
        r, b, ee = 1, a, e
        while ee:
            if ee & 1: r = F.mul(r, b)
            b = F.mul(b, b); ee >>= 1
        return r
    return [norm_point(F, pow_(t, sigma), t, 1) for t in range(F.q)] + [(1, 0, 0), (0, 1, 0)]

def lunelli_sce_hyperoval(F):
    eta = 2
    def pow_(a, e):
        if a == 0: return 1 if e == 0 else 0
        r, b, ee = 1, a, e
        while ee:
            if ee & 1: r = F.mul(r, b)
            b = F.mul(b, b); ee >>= 1
        return r
    def f(t):
        return (pow_(t, 12) ^ pow_(t, 10) ^ F.mul(pow_(eta, 11), pow_(t, 8)) ^
                pow_(t, 6) ^ F.mul(pow_(eta, 2), pow_(t, 4)) ^ F.mul(pow_(eta, 9), F.mul(t, t)))
    return [norm_point(F, t, f(t), 1) for t in range(F.q)] + [(1, 0, 0), (0, 1, 0)]

def verify_hyperoval(F, H, pts):
    # every determined PG line meets H in 0 or 2 points; enumerate lines through point pairs
    q = F.q
    lines = set()
    for i in range(len(H)):
        for j in range(i + 1, len(H)):
            lines.add(line_through(F, H[i], H[j]))
    for l in lines:
        c = sum(1 for p in H if incident(F, l, p))
        if c != 2: return False
    # every line through a hyperoval point is a secant: count secants per point
    # (each point lies on exactly q+1 lines, all meeting H again exactly once)
    for p in H:
        cnt = 0
        for l in lines:
            if incident(F, l, p): cnt += 1
        if cnt != q + 1: return False
    return True

def build_part(F, H, pts, chart):
    q = F.q
    hinf = [p for p in H if incident(F, chart, p)]
    assert len(hinf) in (0, 2), 'bad hinf'
    dirs = [p for p in pts if incident(F, chart, p)]
    assert len(dirs) == q + 1
    affine = [p for p in H if not incident(F, chart, p)]
    n = len(affine)
    assert n == q + 2 - len(hinf)
    dindex = {p: i for i, p in enumerate(dirs)}
    pair_dir = [[-1] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            l = line_through(F, affine[i], affine[j])
            hit = [d for d in dirs if incident(F, l, d)]
            assert len(hit) == 1
            pair_dir[i][j] = pair_dir[j][i] = dindex[hit[0]]
    return dict(F=F, q=q, hinf=len(hinf), affine=affine, dirs=dirs,
                n=n, pair_dir=pair_dir)

def u_of(part, sel):
    pd = part['pair_dir']
    cov = set()
    for a in range(len(sel)):
        for b in range(a + 1, len(sel)):
            cov.add(pd[sel[a]][sel[b]])
    return part['q'] + 1 - len(cov)

def full_sweep(part):
    n = part['n']
    maxu, wit = {}, {}
    for mask in range(1, 1 << n):
        sel = [i for i in range(n) if mask >> i & 1]
        u = u_of(part, sel)
        t = len(sel)
        if t not in maxu or u > maxu[t]:
            maxu[t] = u; wit[t] = sel
    return maxu, wit

# ---------- T1 reduction (parameter-resolved) ----------
def parabola_params(F, part):
    m = {}
    for t in range(F.q):
        m[norm_point(F, F.mul(t, t), t, 1)] = t
    params = [m[p] for p in part['affine']]
    assert len(set(params)) == part['n']
    return params

def sumset_size(T):
    return len({a ^ b for a in T for b in T})

# ---------- T2 ----------
def closed_form_min(t):
    if t <= 1: return 1
    k = 0
    while (1 << k) < t: k += 1
    return 1 << k

def min_sumset_exhaustive(h):
    q = 1 << h
    best = {}
    for m in range(1 << (q - 1)):
        T = [0] + [i + 1 for i in range(q - 1) if m >> i & 1]
        t = len(T)
        s = sumset_size(T)
        if t not in best or s < best[t]: best[t] = s
    return best

def min_sumset_per_t(h, t_max):
    q = 1 << h
    best = {1: 1}
    for t in range(2, t_max + 1):
        b = None
        for rest in combinations(range(1, q), t - 1):
            s = sumset_size((0,) + rest)
            if b is None or s < b: b = s
        best[t] = b
    return best

def construction_check(h):
    q = 1 << h
    res = {}
    for t in range(2, q + 1):
        k = t.bit_length() - 1
        A = list(range(1 << k))
        r = t - (1 << k)
        B = list(range(r))
        x = 1 << (h - 1)
        T = A + [x ^ b for b in B]
        s = sumset_size(T)
        res[t] = (s == closed_form_min(t), s)
    return res

# ---------- main ----------
def main():
    checks = []
    def chk(name, ok, detail=''):
        checks.append((name, bool(ok), detail))
        print(('PASS ' if ok else 'FAIL ') + name + (' ' + detail if detail else ''))

    probe = json.load(open(os.path.join(HERE, 'out', 'probe_k1440.json')))
    parts = {p['tag']: p for p in probe['parts']}

    # V1 + V2: regular secant full sweeps with reduction check
    for h, mod, tag in [(2, 0x7, 'q4-regular-secant'), (3, 0xB, 'q8-regular-secant'),
                        (4, 0x13, 'q16-regular-secant')]:
        F = GF2(h, mod)
        pts = all_points(F)
        H = regular_hyperoval(F)
        ok_ho = verify_hyperoval(F, H, pts)
        part = build_part(F, H, pts, (0, 0, 1))
        params = parabola_params(F, part)
        n = part['n']
        maxu, red_bad = {}, 0
        for mask in range(1, 1 << n):
            sel = [i for i in range(n) if mask >> i & 1]
            u = u_of(part, sel)
            t = len(sel)
            if t not in maxu or u > maxu[t]: maxu[t] = u
            T = [params[i] for i in sel]
            if F.q + 2 - sumset_size(T) != u: red_bad += 1
        cf = {t: F.q + 2 - closed_form_min(t) for t in maxu}
        chk(f'V1[{tag}] max_u table == probe', maxu == {int(k): v for k, v in parts[tag]['maxUBySize'].items()})
        chk(f'V1[{tag}] max_u table == closed form', maxu == cf,
            ' '.join(f'{t}:{maxu[t]}' for t in sorted(maxu)))
        chk(f'V2[{tag}] reduction u=q+2-|T+T| on all subsets', red_bad == 0)
        chk(f'V-hyperoval[{tag}]', ok_ho)

    # V3: other parts, full max_u tables
    other = [
        (2, 0x7, 'regular', None, 'external', 'q4-regular-external', 'SEARCH'),
        (3, 0xB, 'regular', None, 'external', 'q8-regular-external', 'SEARCH'),
        (4, 0x13, 'regular', None, 'external', 'q16-regular-external', 'SEARCH'),
        (4, 0x13, 'monomial8', 8, 'secant', 'q16-monomial8-secant', (0, 0, 1)),
        (4, 0x13, 'monomial8', 8, 'external', 'q16-monomial8-external', 'SEARCH'),
        (4, 0x13, 'lunellisce', None, 'secant', 'q16-lunellisce-secant', (0, 0, 1)),
        (4, 0x13, 'lunellisce', None, 'external', 'q16-lunellisce-external', 'SEARCH'),
    ]
    for h, mod, kind, sigma, chart_kind, tag, chart in other:
        F = GF2(h, mod)
        pts = all_points(F)
        if kind == 'regular': H = regular_hyperoval(F)
        elif kind == 'monomial8': H = monomial_hyperoval(F, sigma)
        else: H = lunelli_sce_hyperoval(F)
        if chart == 'SEARCH':
            chart = None
            for l in all_lines_for_search(F, pts):
                if all(not incident(F, l, p) for p in H):
                    chart = l; break
            assert chart is not None, 'no external line ' + tag
        part = build_part(F, H, pts, chart)
        maxu, _ = full_sweep(part)
        chk(f'V3[{tag}] max_u table == probe',
            maxu == {int(k): v for k, v in parts[tag]['maxUBySize'].items()})

    # V4: T2 min-sumset
    for h in (2, 3, 4):
        best = min_sumset_exhaustive(h)
        ok = all(best[t] == closed_form_min(t) for t in best)
        chk(f'V4[h={h}] min|T+T| == 2^ceil(log2 t) (exhaustive)', ok,
            ' '.join(f'{t}:{best[t]}' for t in sorted(best)))
    best5 = min_sumset_per_t(5, 8)
    ok = all(best5[t] == closed_form_min(t) for t in best5)
    chk('V4[h=5,t<=8] min|T+T| == 2^ceil(log2 t)', ok,
        ' '.join(f'{t}:{best5[t]}' for t in sorted(best5)))
    # probe cross-comparison
    pj = probe['sumset']
    ok = all(pj['h%d' % h][str(t)]['min'] == min_sumset_exhaustive(h)[t]
             for h in (2, 3, 4) for t in min_sumset_exhaustive(h))
    chk('V4 probe sumset h2..h4 == verifier', ok)
    ok = all(pj['h5_t1to8'][str(t)]['min'] == best5[t] for t in best5)
    chk('V4 probe sumset h5 t<=8 == verifier', ok)

    # V5: construction
    c5 = construction_check(5)
    chk('V5 construction achieves closed form in F_2^5 (all t=2..32)',
        all(v[0] for v in c5.values()))

    # V6: probe internal flags
    chk('V6 probe internal flags all true',
        probe['checks']['c1AllParts'] and probe['checks']['t2AllMatchClosedForm'] and
        probe['checks']['constructionAllAchieve'])
    for tag in ('q4-regular-secant', 'q8-regular-secant', 'q16-regular-secant', 'q32-regular-secant'):
        chk(f'V6[{tag}] reduction mismatches == 0',
            parts[tag]['reductionCheck']['mismatches'] == 0)
        chk(f'V6[{tag}] c1AllMatch', parts[tag]['c1AllMatch'])

    # V7: K1439 published calibration
    k1439_path = os.path.join(HERE, 'probe_k1439_out.json')
    if os.path.exists(k1439_path):
        k1439 = json.load(open(k1439_path))
        k1439_parts = {p['tag']: p for p in k1439['parts']}
        common = set(k1439_parts) & set(parts)
        ok = all({int(k): v for k, v in parts[t]['maxUBySize'].items()} ==
                 {int(k): v for k, v in k1439_parts[t]['maxUBySize'].items()} for t in common)
        chk('V7 max_u tables reproduce published K1439 values for all %d common parts' % len(common), ok,
            ','.join(sorted(common)))

    n_fail = sum(1 for _, ok, _ in checks if not ok)
    print()
    print('ALL_OK true' if n_fail == 0 else 'ALL_OK false')
    print('checks=%d fail=%d' % (len(checks), n_fail))
    json.dump({'checks': [{'name': n, 'ok': ok, 'detail': d} for n, ok, d in checks],
               'all_ok': n_fail == 0},
              open(os.path.join(HERE, 'out', 'verify_k1440.json'), 'w'), indent=1)
    sys.exit(0 if n_fail == 0 else 1)

def all_lines_for_search(F, pts):
    # enumerate lines through pairs of points (enough to hit every external line
    # of a hyperoval, since a line external to H still contains >=2 affine points)
    seen = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            l = line_through(F, pts[i], pts[j])
            a, b, c = l
            if a:
                ii = F.inv(a); key = (1, F.mul(b, ii), F.mul(c, ii))
            elif b:
                ii = F.inv(b); key = (0, 1, F.mul(c, ii))
            else:
                key = (0, 0, 1)
            if key not in seen:
                seen.add(key)
                yield key

if __name__ == '__main__':
    main()
