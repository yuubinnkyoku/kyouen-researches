#!/usr/bin/env python3
# independent_python.py — fully independent second implementation (Python/Fraction) of the
# key verifications for the tangent-7-point universal theorem:
#   V1: 4-row reduced systems (exterior brute force, interior sign scan)
#   V2: 3-row Pell tangent family (members + exact circle-equation check)
#   V3: 4-row geometric catalog via point triples (m=4..18), exact Fraction arithmetic
#   V4: C_t structure generation (t: outer {t+1,t+2}, inner {t,t+3}) -> concyclicity check
#       and point-set equality with V3's found circles
#   V5: 4-row parametric shape search (w <= 120) -> expected shapes only
# Writes JSON to stdout. Compares against the Node implementation's outputs when invoked
# with the node output files as arguments.
import json
import sys
from fractions import Fraction
from math import isqrt


def is_square(n):
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


def v1_four(U=1000000):
    ext_solutions = []
    sq3_only = 0
    sq2_only = 0
    for u1 in range(1, U + 1):
        a = 2 * (u1 * u1 - 1)
        b = 3 * (u1 * u1 - 2)
        sa, sb = is_square(a), is_square(b)
        if sa and sb:
            ext_solutions.append([u1, isqrt(a), isqrt(b)])
        if sb:
            sq3_only += 1
        if sa:
            sq2_only += 1
    interior = []
    for q in range(1, 65):
        for p in range(-4096, 4097):
            H = Fraction(p, q)
            if (H - 1) > 0 and (-(H + 1)) > 0 and (-2 * (H - 2)) > 0:
                interior.append([1, str(H)])
            if (-2 * (H + 2)) > 0 and (-(H + 1)) > 0 and (H - 1) > 0:
                interior.append([2, str(H)])
    return {
        'mode': 'V1-four-reduced', 'U': U,
        'exteriorSolutions': ext_solutions, 'sq3only': sq3_only, 'sq2only': sq2_only,
        'interiorSolutions': interior,
        'PASS': len(ext_solutions) == 0 and sq3_only == 0 and len(interior) == 0,
    }


def v2_three(U=2000000, keep=7):
    pell = []
    for u1 in range(1, U + 1):
        a = 2 * (u1 * u1 - 1)
        if is_square(a) and a > 0:
            u2 = isqrt(a)
            H = u1 * u1 + 1
            # circle x^2 + y^2 - H y = 0: (0,0) tangent, (+-u1,1), (+-u2,2)
            ok = (u1 * u1 + 1 - H == 0) and (u2 * u2 + 4 - 2 * H == 0) and (0 + 0 - 0 == 0)
            pell.append({'u1': u1, 'u2': u2, 'H': H, 'minM': 2 * u2 + 1, 'eqCheck': ok})
            if len(pell) >= keep:
                break
    return {
        'mode': 'V2-three-pell', 'U': U,
        'pellMembers': [m['u1'] for m in pell],
        'expectedFirst': [3, 17, 99, 577, 3363, 19601, 114243],
        'allEqCheck': all(m['eqCheck'] for m in pell),
        'PASS': [m['u1'] for m in pell] == [3, 17, 99, 577, 3363, 19601, 114243][:len(pell)] and all(m['eqCheck'] for m in pell),
    }


def circle_from3(p1, p2, p3):
    # exact (D, E, F) with x^2+y^2+Dx+Ey+F=0, or None if collinear
    s = lambda p: p[0] * p[0] + p[1] * p[1]
    a11, a12 = p1[0] - p2[0], p1[1] - p2[1]
    a21, a22 = p1[0] - p3[0], p1[1] - p3[1]
    b1 = -(s(p1) - s(p2))
    b2 = -(s(p1) - s(p3))
    det = a11 * a22 - a12 * a21
    if det == 0:
        return None
    D = Fraction(b1 * a22 - b2 * a12, det)
    E = Fraction(a11 * b2 - a21 * b1, det)
    F = -s(p1) - D * p1[0] - E * p1[1]
    return (D, E, F)


