#!/usr/bin/env python3
# verify_image_lb.py — independent Python verifier for the Theorem D battery
# (image-class completeness + universal lower bound). Rebuilt 2026-12-18.
#
# Deliberately different algorithms from scripts/verify_image_lb.js:
#   - point reconstruction: direct integer circle scan around the center
#     (no Gaussian rep enumeration for the verified classes)
#   - image-class reconstruction: DIRECT circle scan of 2M at parameter
#     (2q0, rho') — no (1+i) map at all — cross-checked against the (1+i)
#     construction on scanned points
#   - ncut5 / ndiagMin: exhaustive itertools.combinations (no greedy bound,
#     no pruning)
#
# Checks (any mismatch -> exit code 1):
#  1. sample classes (160 per grid): size, split sizes, PB residues, image
#     classes (rho, g, size, E2 match, nD, L3p, LB, halving set identity),
#     image classes rebuilt both ways must agree exactly.
#  2. completeness independently: reduced class via circle scan at
#     (2q0/g, 2M/g^2, rho'/g) — exact set equality + primitivity.
#  3. ALL tight cases (36 even + 112 odd): brute-force nD == first(2q0/g),
#     brute-force source n == recorded srcN, source n >= first(q0).
#  4. non-primitive universality probe (600 classes): Theorem D(iii)
#     completeness + g^2 | 2M + Corollary D1 when >= 5 points; g histogram
#     (g >= 3 appears for non-primitive sources); existence of an odd-M
#     non-primitive source with g >= 2 (Lemma G needs primitivity).
import json, math, sys
from itertools import combinations

ROOT = __file__.rsplit('/scripts/', 1)[0]
DATA = ROOT + '/data/'
OUT = ROOT + '/outputs/'

def gcd3(a, b, c):
    return math.gcd(math.gcd(abs(a), abs(b)), abs(c))

def load_first():
    rows = json.load(open(DATA + 'first-table-q0-1-80.json'))['rows'] + \
           json.load(open(DATA + 'first-table-q0-81-100.json'))['rows']
    fm = {r['q0']: r['first'] for r in rows}
    fe = json.load(open(DATA + 'first-even.json'))['first']
    for k, v in fe.items():
        k = int(k)
        if k <= 100:
            assert fm[k] == v, f"first table cross-check fail q0={k}"
        else:
            fm[k] = v
    return fm

FIRST = load_first()
def first_of(q):
    return FIRST.get(q)

def circle_scan(q, M, w0):
    """All lattice points P with (q*P - w0)^2 = M, by direct grid scan."""
    cx, cy = w0[0] / q, w0[1] / q
    r = (math.isqrt(M - 1) + 1) / q if M > 0 else 0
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

def norm_key(pts):
    mnx = min(p[0] for p in pts); mny = min(p[1] for p in pts)
    return tuple(sorted((p[0] - mnx, p[1] - mny) for p in pts))

def set_key(pts):
    return tuple(sorted(pts))

def reps(M):
    out = []
    for x in range(0, math.isqrt(M) + 1):
        y2 = M - x * x
        y = math.isqrt(y2)
        if y * y != y2:
            continue
        if x == 0: out += [(0, y), (0, -y)]
        elif y == 0: out += [(x, 0), (-x, 0)]
        else: out += [(x, y), (x, -y), (-x, y), (-x, -y)]
    return out

FAILS = []
def check(cond, label):
    if not cond:
        FAILS.append(label)
        print('FAIL:', label)

