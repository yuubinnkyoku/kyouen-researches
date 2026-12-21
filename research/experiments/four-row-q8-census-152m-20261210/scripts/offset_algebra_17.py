#!/usr/bin/env python3
"""offset_algebra_17.py — exact pair-intersection structure for the 17-template
q=8 four-row catalog (B=1e8 census, K2057).

Conventions (same as depth5_search*.js):
- A template T has half-chords W = (W0..W3) (odd), circle center at p (integer),
  points on row r at (p +/- W_r)/2.
- Pair (a at p_a, b at p_b), offset d2 = p_b - p_a. Shared points on row r
  <=> d2 = eps*Wa_r + eps'*Wb_r for signs eps,eps' in {+1,-1} (4 combos).
- Row count at (r, d2) = #{(eps,eps') combos giving d2}; total shared at d2
  = sum over r. Two distinct circles share <= 2 lattice points (2-share
  offsets are the IE depth-2 terms; 1-share offsets feed the eps program).

Checks:
 Q1  same-row double share for distinct types (d2=0, Wa_r=Wb_r): must be absent.
 Q2  2-share offsets for every unordered pair of distinct types: must occur
     ONLY for local x local (|d2| in {2,6}) and tuple x mirror within the
     same family (8 signed = 4 |d2| values). All other pairs: none.
 L3  per family, the 2-share |d2| set {a,b,c,e} is triangle-free
     (no x+y=z among elements, x=y allowed).
 S16 1-share offset counts: 16 signed per distinct-type pair, 8 per
     same-type pair (local x local has no 1-share offsets: all 8 are 2-shares).
 U   u-vectors of all 2-share pairs in {(3,4,4,3),(4,3,3,4)}.
 FAM family equation check: W_r^2 = A + B*r - 4*r^2 for each template
     (equivalent to c1/c2), and Pell (u,v) normalization.
"""
import json, itertools, math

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
}

# types: name -> W tuple (tuples and mirrors). A palindromic family (local)
# yields ONE type, not two: localT and localM are the same template.
TYPES = {}
for name, W in FAM.items():
    Wt, Wm = tuple(W), tuple(reversed(W))
    TYPES[name + 'T'] = Wt
    if Wm != Wt:
        TYPES[name + 'M'] = Wm
TNAMES = list(TYPES.keys())

def pair_table(a, b):
    """Map d2 -> total shared count for types a,b (a may equal b; d2=0 excluded
    when a==b since that is the same circle)."""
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
    """u_r = 4 - #{shared points on row r} for pair at offset d2."""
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

# --- family equation + Pell normalization ---
for name, W in FAM.items():
    W = list(W)
    # W_r^2 = A + B*r - 4r^2  <=>  c1: W2^2 = 2W1^2 - W0^2 - 8, c2: W3^2 = 2W2^2 - W1^2 - 8
    c1 = 2 * W[1] ** 2 - W[0] ** 2 - 8 == W[2] ** 2
    c2 = 2 * W[2] ** 2 - W[1] ** 2 - 8 == W[3] ** 2
    A = W[0] ** 2
    B = W[1] ** 2 - W[0] ** 2 + 4
    ok_quad = all(W[r] ** 2 == A + B * r - 4 * r * r for r in range(4))
    u = (W[0] + W[2]) // 2
    v = (W[0] - W[2]) // 2
    # Pell: u^2 - 10 v^2 = ... check the invariant from K0317 (u^2 - 10v^2 = -9 for 9/1 family)
    pell = u * u - 10 * v * v
    report['families'][name] = {
        'W': W, 'c1': c1, 'c2': c2, 'quad': ok_quad,
        'A': A, 'B': B, 'u': u, 'v': v, 'u2-10v2': pell,
        'S': max(W),
    }
    if not (c1 and c2 and ok_quad):
        fail.append(f'family equation violated for {name}')

# --- Q1: same-row double share for distinct types ---
q1 = []
for a, b in itertools.combinations(TNAMES, 2):
    Wa, Wb = TYPES[a], TYPES[b]
    for r in range(4):
        if Wa[r] == Wb[r]:
            q1.append((a, b, r))
report['checks']['Q1_same_row_equal_chords'] = q1
if q1:
    fail.append(f'Q1 violated: {q1}')

# --- Q2 + S16 + U over all pairs ---
two_share = {}   # (a,b) sorted -> list of (d2, count, uvec)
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

# classify 2-share pairs
expected_two = set()
expected_two.add(('localT', 'localT'))  # same-type local pair (two local circles)
for name in FAM:
    if name == 'local':
        continue
    expected_two.add(tuple(sorted((name + 'T', name + 'M'))))
actual_two = {k for k, v in two_share.items() if v}
report['checks']['Q2_two_share_pairs'] = sorted(actual_two)
report['checks']['Q2_expected_pairs'] = sorted(expected_two)
if actual_two != expected_two:
    fail.append(f'Q2 violated: extra/missing 2-share pairs: {actual_two ^ expected_two}')

# local x local: |d2| in {2,6}
ll = two_share[('localT', 'localT')]
if sorted(set(abs(d) for d in ll)) != [2, 6]:
    fail.append(f'local x local 2-share offsets unexpected: {ll}')

# S16: 1-share counts
s16_fail = []
for key, n1 in one_share_cnt.items():
    a, b = key
    if a == b:
        exp = 0 if a == 'localT' else 8   # local: all 8 offsets are 2-shares
    elif TYPES[a] == TYPES[b]:
        exp = 0                          # identical templates: same-circle case only
    else:
        # tuple x mirror of same family: 0 (rows r,3-r lists coincide);
        # all other distinct-template pairs: 16
        base_a = a.rstrip('TM'); base_b = b.rstrip('TM')
        exp = 0 if base_a == base_b else 16
    if n1 != exp:
        s16_fail.append((key, n1, f'expected {exp}'))
report['checks']['S16_one_share_counts'] = {f'{a}|{b}': n for (a, b), n in one_share_cnt.items()}
if s16_fail:
    fail.append(f'S16 violated: {s16_fail}')

# --- U: u-vectors of 2-share pairs ---
uall = set()
for k, v in report['pairs'].items():
    uall.update(tuple(x) for x in v['uvecs'])
report['checks']['U_two_share_uvecs'] = sorted(uall)
if not uall <= {(3, 4, 4, 3), (4, 3, 3, 4)}:
    fail.append(f'U violated: {uall}')

# --- L3: triangle-freeness of per-family 2-share |d2| sets ---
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

# --- K(m)/N(m) building blocks per family (center-unit offsets d = d2/2) ---
regime = {}
for name in FAM:
    if name == 'local':
        regime['local'] = {'S': 1, 'positions': 'm-3'}
        continue
    key = tuple(sorted((name + 'T', name + 'M')))
    ds = sorted(set(abs(d) // 2 for d in two_share[key]))
    S = max(FAM[name])
    regime[name] = {'S': S, 'two_share_d_center': ds,
                    'K_term': '2*[' + '+'.join(f'max(0,m-{S + d})' for d in ds) + ']'}
report['regime_building_blocks'] = regime

# --- verdict ---
report['verdict'] = 'ALL CHECKS PASS' if not fail else 'FAILURES: ' + json.dumps(fail)
print(json.dumps(report, indent=1))
with open('offset_algebra_17.json', 'w') as f:
    json.dump(report, f, indent=1)