#!/usr/bin/env python3
# census_even.py — independent Python verifier for the 2026-12-18 0120z
# even-q0 L4 census (kit even-l4-census-0120z).
#
# Deliberately different algorithms from scripts/census_even.js:
#   - point reconstruction: direct integer circle scan around the center
#     (no Gaussian rep enumeration, no residue grouping)
#   - ncut5 / ndiagMin: exhaustive itertools.combinations over all 5-subsets
#     (no greedy initialization, no branch-and-bound pruning)
#
# Checks (all must PASS; any mismatch -> exit code 1):
#  A. all hardCases (84): size, n, nd, slack, diag {W,H,ndQ,square,swNE,nwSE}
#  B. all sample classes (212): A-checks + e0/e1 split sizes + image classes
#     (rho, size, prim, match C0/C1 point-set identity) + L3p for parts >= 5
#     + sanity n >= first(q0), nD >= first(2*q0)
#  C. the 16 v2=1 L4 violations: case-3 A-odd theory — for a span-argmin
#     5-subset Q* with square bbox m x m and a diagonal corner pair in Q*,
#     the center c = w0/q satisfies, in SW-origin shifted coords,
#     c - SW = (tau/2, m - tau/2), tau = A/B reduced with A odd, B = q0/2,
#     and M = A^2 + (2*m*B - A)^2  (hence M = 2 mod 4).
#  D. E1 direct recount: M in [8, 200000] step 4 with reps -> 12459 values,
#     primitive classes at even q0 in {4..64} -> 0.
import json, math, sys
from itertools import combinations
from functools import lru_cache
from fractions import Fraction

ROOT = __file__.rsplit('/scripts/', 1)[0]
CEN = json.load(open(ROOT + '/outputs/census-even.json'))
FIRST = json.load(open(ROOT + '/data/first-even.json'))['first']

def gcd3(a, b, c):
    return math.gcd(math.gcd(abs(a), abs(b)), abs(c))

def circle_scan(q, M, w0):
    """All lattice points P with (q*P - w0)^2 = M, by direct grid scan."""
    cx, cy = w0[0] / q, w0[1] / q
    r = math.isqrt(M) / q  # radius = sqrt(M)/q; isqrt(M) >= sqrt(M) is false-safe upper? use ceil
    r = math.isqrt(M - 1) + 1  # ceil(sqrt(M))
    r = r / q
    pts = []
    for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
        for y in range(math.floor(cy - r), math.ceil(cy + r) + 1):
            zx, zy = q * x - w0[0], q * y - w0[1]
            if zx * zx + zy * zy == M:
                pts.append((x, y))
    return pts

def ncut5_exhaustive(pts):
    best = None
    for sub in combinations(pts, 5):
        xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
        s = max(max(xs) - min(xs), max(ys) - min(ys)) + 1
        if best is None or s < best:
            best = s
    return best

def ndiag_exhaustive(pts):
    uv = [(p[0] - p[1], p[0] + p[1]) for p in pts]
    best = None
    for sub in combinations(uv, 5):
        us = [p[0] for p in sub]; vs = [p[1] for p in sub]
        s = max(max(us) - min(us), max(vs) - min(vs))
        if best is None or s < best:
            best = s
    return best

def diag_opt(pts, want=None):
    """Over span-argmin 5-subsets: if want is given, verify that SOME argmin
    subset has exactly the recorded diag (W,H,ndQ,square,swNE,nwSE) — the JS
    diagOpt reports one argmin subset (first in its recursion order), so the
    correct independent check is existence of a matching argmin subset."""
    n = ncut5_exhaustive(pts)
    found = []
    for sub in combinations(pts, 5):
        xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
        if max(max(xs) - min(xs), max(ys) - min(ys)) + 1 != n:
            continue
        mnx, mxx, mny, mxy = min(xs), max(xs), min(ys), max(ys)
        has = set(sub)
        us = [p[0] - p[1] for p in sub]; vs = [p[0] + p[1] for p in sub]
        rec = {
            'W': mxx - mnx, 'H': mxy - mny,
            'ndQ': max(max(us) - min(us), max(vs) - min(vs)),
            'square': (mxx - mnx) == (mxy - mny),
            'swNE': (mnx, mny) in has and (mxx, mxy) in has,
            'nwSE': (mnx, mxy) in has and (mxx, mny) in has,
        }
        if want is None:
            found.append(rec)
        elif all(rec[k] == want[k] for k in rec):
            return True
    if want is not None:
        return False
    return found

