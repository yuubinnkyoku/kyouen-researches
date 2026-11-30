#!/usr/bin/env python3
# verify_k1441.py — independent verifier for K1441 (external chart max_u).
#
# Independent of probe_k1441.js: per-digit polynomial GF arithmetic, geometry by
# explicit incident-line search, Python int bitsets for directions, itertools.
#
# Checks:
#   W1  full max_u sweeps (ALL subsets) for q=4,8,16 regular external and
#       q=16 monomial8 / Lunelli-Sce external — must equal the probe tables.
#   W2  q=32 regular external: per-t exhaustive for t <= 6 (C(34,6)); for
#       t = 7, 8 the probe witnesses are re-verified by direct u computation
#       (full enumeration disclosed as probe-only, W2 note).
#   W3  conjecture conformity: parallelogram-FREE parts (q4, q16 regular,
#       q16 monomial8) match max(0, min(q+1, q+4-2t)) on every t.
#   W4  t=4 equivalence: determined == 3  <=>  chart-parallelogram, on every
#       enumerated 4-subset of every part.
#   W5  K1440 external-table calibration: probe tables equal the K1440
#       published external tables (fetched from main).

import json, os, sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))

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
        if a == 0: raise ZeroDivisionError
        e, r, base = self.q - 2, 1, a
        while e:
            if e & 1: r = self.mul(r, base)
            base = self.mul(base, base); e >>= 1
        return r

def norm_point(F, x, y, z):
    if x: i = F.inv(x); return (1, F.mul(y, i), F.mul(z, i))
    if y: i = F.inv(y); return (0, 1, F.mul(z, i))
    if z: return (0, 0, 1)
    raise ValueError

def line_through(F, p, r):
    return (F.mul(p[1], r[2]) ^ F.mul(p[2], r[1]),
            F.mul(p[2], r[0]) ^ F.mul(p[0], r[2]),
            F.mul(p[0], r[1]) ^ F.mul(p[1], r[0]))

def incident(F, l, p):
    return (F.mul(l[0], p[0]) ^ F.mul(l[1], p[1]) ^ F.mul(l[2], p[2])) == 0

def all_points(F):
    q = F.q; seen = set(); pts = []
    for x in range(q):
        for y in range(q):
            for z in range(q):
                if not (x or y or z): continue
                p = norm_point(F, x, y, z)
                if p not in seen:
                    seen.add(p); pts.append(p)
    return pts

def regular_hyperoval(F):
    return [norm_point(F, F.mul(t, t), t, 1) for t in range(F.q)] + [(1, 0, 0), (0, 1, 0)]

def monomial_hyperoval(F, sigma):
    def pw(a, e):
        if a == 0: return 1 if e == 0 else 0
        r, b, ee = 1, a, e
        while ee:
            if ee & 1: r = F.mul(r, b)
            b = F.mul(b, b); ee >>= 1
        return r
    return [norm_point(F, pw(t, sigma), t, 1) for t in range(F.q)] + [(1, 0, 0), (0, 1, 0)]

def lunelli_sce_hyperoval(F):
    eta = 2
    def pw(a, e):
        if a == 0: return 1 if e == 0 else 0
        r, b, ee = 1, a, e
        while ee:
            if ee & 1: r = F.mul(r, b)
            b = F.mul(b, b); ee >>= 1
        return r
    def f(t):
        return (pw(t, 12) ^ pw(t, 10) ^ F.mul(pw(eta, 11), pw(t, 8)) ^
                pw(t, 6) ^ F.mul(pw(eta, 2), pw(t, 4)) ^ F.mul(pw(eta, 9), F.mul(t, t)))
    return [norm_point(F, t, f(t), 1) for t in range(F.q)] + [(1, 0, 0), (0, 1, 0)]

def build_external_part(F, H, pts, chart=None):
    q = F.q
    # chart: explicit (a,b,c) triple from the probe output, or search (fallback)
    lines = set()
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
            lines.add(key)
    if chart is not None:
        chart = tuple(chart)
        assert all(not incident(F, chart, p) for p in H)
    if chart is None:
        chart = None
        for l in lines:
            if all(not incident(F, l, p) for p in H):
                chart = l; break
    assert chart is not None
    dirs = [p for p in pts if incident(F, chart, p)]
    assert len(dirs) == q + 1
    affine = [p for p in H if not incident(F, chart, p)]
    n = len(affine)
    assert n == q + 2, (n, q)
    dindex = {p: i for i, p in enumerate(dirs)}
    pair_dir = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            l = line_through(F, affine[i], affine[j])
            hit = [d for d in dirs if incident(F, l, d)]
            assert len(hit) == 1
            pair_dir[i][j] = pair_dir[j][i] = dindex[hit[0]]
    return dict(F=F, q=q, affine=affine, n=n, pair_dir=pair_dir)

def det_of(part, sel):
    pd = part['pair_dir']
    bits = 0
    for a in range(len(sel)):
        for b in range(a + 1, len(sel)):
            bits |= 1 << pd[sel[a]][sel[b]]
    return bin(bits).count('1')

def is_para(part, idx4):
    pd = part['pair_dir']
    a, b, c, d = idx4
    return (pd[a][b] == pd[c][d] and pd[a][c] == pd[b][d] and pd[a][d] == pd[b][c])

def conjecture(q, t):
    return max(0, min(q + 1, q + 4 - 2 * t))

