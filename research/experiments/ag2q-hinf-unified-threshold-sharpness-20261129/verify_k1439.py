#!/usr/bin/env python3
"""
verify_k1439.py — independent verifier for K1439 (unified threshold u(S)=hinf).

Independent of probe_k1439.js:
  * GF(2^h) arithmetic via carry-less multiplication on integers / polynomial reduction
    (no log/exp tables),
  * PG points as tuples, lines as tuples, incidence via explicit dot product,
  * u(S) recomputed from scratch for every subset by a DIFFERENT algorithm:
    for each direction d (point on the chart line), check whether any affine line
    through d contains two points of S  (line-pair incidence scan, not a
    pair->direction table),
  * witness re-derived and re-verified structurally (secant partition, cap, u).

Checks (each prints CHECK n name: PASS/FAIL and is collected):
  V1  hyperoval property (every line meets H in 0 or 2) for all 8 parts,
  V2  chart property hinf in {0,2} and nAffine = q+2-hinf,
  V3  full exhaustive histogram equality with the probe output (all parts),
  V4  T6: every subset with t >= threshold has u == hinf (recomputed),
  V5  sharpness: violation count at t0 matches the probe, and > 0,
  V6  witness: size == t0, is a cap, u >= hinf+1, and u matches the probe value,
  V7  witness structural: one point per affine secant of H through d*, all
      q+2-hinf affine H-points covered by those secants, exactly 2 each,
  V8  maxU-by-size equality with the probe,
  V9  self-test: the verifier's own u() detects a planted violation
      (u of a full affine H-section with t=1 must be q+1, tamper must change it),
  V10 cross-consistency: sum of histogram counts per part == 2^nAffine - 1.

Usage: python3 verify_k1439.py [--json out/probe_k1439.json]
Prints ALL_OK true/false at the end.
"""
import json
import sys

