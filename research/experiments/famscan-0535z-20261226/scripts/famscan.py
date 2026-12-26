#!/usr/bin/env python3
# famscan.py - independent fam1 scan: M=(t^2+9)(b^2+9) INERT-FREE, k=3 class shapes.
# Third independent path (JS family scan + JS census + Python indep by 0541z; this is a fresh Python reimplementation).
# New focus: G-type (I-pure / R-pure / mixed) vs Dx=3 realization.
import sys, json
from math import isqrt

BOUND = int(sys.argv[1]) if len(sys.argv) > 1 else 10**8

# --- primes up to sqrt(BOUND) for trial division ---
LIM = isqrt(BOUND) + 2
_sv = bytearray([1]) * (LIM + 1)
primes = []
for i in range(2, LIM + 1):
    if _sv[i]:
        primes.append(i)
        for j in range(i * i, LIM + 1, i):
            _sv[j] = 0

def factor(n):
    f = {}
    for p in primes:
        if p * p > n: break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

# --- Cornacchia / Tonelli-Shanks: Gaussian prime pi with a^2+b^2=p, a,b>0 ---
def sqrtm1(p):
    # find s with s^2 = -1 mod p (p = 1 mod 4)
    if p % 4 != 1: return None
    # find quadratic non-residue z
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1: z += 1
    # Tonelli-Shanks for x^2 = -1  (p-1 = 2^k q)
    q, k = p - 1, 0
    while q % 2 == 0: q //= 2; k += 1
    # x = z^q, compute sqrt of (p-1) = -1
    m, c, t, r = k, pow(z, q, p), pow(p - 1, q, p), pow(1, q, p)
    while t != 1:
        i = 0; t2 = t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r

_gpcache = {}
def gprime(p):
    if p in _gpcache: return _gpcache[p]
    s = sqrtm1(p)
    a, b = p, s
    while b * b > p:
        a, b = b, a % b
    res = (b, int(isqrt(p - b * b)))
    _gpcache[p] = res
    return res

