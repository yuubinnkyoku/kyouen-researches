import json
from fractions import Fraction
sup = json.load(open('output/supports.json'))
def pts(p): return (p % 10, p // 10)
circles = []
for cen, ps in sup['circles4']:
    if len(ps) >= 10:
        circles.append((tuple(map(Fraction, cen)), sorted(ps)))
circles.sort(key=lambda c: -len(c[1]))
print('circles with >=10 pts:', len(circles))
allpts = set()
for cen, ps in circles:
    xy = sorted(pts(p) for p in ps)
    print(len(ps), 'center', cen[0], cen[1], xy)
    allpts.update(ps)
print('union size:', len(allpts))
# pairwise intersections
for i in range(len(circles)):
    for j in range(i+1, len(circles)):
        inter = set(circles[i][1]) & set(circles[j][1])
        if len(inter) >= 3:
            print('intersect', i, j, len(inter), sorted(inter))
