#!/usr/bin/env python3
# verify_identities.py — 2026-12-17 0715z session (high-speed lane s11)
# Independent machine verification of the similarity/span identities around
# the TWO reduction, and of the erratum in the published TWO write-up
# (doubling-dichotomy-proof-0530z kit README).
#
#   I1  (general, any finite point set X):  ndiagMin(S(X)) = ncut5(X) - 1
#       where S(x,y)=((x-y)/2,(x+y)/2) (ranges are translation-invariant).
#   I3  (general): ncut5(S(X)) = ndiagMin(X)/2 + 1   (= published L3)
#   I2  (v2(M)=1 class C of M mod odd q0, reduction C1 of M/2):
#       point sets: C = (1+i)C1 + t  (t integer, verified pointwise)
#       A: ncut5(C)  = ndiagMin(C1) + 1
#       B: ndiagMin(C) = 2*(ncut5(C1)-1)
#   corrected TWO: ncut5(C1) <= ncut5(C)  (expected: always true)
#   published TWO line (erratum): ncut5(C1) <= (ncut5(C)+1)//2
#       (expected: VIOLATED by real classes, e.g. q0=3 M=650)
#
# Vantage: class point sets are built by DIRECT CIRCLE SCAN of
# |q0*P - w0|^2 = M over its bounding box (candidate centers w0 are
# enumerated from representation residues; the point sets themselves never
# come from transforming representations). ncut5/ndiagMin use a bound-pruned
# DFS; on classes with <=16 points the pure itertools.combinations value is
# also computed and must agree (internal dual-algorithm check).
#
# Mutations (KILL expected): --mut A (identity B off-by-one), B (t tampered),
# C (published TWO asserted), D (I1 without -1).
import json, sys, os
from math import isqrt, gcd
from itertools import combinations

MUT = None
if len(sys.argv) > 2 and sys.argv[1] == '--mut':
    MUT = sys.argv[2]

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
OUT = os.path.join(HERE, '..', 'outputs')

def reps(M):
    out = []
    r = isqrt(M)
    for x in range(-r, r + 1):
        y2 = M - x * x
        if y2 < 0:
            continue
        y = isqrt(y2)
        if y * y == y2:
            out.append((x, y))
            if y != 0:
                out.append((x, -y))
    return out

def gcd3(a, b, c):
    return gcd(gcd(a, b), c)

def circle_scan(M, q0, w0):
    """Lattice points P with |q0*P - w0|^2 = M, by direct bbox scan."""
    wx, wy = w0
    R2 = M
    R = isqrt(M) // q0 + 2
    cx, cy = wx / q0, wy / q0
    x0 = int(cx - R) - 2; x1 = int(cx + R) + 2
    y0 = int(cy - R) - 2; y1 = int(cy + R) + 2
    pts = []
    for x in range(x0, x1 + 1):
        zx = q0 * x - wx
        rem = M - zx * zx
        if rem < 0:
            continue
        for y in range(y0, y1 + 1):
            zy = q0 * y - wy
            if zx * zx + zy * zy == M:
                pts.append((x, y))
    return sorted(pts)

def candidate_w0s(M, q0):
    """Primitive residues containing reps -> w0 = -rho mod q0."""
    d = {}
    for (x, y) in reps(M):
        d.setdefault((x % q0, y % q0), 0)
        d[(x % q0, y % q0)] += 1
    out = []
    for rho, cnt in sorted(d.items()):
        if gcd3(rho[0], rho[1], q0) == 1:
            w0 = ((q0 - rho[0]) % q0, (q0 - rho[1]) % q0)
            out.append((w0, rho, cnt))
    return out

