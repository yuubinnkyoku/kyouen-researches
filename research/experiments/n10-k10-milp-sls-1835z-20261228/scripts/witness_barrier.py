import json
from collections import Counter
sup = json.load(open('output/supports.json'))
supports = sup['lines4'] + [c[1] for c in sup['circles4']]
kinds = ['line']*len(sup['lines4']) + ['circle']*(len(supports)-len(sup['lines4']))
T = [9,15,16,18,20,22,30,36,44,58,62,65,67,70,71,87,91,93,97]
inT = set(T)
# saturation: supports with exactly 3 points in T
sat3 = [(i, s, kinds[i]) for i, s in enumerate(supports) if sum(1 for p in s if p in inT) == 3]
print('supports saturated at 3 by T:', len(sat3), Counter(k for _,_,k in sat3))
# per-support-size breakdown of saturated supports
print('saturated by size:', Counter((kinds[i], len(sup)) for i,s,_ in [(a,b,c) for a,b,c in sat3] for sup in [supports[i]]))
# cost of adding each empty point
cost = {}
for q in range(100):
    if q in inT: continue
    c = sum(1 for i, s, _ in sat3 if q in s)
    cost[q] = c
cnt = Counter(cost.values())
print('add-cost histogram over 81 empty points:', dict(sorted(cnt.items())))
print('min add-cost:', min(cost.values()))
mins = sorted(q for q, c in cost.items() if c == min(cost.values()))
print('empty points with min cost:', mins, '->', [(p%10, p//10) for p in mins])
# which kinds/sizes are violated by min-cost adds
for q in mins[:5]:
    viol = [(kinds[i], len(supports[i]), sorted(supports[i])) for i, s, _ in sat3 if q in s]
    print('q=', q, (q%10, q//10), 'violates:', viol)
# big circle saturation of T
big = [(i, supports[i]) for i in range(len(supports)) if len(supports[i]) >= 10]
print('\n|T on each big circle (>=10pts):')
for i, s in big:
    t = sum(1 for p in s if p in inT)
    print(f'  {kinds[i]} size={len(s)} |T cap|={t}')
