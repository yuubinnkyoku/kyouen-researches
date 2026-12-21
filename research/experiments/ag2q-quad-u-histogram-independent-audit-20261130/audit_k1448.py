#!/usr/bin/env python3
# K1448 independent audit of K1446 (odd-q) + K1447 (even-q) 4-arc u-histogram closed forms.
#
# Method-independence from both kits:
#   - GF(2^h) built from DIFFERENT irreducible polynomials than the kits where alternatives
#     exist (q=8: x^3+x^2+1 = 0b1101 vs kit 0b1011; q=16: x^4+x^3+1 = 0b11011 vs kit 0b10011;
#     q=32: x^5+x^4+x^3+x+1 = 0b111011 vs kit 0b100101). Irreducibility asserted at runtime.
#   - projective points normalized by LAST-nonzero-coordinate scaling (kits use FIRST-nonzero).
#   - no numpy, no LCG: 4-arcs enumerated as unordered combinations in lexicographic order.
#   - per-arc histogram computed by a DIFFERENT algorithm than the kits' per-line sweeps:
#     held=1 via per-diagonal-point line-set arithmetic ((q+1) - |S-lines ∪ other-D lines|),
#     held=2/3 via explicit diagonal-edge/diagonal-line incidence tests,
#     held=0 as residual of the per-arc avoiding-line count (6 distinct pair-lines verified
#     per arc => |lines meeting S| = 4(q+1)-6 => avoiding = q^2-3q+3).
#   - N_quad(q) checked against the ordered-tuple route 24N = (q^2+q+1)(q^2+q)q^2(q-1)^2
#     and against direct combination enumeration for q in {3,4,5,7,8,9}.
#
# Phases (each writes out/audit_k1448_<phase>.json):
#   p1: A1 odd q=3,5,7 exhaustive per-arc histograms + structural diagonal facts
#   p2: A2 even q=4,8 exhaustive per-arc histograms + diagonal-line facts
#   p3: A3 q=9 exhaustive arc count + first-3000 histogram; A7 counts for odd q
#   p4: A4 q=16,32 first-3000/1000 sampled histograms; A5/A6 identities q<=64; A7 counts even q
#   merge: combine phase results into out/audit_k1448.json

import itertools, json, os, sys, time

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')

