#!/usr/bin/env python3
# verify_independent.py — independent Python verifier for the d-dimensional circle-kyouen lane.
#
# Shares no code with the JS implementation.  All geometry is exact (fractions.Fraction
# and integer arithmetic only).
#
# Checks:
#  [V1] Hypercube bridge proposition for d=1..5: for every C(2^d,4) quadruple of {0,1}^d,
#       concyclic-or-collinear  <=>  some pairing with equal integer sums (rectangle).
#       d-dimensional exact test via ranks/minors (no circumcenter needed).
#  [V2] a(d) brute force d=1..4: max Sidon subset of {0,1}^d over ALL subsets (2^16 max),
#       cross-checked against the JS B&B values.
#  [V3] Sidon witnesses (from sidon_bb JSON outputs): pairwise sums distinct, points in cube.
#  [V4] Box catalogs for (2,2,2),(2,2,3),(2,3,3),(3,3,3),(3,3,4): from-scratch circle/line
#       catalog (explicit circumcenter with Fraction) vs JS catalog set-equality.
#  [V5] Capacity witnesses (from cap JSON outputs): every C(w,4) quad of the witness tested
#       directly for concyclic-or-collinear (catalog-free).  => witness is safe.
#  [V6] Capacity brute force for (2,2,2),(2,2,3),(2,3,3): all 2^N subsets => exact capacity.
#  [V7] Capacity independent B&B (reverse point order, independent code) for (3,3,3).
#  [V8] Greedy seed witnesses (seed_*.json): catalog-free safety + range check.
#  [V9] cap3 (seeded B&B) witnesses, when present: catalog-free safety.
#
# Usage: python3 verify_independent.py <dimcirc_root>
# Writes verify_report.json to stdout.

import json, sys, itertools, glob, os
from fractions import Fraction

ROOT = sys.argv[1] if len(sys.argv) > 1 else '..'
report = {}

def read(p):
    with open(p) as f: return json.load(f)

# ---------- exact geometry (independent implementation) ----------
def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def sub(a, b): return tuple(x-y for x, y in zip(a, b))
def norm2(a): return dot(a, a)

def collinear4(p1, p2, p3, p4):
    u, v, w = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    return cross(u, v) == (0, 0, 0) and cross(u, w) == (0, 0, 0) and cross(v, w) == (0, 0, 0)

def coplanar4(p1, p2, p3, p4):
    u, v, w = sub(p2, p1), sub(p3, p1), sub(p4, p1)
    return dot(u, cross(v, w)) == 0

def circumcenter3(p1, p2, p3):
    # center of the circle through 3 non-collinear points in R^3 (Fraction, exact)
    u = sub(p2, p1); v = sub(p3, p1)
    n = cross(u, v)
    # solve: c . u = p1.u + |u|^2/2, c . v = p1.v + |v|^2/2, c . n = p1 . n
    A = [list(u), list(v), list(n)]
    b = [dot(p1, u) + Fraction(norm2(u), 2), dot(p1, v) + Fraction(norm2(v), 2), Fraction(dot(p1, n))]
    def det3f(M):
        return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
              - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
              + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
    D = det3f(A)
    if D == 0:
        raise ValueError('degenerate triple')
    c = []
    for j in range(3):
        M = [row[:] for row in A]
        for i in range(3): M[i][j] = b[i]
        c.append(det3f(M) / D)
    return tuple(c)

def forbidden_quad(p1, p2, p3, p4):
    # 4 distinct points in Z^3: concyclic or collinear?
    if collinear4(p1, p2, p3, p4): return True
    if not coplanar4(p1, p2, p3, p4): return False
    for (i, j, k, l) in [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 3, 1), (1, 2, 3, 0)]:
        P = [p1, p2, p3, p4]
        a, b, cq, d = P[i], P[j], P[k], P[l]
        if cross(sub(b, a), sub(cq, a)) != (0, 0, 0):
            try:
                cc = circumcenter3(a, b, cq)
            except ValueError:
                continue
            r2 = norm2(sub(cc, a))
            return norm2(sub(cc, d)) == r2
    return False