def verify_sample_record(rec, stats):
    q, M, rho, w0 = rec['q'], rec['M'], rec['rho'], rec['w0']
    pts = circle_scan(q, M, tuple(w0))
    check(len(pts) == rec['size'], f"1 size q={q} M={M} rho={rho}: {len(pts)} != {rec['size']}")
    C0 = [p for p in pts if (p[0] - p[1]) % 2 == 0]
    C1 = [p for p in pts if (p[0] - p[1]) % 2 == 1]
    check((len(C0), len(C1)) == (rec['e0'], rec['e1']), f"1 split q={q} M={M} rho={rho}")
    # PB + (1+i)-image
    rho0 = (-(w0[0] - w0[1])) % (2 * q), (-(w0[0] + w0[1])) % (2 * q)
    rho1 = (rho0[0] + q) % (2 * q), (rho0[1] + q) % (2 * q)
    hit = {}
    for P in pts:
        zx, zy = q * P[0] - w0[0], q * P[1] - w0[1]
        ax, ay = zx - zy, zx + zy
        key = (ax % (2 * q), ay % (2 * q))
        check(key in (rho0, rho1), f"1 PB q={q} M={M} rho={rho} imgRho={key}")
        hit.setdefault(key, []).append((ax, ay))
    check(len(hit) == len(rec['img']), f"1 imgCount q={q} M={M} rho={rho}: {len(hit)} != {len(rec['img'])}")
    exp0 = [((p[0] - p[1]) // 2, (p[0] + p[1]) // 2) for p in C0]
    exp1 = [((p[0] - p[1] - 1) // 2, (p[0] + p[1] - 1) // 2) for p in C1]
    k0 = norm_key(exp0) if exp0 else None
    k1 = norm_key(exp1) if exp1 else None
    for irec in rec['img']:
        rp = tuple(irec['rho'])
        check(rp in hit, f"1 imgRho present q={q} M={M} rho={rp}")
        g = gcd3(rp[0], rp[1], 2 * q)
        check(g == irec['g'], f"1 g q={q} M={M} imgRho={rp}: {g} != {irec['g']}")
        gexp = 1 if M % 2 == 1 else 2
        check(g == gexp, f"1 LemmaG q={q} M={M} imgRho={rp}: g={g} exp={gexp}")
        wp = ((2 * q - rp[0]) % (2 * q), (2 * q - rp[1]) % (2 * q))
        dpts_gauss = [((ax + wp[0]) // (2 * q), (ay + wp[1]) // (2 * q)) for ax, ay in hit[rp]]
        # DIRECT circle scan of 2M at (2q, rho') — independent of (1+i)
        dpts_direct = circle_scan(2 * q, 2 * M, wp)
        check(set_key(dpts_gauss) == set_key(dpts_direct),
              f"1 imgDirect q={q} M={M} imgRho={rp}: gauss {len(dpts_gauss)} vs direct {len(dpts_direct)}")
        check(len(dpts_direct) == irec['size'], f"1 imgSize q={q} M={M} imgRho={rp}")
        # completeness: reduced class via direct scan at (2q/g, 2M/g^2, rho'/g)
        M2 = 2 * M // (g * g)
        check(2 * M % (g * g) == 0, f"1 g^2|2M q={q} M={M} imgRho={rp} g={g}")
        Q2 = 2 * q // g
        rp2 = (rp[0] // g, rp[1] // g)
        w2 = ((Q2 - rp2[0]) % Q2, (Q2 - rp2[1]) % Q2)
        red = circle_scan(Q2, M2, w2)
        check(set_key(red) == set_key(dpts_direct),
              f"1 completeness q={q} M={M} imgRho={rp} g={g}: red {len(red)} vs img {len(dpts_direct)}")
        check(gcd3(rp2[0], rp2[1], Q2) == 1, f"1 redPrim q={q} M={M} imgRho={rp} g={g}")
        # halving dictionary (v2 = 1)
        if M % 2 == 0:
            rph = (rp[0] // 2 % q, rp[1] // 2 % q)
            wh = ((q - rph[0]) % q, (q - rph[1]) % q)
            half = circle_scan(q, M // 2, wh)
            check(set_key(half) == set_key(dpts_direct),
                  f"1 halving q={q} M={M} imgRho={rp}: half {len(half)} vs img {len(dpts_direct)}")
            check(M // 2 % 2 == 1, f"1 M/2 odd q={q} M={M}")
            check(gcd3(rph[0], rph[1], q) == 1, f"1 halfPrim q={q} M={M} imgRho={rp}")
        # E2 match
        dk = norm_key(dpts_direct)
        which = 'C0' if dk == k0 else ('C1' if dk == k1 else 'none')
        check(which == irec['match'] and which != 'none',
              f"1 E2 q={q} M={M} imgRho={rp}: {which} != {irec['match']}")
        # L3p + LB
        if len(dpts_direct) >= 5:
            nD = ncut5_exhaustive(dpts_direct)
            check(nD == irec['nD'], f"1 nD q={q} M={M} imgRho={rp}: {nD} != {irec['nD']}")
            f2g = first_of(2 * q // g)
            check(f2g == irec['first2g'], f"1 first2g q={q} M={M} imgRho={rp}")
            check(nD >= f2g, f"1 LB q={q} M={M} imgRho={rp}: nD={nD} < first(2q/g)={f2g}")
            check((nD == f2g) == irec['tight'], f"1 tightFlag q={q} M={M} imgRho={rp}")
            part = C0 if which == 'C0' else C1
            if len(part) >= 5:
                ndPart = ndiag_exhaustive(part)
                check(nD == ndPart / 2 + 1, f"1 L3p q={q} M={M} imgRho={rp}: nD={nD} ndPart={ndPart}")
            stats['l3p'] += 1
        stats['img'] += 1
    stats['classes'] += 1

def verify_tight(t, stats):
    q, M, rho, imgRho, g = t['q'], t['M'], t['rho'], t['imgRho'], t['g']
    w0 = ((q - rho[0]) % q, (q - rho[1]) % q)
    pts = circle_scan(q, M, w0)
    n = ncut5_exhaustive(pts)
    check(n == t['srcN'], f"3 srcN q={q} M={M}: {n} != {t['srcN']}")
    check(n >= first_of(q), f"3 srcN>=first q={q} M={M}: {n} < {first_of(q)}")
    wp = ((2 * q - imgRho[0]) % (2 * q), (2 * q - imgRho[1]) % (2 * q))
    dpts = circle_scan(2 * q, 2 * M, wp)
    check(len(dpts) == t['size'], f"3 tightSize q={q} M={M}")
    nD = ncut5_exhaustive(dpts)
    f2g = first_of(2 * q // g)
    check(nD == t['nD'] == f2g, f"3 tight nD q={q} M={M} imgRho={imgRho}: nD={nD} rec={t['nD']} first(2q/g)={f2g}")
    check(g == (1 if M % 2 == 1 else 2), f"3 tight g q={q} M={M} g={g}")
    stats['tight'] += 1

def nonprim_probe(stats):
    """600 non-primitive classes: Theorem D(iii) universal + D1 + g histogram."""
    gHist = {}
    oddM_ggt1 = []
    gge3 = []
    lbChecks = 0
    cases = 0
    perQ = {}
    qList = list(range(4, 25, 2)) + list(range(3, 16, 2))
    for q in qList:
        for M in range(5, 30001):
            if M % 4 in (0, 3):
                continue
            rs = reps(M)
            if len(rs) < 5:
                continue
            seen = {}
            for x, y in rs:
                key = (x % q, y % q)
                seen.setdefault(key, []).append((x, y))
            for rho, rr in seen.items():
                if gcd3(rho[0], rho[1], q) == 1:
                    continue  # primitive: not this probe
                if perQ.get(q, 0) >= 40:
                    break
                w0 = ((q - rho[0]) % q, (q - rho[1]) % q)
                pts = [( (x + w0[0]) // q, (y + w0[1]) // q) for x, y in rr]
                if any((x + w0[0]) % q or (y + w0[1]) % q for x, y in rr):
                    continue
                if len(pts) < 3:
                    continue
                # image classes via (1+i)
                hit = {}
                for P in pts:
                    zx, zy = q * P[0] - w0[0], q * P[1] - w0[1]
                    ax, ay = zx - zy, zx + zy
                    hit.setdefault((ax % (2 * q), ay % (2 * q)), []).append((ax, ay))
                for rp, ureps in hit.items():
                    g = gcd3(rp[0], rp[1], 2 * q)
                    gHist[g] = gHist.get(g, 0) + 1
                    check(2 * M % (g * g) == 0, f"4 g^2|2M q={q} M={M} rho={rho} imgRho={rp} g={g}")
                    wp = ((2 * q - rp[0]) % (2 * q), (2 * q - rp[1]) % (2 * q))
                    dpts = [((ax + wp[0]) // (2 * q), (ay + wp[1]) // (2 * q)) for ax, ay in ureps]
                    M2, Q2 = 2 * M // (g * g), 2 * q // g
                    rp2 = (rp[0] // g, rp[1] // g)
                    w2 = ((Q2 - rp2[0]) % Q2, (Q2 - rp2[1]) % Q2)
                    red = circle_scan(Q2, M2, w2)
                    check(set_key(red) == set_key(dpts),
                          f"4 completeness q={q} M={M} rho={rho} imgRho={rp} g={g}: {len(red)} vs {len(dpts)}")
                    check(gcd3(rp2[0], rp2[1], Q2) == 1, f"4 redPrim q={q} M={M} imgRho={rp} g={g}")
                    if M % 2 == 1 and g > 1 and len(oddM_ggt1) < 5:
                        oddM_ggt1.append({'q': q, 'M': M, 'rho': list(rho), 'imgRho': list(rp), 'g': g})
                    if g >= 3 and len(gge3) < 5:
                        gge3.append({'q': q, 'M': M, 'rho': list(rho), 'imgRho': list(rp), 'g': g})
                    if len(dpts) >= 5:
                        nD = ncut5_exhaustive(dpts)
                        f2g = first_of(2 * q // g)
                        check(f2g is not None, f"4 first present q={q} g={g}")
                        check(nD >= f2g, f"4 D1 q={q} M={M} rho={rho} imgRho={rp} g={g}: nD={nD} < {f2g}")
                        lbChecks += 1
                cases += 1
                perQ[q] = perQ.get(q, 0) + 1
                if cases >= 600:
                    break
            if cases >= 600 or perQ.get(q, 0) >= 40:
                break
        if cases >= 600:
            break
    stats['probe'] = {'cases': cases, 'gHist': gHist, 'oddM_ggt1': oddM_ggt1,
                      'gge3': gge3, 'lbChecks': lbChecks}
    check(len(gge3) > 0, "4 expected g>=3 to appear for non-primitive sources")
    check(len(oddM_ggt1) > 0, "4 expected odd-M non-primitive source with g>=2 (Lemma G needs primitivity)")

def main():
    stats = {'classes': 0, 'img': 0, 'l3p': 0, 'tight': 0, 'probe': None}
    for mode in ['even', 'odd']:
        d = json.load(open(OUT + f'image-lb-{mode}.json'))
        for rec in d['sample']:
            verify_sample_record(rec, stats)
    print(f"sample classes verified: {stats['classes']}, image classes: {stats['img']}, L3p brute: {stats['l3p']}")
    for mode in ['even', 'odd']:
        d = json.load(open(OUT + f'image-lb-{mode}.json'))
        for t in d['lb']['tightList']:
            verify_tight(t, stats)
    print(f"tight cases brute-verified: {stats['tight']}")
    nonprim_probe(stats)
    print(f"non-primitive probe: {stats['probe']['cases']} classes, gHist={stats['probe']['gHist']}, "
          f"lbChecks={stats['probe']['lbChecks']}, oddM_ggt1={len(stats['probe']['oddM_ggt1'])}, gge3={len(stats['probe']['gge3'])}")
    result = {'all_ok': not FAILS, 'fails': len(FAILS), 'stats': stats}
    json.dump(result, open(OUT + 'python-verify.json', 'w'), indent=1)
    if FAILS:
        print(f"TOTAL FAILS: {len(FAILS)}")
        sys.exit(1)
    print('ALL PASS')

main()