# ---------------- fields ----------------
def gf_even(q):
    MOD = {4: 0b111, 8: 0b1101, 16: 0b11001, 32: 0b111011}[q]
    h = {4: 2, 8: 3, 16: 4, 32: 5}[q]
    def reducible(m):
        for g in range(3, 1 << ((h + 2) // 2 + 1), 2):
            dg = g.bit_length() - 1
            if dg < 1 or dg > h // 2:
                continue
            r = m
            while r and r.bit_length() - 1 >= dg:
                r ^= g << (r.bit_length() - 1 - dg)
            if r == 0:
                return True
        return False
    assert not reducible(MOD), 'chosen even polynomial reducible'
    def mul(a, b):
        r, x, m = 0, a, b
        while m:
            if m & 1:
                r ^= x
            m >>= 1
            x <<= 1
            if x & (1 << h):
                x ^= MOD
        return r
    inv = [0] * q
    for x in range(1, q):
        for y in range(1, q):
            if mul(x, y) == 1:
                inv[x] = y
                break
    assert all(inv[x] for x in range(1, q))
    return {'q': q, 'add': lambda a, b: a ^ b, 'sub': lambda a, b: a ^ b,
            'mul': mul, 'inv': lambda a: inv[a], 'zero': 0, 'one': 1}

def gf_odd(q):
    if q in (3, 5, 7, 11, 13):
        inv = [0] * q
        for x in range(1, q):
            inv[x] = pow(x, -1, q)
        return {'q': q, 'add': lambda a, b: (a + b) % q, 'sub': lambda a, b: (a - b) % q,
                'mul': lambda a, b: (a * b) % q, 'inv': lambda a: inv[a], 'zero': 0, 'one': 1}
    if q == 9:
        p = 3
        def dec(e):
            return e % p, e // p
        def enc(a, b):
            return a + b * p
        def mul(a, b):
            a1, a2 = dec(a)
            b1, b2 = dec(b)
            return enc((a1 * b1 + 2 * a2 * b2) % p, (a1 * b2 + a2 * b1) % p)
        inv = [0] * q
        for x in range(1, q):
            for y in range(1, q):
                if mul(x, y) == 1:
                    inv[x] = y
                    break
        assert all(inv[x] for x in range(1, q))
        return {'q': q,
                'add': lambda a, b: enc((a % p + b % p) % p, (a // p + b // p) % p),
                'sub': lambda a, b: enc((a % p - b % p) % p, (a // p - b // p) % p),
                'mul': mul, 'inv': lambda a: inv[a], 'zero': 0, 'one': 1}
    raise ValueError('unsupported odd q %d' % q)

# ---------------- PG(2,q) ----------------
def build_pg(F):
    q = F['q']
    mul, add, sub, inv = F['mul'], F['add'], F['sub'], F['inv']
    pts = []
    index = {}
    for t in itertools.product(range(q), repeat=3):
        if t == (0, 0, 0):
            continue
        nz = 2
        while t[nz] == 0:
            nz -= 1
        w = inv(t[nz])
        tt = (mul(t[0], w), mul(t[1], w), mul(t[2], w))
        if tt not in index:
            index[tt] = len(pts)
            pts.append(tt)
    v = len(pts)
    assert v == q * q + q + 1, v

    def cross(u, w):
        return (sub(mul(u[1], w[2]), mul(u[2], w[1])),
                sub(mul(u[2], w[0]), mul(u[0], w[2])),
                sub(mul(u[0], w[1]), mul(u[1], w[0])))

    lines = []
    lindex = {}
    for t in itertools.product(range(q), repeat=3):
        if t == (0, 0, 0):
            continue
        nz = 2
        while t[nz] == 0:
            nz -= 1
        w = inv(t[nz])
        tt = (mul(t[0], w), mul(t[1], w), mul(t[2], w))
        if tt not in lindex:
            lindex[tt] = len(lines)
            lines.append(tt)
    assert len(lines) == v

    # linesets[p] = set of line indices through point p
    linesets = [set() for _ in range(v)]
    for li, L in enumerate(lines):
        for pi, P in enumerate(pts):
            if add(add(mul(L[0], P[0]), mul(L[1], P[1])), mul(L[2], P[2])) == 0:
                linesets[pi].add(li)
    assert all(len(s) == q + 1 for s in linesets)

    # pairLine[i][j] = line through points i, j
    def norm(t):
        nz = 2
        while t[nz] == 0:
            nz -= 1
        w = inv(t[nz])
        return (mul(t[0], w), mul(t[1], w), mul(t[2], w))
    pairLine = [[-1] * v for _ in range(v)]
    for i in range(v):
        Pi = pts[i]
        for j in range(i + 1, v):
            k = lindex[norm(cross(Pi, pts[j]))]
            pairLine[i][j] = k
            pairLine[j][i] = k
            assert k in linesets[i] and k in linesets[j]
    return {'q': q, 'v': v, 'pts': pts, 'lines': lines, 'index': index,
            'linesets': linesets, 'pairLine': pairLine, 'F': F, 'cross': cross}

def det3(pg, i, j, k):
    F = pg['F']
    m, s, ad = F['mul'], F['sub'], F['add']
    a, b, c = pg['pts'][i], pg['pts'][j], pg['pts'][k]
    # det = a0(b1c2-b2c1) - a1(b0c2-b2c0) + a2(b0c1-b1c0)
    #      = a0(b1c2-b2c1) + a1(b2c0-b0c2) + a2(b0c1-b1c0)
    return ad(ad(m(a[0], s(m(b[1], c[2]), m(b[2], c[1]))),
                m(a[1], s(m(b[2], c[0]), m(b[0], c[2])))),
              m(a[2], s(m(b[0], c[1]), m(b[1], c[0]))))

def enumerate_arcs(pg, limit=None):
    """4-arcs (unordered point-index tuples) in lexicographic combination order.
    limit: stop after that many arcs (deterministic lazy sampling, no RNG)."""
    v = pg['v']
    pl = pg['pairLine']
    arcs = []
    ap = arcs.append
    for combo in itertools.combinations(range(v), 4):
        a, b, c, d = combo
        if pl[a][b] == pl[a][c]:
            continue
        if pl[a][b] == pl[a][d]:
            continue
        if pl[a][c] == pl[a][d]:
            continue
        if pl[b][c] == pl[b][d]:
            continue
        ap(combo)
        if limit is not None and len(arcs) >= limit:
            break
    return arcs

def diagonal_points(pg, arc):
    F = pg['F']
    pts = pg['pts']
    cross = pg['cross']
    a, b, c, d = arc

    def meet(i, j, k, l):
        L1 = cross(pts[i], pts[j])
        L2 = cross(pts[k], pts[l])
        P = cross(L1, L2)
        nz = 2
        while P[nz] == 0:
            nz -= 1
        w = F['inv'](P[nz])
        return (F['mul'](P[0], w), F['mul'](P[1], w), F['mul'](P[2], w))

    return [pg['index'][t] for t in
            (meet(a, b, c, d), meet(a, c, b, d), meet(a, d, b, c))]

def audit_arcs(pg, arcs, qeven):
    """Independent per-arc histogram algorithm. Returns aggregate result dict."""
    q = pg['q']
    pl = pg['pairLine']
    ls = pg['linesets']
    n_avoid_expected = q * q - 3 * q + 3
    exp = ({3: 1, 2: 0, 1: 3 * (q - 2), 0: (q - 2) * (q - 4)} if qeven
           else {3: 0, 2: 3, 1: 3 * (q - 3), 0: (q - 3) ** 2})
    T = [0, 0, 0, 0]
    bad_hist = bad_ddist = bad_dcoll = bad_delta = bad_pairs = 0
    for arc in arcs:
        a, b, c, d = arc
        # 6 pair-lines distinct (guaranteed for arcs; verified)
        pl6 = (pl[a][b], pl[a][c], pl[a][d], pl[b][c], pl[b][d], pl[c][d])
        if len(set(pl6)) != 6:
            bad_pairs += 1
            continue
        D = diagonal_points(pg, arc)
        if len(set(D)) != 3:
            bad_ddist += 1
            continue
        d0, d1, d2 = D
        s0, s1, s2, s3 = ls[a], ls[b], ls[c], ls[d]
        h3 = h2 = h1 = 0
        if qeven:
            delta = pl[d0][d1]
            if delta not in ls[d2]:
                bad_dcoll += 1
                continue
            if delta in s0 or delta in s1 or delta in s2 or delta in s3:
                bad_delta += 1
                continue
            h3 = 1
            # held=2: any line through two diagonal points is delta -> none besides
            # (d0,d1),(d0,d2),(d1,d2) all map to delta; verify
            if pl[d0][d2] != delta or pl[d1][d2] != delta:
                bad_dcoll += 1
                continue
        else:
            if det3(pg, d0, d1, d2) == 0:
                bad_dcoll += 1
                continue
            # held=2: the 3 diagonal edges
            for (i, j, k) in ((d0, d1, d2), (d0, d2, d1), (d1, d2, d0)):
                L = pl[i][j]
                if L in s0 or L in s1 or L in s2 or L in s3:
                    continue  # meets S -> not S-avoiding
                if L in ls[k]:
                    bad_dcoll += 1
                    continue
                h2 += 1
        # held=1: per diagonal point
        for i in range(3):
            Di = D[i]
            others = [D[j] for j in range(3) if j != i]
            slines = {pl[Di][a], pl[Di][b], pl[Di][c], pl[Di][d]}
            dlines = {pl[Di][o] for o in others}
            excl = slines | dlines
            # every excluded line must actually pass through Di (sanity, cheap)
            if not all(L in ls[Di] for L in excl):
                bad_pairs += 1
                continue
            h1 += (q + 1) - len(excl)
        h0 = n_avoid_expected - (h3 + h2 + h1)
        if (h3, h2, h1, h0) != (exp[3], exp[2], exp[1], exp[0]):
            bad_hist += 1
            continue
        T[3] += h3
        T[2] += h2
        T[1] += h1
        T[0] += h0
    return {'q': q, 'N_arcs': len(arcs), 'T3': T[3], 'T4': T[2], 'T5': T[1], 'T6': T[0],
            'bad_hist': bad_hist, 'bad_pairs': bad_pairs, 'bad_ddist': bad_ddist,
            'bad_dcollinear': bad_dcoll, 'bad_delta_avoid': bad_delta}

def N_quad_formula(q):
    return (q * q + q + 1) * (q * q + q) * q * q * (q - 1) ** 2 // 24

def is_prime(n):
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return n >= 2

def prime_powers(limit):
    out = []
    for p in range(2, limit + 1):
        if not is_prime(p):
            continue
        q = p
        while q <= limit:
            out.append(q)
            q *= p
    return sorted(set(out))

def save(obj, name):
    with open(os.path.join(OUTDIR, name), 'w') as f:
        json.dump(obj, f, indent=1, sort_keys=True)

def phase(p):
    t0 = time.time()
    res = {'phase': p}
    if p == 'p1':
        for q in (3, 5, 7):
            pg = build_pg(gf_odd(q))
            arcs = enumerate_arcs(pg)
            r = audit_arcs(pg, arcs, False)
            N = N_quad_formula(q)
            ok = (r['N_arcs'] == N and r['bad_hist'] == 0 and r['bad_pairs'] == 0
                  and r['bad_ddist'] == 0 and r['bad_dcollinear'] == 0
                  and r['T3'] == 0 and r['T4'] == 3 * N
                  and r['T5'] == 3 * (q - 3) * N and r['T6'] == (q - 3) ** 2 * N)
            r['formula_N'] = N
            r['pass'] = ok
            print(('OK  ' if ok else 'FAIL') + ' A1-odd-q%d: %s' % (q, r), flush=True)
            res['odd_q%d' % q] = r
    elif p == 'p2':
        for q in (4, 8):
            pg = build_pg(gf_even(q))
            arcs = enumerate_arcs(pg)
            r = audit_arcs(pg, arcs, True)
            N = N_quad_formula(q)
            ok = (r['N_arcs'] == N and r['bad_hist'] == 0 and r['bad_pairs'] == 0
                  and r['bad_ddist'] == 0 and r['bad_dcollinear'] == 0 and r['bad_delta_avoid'] == 0
                  and r['T3'] == N and r['T4'] == 0
                  and r['T5'] == 3 * (q - 2) * N and r['T6'] == (q - 2) * (q - 4) * N)
            r['formula_N'] = N
            r['pass'] = ok
            print(('OK  ' if ok else 'FAIL') + ' A2-even-q%d: %s' % (q, r), flush=True)
            res['even_q%d' % q] = r
    elif p == 'p3':
        pg = build_pg(gf_odd(9))
        arcs = enumerate_arcs(pg)
        N = N_quad_formula(9)
        ok = len(arcs) == N
        res['q9_arc_count'] = {'N': len(arcs), 'formula_N': N, 'pass': ok}
        print(('OK  ' if ok else 'FAIL') + ' A3-q9-arc-count: N=%d expected %d' % (len(arcs), N), flush=True)
        r = audit_arcs(pg, arcs[:3000], False)
        ok2 = (len(arcs) >= 3000 and r['bad_hist'] == 0 and r['bad_pairs'] == 0
               and r['bad_ddist'] == 0 and r['bad_dcollinear'] == 0)
        r['pass'] = ok2
        print(('OK  ' if ok2 else 'FAIL') + ' A3-q9-histogram: %s' % {k: r[k] for k in
              ('N_arcs', 'T3', 'T4', 'T5', 'T6', 'bad_hist', 'bad_dcollinear')}, flush=True)
        res['q9_sample'] = r
        # A7 odd counts
        counts = {}
        for q in (3, 5, 7):
            pg2 = build_pg(gf_odd(q))
            counts[q] = len(enumerate_arcs(pg2))
        res['a7_odd_counts'] = {str(q): [counts[q], N_quad_formula(q)] for q in counts}
        ok3 = all(counts[q] == N_quad_formula(q) for q in counts)
        res['a7_odd_counts_pass'] = ok3
        print(('OK  ' if ok3 else 'FAIL') + ' A7-odd-counts: %s' % res['a7_odd_counts'], flush=True)
    elif p == 'p4':
        for q, k in ((16, 3000), (32, 1000)):
            pg = build_pg(gf_even(q))
            arcs = enumerate_arcs(pg, limit=k)
            r = audit_arcs(pg, arcs, True)
            ok = (len(arcs) == k and r['bad_hist'] == 0 and r['bad_pairs'] == 0
                  and r['bad_ddist'] == 0 and r['bad_dcollinear'] == 0 and r['bad_delta_avoid'] == 0)
            r['pass'] = ok
            print(('OK  ' if ok else 'FAIL') + ' A4-even-q%d: %s' % (q,
                  {kk: r[kk] for kk in ('N_arcs', 'T3', 'T4', 'T5', 'T6', 'bad_hist', 'bad_delta_avoid')}), flush=True)
            res['q%d_sample' % q] = r
        # A5 sum identities
        pps = prime_powers(64)
        ok5 = all(1 + 3 * (q - 2) + (q - 2) * (q - 4) == q * q - 3 * q + 3
                  for q in pps if q % 2 == 0) and \
              all(3 + 3 * (q - 3) + (q - 3) ** 2 == q * q - 3 * q + 3
                  for q in pps if q % 2 == 1)
        res['a5_sum_identities'] = {'pass': ok5, 'n_prime_powers': len(pps)}
        print(('OK  ' if ok5 else 'FAIL') + ' A5-sum-identities: both parities, %d prime powers' % len(pps), flush=True)
        # A6 dichotomy totals + integrality
        bad = []
        for q in pps:
            N = N_quad_formula(q)
            if q % 2 == 0:
                Ts = (N, 0, 3 * (q - 2) * N, (q - 2) * (q - 4) * N)
            else:
                Ts = (0, 3 * N, 3 * (q - 3) * N, (q - 3) ** 2 * N)
            if sum(Ts) != (q * q - 3 * q + 3) * N:
                bad.append(q)
            if (q * q + q + 1) * (q * q + q) * q * q * (q - 1) ** 2 % 24 != 0:
                bad.append('int%d' % q)
        res['a6_dichotomy'] = {'pass': not bad, 'bad': bad}
        print(('OK  ' if not bad else 'FAIL') + ' A6-dichotomy-sums: bad=%s' % bad, flush=True)
        # A7 even counts
        counts = {}
        for q in (4, 8):
            pg2 = build_pg(gf_even(q))
            counts[q] = len(enumerate_arcs(pg2))
        res['a7_even_counts'] = {str(q): [counts[q], N_quad_formula(q)] for q in counts}
        ok7 = all(counts[q] == N_quad_formula(q) for q in counts)
        res['a7_even_counts_pass'] = ok7
        print(('OK  ' if ok7 else 'FAIL') + ' A7-even-counts: %s' % res['a7_even_counts'], flush=True)
    elif p == 'merge':
        merged = {'checks': [], 'all_pass': True}
        def add(cid, ok, detail):
            merged['checks'].append({'id': cid, 'pass': bool(ok), 'detail': detail})
            merged['all_pass'] = merged['all_pass'] and bool(ok)
        for ph in ('p1', 'p2', 'p3', 'p4'):
            with open(os.path.join(OUTDIR, 'audit_k1448_%s.json' % ph)) as f:
                d = json.load(f)
            for k, v2 in d.items():
                if k == 'phase' or k == 'runtime_s':
                    continue
                merged[k] = v2
                if isinstance(v2, dict) and 'pass' in v2:
                    add('%s-%s' % (ph, k), v2['pass'], json.dumps(
                        {kk: v2[kk] for kk in v2 if kk != 'pass'}, sort_keys=True))
        merged['n_checks'] = len(merged['checks'])
        merged['all_pass'] = all(c['pass'] for c in merged['checks'])
        save(merged, 'audit_k1448.json')
        print('MERGE n_checks=%d all_pass=%s' % (merged['n_checks'], merged['all_pass']), flush=True)
        print('ALL_OK' if merged['all_pass'] else 'SOME_FAIL', flush=True)
        return
    save(res, 'audit_k1448_%s.json' % p)
    print('PHASE %s done in %.1fs' % (p, time.time() - t0), flush=True)

if __name__ == '__main__':
    os.makedirs(OUTDIR, exist_ok=True)
    phase(sys.argv[1] if len(sys.argv) > 1 else 'merge')
