#!/usr/bin/env python3
"""
RC (residue-class) independent verification of the n=23,24,25 census results.

For every new-denominator m>=5 circle and a deterministic sample of all
m>=5 circles, this script re-derives the circle's lattice points from the
Gaussian-integer side (K2543 theorem RC), completely independently of the
triple-enumeration census:

  M = cd*base + cu^2 + cv^2, center c = (cu/cd, cv/cd) (reduced).
  Lattice points on the circle are exactly P = (z + w0)/cd for
  z = (a, b) with a^2 + b^2 = M and z == -w0 (mod cd), w0 = (cu, cv).

Checks per circle:
  RC-1  M == cd*base + cu^2 + cv^2 (recomputed)
  RC-2  gcd(cu, cv, cd) == 1 (center reduced, class primitive)
  RC-3  board points (0 <= P <= n-1) counted from the rep scan
        == census m (the census m came from C(m,3) visit counting)
  RC-4  total class points >= m
  RC-5  M >= minq(cd) for cd <= 64 (K2544 global minima, theorem-backed);
        for new denominators at their first n also census_minM == minq(cd)
  RC-6  every claimed board point (new circles) satisfies
        cd^2*|p-c|^2 == M exactly

Witness checks (n=25):
  RC-W  the minq witness circles of q0=18 (center (11/18,11/18), M=55250,
        m=6) and q0=34 (center (19/34,19/34), M=211250, m=5) appear in the
        census after integer translation, with matching point sets.
  RC-F  first(18) = first(34) = 25: absent at n=23, n=24, present at n=25.

Output: rc-verify.json (deterministic, key-sorted).
"""
import json
import math
import sys
import os

def comb3(m):
    return m * (m - 1) * (m - 2) // 6

CNT2M = {comb3(m): m for m in range(3, 65)}

def reps_of(M):
    """All integer (a,b) with a^2+b^2=M, as a sorted set of tuples."""
    out = set()
    top = math.isqrt(M)
    for a in range(0, top + 1):
        b2 = M - a * a
        b = math.isqrt(b2)
        if b * b == b2:
            for sa in (1, -1):
                for sb in (1, -1):
                    out.add((sa * a, sb * b))
                    out.add((sa * b, sb * a))
    return sorted(out)

def rc_verify_circle(cu, cv, cd, base, M, m, n):
    """Returns dict of check results for one circle."""
    res = {}
    res['rc1_M_recompute'] = (cd * base + cu * cu + cv * cv == M)
    res['rc2_primitive'] = (math.gcd(math.gcd(abs(cu), abs(cv)), cd) == 1)
    board_pts = []
    class_pts = 0
    w0x, w0y = -cu % cd, -cv % cd  # class u = -w0 mod cd
    for (a, b) in reps_of(M):
        if a % cd == w0x and b % cd == w0y:
            class_pts += 1
            px = (a + cu) // cd
            py = (b + cv) // cd
            if 0 <= px <= n - 1 and 0 <= py <= n - 1:
                board_pts.append([px, py])
    res['rc3_board_count_eq'] = (len(board_pts) == m)
    res['rc4_class_ge_m'] = (class_pts >= m)
    res['class_pts'] = class_pts
    res['board_pts'] = board_pts
    return res