def v3_geom4(mMax=18):
    perM = []
    for m in range(4, mMax + 1):
        pts = [(x, y) for y in range(4) for x in range(m)]
        circles = {}
        n = len(pts)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    c = circle_from3(pts[i], pts[j], pts[k])
                    if c is None:
                        continue
                    circles[c] = True
        found = []
        for c in circles:
            D, E, F = c
            on = [p for p in pts if Fraction(p[0] * p[0] + p[1] * p[1]) + D * p[0] + E * p[1] + F == 0]
            if len(on) >= 7:
                found.append(sorted(on))
        found.sort()
        perM.append({
            'm': m, 'count': len(found),
            'allEight': all(len(f) == 8 for f in found),
            'anySeven': any(len(f) == 7 for f in found),
            'expectedCt': m - 3,
            'matchesCt': len(found) == m - 3,
            'first': found[0] if found else [],
        })
    return {
        'mode': 'V3-geom4-triples', 'mMax': mMax, 'perM': perM,
        'PASS': all(r['allEight'] and not r['anySeven'] and r['matchesCt'] for r in perM),
    }


def v4_ct(mMax=18):
    # C_t structure: outer rows (0,3): columns {t+1, t+2}; inner rows (1,2): columns {t, t+3}
    def ct_points(t):
        return [(t + 1, 0), (t + 2, 0), (t, 1), (t + 3, 1), (t, 2), (t + 3, 2), (t + 1, 3), (t + 2, 3)]
    results = []
    for t in range(0, mMax - 3):
        pts = ct_points(t)
        c = circle_from3(pts[0], pts[1], pts[2])
        if c is None:
            results.append({'t': t, 'concyclic': False})
            continue
        D, E, F = c
        on = all(Fraction(x * x + y * y) + D * x + E * y + F == 0 for (x, y) in pts)
        sigma = 2 * t + 3
        w = [1, 3, 3, 1]
        results.append({'t': t, 'concyclic': on, 'sigma': sigma,
                        'sigmaOk': D == -sigma, 'w': w})
    return {
        'mode': 'V4-ct-structure', 'results': results,
        'PASS': all(r.get('concyclic') and r.get('sigmaOk') for r in results),
    }


def v5_shapes(wBound=120):
    shapes = []
    for p in (0, 1):
        for w0 in range(p, wBound + 1, 2):
            for w1 in range(p, wBound + 1, 2):
                L0 = w0 * w0
                beta = (w1 * w1 + 4) - L0
                v2 = L0 + 2 * beta - 16
                v3 = L0 + 3 * beta - 36
                if v2 < 0 or v3 < 0:
                    continue
                if is_square(v2) and is_square(v3):
                    w2, w3 = isqrt(v2), isqrt(v3)
                    if w2 % 2 == p and w3 % 2 == p:
                        shapes.append([w0, w1, w2, w3])
    expected = [[1, 3, 3, 1], [35, 51, 63, 73], [73, 63, 51, 35]]
    return {
        'mode': 'V5-param-shapes', 'wBound': wBound,
        'shapes': shapes, 'expected': expected,
        'PASS': sorted(shapes) == sorted(expected),
    }


def main():
    out = {
        'V1': v1_four(),
        'V2': v2_three(),
        'V3': v3_geom4(),
        'V4': v4_ct(),
        'V5': v5_shapes(),
    }
    out['ALL_PASS'] = all(out[k]['PASS'] for k in ('V1', 'V2', 'V3', 'V4', 'V5'))
    # cross-check against Node outputs if provided
    if len(sys.argv) > 1:
        node_four = json.load(open(sys.argv[1]))  # output_four.json
        node_three = json.load(open(sys.argv[2]))  # output_three.json
        node_geom4 = json.load(open(sys.argv[3]))  # output_geom4.json
        x1 = out['V1']['exteriorSolutions'] == node_four['caseExt']['solutions'] and out['V1']['sq3only'] == node_four['caseExt']['sq3only']
        x2 = out['V2']['pellMembers'][:len(node_three['pell'])] == [m['u1'] for m in node_three['pell']]
        x3 = all(
            out['V3']['perM'][i]['count'] == node_geom4['perM'][i]['count'] and
            out['V3']['perM'][i]['m'] == node_geom4['perM'][i]['m']
            for i in range(min(len(out['V3']['perM']), len(node_geom4['perM'])))
        )
        out['crossCheckNode'] = {'reducedFour': x1, 'pellThree': x2, 'geom4Counts': x3,
                                  'PASS': x1 and x2 and x3}
        out['ALL_PASS'] = out['ALL_PASS'] and out['crossCheckNode']['PASS']
    print(json.dumps(out))


if __name__ == '__main__':
    main()