def norm_key(pts):
    mnx = min(p[0] for p in pts); mny = min(p[1] for p in pts)
    return tuple(sorted((p[0] - mnx, p[1] - mny) for p in pts))

FAILS = []

def check(cond, label):
    if not cond:
        FAILS.append(label)
        print('FAIL:', label)

# ---------- A+B: hardCases and sample ----------
nA = nB = 0
for hc in CEN['hardCases']:
    q, M, rho = hc['q'], hc['M'], hc['rho']
    w0 = ((q - rho[0]) % q, (q - rho[1]) % q)
    pts = circle_scan(q, M, w0)
    check(len(pts) == hc['size'], f"A size q={q} M={M} rho={rho}: {len(pts)} != {hc['size']}")
    n = ncut5_exhaustive(pts)
    nd = ndiag_exhaustive(pts)
    check(n == hc['n'], f"A n q={q} M={M} rho={rho}: {n} != {hc['n']}")
    check(nd == hc['nd'], f"A nd q={q} M={M} rho={rho}: {nd} != {hc['nd']}")
    check(2 * n - 4 - nd == hc['slack'], f"A slack q={q} M={M}")
    d = diag_opt(pts, want=hc['diag'])
    check(d, f"A diag realized q={q} M={M} rho={rho}: want={hc['diag']}")
    check(n >= FIRST[str(q)], f"A n>=first q={q} M={M} n={n}")
    nA += 1

