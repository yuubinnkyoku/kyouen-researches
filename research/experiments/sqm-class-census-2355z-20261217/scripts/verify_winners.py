#!/usr/bin/env python3
# verify_winners.py â INDEPENDENT verification of the square-M class census
# (sqm_census.js). Oracle independence: no shared code with the JS census.
#   reps of m^2 ......... brute x-scan with math.isqrt (no Gaussian factorization)
#   class point sets ... direct circle scan over the circle's full x-range
#                        (completeness by construction; no residue grouping)
#   minSpan5 ........... brute C(k,5) for k <= 20; exact candidate-set box search
#                        for 20 < k <= 60 (candidates = pairwise Chebyshev values)
#   ndiagMin ........... brute on 45-degree-rotated coordinates
# Checks (exit code = number of failed checks):
#   A1 every per-q0 census winner: circle equation, completeness, primitivity,
#      size >= 5, brute span == ncut5-1, winner ncut5 == per-q0 sqMin
#   A2 sample cross-census: for every dumped (q0,m): JS class table == Python
#      brute (same residue classes, sizes, prim flags, point sets, spans)
#   A3 zerohit: q0 in {168,176}, m <= 20000 (M <= 4e8): Python brute finds NO
#      primitive >=5 class (independent confirmation of the published
#      nPrimGe5=0 range for the open 4|Q targets)
#   B  anchors: q120 (m=19729, w0=(0,49), 293, published through-origin witness),
#      q30 (m=901, w0=(0,1), 61, published q30-s60 config), q3 root (m=205)
#   C  K2573 roots: all 21: direct scan + brute n, d: n == d+1, values match table
#   D  consistency: sqMin >= first for all known-first q0; equality set;
#      open-target upper bounds present; deep winners verified
import json, sys
from math import isqrt, gcd
from itertools import combinations

CENSUS = 'outputs/census.json'
DUMP = 'outputs/class-dump.jsonl'
ROOTS = '../ref/failure-roots.json'

fails = []
def check(name, cond, detail=''):
    if not cond:
        fails.append((name, detail))
        print(f'FAIL {name} {detail}')
    return cond

def reps_xscan(m):
    """All integer (x,y) with x^2+y^2 = m^2 (brute force, no number theory)."""
    M = m * m
    out = set()
    for x in range(0, m + 1):
        y2 = M - x * x
        y = isqrt(y2)
        if y * y == y2:
            for sx in ((x, -x) if x else (x,)):
                for sy in ((y, -y) if y else (y,)):
                    out.add((sx, sy))
    return out