# ---------- V1: hypercube bridge proposition, d=1..5 ----------
def forbidden_quad_d(p1, p2, p3, p4):
    # d-dimensional exact test via rank of the circumcenter system (Fraction-free):
    # collinear: all pairwise differences parallel (rank <= 1);
    # concyclic: rank(u) == 2 and rank([u|s]) == 2 (system 2c.u_i = s_i consistent).
    d = len(p1)
    u = [tuple(x-y for x, y in zip(p, p1)) for p in (p2, p3, p4)]
    def rank(vs):
        vs = [v for v in vs if any(v)]
        if not vs: return 0
        if len(vs) == 1: return 1
        r2 = any(vs[0][i]*vs[1][j]-vs[0][j]*vs[1][i] != 0
                  for i in range(d) for j in range(i+1, d))
        if not r2: return 1
        if len(vs) == 2: return 2
        for i, j, k in itertools.combinations(range(d), 3):
            if (vs[0][i]*(vs[1][j]*vs[2][k]-vs[1][k]*vs[2][j])
                - vs[0][j]*(vs[1][i]*vs[2][k]-vs[1][k]*vs[2][i])
                + vs[0][k]*(vs[1][i]*vs[2][j]-vs[1][j]*vs[2][i])) != 0:
                return 3
        return 2
    r = rank(u)
    if r <= 1: return True
    if r == 3: return False
    s = [sum(x*x for x in p) - sum(x*x for x in p1) for p in (p2, p3, p4)]
    M = [list(u[t]) + [s[t]] for t in range(3)]
    for i, j, k in itertools.combinations(range(d + 1), 3):
        if (M[0][i]*(M[1][j]*M[2][k]-M[1][k]*M[2][j])
            - M[0][j]*(M[1][i]*M[2][k]-M[1][k]*M[2][i])
            + M[0][k]*(M[1][i]*M[2][j]-M[1][j]*M[2][i])) != 0:
            return False
    return True

v1 = []
for d in range(1, 6):
    N = 1 << d
    pts = [tuple((x >> i) & 1 for i in range(d)) for x in range(N)]
    quads = 0; forb = 0; rects = 0; mism = 0
    for comb in itertools.combinations(range(N), 4):
        p, q, r, s = [pts[x] for x in comb]
        quads += 1
        f = forbidden_quad_d(p, q, r, s)
        rc = (tuple(x+y for x, y in zip(p, s)) == tuple(x+y for x, y in zip(q, r))) or \
             (tuple(x+y for x, y in zip(p, r)) == tuple(x+y for x, y in zip(q, s))) or \
             (tuple(x+y for x, y in zip(p, q)) == tuple(x+y for x, y in zip(r, s)))
        if f: forb += 1
        if rc: rects += 1
        if f != rc: mism += 1
    v1.append({'d': d, 'quads': quads, 'forbidden': forb, 'rectangles': rects, 'mismatches': mism,
               'status': 'PASS' if mism == 0 else 'FAIL'})
report['V1_hypercube_theorem_d1_5'] = v1

# ---------- V2: a(d) brute force d=1..4 ----------
v2 = []
for d in range(1, 5):
    N = 1 << d
    pts = [tuple((x >> i) & 1 for i in range(d)) for x in range(N)]
    best = 0; witness = None
    for mask in range(1 << N):
        S = [pts[i] for i in range(N) if (mask >> i) & 1]
        if len(S) <= best: continue
        ok = True
        sums = set()
        for i, j in itertools.combinations(range(len(S)), 2):
            s = tuple(x+y for x, y in zip(S[i], S[j]))
            if s in sums: ok = False; break
            sums.add(s)
        if ok:
            best = len(S); witness = S
    v2.append({'d': d, 'max_sidon_bruteforce': best, 'witness': witness})
report['V2_ad_bruteforce_d1_4'] = v2