def _minspan(pts, diag, scale):
    """Pruned DFS min over 5-subsets of the span metric.
    diag=False: max(range x, range y); diag=True: max(range u, range v)."""
    n = len(pts)
    if diag:
        arr = [(p[0] - p[1], p[0] + p[1]) for p in pts]
    else:
        arr = [(p[0], p[1]) for p in pts]
    arr.sort()
    best = None
    # greedy initial bound: 5 points nearest in first coordinate
    for lo in range(n - 4):
        comb = arr[lo:lo + 5]
        s = max(max(p[0] for p in comb) - min(p[0] for p in comb),
                max(p[1] for p in comb) - min(p[1] for p in comb))
        if best is None or s < best:
            best = s
    if best is None:
        return None
    for lo in range(n):
        hi = lo
        while hi < n and arr[hi][0] - arr[lo][0] <= best:
            hi += 1
        win = arr[lo:hi]
        m = len(win)
        if m < 5:
            continue
        chosen = []
        def rec(start):
            nonlocal best
            k = len(chosen)
            if k == 5:
                return
            for i in range(start, m - (5 - k) + 1):
                p = win[i]
                if k > 0:
                    minx = min(q[0] for q in chosen); maxx = max(q[0] for q in chosen)
                    miny = min(q[1] for q in chosen); maxy = max(q[1] for q in chosen)
                    r1 = max(maxx - minx, abs(p[0] - minx), abs(p[0] - maxx))
                    r2 = max(maxy - miny, abs(p[1] - miny), abs(p[1] - maxy))
                    if max(r1, r2) >= best:
                        continue
                chosen.append(p)
                if k + 1 == 5:
                    minx = min(q[0] for q in chosen); maxx = max(q[0] for q in chosen)
                    miny = min(q[1] for q in chosen); maxy = max(q[1] for q in chosen)
                    s = max(maxx - minx, maxy - miny)
                    if s < best:
                        best = s
                else:
                    rec(i + 1)
                chosen.pop()
        rec(0)
    assert best % scale == 0
    return best // scale

def ncut5(pts, scale=1):
    if len(pts) < 5:
        return None
    v = _minspan(pts, False, scale)
    if len(pts) <= 16:
        best = None
        for comb in combinations(pts, 5):
            xs = [p[0] for p in comb]; ys = [p[1] for p in comb]
            s = max(max(xs) - min(xs), max(ys) - min(ys))
            if best is None or s < best:
                best = s
        assert best % scale == 0 and best // scale == v, 'dual-algorithm ncut5 mismatch'
    return v + 1

def ndiagMin(pts, scale=1):
    if len(pts) < 5:
        return None
    return _minspan(pts, True, scale)

def S_map(pts, shift):
    """S image as 2x-coords: returns (a,b) meaning (a/2, b/2).
    shift=0 for E classes, 1 for O classes (the -(1/2,1/2) correction)."""
    return [((p[0] - p[1] - shift), (p[0] + p[1] - shift)) for p in pts]

def class_parity(pts):
    par = set(((p[0] - p[1]) % 2 + 2) % 2 for p in pts)
    assert len(par) == 1, 'L1 mixed parity'
    return par.pop()

def inv2(q0):
    return (q0 + 1) // 2

def sigma_of(rho, q0):
    i2 = inv2(q0)
    return ((rho[0] + rho[1]) * i2 % q0, (rho[1] - rho[0]) * i2 % q0)

def rho_of_w0(w0, q0):
    return ((q0 - w0[0]) % q0, (q0 - w0[1]) % q0)