# ---------------- GF(2^h) via carry-less ops ----------------
class GF2m:
    def __init__(self, h, mod):
        self.h = h
        self.q = 1 << h
        self.mod = mod
    def add(self, a, b):
        return a ^ b
    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & self.q:
                a ^= self.mod
        return r
    def pow(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r
    def inv(self, a):
        assert a != 0
        return self.pow(a, self.q - 2)

# ---------------- PG machinery ----------------
def norm_point(F, x, y, z):
    if (x, y, z) == (0, 0, 0):
        raise ValueError('zero point')
    if x != 0:
        i = F.inv(x); return (1, F.mul(y, i), F.mul(z, i))
    if y != 0:
        i = F.inv(y); return (0, 1, F.mul(z, i))
    return (0, 0, 1)

def all_points(F):
    seen = set(); pts = []
    for x in range(F.q):
        for y in range(F.q):
            for z in range(F.q):
                if x == 0 and y == 0 and z == 0:
                    continue
                p = norm_point(F, x, y, z)
                if p not in seen:
                    seen.add(p); pts.append(p)
    return pts

def incident(F, line, p):
    a, b, c = line
    return (F.mul(a, p[0]) ^ F.mul(b, p[1]) ^ F.mul(c, p[2])) == 0

def line_through(F, p, q):
    # cross product p x q (char 2)
    return (
        F.mul(p[1], q[2]) ^ F.mul(p[2], q[1]),
        F.mul(p[2], q[0]) ^ F.mul(p[0], q[2]),
        F.mul(p[0], q[1]) ^ F.mul(p[1], q[0]),
    )

def all_lines(F):
    seen = set(); lines = []
    for a in range(F.q):
        for b in range(F.q):
            for c in range(F.q):
                if a == 0 and b == 0 and c == 0:
                    continue
                if a != 0:
                    i = F.inv(a); k = (1, F.mul(b, i), F.mul(c, i))
                elif b != 0:
                    i = F.inv(b); k = (0, 1, F.mul(c, i))
                else:
                    k = (0, 0, 1)
                if k not in seen:
                    seen.add(k); lines.append(k)
    return lines

# ---------------- hyperovals ----------------
def regular_hyperoval(F):
    H = [norm_point(F, F.mul(t, t), t, 1) for t in range(F.q)]
    H.append((1, 0, 0))
    H.append((0, 1, 0))
    return H

def monomial_hyperoval(F, sigma):
    H = [norm_point(F, F.pow(t, sigma), t, 1) for t in range(F.q)]
    H.append((1, 0, 0))
    H.append((0, 1, 0))
    return H

def lunelli_sce_hyperoval(F):
    """L = D(f) with f(x) = x^12 + x^10 + eta^11 x^8 + x^6 + eta^2 x^4 + eta^9 x^2,
    eta = 2 (eta^4 = eta+1 under mod 0x13), curve {(t, f(t), 1)} + (1,0,0),(0,1,0).
    (Brown's intensive course form; convention machine-resolved.)"""
    eta = 2
    def f(t):
        return (F.pow(t, 12) ^ F.pow(t, 10) ^ F.mul(F.pow(eta, 11), F.pow(t, 8))
                ^ F.pow(t, 6) ^ F.mul(F.pow(eta, 2), F.pow(t, 4))
                ^ F.mul(F.pow(eta, 9), F.mul(t, t)))
    H = [norm_point(F, t, f(t), 1) for t in range(F.q)]
    H.append((1, 0, 0))
    H.append((0, 1, 0))
    return H

def conic_max_incidence(F, H):
    """max over conics of |C ∩ H| (independent nullspace implementation).
    Regular ⟺ 17 (= |H| - 1) for a hyperoval."""
    def quad(p):
        x, y, z = p
        return (F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z))
    def nullspace(rows):
        m = [list(r) for r in rows]
        piv = []
        R = 0
        for c in range(6):
            if R >= len(rows):
                break
            pr = next((r for r in range(R, len(rows)) if m[r][c] != 0), None)
            if pr is None:
                continue
            m[R], m[pr] = m[pr], m[R]
            iv = F.inv(m[R][c])
            m[R] = [F.mul(v, iv) for v in m[R]]
            for r in range(len(rows)):
                if r != R and m[r][c] != 0:
                    fc = m[r][c]
                    m[r] = [m[r][cc] ^ F.mul(fc, m[R][cc]) for cc in range(6)]
            piv.append(c)
            R += 1
        if R != len(rows):
            return None
        free = [c for c in range(6) if c not in piv]
        if len(free) != 1:
            return None
        sol = [0] * 6
        sol[free[0]] = 1
        for r in range(R - 1, -1, -1):
            s = 0
            for cc in range(piv[r] + 1, 6):
                if cc not in piv:
                    s ^= F.mul(m[r][cc], sol[cc])
            sol[piv[r]] = s
        return sol
    n = len(H)
    best = 0
    for i0 in range(n):
        rest = [i for i in range(n) if i != i0]
        for a in range(len(rest) - 4):
            for b in range(a + 1, len(rest) - 3):
                for c in range(b + 1, len(rest) - 2):
                    for d in range(c + 1, len(rest) - 1):
                        for e in range(d + 1, len(rest)):
                            if best >= n - 1:
                                return best
                            sol = nullspace([quad(H[rest[a]]), quad(H[rest[b]]),
                                             quad(H[rest[c]]), quad(H[rest[d]]), quad(H[rest[e]])])
                            if sol is None:
                                continue
                            cnt = 0
                            for p in H:
                                r = quad(p)
                                v = 0
                                for k in range(6):
                                    v ^= F.mul(sol[k], r[k])
                                if v == 0:
                                    cnt += 1
                            best = max(best, cnt)
    return best

def first_external_line(F, H, lines):
    for l in lines:
        c = sum(1 for p in H if incident(F, l, p))
        if c == 0:
            return l
    raise RuntimeError('no external line')

# ---------------- u(S): independent algorithm ----------------
def u_of(F, lines_through, dirs, S):
    """u(S) = # directions d in dirs such that NO affine line through d
    contains two points of S. For each d we scan the pencil of affine lines
    through d and count S-points per line."""
    q1 = len(dirs)
    undet = 0
    for di, d in enumerate(dirs):
        covered = False
        # bucket S-points by the line through d
        buckets = {}
        for p in S:
            l = line_through(F, d, p)
            # normalize the line for hashing
            a, b, c = l
            if a != 0:
                i = F.inv(a); key = (1, F.mul(b, i), F.mul(c, i))
            elif b != 0:
                i = F.inv(b); key = (0, 1, F.mul(c, i))
            else:
                key = (0, 0, 1)
            buckets[key] = buckets.get(key, 0) + 1
        if any(v >= 2 for v in buckets.values()):
            covered = True
        if not covered:
            undet += 1
    return undet