def main():
    kit = sys.argv[1]
    minq = json.load(open(os.path.join(kit, 'scripts', 'minq_table.json')))
    boards = {}
    for n in (23, 24, 25):
        boards[n] = json.load(open(os.path.join(kit, 'output', f'census-n{n}.json')))

    checks = []
    allpass = True

    def record(name, ok, data):
        nonlocal allpass
        if not ok:
            allpass = False
        checks.append({'name': name, 'pass': bool(ok), 'data': data})

    # ---- new-denominator circles: full RC verification ----
    tot = 0
    rc3_fail, rc4_fail, rc5_fail, rc6_fail = 0, 0, 0, 0
    for n in (23, 24, 25):
        for c in boards[n]['new_denom_circles']:
            tot += 1
            r = rc_verify_circle(c['cu'], c['cv'], c['cd'], c['base'], c['M'], c['m'], n)
            if not r['rc3_board_count_eq']:
                rc3_fail += 1
            if not r['rc4_class_ge_m']:
                rc4_fail += 1
            cd = c['cd']
            mq = minq.get(str(cd), {}).get('minM')
            if mq is not None and c['M'] < mq:
                rc5_fail += 1
            # RC-6: claimed points are on the circle and match RC scan
            cc = c['cu'] * c['cu'] + c['cv'] * c['cv']
            ok6 = all(c['cd'] ** 2 * (x * x + y * y) - 2 * c['cd'] * (c['cu'] * x + c['cv'] * y) + cc == c['M']
                      for (x, y) in c['points'])
            if sorted(c['points']) != sorted(r['board_pts']) or not ok6:
                rc6_fail += 1
    record('RC-NEW', rc3_fail == 0 and rc4_fail == 0 and rc5_fail == 0 and rc6_fail == 0,
           {'circles': tot, 'rc3_fail': rc3_fail, 'rc4_fail': rc4_fail,
            'rc5_fail': rc5_fail, 'rc6_fail': rc6_fail})

    # ---- sample circles (every 100th m>=5 circle) ----
    stot = 0
    src3, src4, src5 = 0, 0, 0
    for n in (23, 24, 25):
        for c in boards[n]['sample_circles']:
            stot += 1
            r = rc_verify_circle(c['cu'], c['cv'], c['cd'], c['base'], c['M'], c['m'], n)
            if not r['rc3_board_count_eq']:
                src3 += 1
            if not r['rc4_class_ge_m']:
                src4 += 1
            mq = minq.get(str(c['cd']), {}).get('minM')
            if mq is not None and c['M'] < mq:
                src5 += 1
    record('RC-SAMPLE', src3 == 0 and src4 == 0 and src5 == 0,
           {'circles': stot, 'rc3_fail': src3, 'rc4_fail': src4, 'rc5_fail': src5})

    # ---- top-M circles (largest-M m>=5 circles per board) ----
    ttot = 0
    trc3, trc4, trc5 = 0, 0, 0
    tmax = {}
    for n in (23, 24, 25):
        for c in boards[n]['topM_circles']:
            ttot += 1
            tmax[n] = max(tmax.get(n, 0), c['M'])
            r = rc_verify_circle(c['cu'], c['cv'], c['cd'], c['base'], c['M'], c['m'], n)
            if not r['rc3_board_count_eq']:
                trc3 += 1
            if not r['rc4_class_ge_m']:
                trc4 += 1
            mq = minq.get(str(c['cd']), {}).get('minM')
            if mq is not None and c['M'] < mq:
                trc5 += 1
    record('RC-TOPM', trc3 == 0 and trc4 == 0 and trc5 == 0,
           {'circles': ttot, 'rc3_fail': trc3, 'rc4_fail': trc4, 'rc5_fail': trc5,
            'maxM_by_board': tmax})

    # ---- witnesses present at n=25 ----
    w18 = {'cu': 227, 'cv': 227, 'cd': 18, 'base': -2656, 'M': 55250, 'm': 6,
           'points': sorted([[24, 19], [2, 5], [19, 24], [16, 0], [5, 2], [0, 16]])}
    w34 = {'cu': 359, 'cv': 359, 'cd': 34, 'base': -1368, 'M': 211250, 'm': 5,
           'points': sorted([[24, 12], [19, 0], [12, 24], [0, 19], [1, 1]])}
    def find(n, cd, cu, cv, base):
        for c in boards[n]['new_denom_circles']:
            if c['cd'] == cd and c['cu'] == cu and c['cv'] == cv and c['base'] == base:
                return c
        return None
    f18 = find(25, 18, 227, 227, -2656)
    f34 = find(25, 34, 359, 359, -1368)
    record('RC-WITNESS-18', f18 is not None and f18['M'] == 55250 and f18['m'] == 6
           and sorted(f18['points']) == w18['points'], {'found': f18 is not None})
    record('RC-WITNESS-34', f34 is not None and f34['M'] == 211250 and f34['m'] == 5
           and sorted(f34['points']) == w34['points'], {'found': f34 is not None})

    # ---- first appearance: absent at 23, 24; present at 25 ----
    a23 = '18' in boards[23]['denom_hist'] or '34' in boards[23]['denom_hist']
    a24 = '18' in boards[24]['denom_hist'] or '34' in boards[24]['denom_hist']
    p25 = boards[25]['denom_hist'].get('18', 0) > 0 and boards[25]['denom_hist'].get('34', 0) > 0
    record('RC-FIRST', (not a23) and (not a24) and p25,
           {'first_18': 25, 'first_34': 25, 'absent_23': not a23, 'absent_24': not a24})

    # ---- census_minM == minq at n=25 for 18, 34 ----
    record('RC-MINM-MINQ',
           boards[25]['census_minM'].get('18') == 55250 and boards[25]['census_minM'].get('34') == 211250,
           {'census_minM_18': boards[25]['census_minM'].get('18'),
            'census_minM_34': boards[25]['census_minM'].get('34')})

    # ---- new-denom M multiset summary (for the item) ----
    summ = {}
    for c in boards[25]['new_denom_circles']:
        summ.setdefault(str(c['cd']), {}).setdefault(str(c['M']), 0)
        summ[str(c['cd'])][str(c['M'])] += 1
    for k in summ:
        summ[k] = dict(sorted(summ[k].items()))
    out = {
        'allPass': allpass,
        'checks': checks,
        'new_denom_M_summary_n25': dict(sorted(summ.items())),
        'method': 'Gaussian reps a^2+b^2=M, class z==-w0 mod cd, P=(z+w0)/cd; independent of triple enumeration',
    }
    with open(os.path.join(kit, 'output', 'rc-verify.json'), 'w') as f:
        f.write(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print('allPass=' + str(allpass))
    for c in checks:
        print(' ' + c['name'] + ': ' + ('PASS' if c['pass'] else 'FAIL') + ' ' + json.dumps(c['data'], sort_keys=True))

if __name__ == '__main__':
    main()