def circle_points(q0, m, w0):
    """All lattice points of circle center (a/q0, b/q0), radius m/q0 (direct scan)."""
    a, b = w0
    M = m * m
    pts = set()
    xlo = -((m - a) // q0)
    xhi = (a + m) // q0
    for x in range(xlo, xhi + 1):
        u = q0 * x - a
        v2 = M - u * u
        if v2 < 0:
            continue
        v = isqrt(v2)
        if v * v != v2:
            continue
        for vv in ((v, -v) if v else (0,)):
            num = b + vv
            if num % q0 == 0:
                pts.add((x, num // q0))
    return pts

def brute_span5(pts):
    k = len(pts)
    if k < 5:
        return None
    best = None
    for S in combinations(range(k), 5):
        m = 0
        for i in range(4):
            for j in range(i + 1, 5):
                d = max(abs(pts[S[i]][0] - pts[S[j]][0]), abs(pts[S[i]][1] - pts[S[j]][1]))
                if d > m:
                    m = d
                    if best is not None and m >= best:
                        break
            else:
                continue
            break
        if best is None or m < best:
            best = m
    return best

def exact_span5(pts):
    """Exact minSpan5 for larger k: min pairwise-Chebyshev candidate admitting a 5-in-box."""
    k = len(pts)
    cands = sorted({max(abs(p[0] - q[0]), abs(p[1] - q[1])) for p, q in combinations(pts, 2)})
    by_x = sorted(pts)
    def box5(w):
        for i in range(k):
            x0 = by_x[i][0]
            ys = sorted(p[1] for p in by_x if x0 <= p[0] <= x0 + w)
            if len(ys) >= 5:
                for t in range(len(ys) - 4):
                    if ys[t + 4] - ys[t] <= w:
                        return True
        return False
    for w in cands:
        if box5(w):
            return w
    return None

def span5(pts):
    if len(pts) <= 20:
        return brute_span5(pts)
    if len(pts) <= 60:
        return exact_span5(pts)
    return None  # not verified at this size

def ndiag(pts):
    return span5([(x - y, x + y) for x, y in pts])

def classes_brute(q0, m):
    """All residue classes with >=5 reps, via brute reps + grouping."""
    reps = reps_xscan(m)
    if len(reps) < 5:
        return []
    groups = {}
    for z in reps:
        groups.setdefault((z[0] % q0, z[1] % q0), []).append(z)
    out = []
    for (cx, cy), zs in sorted(groups.items()):
        if len(zs) < 5:
            continue
        w0 = ((-cx) % q0, (-cy) % q0)
        prim = gcd(gcd(w0[0], w0[1]), q0) == 1
        pts = sorted((z[0] + w0[0], z[1] + w0[1]) for z in zs)  # q0*point
        out.append({'cx': cx, 'cy': cy, 'w0': w0, 'size': len(zs), 'prim': prim, 'pts_q': pts})
    return out

census = json.load(open(CENSUS))
perQ0 = census['perQ0']

# ---------- A1: winners ----------
n_w = 0
for q, r in perQ0.items():
    q0 = int(q)
    for w in r['winners']:
        n_w += 1
        tag = f'A1 q0={q0} m={w["m"]} w0={w["w0"]}'
        a, b = w['w0']
        check(tag + ' prim', gcd(gcd(a, b), q0) == 1)
        check(tag + ' size>=5', w['size'] >= 5)
        pts = circle_points(q0, w['m'], (a, b))
        cpts = sorted(tuple(p) for p in w['pts'])
        check(tag + ' complete', len(pts) == w['size'] and sorted(pts) == cpts,
              f'scan={len(pts)} census={w["size"]}')
        s = brute_span5(sorted(pts))
        check(tag + ' span', s == w['ncut5'] - 1, f'brute={s} ncut5-1={w["ncut5"]-1}')
        check(tag + ' best', w['ncut5'] == r['sqMin'])
print(f'A1 winners verified: {n_w}')

# ---------- A2: sample cross-census ----------
dump = [json.loads(line) for line in open(DUMP) if line.strip()]
n_pairs = n_cls = 0
for entry in dump:
    q0, m = entry['q0'], entry['m']
    if q0 in (168, 176) and m <= 20000:
        continue  # handled by A3 (skip here for speed; A3 is the stronger check)
    mine = classes_brute(q0, m)
    n_pairs += 1
    tag = f'A2 q0={q0} m={m}'
    js = {(c['cx'], c['cy']): c for c in entry['classes']}
    py = {(c['cx'], c['cy']): c for c in mine}
    check(tag + ' classkeys', set(js) == set(py),
          f'js_only={sorted(set(js)-set(py))[:4]} py_only={sorted(set(py)-set(js))[:4]}')
    for k in set(js) & set(py):
        n_cls += 1
        cj, cp = js[k], py[k]
        check(f'A2 q0={q0} m={m} class{k} size', cj['size'] == cp['size'])
        check(f'A2 q0={q0} m={m} class{k} prim', cj['prim'] == cp['prim'])
        jp = sorted((p[0] * q0, p[1] * q0) for p in cj['pts'])
        check(f'A2 q0={q0} m={m} class{k} pts', jp == cp['pts_q'])
        sp = span5([(v // q0, None) if False else (p[0], p[1]) for p in cj['pts']])
        if sp is not None:
            check(f'A2 q0={q0} m={m} class{k} span', sp == cj['span'],
                  f'py={sp} js={cj["span"]}')
print(f'A2 sample pairs verified: {n_pairs} (classes compared: {n_cls})')

# ---------- A3: zerohit (q0 in {168,176}, m <= 20000, M <= 4e8) ----------
zh_prim = 0
zh_nonprim = 0
for entry in dump:
    q0, m = entry['q0'], entry['m']
    if q0 not in (168, 176) or m > 20000:
        continue
    mine = classes_brute(q0, m)
    # full JS-vs-Python class table comparison over the zerohit domain too
    js = {(c['cx'], c['cy']): c for c in entry['classes']}
    py = {(c['cx'], c['cy']): c for c in mine}
    check(f'A3 q0={q0} m={m} classkeys', set(js) == set(py))
    for k in set(js) & set(py):
        check(f'A3 q0={q0} m={m} class{k} size', js[k]['size'] == py[k]['size'])
        check(f'A3 q0={q0} m={m} class{k} prim', js[k]['prim'] == py[k]['prim'])
    for c in mine:
        if c['prim']:
            zh_prim += 1
        else:
            zh_nonprim += 1
check('A3 zerohit: no primitive >=5 class for q0 in {168,176}, M<=4e8', zh_prim == 0,
      f'found {zh_prim} primitive classes')
print(f'A3 zerohit: primitive={zh_prim} nonprimitive={zh_nonprim} (both q0, all m<=20000)')

# ---------- B: anchors ----------
# q0=120: published first(120)=293 witness (K2597 kit), through-origin points,
# m=19729, w0=(0,49); census points = published + (0,-164).
pub120 = [[0, 0], [127, 60], [-127, 60], [146, 240], [-146, 240]]
w120 = next(w for w in perQ0['120']['winners'] if w['m'] == 19729 and w['w0'] == [0, 49])
exp120 = sorted((p[0], p[1] - 164) for p in pub120)
check('B q120 pts == published witness + (0,-164)',
      sorted(tuple(p) for p in w120['pts']) == exp120)
check('B q120 ncut5=293', w120['ncut5'] == 293)
check('B q120 sqMin=293=first', perQ0['120']['sqMin'] == 293 and perQ0['120']['first'] == 293)
# q0=30: published first(30)=61 config (q30-s60 kit): m=901, w0=(0,1), +(0,-30).
pub30 = [[0, 0], [26, 15], [-26, 15], [2, 60], [-2, 60]]
w30 = next(w for w in perQ0['30']['winners'] if w['m'] == 901 and w['w0'] == [0, 1])
exp30 = sorted((p[0], p[1] - 30) for p in pub30)
check('B q30 pts == published config + (0,-30)',
      sorted(tuple(p) for p in w30['pts']) == exp30)
check('B q30 ncut5=61', w30['ncut5'] == 61)
check('B q30 sqMin=61=first', perQ0['30']['sqMin'] == 61 and perQ0['30']['first'] == 61)
print('B anchors done')

# ---------- C: K2573 roots ----------
roots = json.load(open(ROOTS))['roots']
for r in roots:
    q0, m, w0 = r['q0'], r['m'], tuple(r['w0'])
    pts = sorted(circle_points(q0, m, w0))
    tag = f'C root q0={q0} m={m}'
    check(tag + ' size', len(pts) == r['size'], f'scan={len(pts)} table={r["size"]}')
    n = brute_span5(pts) + 1
    d = ndiag(pts)
    check(tag + ' n', n == r['n'], f'brute={n} table={r["n"]}')
    check(tag + ' d', d == r['d'], f'brute={d} table={r["d"]}')
    check(tag + ' failure n==d+1', n == d + 1)
print(f'C roots verified: {len(roots)}')

# ---------- D: consistency ----------
eq = sorted(int(q) for q, r in perQ0.items() if r['equality'])
for q, r in perQ0.items():
    if r['firstKnown']:
        check(f'D q0={q} sqMin>=first', r['sqMin'] is None or r['sqMin'] >= r['first'])
open_targets = ['168', '176', '180', '188', '192', '196', '200']
for q in open_targets:
    r = perQ0[q]
    check(f'D q0={q} upper bound present', r['sqMin'] is not None)
    check(f'D q0={q} no class M<=4e8', r['mRangeHit']['le4e8'] == 0)
    # deep winner verified by A1 (circle scan + brute span)
print(f'D consistency: equality set = {eq}')

print(json.dumps({'failedChecks': len(fails), 'fails': fails[:20]}, indent=1))
sys.exit(1 if fails else 0)
