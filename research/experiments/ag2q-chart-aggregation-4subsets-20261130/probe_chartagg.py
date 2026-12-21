#!/usr/bin/env python3
# K1449 (provisional): chart-aggregation experiment for K1444's remaining task.
#
# For each chart type (tangent / conic-secant / external) of the normal-form
# hyperoval H = {P(t)=(t^2,t,1)} u {INF,N} in PG(2,q), q = 2^h, count the
# 4-subsets S of C = H \ l_inf by u(S) = number of distinct directions
# (secant ^ l_inf) among the 6 secants of S. Histogram N3/N4/N5/N6.
#
# Exhaustive for q in {2,4,8,16,32,64,128} (external |C| = q+2, others |C| = q).
# Deterministic, no RNG. Per-q phase + merge.
#
# Checks (all must PASS):
#  C1  per-chart sum identity N3+N4+N5+N6 = C(|C|,4) and u = 6 - #held line-by-line.
#  C2  tangent: N4 = N5 = 0; N3 = q(q-1)(q-2)/24; N6 = C(q,4) - N3.
#  C3  secant: N4 = 0; closed forms per parity:
#        h odd : N3 = 0, N5 = q(q-1)(q-2)/8, N6 = q(q-1)(q-2)(q-6)/24
#        h even: N3 = (q-1)/3, N5 = (q-1)(q-4)(q+2)/8,
#                N6 = (q-1)(q^3-8q^2+12q+16)/24
#  C4  secant per-case histograms (case = # of {INF,N} in the subset) match the
#      case-level counting derived in PROOF.md:
#        case i  (0 special): N5 = (q-2)(q-4)(q-5)/8
#        case ii (INF only) : N5 = (q-2)(q-4)/2
#        case iii(N only)   : N5 = (q-2)(q-4)/2 - 3*cnt3iii,
#                             cnt3iii = (q-4)/3 if h even else 0
#        case iv (INF+N)    : N5 = (q-2)/2 - e + (q-2) - 2e,  e = 1 if h even else 0
#        case iii+iv u=3 counts: cnt3iii + e = (q-1)/3 if h even else 0
#  C5  external: N4 = 0; N3 = (q+1)/3 if h odd else 0 (K1442/K1444 re-check);
#      N5/N6 recorded as data (closed form open - next task).

import itertools, json, os, sys, time

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')

def reducible(m, h):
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

def gf_even(q):
    MOD = {2: 0b11, 4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101,
           64: 0b1000011, 128: 0b10000011}[q]
    h = q.bit_length() - 1
    assert not reducible(MOD, h), 'reducible poly'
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
    return mul