for s in CEN['sample']:
    q, M, rho, w0 = s['q'], s['M'], s['rho'], s['w0']
    pts = circle_scan(q, M, tuple(w0))
    check(len(pts) == s['size'], f"B size q={q} M={M} rho={rho}")
    n = ncut5_exhaustive(pts)
    nd = ndiag_exhaustive(pts)
    check(n == s['n'] and nd == s['nd'], f"B n/nd q={q} M={M} rho={rho}: {n},{nd} != {s['n']},{s['nd']}")
    check(n >= FIRST[str(q)], f"B n>=first q={q} M={M} n={n}")
    C0 = [p for p in pts if (p[0] - p[1]) % 2 == 0]
    C1 = [p for p in pts if (p[0] - p[1]) % 2 == 1]
    check((len(C0), len(C1)) == (s['e0'], s['e1']), f"B split q={q} M={M} rho={rho}")
    # image classes of the whole class, mod 2q
    hit = {}
    for P in pts:
        zx, zy = q * P[0] - w0[0], q * P[1] - w0[1]
        assert zx * zx + zy * zy == M
        ax, ay = zx - zy, zx + zy
        key = (ax % (2 * q), ay % (2 * q))
        hit.setdefault(key, []).append((ax, ay))
    check(len(hit) == len(s['img']), f"B img count q={q} M={M} rho={rho}")
    if s['v2'] == 0:
        # E2: each image class point set == T(C0) or T(C1)-(1/2,1/2) up to translation
        exp0 = [((p[0] - p[1]) // 2, (p[0] + p[1]) // 2) for p in C0]
        exp1 = [((p[0] - p[1] - 1) // 2, (p[0] + p[1] - 1) // 2) for p in C1]
        k0 = norm_key(exp0) if exp0 else None
        k1 = norm_key(exp1) if exp1 else None
        for rec in s['img']:
            key = tuple(rec['rho'])
            check(key in hit, f"B img rho present q={q} M={M} rho={rec['rho']}")
            reps = hit[key]
            g = gcd3(key[0], key[1], 2 * q)
            check((g == 1) == rec['prim'], f"B img prim q={q} M={M} rho={rec['rho']}")
            check(len(reps) == rec['size'], f"B img size q={q} M={M} rho={rec['rho']}")
            wx, wy = (2 * q - key[0]) % (2 * q), (2 * q - key[1]) % (2 * q)
            dpts = [((ax + wx) // (2 * q), (ay + wy) // (2 * q)) for ax, ay in reps]
            k = norm_key(dpts)
            which = 'C0' if k == k0 else ('C1' if k == k1 else 'none')
            check(which == rec['match'], f"B img match q={q} M={M} rho={rec['rho']}: {which} != {rec['match']}")
            check(which != 'none', f"B img match none q={q} M={M} rho={rec['rho']}")
            if len(dpts) >= 5 and which != 'none':
                nD = ncut5_exhaustive(dpts)
                part = C0 if which == 'C0' else C1
                ndPart = ndiag_exhaustive(part)
                check(nD == ndPart / 2 + 1, f"B L3p q={q} M={M} rho={rec['rho']}: nD={nD} ndPart={ndPart}")
                check(nD >= FIRST[str(2 * q)], f"B nD>=first2 q={q} M={M} nD={nD}")
    else:
        # E1 image: every hit residue imprimitive mod 2q
        for rec in s['img']:
            key = tuple(rec['rho'])
            check(key in hit, f"B img rho present q={q} M={M} rho={rec['rho']}")
            g = gcd3(key[0], key[1], 2 * q)
            check(g != 1, f"B E1img primitive! q={q} M={M} rho={rec['rho']}")
            check((g == 1) == rec['prim'] and len(hit[key]) == rec['size'], f"B img rec q={q} M={M} rho={rec['rho']}")
    nB += 1

# ---------- C: case-3 A-odd theory on the 16 v2=1 violations ----------
nC = 0
for hc in CEN['hardCases']:
    if hc['v2'] != 1:
        continue
    q, M, rho = hc['q'], hc['M'], hc['rho']
    w0 = ((q - rho[0]) % q, (q - rho[1]) % q)
    pts = circle_scan(q, M, w0)
    n = ncut5_exhaustive(pts)
    cx, cy = Fraction(w0[0], q), Fraction(w0[1], q)
    ok_cfg = False
    for reflect in (False, True):
        # reflect y -> -y turns the nwSE config into swNE (class maps to class)
        P = [(x, -y) for x, y in pts] if reflect else pts
        C = (cx, -cy) if reflect else (cx, cy)
        for sub in combinations(P, 5):
            xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
            mnx, mxx, mny, mxy = min(xs), max(xs), min(ys), max(ys)
            if max(mxx - mnx, mxy - mny) + 1 != n:
                continue
            m = mxx - mnx
            if m != mxy - mny:
                continue  # need square bbox
            has = set(sub)
            if not ((mnx, mny) in has and (mxx, mxy) in has):
                continue  # need SW,NE in Q*
            # center on bisector: (c-SW) sums to m
            dx = C[0] - mnx; dy = C[1] - mny
            if dx + dy != m:
                check(False, f"C bisector q={q} M={M} rho={rho} reflect={reflect}")
                continue
            tau = 2 * dx
            A, B = tau.numerator, tau.denominator
            check(A % 2 == 1, f"C A odd q={q} M={M} rho={rho}: A={A}")
            check(B == q // 2, f"C B=q/2 q={q} M={M} rho={rho}: B={B} q/2={q//2}")
            check(A * A + (2 * m * B - A) ** 2 == M,
                  f"C M identity q={q} M={M} rho={rho}: A={A} B={B} m={m} -> {A*A + (2*m*B-A)**2}")
            ok_cfg = True
            break
        if ok_cfg:
            break
    check(ok_cfg, f"C config found q={q} M={M} rho={rho}")
    nC += 1

# ---------- D: E1 direct recount ----------
def reps_count_and_classes(Mmax=200000):
    m_with = 0
    prim_classes = 0
    for M in range(8, Mmax + 1, 4):
        r = math.isqrt(M)
        found = False
        for x in range(0, r + 1):
            y2 = M - x * x
            y = math.isqrt(y2)
            if y * y == y2:
                found = True
                break
        if not found:
            continue
        m_with += 1
        # collect reps (all signs), then check primitive classes at even q0
        rs = []
        for x in range(0, r + 1):
            y2 = M - x * x
            y = math.isqrt(y2)
            if y * y != y2:
                continue
            if x == 0:
                rs += [(0, y), (0, -y)]
            elif y == 0:
                rs += [(x, 0), (-x, 0)]
            else:
                rs += [(x, y), (x, -y), (-x, y), (-x, -y)]
        for q in range(4, 65, 2):
            seen = set()
            for x, y in rs:
                key = (x % q, y % q)
                if key in seen:
                    continue
                seen.add(key)
                if gcd3(key[0], key[1], q) == 1:
                    prim_classes += 1
    return m_with, prim_classes

m_with, prim_classes = reps_count_and_classes()
check(m_with == CEN['e1Direct']['mChecked'], f"D mChecked {m_with} != {CEN['e1Direct']['mChecked']}")
check(prim_classes == 0, f"D primitive classes {prim_classes} != 0")

print(f'hardCases verified: {nA}, sample verified: {nB}, violations theory-checked: {nC}')
print(f'E1 direct: mChecked={m_with} (expect {CEN["e1Direct"]["mChecked"]}), primitiveClasses={prim_classes}')
if FAILS:
    print(f'TOTAL FAILS: {len(FAILS)}')
    sys.exit(1)
print('ALL PASS')