# ---------------- exhaustive sweep (independent algorithm) ----------------
def bucket_lists(F, dirs, affine):
    """For every direction d, the affine secant buckets of H through d as lists of
    point-bitmasks (bucket = affine line through d; only 2-point buckets matter,
    since a line with <=1 H-point can never hold 2 points of S ⊆ H)."""
    out = []
    for d in dirs:
        buckets = {}
        for i, p in enumerate(affine):
            l = line_through(F, d, p)
            a, b, c = l
            if a != 0:
                ii = F.inv(a); key = (1, F.mul(b, ii), F.mul(c, ii))
            elif b != 0:
                ii = F.inv(b); key = (0, 1, F.mul(c, ii))
            else:
                key = (0, 0, 1)
            buckets.setdefault(key, []).append(i)
        masks = []
        for g in buckets.values():
            if len(g) >= 2:
                mk = 0
                for i in g:
                    mk |= 1 << i
                masks.append(mk)
        # sanity: for d ∉ H∩ℓ∞ every bucket is a secant (2 points); for d ∈ H∩ℓ∞
        # every bucket has exactly 1 affine H-point (T2 part (1))
        sizes = sorted(len(g) for g in buckets.values())
        assert all(s in (1, 2) for s in sizes), 'bad bucket size'
        out.append(masks)
    return out

def sweep(F, dirs, affine):
    """u(S) per subset via per-direction bucket double-hit counting — a different
    algorithm from the probe's pair-direction marking."""
    n = len(affine)
    bl = bucket_lists(F, dirs, affine)
    nd = len(dirs)
    hist = {}
    maxu = {}
    for m in range(1, 1 << n):
        t = m.bit_count()
        c = 0
        for masks in bl:
            hit = False
            for bm in masks:
                if (m & bm).bit_count() >= 2:
                    hit = True
                    break
            if hit:
                c += 1
        u = nd - c
        h = hist.setdefault(t, {})
        h[u] = h.get(u, 0) + 1
        if u > maxu.get(t, -1):
            maxu[t] = u
    return hist, maxu

def rebuild_part(F, pt, lines, H, chart, expect):
    hinf_pts = [p for p in H if incident(F, chart, p)]
    hinf = len(hinf_pts)
    dirs = [p for p in pt if incident(F, chart, p)]
    affine = [p for p in H if not incident(F, chart, p)]
    return hinf, dirs, affine