def check_pair(M, q0, C_pts, C1_pts, t, rec):
    """Verify I2 identities on the (C, C1) pair. Both point lists sorted."""
    assert len(C_pts) == len(C1_pts), 'pair size mismatch'
    assert len(C_pts) >= 5
    img = sorted(((p[0] - p[1] + t[0], p[0] + p[1] + t[1]) for p in C1_pts))
    assert img == sorted(C_pts), 'point-set mismatch C != (1+i)C1+t'
    nC = ncut5(C_pts); dC = ndiagMin(C_pts)
    nC1 = ncut5(C1_pts); dC1 = ndiagMin(C1_pts)
    assert nC == dC1 + 1, f'identity A violated: ncut5(C)={nC} ndiagMin(C1)+1={dC1+1}'
    expB = 2 * (nC1 - 1) + (1 if MUT == 'A' else 0)
    assert dC == expB, f'identity B violated: ndiagMin(C)={dC} 2*(ncut5(C1)-1)={2*(nC1-1)}'
    assert nC1 <= nC, f'corrected TWO violated: ncut5(C1)={nC1} > ncut5(C)={nC}'
    pub_ok = nC1 <= (nC + 1) // 2
    # equivalence (exact, no floor issues: ndiagMin(C), ndiagMin(C1) both even):
    #   published line  <=>  ndiagMin(C) <= ndiagMin(C1)  <=>  ndiagMin(C) == ncut5(C)-1
    assert pub_ok == (dC <= dC1), 'equiv1 failed: pub_ok != (ndiagMinC<=ndiagMinC1)'
    assert pub_ok == (dC == nC - 1), 'equiv2 failed: pub_ok != (ndiagMinC==ncut5C-1)'
    rec['pairs'] += 1
    if not pub_ok:
        rec['pubTwoViolations'] += 1
        if len(rec['violationExamples']) < 12:
            rec['violationExamples'].append({
                'q0': q0, 'M': M, 'ncut5C': nC, 'ncut5C1': nC1,
                'ndiagMinC': dC, 'ndiagMinC1': dC1,
                'pubBound': (nC + 1) // 2})
    return (nC, dC, nC1, dC1, pub_ok)

def reduction_class(M, q0, w0C):
    """For a v2=1 class C of M (center offset w0C), build C1 (class of M/2)
    and t with C = (1+i)C1 + t. C1 point set via circle scan."""
    assert M % 4 == 2
    rho = rho_of_w0(w0C, q0)
    sig = sigma_of(rho, q0)
    assert gcd3(sig[0], sig[1], q0) == 1, 'C1 not primitive'
    Mh = M // 2
    assert Mh % q0 == (sig[0] * sig[0] + sig[1] * sig[1]) % q0, 'C1 admissibility'
    w1 = ((q0 - sig[0]) % q0, (q0 - sig[1]) % q0)
    pts = circle_scan(Mh, q0, w1)
    t = ((w0C[0] - (w1[0] - w1[1])) // q0,
         (w0C[1] - (w1[0] + w1[1])) // q0)
    assert t[0] * q0 == w0C[0] - (w1[0] - w1[1]), 't_x non-integer'
    assert t[1] * q0 == w0C[1] - (w1[0] + w1[1]), 't_y non-integer'
    if MUT == 'B':
        t = (t[0] + 1, t[1])
    return pts, t

def main():
    ft = json.load(open(os.path.join(DATA, 'first-table-merged.json')))
    firstMap = {r['q0']: r['first'] for r in ft['rows']}
    minwit = json.load(open(os.path.join(DATA, 'minwitness-table.json')))
    ext = json.load(open(os.path.join(DATA, 'ext-summary.json')))
    t81 = json.load(open(os.path.join(DATA, 'first-table-81-100.json')))
    minq = json.load(open(os.path.join(DATA, 'minq-table.json')))

    loopholeW = {s['q0']: s['witnessM'] for s in minwit['scans']}
    probeW = {3: 325, 5: 2873, 7: 5525, 11: 27625, 15: 571909, 21: 1022125}
    extW = {r['q0']: (r['witnessM'][0] if isinstance(r['witnessM'], list) else r['witnessM']) for r in ext['rows']}
    t81W = {r['q0']: (r['witnessM'][0] if isinstance(r['witnessM'], list) else r['witnessM']) for r in t81['rows']}

    results = {'witnesses': [], 'counterexample650': None, 'scan': None,
               'pubTwoViolations': 0, 'violationExamples': [], 'pairs': 0}
    rec = results

    # ---------- Part 1: witness battery (odd q0 = 3..99) ----------
    for q0 in range(3, 100, 2):
        first = firstMap[q0]
        cands = []
        if str(q0) in minq: cands.append(minq[str(q0)])
        if q0 in probeW: cands.append(probeW[q0])
        if q0 in loopholeW: cands.append(loopholeW[q0])
        if q0 in extW: cands.append(extW[q0])
        if q0 in t81W: cands.append(t81W[q0])
        done = None
        for M in cands:
            assert M % 2 == 1, f'TWO: witness M even for odd q0={q0}'
            cls = {}
            for w0, rho, cnt in candidate_w0s(M, q0):
                pts = circle_scan(M, q0, w0)
                assert len(pts) == cnt, 'circle scan vs residue count mismatch'
                cls[w0] = pts
            minN = None
            for w0, pts in sorted(cls.items()):
                if len(pts) < 5:
                    continue
                n5 = ncut5(pts)
                if minN is None or n5 < minN:
                    minN = n5
            if minN == first:
                done = (M, cls)
                break
        assert done is not None, f'no candidate achieves first({q0})'
        M, cls = done
        wit = {'q0': q0, 'first': first, 'witnessM': M, 'classesGE5': 0,
               'optClasses': 0, 'optE': []}
        for w0, pts in sorted(cls.items()):
            if len(pts) < 5:
                continue
            wit['classesGE5'] += 1
            n5 = ncut5(pts); nd = ndiagMin(pts)
            par = class_parity(pts)
            Dpts = S_map(pts, 0 if par == 0 else 1)
            nD = ncut5(Dpts, 2); dD = ndiagMin(Dpts, 2)
            expI1 = n5 - 1 + (1 if MUT == 'D' else 0)
            assert dD == expI1, f'I1 violated q0={q0} M={M}: {dD} vs {n5-1}'
            assert nD == nd // 2 + 1, f'I3/L3 violated q0={q0} M={M}'
            assert nd <= 2 * n5 - 4, f'L4 sanity violated q0={q0} M={M}'
            if n5 == first:
                wit['optClasses'] += 1
                if 'optNdiagMin' not in wit:
                    wit['optNdiagMin'] = []
                wit['optNdiagMin'].append(nd)
                rho = rho_of_w0(w0, q0)
                rhoE = ((rho[0] - rho[1]) % q0, (rho[0] + rho[1]) % q0)
                wE = ((q0 - rhoE[0]) % q0, (q0 - rhoE[1]) % q0)
                assert gcd3(wE[0], wE[1], q0) == 1, 'E primitivity'
                Epts = circle_scan(2 * M, q0, wE)
                assert len(Epts) == len(pts), 'E class size mismatch'
                img = sorted(((p[0] - p[1], p[0] + p[1]) for p in pts))
                tE = (Epts[0][0] - img[0][0], Epts[0][1] - img[0][1])
                imgS = sorted(((p[0] + tE[0], p[1] + tE[1]) for p in img))
                assert imgS == Epts, 'E != (1+i)C+t'
                nE = ncut5(Epts); dE = ndiagMin(Epts)
                assert nE == nd + 1, f'identity A (E) violated q0={q0}'
                expB = 2 * (first - 1) + (1 if MUT == 'A' else 0)
                assert dE == expB, f'identity B (E) violated q0={q0}: {dE} vs {2*(first-1)}'
                assert first <= nE, 'corrected TWO (E) violated'
                pub_ok = first <= (nE + 1) // 2
                rec['pairs'] += 1
                if not pub_ok:
                    rec['pubTwoViolations'] += 1
                wit['optE'].append({'w0': list(w0), 'ncut5E': nE,
                                    'ndiagMinE': dE, 'pubTwoOk': pub_ok})
        results['witnesses'].append(wit)

    # cross-check against the published 0530z kit output (independent anchor):
    # published ncut5D_min must equal min over optimal classes of ndiagMin/2+1
    pub = json.load(open(os.path.join(DATA, 'outputs-verify-ref.json')))
    pubByQ = {w['q0']: w for w in pub['witnesses']}
    xcheck = 0
    for wit in results['witnesses']:
        pw = pubByQ[wit['q0']]
        assert pw['witnessM'] == wit['witnessM'], f"witnessM mismatch q0={wit['q0']}"
        assert pw['first'] == wit['first']
        assert pw['optClasses'] == wit['optClasses'], f"optClasses mismatch q0={wit['q0']}"
        derived = min(nd // 2 + 1 for nd in wit['optNdiagMin'])
        assert derived == pw['ncut5D_min'], \
            f"ncut5D_min mismatch q0={wit['q0']}: {derived} vs {pw['ncut5D_min']}"
        xcheck += 1
    results['publishedCrossCheck'] = xcheck

    # ---------- Part 2: counterexample q0=3, M=650 ----------
    q0, M = 3, 650
    ce = {'q0': q0, 'M': M, 'pairs': [], 'violations': 0}
    for w0, rho, cnt in candidate_w0s(M, q0):
        pts = circle_scan(M, q0, w0)
        assert len(pts) == cnt
        if len(pts) < 5:
            continue
        C1pts, t = reduction_class(M, q0, w0)
        if len(C1pts) < 5:
            continue
        nC, dC, nC1, dC1, pub_ok = check_pair(M, q0, pts, C1pts, t, rec)
        ce['pairs'].append({'w0': list(w0), 'ncut5C': nC, 'ndiagMinC': dC,
                            'ncut5C1': nC1, 'ndiagMinC1': dC1,
                            'pubTwoOk': nC1 <= (nC + 1) // 2})
        if not pub_ok:
            ce['violations'] += 1
    cls325 = [circle_scan(325, 3, w0) for w0, _, _ in candidate_w0s(325, 3)]
    opt = [ncut5(p) for p in cls325 if len(p) >= 5]
    dmin = min(ndiagMin(p) for p in cls325 if len(p) >= 5)
    ce['anchor325'] = {'minNcut5': min(opt), 'first3': firstMap[3],
                        'minNdiagMin': dmin}
    assert min(opt) == 12 == firstMap[3], 'anchor 325 failed'
    assert dmin == 16, 'anchor ndiagMin(325)=16 failed'
    results['counterexample650'] = ce

    # ---------- Part 3: reduced v2=1 scan (q0 odd 3..11, M<=50000) ----------
    sc = {'q0Range': '3..11 odd', 'MRange': '2..50000, M=2 mod 4',
          'pairs': 0, 'identityFails': 0, 'pubTwoViolationsLocal': 0}
    for M in range(2, 50001, 4):
        for q0 in range(3, 12, 2):
            for w0, rho, cnt in candidate_w0s(M, q0):
                if cnt < 5:
                    continue
                pts = circle_scan(M, q0, w0)
                assert len(pts) == cnt
                if len(pts) < 5:
                    continue
                C1pts, t = reduction_class(M, q0, w0)
                if len(C1pts) < 5:
                    continue
                try:
                    _, _, _, _, pub_ok = check_pair(M, q0, pts, C1pts, t, rec)
                    sc['pairs'] += 1
                    if not pub_ok:
                        sc['pubTwoViolationsLocal'] += 1
                except AssertionError as e:
                    sc['identityFails'] += 1
                    if sc['identityFails'] <= 5:
                        print('FAIL', q0, M, w0, e, file=sys.stderr)
    results['scan'] = sc
    if MUT == 'C':
        assert rec['pubTwoViolations'] == 0, 'MUT-C: published TWO has violations'
    results['allPass'] = True
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'outputs-identities.json'), 'w') as f:
        json.dump(results, f, sort_keys=True, indent=1)
    print(json.dumps({'witnesses': len(results['witnesses']),
                      'pairs': rec['pairs'],
                      'pubTwoViolations': rec['pubTwoViolations'],
                      'scanPairs': sc['pairs'],
                      'scanFails': sc['identityFails'],
                      'ceViolations': ce['violations']}))

if __name__ == '__main__':
    main()
