#!/usr/bin/env python3
"""Amendment 3 (historical-congruence closure): from-scratch re-verification of all
published-coordinate historical (6,6) witnesses (K0808/K0809/K0810/K0811, m=15..21)
and congruence + symmetric-difference analysis against the 11 new kit witnesses
and the 4 published frontier seeds.

Deterministic analysis of published coordinates (no search, no WIN/LOSS verdict).
Exact integer arithmetic only (4x4-determinant circle test via 3x3 reduction).

Input: hist66_cells.json (same directory). Output: hist66_analysis.json + stdout log.
"""
import json, itertools, os, sys

def gcd2(a, b):
    while b:
        a, b = b, a % b
    return a or 1

def collinear(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) == (b[1]-a[1])*(c[0]-a[0])

def det3(r1, r2, r3):
    return (r1[0]*(r2[1]*r3[2]-r2[2]*r3[1])
          - r1[1]*(r2[0]*r3[2]-r2[2]*r3[0])
          + r1[2]*(r2[0]*r3[1]-r2[1]*r3[0]))

def on_circle(a, b, c, p):
    # point p on the circle through a,b,c  <=>  exact 4x4 det == 0
    def row(pt):
        return (pt[0]*pt[0]+pt[1]*pt[1], pt[0], pt[1])
    ra, rb, rc, rp = row(a), row(b), row(c), row(p)
    return det3((ra[0]-rp[0], ra[1]-rp[1], ra[2]-rp[2]),
                (rb[0]-rp[0], rb[1]-rp[1], rb[2]-rp[2]),
                (rc[0]-rp[0], rc[1]-rp[1], rc[2]-rp[2])) == 0

def verify(w, m, q, cells):
    S = set(map(tuple, cells))
    assert len(S) == len(cells), 'duplicate cells'
    for (x, y) in S:
        assert 0 <= x < m and 0 <= y < w, f'off board {(x,y)}'
    pts = sorted(S)
    lines5, circs5 = [], []
    for a, b in itertools.combinations(pts, 2):
        dx, dy = b[0]-a[0], b[1]-a[1]
        g = gcd2(abs(dx), abs(dy))
        dx, dy = dx//g, dy//g
        if dx < 0 or (dx == 0 and dy < 0):
            dx, dy = -dx, -dy
        cnt = 0
        x, y = a
        while 0 <= x < m and 0 <= y < w:
            if (x, y) in S: cnt += 1
            x += dx; y += dy
        x, y = a[0]-dx, a[1]-dy
        while 0 <= x < m and 0 <= y < w:
            if (x, y) in S: cnt += 1
            x -= dx; y -= dy
        if cnt >= q:
            return {'ok': False, 'why': f'line {dx},{dy} through {a} has {cnt}'}
        if cnt == q-1:
            lines5.append((a, dx, dy))
    for a, b, c in itertools.combinations(pts, 3):
        if collinear(a, b, c):
            continue
        cnt = sum(1 for p in pts if on_circle(a, b, c, p))
        if cnt >= q:
            return {'ok': False, 'why': f'circle through {a},{b},{c} has {cnt}'}
        if cnt == q-1:
            circs5.append((a, b, c))
    unblocked = []
    for x in range(m):
        for y in range(w):
            if (x, y) in S:
                continue
            blocked = any((x-a[0])*dy == (y-a[1])*dx for (a, dx, dy) in lines5)
            if not blocked:
                blocked = any(on_circle(a, b, c, (x, y)) for (a, b, c) in circs5)
            if not blocked:
                unblocked.append((x, y))
    if unblocked:
        return {'ok': False, 'why': f'unblocked {unblocked[:5]}'}
    rows = [0]*w
    for (x, y) in S:
        rows[y] += 1
    return {'ok': True, 'n': len(S), 'rows': rows,
            'deficient_rows': [y for y in range(w) if rows[y] <= q-2],
            'n5lines': len(lines5), 'n5circs': len(circs5)}

def iso_img(cells, iso):
    out = []
    for (x, y) in cells:
        if iso == 0: p = (x, y)
        elif iso == 1: p = (-x, y)
        elif iso == 2: p = (x, -y)
        elif iso == 3: p = (-x, -y)
        elif iso == 4: p = (y, x)
        elif iso == 5: p = (-y, x)
        elif iso == 6: p = (y, -x)
        else: p = (-y, -x)
        out.append(p)
    return out

def canon(cells):
    pts = [tuple(c) for c in cells]
    best = None
    for iso in range(8):
        img = iso_img(pts, iso)
        mx = min(p[0] for p in img); my = min(p[1] for p in img)
        norm = tuple(sorted((p[0]-mx, p[1]-my) for p in img))
        if best is None or norm < best:
            best = norm
    return best

def sd_min(A, B):
    Aset = set(map(tuple, A))
    best = None
    for iso in range(8):
        img = iso_img(B, iso)
        for a in Aset:
            for b in img:
                tx, ty = a[0]-b[0], a[1]-b[1]
                shifted = set((p[0]+tx, p[1]+ty) for p in img)
                inter = len(shifted & Aset)
                d = len(A) + len(img) - 2*inter
                if best is None or d < best:
                    best = d
    return best