def main():
    checks = []
    def chk(name, ok, detail=''):
        checks.append((name, bool(ok), detail))
        print(('PASS ' if ok else 'FAIL ') + name + (' ' + detail if detail else ''))

    probe = json.load(open(os.path.join(HERE, 'out', 'probe_k1441.json')))
    parts = {p['tag']: p for p in probe['parts']}

    cfg = [
        (2, 0x7, 'regular', None, 'q4-regular-external'),
        (3, 0xB, 'regular', None, 'q8-regular-external'),
        (4, 0x13, 'regular', None, 'q16-regular-external'),
        (4, 0x13, 'monomial8', 8, 'q16-monomial8-external'),
        (4, 0x13, 'lunellisce', None, 'q16-lunellisce-external'),
    ]
    for h, mod, kind, sigma, tag in cfg:
        F = GF2(h, mod)
        pts = all_points(F)
        if kind == 'regular': H = regular_hyperoval(F)
        elif kind == 'monomial8': H = monomial_hyperoval(F, sigma)
        else: H = lunelli_sce_hyperoval(F)
        part = build_external_part(F, H, pts, chart=parts[tag].get('chartLine'))
        n, q = part['n'], part['q']
        maxu = {}
        para_total = para_det3 = para_mismatch = 0
        for r in range(1, n + 1):
            best = -1
            for sel in combinations(range(n), r):
                det = det_of(part, sel)
                u = q + 1 - det
                if u > best: best = u
                if r == 4:
                    p = is_para(part, sel)
                    if p: para_total += 1
                    if det == 3:
                        para_det3 += 1
                        if not p: para_mismatch += 1
            maxu[r] = best
        chk('W1[%s] full max_u == probe' % tag,
            maxu == {int(k): v for k, v in parts[tag]['maxUBySize'].items()})
        chk('W4[%s] determined==3 <=> parallelogram (all 4-subsets)' % tag,
            para_mismatch == 0 and para_total == parts[tag]['parallelogramCensus']['total'],
            'para=%d' % para_total)

    # W1/W2/W4 for q=32: per-t t<=6 exhaustive; t=7,8 witness verification.
    F = GF2(5, 0x25)
    pts = all_points(F)
    H = regular_hyperoval(F)
    part = build_external_part(F, H, pts, chart=parts['q32-regular-external']['chartLine'])
    n, q = part['n'], part['q']
    maxu6, para_total, para_mismatch = {}, 0, 0
    for r in range(1, 7):
        best = -1
        for sel in combinations(range(n), r):
            det = det_of(part, sel)
            u = q + 1 - det
            if u > best: best = u
            if r == 4:
                p = is_para(part, sel)
                if p: para_total += 1
                if det == 3 and not p: para_mismatch += 1
        maxu6[r] = best
    probe32 = {int(k): v for k, v in parts['q32-regular-external']['maxUBySize'].items()}
    chk('W2[q32] per-t t<=6 max_u == probe',
        all(maxu6[t] == probe32[t] for t in range(1, 7)),
        ' '.join('%d:%d' % (t, maxu6[t]) for t in sorted(maxu6)))
    chk('W4[q32] determined==3 <=> parallelogram (t=4 subset)', para_mismatch == 0,
        'para=%d' % para_total)
    ok77 = True
    for t in ('7', '8'):
        wit = parts['q32-regular-external']['witnessPoints'][t]
        sel = [part['affine'].index(tuple(int(v) for v in w.split(','))) for w in wit]
        u = q + 1 - det_of(part, sel)
        if u != probe32[int(t)] or len(sel) != int(t): ok77 = False
    chk('W2[q32] t=7,8 probe witnesses re-verified by direct u computation', ok77,
        'full t=7,8 enumeration disclosed as probe-only (C(34,7), C(34,8))')

    # W3: parallelogram-free parts match the conjecture
    ok = True
    for tag in ('q4-regular-external', 'q16-regular-external', 'q16-monomial8-external'):
        tab = {int(k): v for k, v in parts[tag]['maxUBySize'].items()}
        if any(tab[t] != conjecture(parts[tag]['q'], t) for t in tab): ok = False
        if parts[tag]['parallelogramCensus']['total'] != 0: ok = False
    chk('W3 parallelogram-free parts match max(0,min(q+1,q+4-2t)) on all t', ok)

    # W5: K1440 calibration
    k1440_path = os.path.join(HERE, 'probe_k1440_out.json')
    if os.path.exists(k1440_path):
        k1440 = json.load(open(k1440_path))
        kp = {p['tag']: p for p in k1440['parts']}
        common = [t for t in ('q4-regular-external', 'q8-regular-external',
                              'q16-regular-external', 'q16-monomial8-external',
                              'q16-lunellisce-external') if t in kp]
        ok = all({int(k): v for k, v in parts[t]['maxUBySize'].items()} ==
                 {int(k): v for k, v in kp[t]['maxUBySize'].items()} for t in common)
        chk('W5 external tables reproduce published K1440 values (%d parts)' % len(common), ok)

    # probe internal flags
    chk('W6 probe internal flags all true',
        probe['checks']['freePartsMatchConjecture'] and
        probe['checks']['exceptionPartsDeviateAtT4withQminus2'] and
        probe['checks']['q8andLSdeviateOnlyAtT4'] and
        probe['checks']['q32additionalT7deviation'] and
        probe['checks']['parallelogramEquivalence'])

    n_fail = sum(1 for _, ok, _ in checks if not ok)
    print()
    print('ALL_OK true' if n_fail == 0 else 'ALL_OK false')
    print('checks=%d fail=%d' % (len(checks), n_fail))
    json.dump({'checks': [{'name': n, 'ok': ok, 'detail': d} for n, ok, d in checks],
               'all_ok': n_fail == 0},
              open(os.path.join(HERE, 'out', 'verify_k1441.json'), 'w'), indent=1)
    sys.exit(0 if n_fail == 0 else 1)

if __name__ == '__main__':
    main()