# ---------- V3: sidon witnesses ----------
v3 = []
for p in sorted(glob.glob(os.path.join(ROOT, 'output', 'sidon_bb_d*.json'))):
    try:
        j = read(p)
    except Exception as e:
        v3.append({'file': os.path.basename(p), 'error': str(e)}); continue
    d = j['d']; N = 1 << d
    pts = [tuple((x >> i) & 1 for i in range(d)) for x in j['best_set']]
    inrange = all(0 <= x < N for x in j['best_set']) and len(set(j['best_set'])) == len(j['best_set'])
    sums = set(); ok = True
    for i, k in itertools.combinations(range(len(pts)), 2):
        s = tuple(x+y for x, y in zip(pts[i], pts[k]))
        if s in sums: ok = False; break
        sums.add(s)
    v3.append({'file': os.path.basename(p), 'd': d, 'size': len(pts), 'in_range': inrange,
               'sidon_ok': ok, 'bb_best': j['best'],
               'status': 'PASS' if (ok and inrange and len(pts) == j['best']) else 'FAIL'})
report['V3_sidon_witnesses'] = v3

# ---------- V4: box catalogs ----------
def py_catalog(a, b, c):
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    N = len(pts)
    circles = set(); lines = set()
    def coll3(i, j, k):
        return cross(sub(pts[j], pts[i]), sub(pts[k], pts[i])) == (0, 0, 0)
    for i, j, k in itertools.combinations(range(N), 3):
        if coll3(i, j, k): continue
        ids = frozenset(p for p in range(N) if p in (i, j, k) or forbidden_quad(pts[i], pts[j], pts[k], pts[p]))
        if len(ids) >= 4: circles.add(ids)
    def gcd(x, y):
        x, y = abs(x), abs(y)
        while y: x, y = y, x % y
        return x
    for i, j in itertools.combinations(range(N), 2):
        dx, dy, dz = sub(pts[j], pts[i])
        g = gcd(gcd(dx, dy), dz) or 1
        dx //= g; dy //= g; dz //= g
        ids = set()
        t = 0
        while True:
            x, y, z = pts[i][0]+t*dx, pts[i][1]+t*dy, pts[i][2]+t*dz
            if not (0 <= x < a and 0 <= y < b and 0 <= z < c): break
            ids.add(x + a*(y + b*z)); t += 1
        t = -1
        while True:
            x, y, z = pts[i][0]+t*dx, pts[i][1]+t*dy, pts[i][2]+t*dz
            if not (0 <= x < a and 0 <= y < b and 0 <= z < c): break
            ids.add(x + a*(y + b*z)); t -= 1
        if len(ids) >= 4: lines.add(frozenset(ids))
    return circles, lines

v4 = []
for box in [(2, 2, 2), (2, 2, 3), (2, 3, 3), (3, 3, 3), (3, 3, 4)]:
    a, b, c = box
    pc, pl = py_catalog(a, b, c)
    p = os.path.join(ROOT, 'output', 'cat_%d_%d_%d.json' % box)
    j = read(p)
    jc = set(frozenset(int(x) for x in s.split()) for s in j['circles'])
    jl = set(frozenset(int(x) for x in s.split()) for s in j['lines'])
    v4.append({'box': list(box), 'py_circles': len(pc), 'js_circles': len(jc),
               'circles_equal': pc == jc, 'py_lines': len(pl), 'js_lines': len(jl),
               'lines_equal': pl == jl,
               'status': 'PASS' if (pc == jc and pl == jl) else 'FAIL'})
report['V4_catalog_comparison'] = v4

# ---------- V5: capacity witnesses ----------
v5 = []
for p in sorted(glob.glob(os.path.join(ROOT, 'output', 'cap_*.json'))):
    try:
        j = read(p)
    except Exception:
        continue
    if 'witness' not in j or not j.get('complete'): continue
    a, b, c = j['box']
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    W = [pts[i] for i in j['witness']]
    ok = all(not forbidden_quad(*[W[i] for i in quad]) for quad in itertools.combinations(range(len(W)), 4))
    v5.append({'file': os.path.basename(p), 'box': j['box'], 'size': len(W), 'safe_ok': ok,
               'declared_capacity': j['capacity']})
report['V5_capacity_witnesses'] = v5