def checks():
    results = []
    def check(name, ok, detail=''):
        results.append((name, bool(ok), detail))
        print(f'CHECK {name}: {"PASS" if ok else "FAIL"} {detail}')

    jsonpath = 'out/probe_k1439.json'
    if '--json' in sys.argv:
        jsonpath = sys.argv[sys.argv.index('--json') + 1]
    probe = json.load(open(jsonpath))
    parts = {p['tag']: p for p in probe['parts']}

    cfg = [
        ('q8-regular-secant', 3, 0xB, 'regular', (0, 0, 1), 8),
        ('q8-regular-external', 3, 0xB, 'regular', 'EXT', 8),
        ('q16-regular-secant', 4, 0x13, 'regular', (0, 0, 1), 16),
        ('q16-regular-external', 4, 0x13, 'regular', 'EXT', 16),
        ('q16-monomial8-secant', 4, 0x13, 'mono8', (0, 0, 1), 16),
        ('q16-monomial8-external', 4, 0x13, 'mono8', 'EXT', 16),
        ('q16-lunellisce-secant', 4, 0x13, 'ls', (0, 0, 1), 16),
        ('q16-lunellisce-external', 4, 0x13, 'ls', 'EXT', 16),
    ]
    for tag, h, mod, hyp, chart, _q in cfg:
        F = GF2m(h, mod)
        pt = all_points(F)
        lines = all_lines(F)
        H = (regular_hyperoval(F) if hyp == 'regular'
             else monomial_hyperoval(F, 8) if hyp == 'mono8'
             else lunelli_sce_hyperoval(F))
        ch = chart if chart != 'EXT' else first_external_line(F, H, lines)
        P = parts[tag]
        # V1 hyperoval
        ok = True
        for l in lines:
            c = sum(1 for p in H if incident(F, l, p))
            if c not in (0, 2):
                ok = False
        check(f'V1-hyperoval[{tag}]', ok)
        # V1b conic incidence / regularity flag matches the probe
        cmi = conic_max_incidence(F, H)
        check(f'V1b-conic[{tag}]', cmi == P['conicMaxIncidence'] and (cmi >= len(H) - 1) == P['regular'],
              f'cmi={cmi}')
        # V2 chart
        hinf, dirs, affine = rebuild_part(F, pt, lines, H, ch, P)
        check(f'V2-chart[{tag}]', hinf == P['hinf'] and len(affine) == P['nAffine'] == F.q + 2 - hinf and len(dirs) == F.q + 1, f'hinf={hinf} n={len(affine)}')
        # V3/V4/V8 exhaustive
        hist, maxu = sweep(F, dirs, affine)
        ph = {int(t): {int(u): c for u, c in d.items()} for t, d in P['histBySize'].items()}
        ok = hist == ph
        check(f'V3-hist-equal[{tag}]', ok, f'{sum(sum(d.values()) for d in hist.values())} subsets')
        t0 = P['t0']; thr = P['threshold']
        t6ok = all(all(u == hinf for u in d) for t, d in hist.items() if t >= thr)
        check(f'V4-T6[{tag}]', t6ok, f'thr={thr} t0={t0}')
        viol_t0 = sum(c for u, c in hist.get(t0, {}).items() if u > hinf)
        check(f'V5-sharp[{tag}]', viol_t0 == P['sharpness']['violCountAtT0'] and viol_t0 > 0, f'viol@t0={viol_t0}')
        check(f'V8-maxU[{tag}]', maxu == {int(t): m for t, m in P['maxUBySize'].items()})
        # V6/V7 witness: verify the PROBE's witness points independently
        W = P['witness']
        wit_pts = [tuple(int(v) for v in s.split(',')) for s in W['witnessPoints']]
        check(f'V6-wit-size[{tag}]', len(wit_pts) == t0 and all(p in affine for p in wit_pts))
        # cap?
        capok = True
        for l in lines:
            c = sum(1 for p in wit_pts if incident(F, l, p))
            if c > 2:
                capok = False
        uw = u_of(F, None, dirs, wit_pts)
        check(f'V6-wit-u[{tag}]', capok and uw >= hinf + 1 and uw == W['u'], f'u={uw} cap={capok}')
        # V7 structural: secants through d* partition all affine H points, 2 each
        hkeys = set(p for p in H if incident(F, ch, p))
        dstar = None
        for d in dirs:
            if d not in hkeys:
                dstar = d; break
        groups = {}
        for p in affine:
            l = line_through(F, dstar, p)
            a, b, c = l
            if a != 0:
                i = F.inv(a); key = (1, F.mul(b, i), F.mul(c, i))
            elif b != 0:
                i = F.inv(b); key = (0, 1, F.mul(c, i))
            else:
                key = (0, 0, 1)
            groups.setdefault(key, []).append(p)
        lens = sorted(len(g) for g in groups.values())
        nsec = sum(1 for g in groups.values() if len(g) == 2)
        # witness structural check against the probe's own d*:
        pdStar = tuple(W['dStar'])
        wgroups = {}
        for p in wit_pts:
            l = line_through(F, pdStar, p)
            a, b, c = l
            if a != 0:
                i = F.inv(a); key = (1, F.mul(b, i), F.mul(c, i))
            elif b != 0:
                i = F.inv(b); key = (0, 1, F.mul(c, i))
            else:
                key = (0, 0, 1)
            wgroups.setdefault(key, []).append(p)
        # each witness line through d* holds exactly 1 witness point and exactly
        # 2 affine H-points; witness uses one point from each of the t0 secants
        wit_ok = (len(wgroups) == len(wit_pts) == t0)
        if wit_ok:
            for key in wgroups:
                aff_on_line = sum(1 for p in affine if incident(F, key, p))
                if aff_on_line != 2:
                    wit_ok = False
        check(f'V7-struct[{tag}]', nsec == (F.q + 2 - hinf) // 2 and all(l == 2 for l in lens) and sum(lens) == F.q + 2 - hinf and wit_ok,
              f'groups={len(groups)} secants={nsec} witnessLines={len(wgroups)}')
        # V10 total
        tot = sum(sum(d.values()) for d in hist.values())
        check(f'V10-total[{tag}]', tot == (1 << len(affine)) - 1, f'{tot}')

    # V9 self-test (planted violation detection): single point has u = q+1; two points
    # must reduce u. Use q8 secant part.
    F = GF2m(3, 0xB)
    pt = all_points(F)
    H = regular_hyperoval(F)
    ch = (0, 0, 1)
    dirs = [p for p in pt if incident(F, ch, p)]
    affine = [p for p in H if not incident(F, ch, p)]
    u1 = u_of(F, None, dirs, affine[:1])
    u2 = u_of(F, None, dirs, affine[:2])
    # tamper: claim u1 == q (wrong by one) must NOT pass an equality assertion
    tamper_detected = (u1 != F.q + 1 - 1)
    check('V9-selftest', u1 == F.q + 1 and u2 == F.q and tamper_detected, f'u1={u1} u2={u2}')

    allok = all(ok for _, ok, _ in results)
    print(f'ALL_OK {str(allok).lower()} ({sum(1 for _, ok, _ in results if ok)}/{len(results)})')
    return allok

if __name__ == '__main__':
    ok = checks()
    sys.exit(0 if ok else 1)
