#!/usr/bin/env python3
"""Structure observations over the complete first(q0) table q0=1..100.
All first values are universal (K2554 + this kit). The observations here are
finite facts about certified values plus heuristic fits - clearly labeled."""
import json, math

pub = json.load(open('outputs/first-table-q0-1-80.json'))
ext = json.load(open('outputs/first-table-q0-81-100.json'))
first = {r['q0']: r['first'] for r in pub['rows']}
first.update({r['q0']: r['first'] for r in ext['rows']})
assert sorted(first) == list(range(1, 101))

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

out = {}

# 1. doubling dichotomy: for q <= 50, compare first(q) vs first(2q)
dec, inc, viol = [], [], []
for q in range(1, 51):
    a, b = first[q], first[2*q]
    if q % 2 == 1:
        (dec if b < a else viol).append((q, a, 2*q, b))
    else:
        (inc if b > a else viol).append((q, a, 2*q, b))
out['doubling_dichotomy'] = {
    'rule': 'q odd => first(2q) < first(q); q even => first(2q) > first(q)',
    'odd_pairs': len(dec), 'odd_all_decrease': not [x for x in viol if x[0] % 2 == 1],
    'even_pairs': len(inc), 'even_all_increase': not [x for x in viol if x[0] % 2 == 0],
    'violations': viol}
# ratios for odd q
ratios = [first[2*q]/first[q] for q in range(1, 51, 2)]
out['doubling_ratio_odd'] = {
    'mean': sum(ratios)/len(ratios), 'min': min(ratios), 'max': max(ratios),
    'inv_sqrt2': 1/math.sqrt(2)}

# 2. chain minimum at v2=1: for odd m, min over {m,2m,4m,...} <= 100 sits at 2m
chain_ok, chain_bad = 0, []
for m in range(1, 51, 2):
    chain = []
    q = m
    while q <= 100: chain.append(q); q *= 2
    vals = [first[q] for q in chain]
    if vals.index(min(vals)) == 1 and len(chain) >= 2: chain_ok += 1
    else: chain_bad.append((m, chain, vals))
out['chain_min_at_v2_1'] = {'ok': chain_ok, 'bad': chain_bad}

# 3. REDUCE analogue fails: q'|q but first(q') > first(q)
fails = []
for q in range(1, 101):
    for d in range(2, q+1):
        if q % d == 0 and first[d] > first[q]:
            fails.append((d, first[d], q, first[q]))
out['reduce_analogue_failures'] = {
    'claim': "q'|q => first(q') <= first(q) is FALSE (unlike minq REDUCE)",
    'counterexamples': fails[:12], 'total': len(fails)}

# 4. growth fit (heuristic): log-log OLS over q0=3..100 (skip q0=1,2 outliers)
import statistics
xs = [math.log(q) for q in range(3, 101)]
ys = [math.log(first[q]) for q in range(3, 101)]
n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
sxx = sum((x-mx)**2 for x in xs); sxy = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
beta = sxy/sxx; alpha = my - beta*mx
r2 = (sxy**2) / (sxx * sum((y-my)**2 for y in ys))
out['growth_fit'] = {'model': 'log first ~ alpha + beta log q0 (q0=3..100)',
                     'alpha': alpha, 'beta': beta, 'R2': r2,
                     'label': 'heuristic fit, not a theorem'}

# 5. parity separation in 81..100
odd_vals = [first[q] for q in range(81, 101, 2)]
even_vals = [first[q] for q in range(82, 101, 2)]
out['parity_81_100'] = {'odd_min': min(odd_vals), 'even_min': min(even_vals),
                        'note': 'odd q0 first >= 162; even q0 with v2=1 are the small ones (61-127)'}
# v2 breakdown
out['by_v2'] = {str(k): sorted(first[q] for q in range(81, 101) if v2(q) == k)
                for k in range(0, 3)}

# 6. record values
out['top10'] = sorted(((q, first[q]) for q in range(1, 101)),
                      key=lambda t: -t[1])[:10]
json.dump(out, open('outputs/structure-observations.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
