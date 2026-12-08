#!/usr/bin/env python3
# eval_A_m45_46.py --- evaluate prediction_A_m45_46.json against msjs_dp_T43.json / msjs_dp_T44.json
# Convention (K1836 item): delta(m) = rho(m-1) - 2(m-1), rho(m) = N(m+1)/N(m),
# A(m) = N(m) / (2^(m-2) * (m-1)!).
# Prediction file keys are item-convention indexed directly:
#   delta45 == delta(45) = rho(44) - 88 = N(45)/N(44) - 88
#   delta46 == delta(46) = rho(45) - 90 = N(46)/N(45) - 90
# N(43), N(44) are taken from msjs_dp_T41.json / msjs_dp_T42.json, which are
# sha256-verified byte-identical to the published follow-up 4 outputs
# (git blob sha1 539a0346... / c0e6b1fb... on main, commit 878b7d03).
from fractions import Fraction
import json, math

BASE = '/home/user/knowledge/kyouen-research/_n39-ext-20261208'

Nprev = {
    43: 1554099299578940349034730517492250251506298861712630080000,
    44: 132843726452660682584070754683498089021234202280736256076800,
}

d = json.load(open(f'{BASE}/msjs_dp_T43.json'))
d2 = json.load(open(f'{BASE}/msjs_dp_T44.json'))
assert '43' in d and '44' in d2, f'keys: {list(d.keys())} / {list(d2.keys())}'

report = {'structural': {}, 'values': {}, 'bands': {}, 'band_results': {}}
for T, m, dd in ((43, 45, d), (44, 46, d2)):
    e = dd[str(T)]
    assert e['m'] == m, (T, e['m'])
    N = int(e['N']); blocks = int(e['blocks'])
    # structural checks: blocks = N/2 bijection; byRS sum == blocks
    assert 2 * blocks == N, f'T={T}: 2*blocks != N'
    byrs_sum = sum(int(v) for v in e['byRS'].values())
    assert byrs_sum == blocks, f'T={T}: byRS sum {byrs_sum} != blocks {blocks}'
    Nprev[m] = N
    report['structural'][f'T={T}'] = {
        'm': m, 'N': str(N), 'blocks': str(blocks), 'byRS_sum_eq_blocks': True,
        'ms': e['ms'],
    }

def A(m):
    return Fraction(Nprev[m], (1 << (m - 2)) * math.factorial(m - 1))

for m in (45, 46):
    report['values'][f'A({m})'] = float(A(m))

# item-convention deltas: delta(45) = rho(44) - 88, delta(46) = rho(45) - 90
d45 = Fraction(Nprev[45], Nprev[44]) - 88
d46 = Fraction(Nprev[46], Nprev[45]) - 90
report['values']['delta(45)'] = float(d45)
report['values']['delta(46)'] = float(d46)
report['values']['rho(44)'] = float(Fraction(Nprev[45], Nprev[44]))
report['values']['rho(45)'] = float(Fraction(Nprev[46], Nprev[45]))

# ratios
r45 = A(45) / A(44) - 1
r46 = A(46) / A(45) - 1
report['values']['A45_ratio_minus_1'] = float(r45)
report['values']['A46_ratio_minus_1'] = float(r46)

# prediction evaluation (prediction_A_m45_46.json, pushed to main at
# commit e3597963 BEFORE the T=43,44 DP runs started)
pred = json.load(open(f'{BASE}/prediction_A_m45_46.json'))
P = pred['predictions']

def band_check(key, value):
    center = P[key]['center']; lo, hi = P[key]['band']
    inside = lo <= value <= hi
    report['bands'][key] = {'center': center, 'band': [lo, hi], 'observed': value, 'inside': inside}
    return inside

results = {
    'delta45': band_check('delta45', float(d45)),
    'delta46': band_check('delta46', float(d46)),
    'A45_ratio_minus_1': band_check('A45_ratio_minus_1', float(r45)),
    'A46_ratio_minus_1': band_check('A46_ratio_minus_1', float(r46)),
}
# qualitative: delta(45)<0, delta(46)<0, A(45)<A(44), A(46)<A(45)
qual = {
    'delta45_negative': d45 < 0,
    'delta46_negative': d46 < 0,
    'A45_lt_A44': A(45) < A(44),
    'A46_lt_A45': A(46) < A(45),
}
results['qualitative'] = qual
# refutation conditions from the prediction file
refuted = (d45 >= 0) or (d46 >= 0) or not all([
    results['delta45'], results['delta46'],
    results['A45_ratio_minus_1'], results['A46_ratio_minus_1'],
]) or (A(46) >= A(45))
report['band_results'] = results
report['prediction_refuted'] = bool(refuted)

# exact fractions for the record
report['exact'] = {
    'N(45)': str(Nprev[45]), 'N(46)': str(Nprev[46]),
    'rho(44)_exact': f'{Nprev[45]}/{Nprev[44]}',
    'rho(45)_exact': f'{Nprev[46]}/{Nprev[45]}',
    'delta(45)_exact': str(Fraction(Nprev[45], Nprev[44]) - 88),
    'delta(46)_exact': str(Fraction(Nprev[46], Nprev[45]) - 90),
}

print(json.dumps(report, indent=1))