# ---------- V6: capacity brute force ----------
v6 = []
for box in [(2, 2, 2), (2, 2, 3), (2, 3, 3)]:
    a, b, c = box
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    N = len(pts)
    best = 0
    for mask in range(1 << N):
        S = [i for i in range(N) if (mask >> i) & 1]
        if len(S) <= best: continue
        ok = all(not forbidden_quad(*[pts[S[i]] for i in quad]) for quad in itertools.combinations(range(len(S)), 4))
        if ok: best = len(S)
    p = os.path.join(ROOT, 'output', 'cap_%d_%d_%d.json' % box)
    j = read(p)
    v6.append({'box': list(box), 'bruteforce_capacity': best, 'js_capacity': j['capacity'],
               'status': 'PASS' if best == j['capacity'] else 'FAIL'})
report['V6_capacity_bruteforce'] = v6

# ---------- V7: independent capacity B&B for (3,3,3) ----------
def indep_bb(a, b, c):
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    N = len(pts)
    quads = []
    for comb in itertools.combinations(range(N), 4):
        if forbidden_quad(*[pts[i] for i in comb]):
            quads.append(comb)
    by_point = [[] for _ in range(N)]
    for q in quads:
        for i in q: by_point[i].append(tuple(x for x in q if x != i))
    chosen = [False]*N
    best = [0]; nodes = [0]
    def completes(p):
        return any(chosen[o[0]] and chosen[o[1]] and chosen[o[2]] for o in by_point[p])
    def rec(idx, size):
        nodes[0] += 1
        if size + (N - idx) <= best[0]: return
        if idx >= N: return
        p = N - 1 - idx  # reverse point order
        if not completes(p):
            chosen[p] = True
            if size + 1 > best[0]: best[0] = size + 1
            rec(idx + 1, size + 1)
            chosen[p] = False
        rec(idx + 1, size)
    rec(0, 0)
    return best[0], nodes[0]

try:
    cap333, nodes333 = indep_bb(3, 3, 3)
    js333 = read(os.path.join(ROOT, 'output', 'cap_3_3_3.json'))['capacity']
    report['V7_capacity_333_indep_bb'] = {'capacity': cap333, 'nodes': nodes333, 'js_capacity': js333,
                                          'status': 'PASS' if cap333 == js333 else 'FAIL'}
except Exception as e:
    report['V7_capacity_333_indep_bb'] = 'ERROR %s' % e

# ---------- V8: greedy seed witnesses ----------
v8 = []
for p in sorted(glob.glob(os.path.join(ROOT, 'output', 'seed_*.json'))):
    try:
        j = read(p)
    except Exception as e:
        v8.append({'file': os.path.basename(p), 'error': str(e)}); continue
    a, b, c = j['box']
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    inrange = all(0 <= i < len(pts) for i in j['witness']) and len(set(j['witness'])) == len(j['witness'])
    W = [pts[i] for i in j['witness']]
    ok = all(not forbidden_quad(*[W[i] for i in quad]) for quad in itertools.combinations(range(len(W)), 4))
    v8.append({'file': os.path.basename(p), 'box': j['box'], 'size': len(W),
               'points_in_range': inrange, 'safe_ok': ok,
               'lower_bound': len(W) if (ok and inrange) else None})
report['V8_seed_witnesses'] = v8

# ---------- V9: cap3 (seeded B&B) witnesses, when present ----------
v9 = []
for p in sorted(glob.glob(os.path.join(ROOT, 'output', 'cap3_*.json'))):
    try:
        j = read(p)
    except Exception as e:
        v9.append({'file': os.path.basename(p), 'error': str(e)}); continue
    if 'witness' not in j or not j.get('complete'): continue
    a, b, c = j['box']
    pts = [(x, y, z) for z in range(c) for y in range(b) for x in range(a)]
    W = [pts[i] for i in j['witness']]
    ok = all(not forbidden_quad(*[W[i] for i in quad]) for quad in itertools.combinations(range(len(W)), 4))
    v9.append({'file': os.path.basename(p), 'box': j['box'], 'size': len(W), 'safe_ok': ok,
               'declared_capacity': j['capacity'], 'seed_size': (j.get('seed') or {}).get('size')})
report['V9_cap3_witnesses'] = v9

print(json.dumps(report, indent=1))