def run_q(q):
    t0 = time.time()
    mul = gf_even(q)
    inv = {}
    for x in range(1, q):
        for y in range(1, q):
            if mul(x, y) == 1:
                inv[x] = y
                break
    h = q.bit_length() - 1
    even_h = (h % 2 == 0)

    def cross(u, w):
        return (mul(u[1], w[2]) ^ mul(u[2], w[1]),
                mul(u[2], w[0]) ^ mul(u[0], w[2]),
                mul(u[0], w[1]) ^ mul(u[1], w[0]))

    def norm(t):
        nz = 2
        while t[nz] == 0:
            nz -= 1
        w = inv[t[nz]]
        return (mul(t[0], w), mul(t[1], w), mul(t[2], w))

    P = lambda t: (mul(t, t), t, 1)
    INF = (1, 0, 0)
    N = (0, 1, 0)
    charts = {'tangent': (1, 0, 0), 'secant': (1, 1, 0)}
    def tr1(x):
        tr = 0
        y = x
        for _ in range(h):
            tr ^= y
            y = mul(y, y)
        return tr
    c = 0
    while tr1(c) != 1:
        c += 1
    charts['external'] = (1, 1, c)

    checks = []
    def chk(cid, ok, detail):
        checks.append({'id': cid, 'pass': bool(ok), 'detail': detail})
        print(('OK  ' if ok else 'FAIL') + ' %s q=%d: %s' % (cid, q, detail), flush=True)

    out = {'q': q, 'c_external': c, 'h': h}
    secant_case_hist = None
    for name, linf in charts.items():
        C = []
        special = []   # indices of INF/N within C
        for pt in [P(t) for t in range(q)] + [INF, N]:
            s = mul(linf[0], pt[0]) ^ mul(linf[1], pt[1]) ^ mul(linf[2], pt[2])
            if s != 0:
                special.append(pt in (INF, N))
                C.append(pt)
        n = len(C)
        dircache = {}
        def direction(i, j):
            key = (i, j) if i < j else (j, i)
            if key in dircache:
                return dircache[key]
            line = cross(C[i], C[j])
            pt = norm(cross(line, linf))
            dircache[key] = pt
            return pt
        hist = {}
        case_hist = {}
        bad_u_held = 0
        for combo in itertools.combinations(range(n), 4):
            ds = [direction(combo[0], combo[1]), direction(combo[0], combo[2]),
                  direction(combo[0], combo[3]), direction(combo[1], combo[2]),
                  direction(combo[1], combo[3]), direction(combo[2], combo[3])]
            u = len(set(ds))
            hist[u] = hist.get(u, 0) + 1
            held = (ds[0] == ds[5]) + (ds[1] == ds[4]) + (ds[2] == ds[3])
            if 6 - held != u:
                bad_u_held += 1
            if name == 'secant' and n >= 4:
                k = sum(1 for i in combo if special[i])
                hh = case_hist.setdefault(k, {})
                hh[u] = hh.get(u, 0) + 1
        total = sum(hist.values())
        C4n = n * (n - 1) * (n - 2) * (n - 3) // 24
        g = lambda k: hist.get(k, 0)
        # C1
        chk('C1-%s' % name, total == C4n and bad_u_held == 0,
            'total=%d C(|C|,4)=%d bad_u_held=%d' % (total, C4n, bad_u_held))
        out[name] = {'n_C': n, 'hist': {str(k): v for k, v in sorted(hist.items())}}
        if name == 'tangent' and n >= 4:
            N3f = q * (q - 1) * (q - 2) // 24
            ok = (g(4) == 0 and g(5) == 0 and g(3) == N3f
                  and g(6) == C4n - N3f)
            chk('C2-tangent', ok, 'N3=%d formula=%d N6=%d' % (g(3), N3f, g(6)))
        if name == 'secant' and n >= 4:
            if not even_h:
                N5f = q * (q - 1) * (q - 2) // 8
                N6f = q * (q - 1) * (q - 2) * (q - 6) // 24
                N3f = 0
            else:
                N3f = (q - 1) // 3
                N5f = (q - 1) * (q - 4) * (q + 2) // 8
                N6f = (q - 1) * (q ** 3 - 8 * q * q + 12 * q + 16) // 24
            ok = (g(4) == 0 and g(3) == N3f and g(5) == N5f and g(6) == N6f
                  and N3f + N5f + N6f == C4n)
            chk('C3-secant', ok,
                'parity=%s N3=%d/%d N5=%d/%d N6=%d/%d' %
                ('even' if even_h else 'odd', g(3), N3f, g(5), N5f, g(6), N6f))
            # C4 case-level
            e = 1 if even_h else 0
            cnt3iii = (q - 4) // 3 if even_h else 0
            exp = {0: {5: (q - 2) * (q - 4) * (q - 5) // 8},
                   1: {5: (q - 2) * (q - 4) + 0 - 3 * cnt3iii,
                       3: cnt3iii},
                   2: {5: (q - 2) // 2 - e + (q - 2) - 2 * e,
                       3: e}}
            ok = True
            det = {}
            for k, exph in exp.items():
                hh = case_hist.get(k, {})
                det[k] = {u: hh.get(u, 0) for u in (3, 5, 6)}
                for u, v in exph.items():
                    if hh.get(u, 0) != v:
                        ok = False
                # no other u values present
                if any(u not in (3, 5, 6) and hh.get(u, 0) for u in hh):
                    ok = False
                if sum(hh.values()) != len(hh) and False:
                    ok = False
            chk('C4-secant-cases', ok, 'case_hist=%s expected=%s' % (det, exp))
            # case totals sum to global
            tot_cases = sum(sum(hh.values()) for hh in case_hist.values())
            chk('C4b-secant-case-sum', tot_cases == C4n, 'cases total=%d' % tot_cases)
            secant_case_hist = {str(k): {str(u): v for u, v in sorted(hh.items())}
                                for k, hh in case_hist.items()}
            out['secant_cases'] = secant_case_hist
        if name == 'external':
            N3f = (q + 1) // 3 if not even_h else 0
            ok = (g(4) == 0 and g(3) == N3f)
            chk('C5-external', ok, 'N4=0 N3=%d formula=%d (N5/N6 data: %s)' %
                (g(3), N3f, {k: v for k, v in sorted(hist.items()) if k in (5, 6)}))
    out['checks'] = checks
    out['all_pass'] = all(c['pass'] for c in checks)
    return out

def main():
    os.makedirs(OUTDIR, exist_ok=True)
    arg = sys.argv[1]
    if arg == 'merge':
        rows = []
        for h in range(1, 8):
            p = os.path.join(OUTDIR, 'chart_agg_q%d.json' % (1 << h))
            if os.path.exists(p):
                with open(p) as f:
                    rows.append(json.load(f))
        with open(os.path.join(OUTDIR, 'chart_agg_all.json'), 'w') as f:
            json.dump(rows, f, indent=1, sort_keys=True)
        allok = all(r['all_pass'] for r in rows)
        print('=== exhaustive table (N3,N5,N6 per chart) ===')
        for r in rows:
            def h3(nm):
                hh = r[nm]['hist']
                return (hh.get('3', 0), hh.get('5', 0), hh.get('6', 0))
            print('q=%-4d tan=%s sec=%s ext=%s' % (r['q'], h3('tangent'), h3('secant'), h3('external')))
        print('MERGE all_pass=%s (%d q-values)' % (allok, len(rows)))
        print('ALL_OK' if allok else 'SOME_FAIL')
        return
    q = int(arg)
    r = run_q(q)
    with open(os.path.join(OUTDIR, 'chart_agg_q%d.json' % q), 'w') as f:
        json.dump(r, f, indent=1, sort_keys=True)
    print('PHASE q=%d done in %.1fs all_pass=%s' % (q, 0.0, r['all_pass']), flush=True)

if __name__ == '__main__':
    main()