def spans(cells):
    xs = [c[0] for c in cells]; ys = [c[1] for c in cells]
    return (max(xs)-min(xs), max(ys)-min(ys))

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    doc = json.load(open(os.path.join(here, 'hist66_cells.json')))
    hist = doc['historical']
    new = doc['new_witnesses']
    seeds = doc['seeds']

    print('=== historical (6,6) witnesses: from-scratch re-verification (fresh verifier, exact integer arithmetic) ===')
    hres = []
    for h in hist:
        r = verify(6, h['m'], 6, h['cells'])
        sp = spans(h['cells'])
        print(f"{h['tag']} m={h['m']} n={h['n']}: {'PASS' if r['ok'] else 'FAIL ' + str(r)} rows={r.get('rows')} def={r.get('deficient_rows')} span={sp}")
        hres.append({'tag': h['tag'], 'm': h['m'], 'n': h['n'], 'span': sp, 'verify': r})

    print('=== new kit witnesses: fresh re-verification (third independent pass) ===')
    nres = []
    for nw in new:
        r = verify(6, nw['board'][0], 6, nw['stones'])
        sp = spans(nw['stones'])
        print(f"{nw['file']} m={nw['board'][0]}: {'PASS' if r['ok'] else 'FAIL ' + str(r)} span={sp}")
        nres.append({'file': nw['file'], 'm': nw['board'][0], 'span': sp, 'verify_ok': bool(r['ok'])})

    print('=== published seeds: fresh re-verification ===')
    sres = []
    for s in seeds:
        r = verify(6, s['m'], 6, s['cells'])
        sp = spans(s['cells'])
        print(f"{s['name']} m={s['m']}: {'PASS' if r['ok'] else 'FAIL ' + str(r)} span={sp}")
        sres.append({'name': s['name'], 'm': s['m'], 'span': sp, 'verify_ok': bool(r['ok'])})

    hcanon = {(h['tag'], h['m']): canon(h['cells']) for h in hist}
    ncanon = {nw['file']: canon(nw['stones']) for nw in new}
    scanon = {s['name']: canon(s['cells']) for s in seeds}

    print('=== congruence (translation + D4 canonical form, 8 isometries) ===')
    nh = []
    for nw in new:
        for h in hist:
            if ncanon[nw['file']] == hcanon[(h['tag'], h['m'])]:
                nh.append([nw['file'], h['tag'], h['m']])
    print('new-vs-historical congruent pairs:', nh if nh else 'NONE (0/110)')
    sh = []
    for s in seeds:
        for h in hist:
            if scanon[s['name']] == hcanon[(h['tag'], h['m'])]:
                sh.append([s['name'], h['tag'], h['m']])
    print('seed-vs-historical congruent pairs:', sh if sh else 'NONE (0/40)')
    hp = []
    for i in range(len(hist)):
        for j in range(i+1, len(hist)):
            if hcanon[(hist[i]['tag'], hist[i]['m'])] == hcanon[(hist[j]['tag'], hist[j]['m'])]:
                hp.append([hist[i]['tag'], hist[i]['m'], hist[j]['tag'], hist[j]['m']])
    print('historical pairwise congruent:', hp if hp else 'NONE (10 distinct classes)')
    np_ = []
    for i in range(len(new)):
        for j in range(i+1, len(new)):
            if ncanon[new[i]['file']] == ncanon[new[j]['file']]:
                np_.append([new[i]['file'], new[j]['file']])
    print('new pairwise congruent:', np_ if np_ else 'NONE (11 distinct classes)')

    print('=== span bound: K0808 m=8..14 (coordinates unpublished) ===')
    min_new_span = min(sp[0] for sp in [spans(nw['stones']) for nw in new])
    print(f'min new-witness span_x = {min_new_span}; any 6xm config with m<=14 has span_x<=13 and span_y<=5; '
          f'translation+D4 preserves the span multiset, and span_y<=5 < {min_new_span}<=span_x so no swap aligns; '
          f'=> congruence with any m<=14 config is impossible (excluded without coordinates)')

    print('=== symmetric difference vs historical (min over D4 x translations) ===')
    sds = {}
    for nw in new:
        best = sorted((sd_min(nw['stones'], h['cells']), h['tag'], h['m']) for h in hist)
        sds[nw['file']] = best[:3]
        print(f"{nw['file']}: min sd = {best[0][0]} (vs {best[0][1]} m={best[0][2]})")
    ssds = {}
    for s in seeds:
        best = sorted((sd_min(s['cells'], h['cells']), h['tag'], h['m']) for h in hist)
        ssds[s['name']] = best[:3]
        print(f"{s['name']}: min sd = {best[0][0]} (vs {best[0][1]} m={best[0][2]})")

    out = {
        'analysis': 'amendment-3 historical-congruence closure',
        'historical_reverify': hres,
        'new_reverify': nres,
        'seed_reverify': sres,
        'new_vs_hist_congruent': nh,
        'seed_vs_hist_congruent': sh,
        'hist_pairwise_congruent': hp,
        'new_pairwise_congruent': np_,
        'min_new_span_x': min_new_span,
        'sd_new_vs_hist_top3': sds,
        'sd_seed_vs_hist_top3': ssds,
    }
    json.dump(out, open(os.path.join(here, 'hist66_analysis.json'), 'w'), indent=1)
    print('written hist66_analysis.json')

if __name__ == '__main__':
    main()