# --- class points (direct enumeration, mirrors k63class.js classPointsRaw) ---
def class_points(fact, w0x, q0=6):
    kx = ((q0 - w0x) % q0 + q0) % q0
    items = []  # (pi, e)
    for p, e in fact.items():
        a, b = gprime(p)
        items.append(((a, b), e))
    t = len(items)
    pts = set()
    f = [0] * t
    while True:
        w = (1, 0)
        for i in range(t):
            pa, pb = items[i][0]
            for _ in range(f[i]): w = (w[0] * pa - w[1] * pb, w[0] * pb + w[1] * pa)
            for _ in range(items[i][1] - f[i]): w = (w[0] * pa + w[1] * pb, -w[0] * pb + w[1] * pa)
        for base in (w, (w[0], -w[1])):
            z = base
            for _ in range(4):
                A, S = z
                if S > 0 and S % q0 == 0 and A % q0 == kx:
                    pts.add((A, S))
                z = (-z[1], z[0])
        i = t - 1
        while i >= 0 and f[i] == items[i][1]: i -= 1
        if i < 0: break
        f[i] += 1
        for j in range(i + 1, t): f[j] = 0
    out = sorted([((A + w0x) // q0, S // q0, A, S) for (A, S) in pts])
    return out

def analyze(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    X = max(xs) - min(xs)
    ysort = sorted(ys, reverse=True)
    T = ysort[0] + ysort[1]
    bb = [x + y for x, y in zip(xs, ys)]
    aa = [x - y for x, y in zip(xs, ys)]
    pi = 0
    for i in range(1, 3):
        if bb[i] > bb[pi]: pi = i
    qi = 0
    for i in range(1, 3):
        if aa[i] < aa[qi]: qi = i
    return dict(X=X, T=T, Dx=X - (xs[pi] - xs[qi]), Dy=T - (ys[pi] + ys[qi]),
                z=aa[pi] - bb[qi], pi=pi, qi=qi)

def gtype(G):
    f = factor(G)
    rs = set(p % 12 for p in f)
    if rs == {5}: return 'I'
    if rs == {1}: return 'R'
    return 'M'

# --- control ---
def control():
    for M, want in [(12325, dict(X=27, T=28, Dx=3, Dy=0, z=-4))]:
        f = factor(M)
        for w0x in (1, 5):
            pts = class_points(f, w0x)
            assert len(pts) == 3, (M, w0x, pts)
            an = analyze(pts)
            ok = all(an[k] == v for k, v in want.items())
            print('control', M, 'w0x', w0x, 'k', len(pts), an, 'OK' if ok else 'FAIL')
            assert ok

control()

# --- main scan ---
seen = {}
cands = 0
t = 2
while t * t + 9 <= BOUND // 13:
    if t % 3:
        G = t * t + 9
        b = 2
        while G * (b * b + 9) <= BOUND:
            if b % 3:
                M = G * (b * b + 9)
                cands += 1
                if M not in seen:
                    fm = factor(M)
                    if all(p % 4 == 1 for p in fm):
                        seen[M] = (t, b, G, fm)
            b += 2
    t += 2
print('fam1 INERT-FREE candidates <=', BOUND, ':', len(seen), '(raw pairs', cands, ')', file=sys.stderr)

# config classification for k=3 (close pair / w3 position / (pi,qi) role)
def classify(pts, an):
    cp = None
    for i in range(3):
        for j in range(i + 1, 3):
            if abs(pts[i][2] - pts[j][2]) == 18:
                cp = (i, j)
    if cp is None:
        return 'nocp'
    i, j = cp
    w3 = 3 - i - j
    order = sorted(range(3), key=lambda k: pts[k][0])
    p3 = order.index(w3)
    ci, cj = order.index(i), order.index(j)
    if p3 == 1:
        return 'w3mid'
    adj = i if ci == 1 else j
    if p3 == 1 or (p3 == 0 and ci == 2) or (p3 == 2 and cj == 0):
        adj = i if ((p3 == 0 and ci == 1) or (p3 == 2 and ci == 1)) else j
    far = j if adj == i else i
    s = {an['pi'], an['qi']}
    if len(s) == 1:
        return 'w3w3' if an['pi'] == w3 else 'cc'
    if s == {w3, adj}: return 'adj'
    if s == {w3, far}: return 'far'
    if s == {i, j}: return 'cppair'
    return 'other'

kdist = {}
results = []
k3 = 0
dx3c = 0
k1list = []
nocplist = []
for M, (t, b, G, fm) in sorted(seen.items()):
    pts = class_points(fm, 1)
    k = len(pts)
    kdist[k] = kdist.get(k, 0) + 1
    if k == 1:
        k1list.append(dict(M=M, t=t, b=b, tb_equal=(t == b)))
    if k >= 2:
        has18 = any(abs(pts[i][2] - pts[j][2]) == 18 for i in range(k) for j in range(i + 1, k))
        if not has18:
            nocplist.append(dict(M=M, t=t, b=b, tb_equal=(t == b), k=k))
    if k != 3: continue
    k3 += 1
    an = analyze(pts)
    cfg = classify(pts, an)
    if an['Dx'] == 3: dx3c += 1
    results.append(dict(M=M, t=t, b=b, G=G, m=M // G, gtype=gtype(G),
                        fact=[[p, e] for p, e in sorted(fm.items())],
                        X=an['X'], T=an['T'], Dx=an['Dx'], Dy=an['Dy'], z=an['z'], cfg=cfg))

print('fam1 k=3 classes:', k3, ' Dx=3:', dx3c, file=sys.stderr)
from collections import Counter
gt_dx3 = Counter(r['gtype'] for r in results if r['Dx'] == 3)
gt_all = Counter(r['gtype'] for r in results)
print('G-type tally k=3:', dict(gt_all), ' Dx=3:', dict(gt_dx3), file=sys.stderr)
gdist = Counter(r['G'] for r in results if r['Dx'] == 3)
print('Dx=3 G distribution:', dict(sorted(gdist.items())), file=sys.stderr)
cfgd = Counter((r['cfg'], r['Dx'] == 3) for r in results)
print('cfg x Dx3:', dict(sorted(cfgd.items())), file=sys.stderr)
print('kdist:', dict(sorted(kdist.items())), ' k1 all t==b:', all(x['tb_equal'] for x in k1list),
      ' nocp all t==b:', all(x['tb_equal'] for x in nocplist), file=sys.stderr)
json.dump(dict(bound=BOUND, candidates=len(seen), kdist=dict(sorted(kdist.items())),
               k3=k3, dx3count=dx3c, k1_tb_equal=k1list, nocp_tb_equal=nocplist,
               results=results),
          open('/home/user/work/famR/famscan-%d.json' % BOUND, 'w'), indent=1)
print('written', file=sys.stderr)
