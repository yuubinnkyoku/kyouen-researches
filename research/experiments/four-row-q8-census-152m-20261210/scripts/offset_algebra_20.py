#!/usr/bin/env python3
"""offset_algebra_20.py — pair-intersection structure for the 20-template
known catalog: the 17 census templates (B=1.52e8, K2058) PLUS the exact
9/1-family members 6 and 7 (f10, f11, verified; max chords 5,766,072,157 and
218,958,897,997). 20 types = local + 10 families x (tuple, mirror) = 41
templates, 861 unordered pairs.

Same conventions and checks as offset_algebra_17.py (Q1/Q2/L3/S16/U + family
equation), extended to f10. Purpose: verify that f10 integrates into the same
offset algebra (2-share only within-family tuple x mirror + local x local,
1-share counts 16/8, u-vector confinement), i.e. the K(m)/regime machinery
extends to it CONDITIONALLY on the census being extended with no other new
types (not claimed).
"""
import json, itertools

FAM = {
    'local': (1, 3, 3, 1),
    'f2': (35, 51, 63, 73),
    'f3': (1331, 1935, 2391, 2773),
    'f4': (50543, 73479, 90795, 105301),
    'f5': (445465, 715719, 908883, 1067653),
    'f6': (98119, 1096275, 1547259, 1893727),
    'f7': (1919303, 2790267, 3447819, 3998665),
    'f8': (5371183, 43796547, 61704339, 75476575),
    'f9': (72882971, 105956667, 130926327, 151843969),
    'f10': (2767633595, 4023563079, 4971752607, 5766072157),
    'f11': (105097193639, 152789440335, 188795672739, 218958897997),  # 9/1 gen 7
}

TYPES = {}
for name, W in FAM.items():
    Wt, Wm = tuple(W), tuple(reversed(W))
    TYPES[name + 'T'] = Wt
    if Wm != Wt:
        TYPES[name + 'M'] = Wm
TNAMES = list(TYPES.keys())

def pair_table(a, b):
    Wa, Wb = TYPES[a], TYPES[b]
    tab = {}
    for r in range(4):
        for e1 in (1, -1):
            for e2 in (1, -1):
                d2 = e1 * Wa[r] + e2 * Wb[r]
                if a == b and d2 == 0:
                    continue
                tab[d2] = tab.get(d2, 0) + 1
    return tab

def uvec(a, b, d2):
    Wa, Wb = TYPES[a], TYPES[b]
    u = [4, 4, 4, 4]
    for r in range(4):
        cnt = 0
        for e1 in (1, -1):
            for e2 in (1, -1):
                if e1 * Wa[r] + e2 * Wb[r] == d2 and not (a == b and d2 == 0):
                    cnt += 1
        u[r] -= cnt
    return tuple(u)

report = {'families': {}, 'checks': {}, 'pairs': {}}
fail = []

for name, W in FAM.items():
    W = list(W)
    c1 = 2 * W[1] ** 2 - W[0] ** 2 - 8 == W[2] ** 2
    c2 = 2 * W[2] ** 2 - W[1] ** 2 - 8 == W[3] ** 2
    A = W[0] ** 2
    B = W[1] ** 2 - W[0] ** 2 + 4
    ok_quad = all(W[r] ** 2 == A + B * r - 4 * r * r for r in range(4))
    report['families'][name] = {'c1': c1, 'c2': c2, 'quad': ok_quad, 'S': max(W)}
    if not (c1 and c2 and ok_quad):
        fail.append(f'family equation violated for {name}')

# Q1
q1 = []
for a, b in itertools.combinations(TNAMES, 2):
    Wa, Wb = TYPES[a], TYPES[b]
    for r in range(4):
        if Wa[r] == Wb[r]:
            q1.append((a, b, r))
report['checks']['Q1_same_row_equal_chords'] = q1
if q1:
    fail.append(f'Q1 violated: {q1}')

# Q2 + S16 + U
two_share = {}
one_share_cnt = {}
for a, b in itertools.combinations_with_replacement(TNAMES, 2):
    tab = pair_table(a, b)
    twos = sorted([d2 for d2, c in tab.items() if c >= 2])
    ones = sorted([d2 for d2, c in tab.items() if c == 1])
    key = tuple(sorted((a, b)))
    two_share[key] = twos
    one_share_cnt[key] = len(ones)
    if twos:
        report['pairs'][f'{a}|{b}'] = {
            'two_share_d2': twos,
            'uvecs': sorted(set(uvec(a, b, d2) for d2 in twos)),
            'max_count': max(tab.values()),
        }

expected_two = {('localT', 'localT')}
for name in FAM:
    if name == 'local':
        continue
    expected_two.add(tuple(sorted((name + 'T', name + 'M'))))
actual_two = {k for k, v in two_share.items() if v}
report['checks']['Q2_two_share_pairs'] = sorted(actual_two)
if actual_two != expected_two:
    fail.append(f'Q2 violated: extra/missing 2-share pairs: {actual_two ^ expected_two}')

ll = two_share[('localT', 'localT')]
if sorted(set(abs(d) for d in ll)) != [2, 6]:
    fail.append(f'local x local 2-share offsets unexpected: {ll}')

s16_fail = []
for key, n1 in one_share_cnt.items():
    a, b = key
    if a == b:
        exp = 0 if a == 'localT' else 8
    elif TYPES[a] == TYPES[b]:
        exp = 0
    else:
        base_a = a.rstrip('TM'); base_b = b.rstrip('TM')
        exp = 0 if base_a == base_b else 16
    if n1 != exp:
        s16_fail.append((key, n1, f'expected {exp}'))
if s16_fail:
    fail.append(f'S16 violated: {s16_fail}')

uall = set()
for k, v in report['pairs'].items():
    uall.update(tuple(x) for x in v['uvecs'])
report['checks']['U_two_share_uvecs'] = sorted(uall)
if not uall <= {(3, 4, 4, 3), (4, 3, 3, 4)}:
    fail.append(f'U violated: {uall}')

# L3
l3 = {}
for name in FAM:
    if name == 'local':
        continue
    key = tuple(sorted((name + 'T', name + 'M')))
    ds = sorted(set(abs(d) for d in two_share[key]))
    l3[name] = ds
    for x, y in itertools.combinations_with_replacement(ds, 2):
        if x + y in ds:
            fail.append(f'L3 violated for {name}: {x}+{y}={x+y} in {ds}')
report['checks']['L3_offset_sets'] = l3

# K(m) building blocks per family (center-unit offsets d = d2/2)
regime = {'local': {'S': 1, 'positions': 'm-3'}}
for name in FAM:
    if name == 'local':
        continue
    key = tuple(sorted((name + 'T', name + 'M')))
    ds = sorted(set(abs(d) // 2 for d in two_share[key]))
    S = max(FAM[name])
    regime[name] = {'S': S, 'two_share_d_center': ds,
                    'K_term': '2*[' + '+'.join(f'max(0,m-{S + d})' for d in ds) + ']'}
report['regime_building_blocks'] = regime

report['verdict'] = 'ALL CHECKS PASS' if not fail else 'FAILURES: ' + json.dumps(fail)
print(json.dumps(report, indent=1))
with open('offset_algebra_20.json', 'w') as f:
    json.dump(report, f, indent=1)
