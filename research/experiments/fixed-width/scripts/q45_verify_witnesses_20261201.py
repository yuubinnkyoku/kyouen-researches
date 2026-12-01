#!/usr/bin/env python3
"""Independent Python verification of deficient maximal safe sets on the 4xm q=5 board.
Different method from the JS verifier:
- safety: enumerate all 5-subsets of stones; a subset is forbidden iff its points are
  collinear or cocircular (fit a line/circle through 3 of them and check the other 2).
- maximality: for every blank point p, enumerate all 4-subsets of stones; p is blocked
  iff some 4-subset together with p is collinear or cocircular (5 forbidden points),
  or the row of p is full (>=4 stones -> 5 in that row).
Pure integer arithmetic via fractions.Fraction circle/line fitting.
"""
import json
from fractions import Fraction
from itertools import combinations

def line3(p1, p2, p3):
    # returns (a,b,c) with a*x+b*y=c, or None if not collinear
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    if d == 0:  # collinear
        a, b = (y2 - y1), (x1 - x2)
        return (a, b, a * x1 + b * y1)
    return None

def circle3(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    if line3(p1, p2, p3) is not None and ((x2-x1)*(y3-y1)-(x3-x1)*(y2-y1)) == 0:
        return None
    d = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    if d == 0: return None
    r1 = x1*x1 + y1*y1; r2 = x2*x2 + y2*y2; r3 = x3*x3 + y3*y3
    A = Fraction(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
    a = Fraction(y1*(r2-r3) + y2*(r3-r1) + y3*(r1-r2))
    b = Fraction(x1*(r3-r2) + x2*(r1-r3) + x3*(r2-r1))
    c = Fraction(r1*(y2*x3-x2*y3) + r2*(x1*y3-y1*x3) + r3*(y1*x2-x1*y2))
    # circle: A(x^2+y^2)+a x+b y+c=0  with A!=0
    if A == 0: return None
    return (A, a, b, c)

def forbidden5(pts):
    # 5 points collinear or cocircular?
    # try all triples as generators
    gens = []
    for t in combinations(pts, 3):
        ln = line3(*t)
        if ln is not None:
            gens.append(('L', ln))
            continue
        cir = circle3(*t)
        if cir is not None:
            gens.append(('C', cir))
    if not gens: return False
    rest_of = {}
    for kind, g in gens:
        if kind == 'L':
            a, b, c = g
            if all(a*x + b*y == c for (x, y) in pts): return True
        else:
            A, a, b, c = g
            if all(A*(x*x+y*y) + a*x + b*y + c == 0 for (x, y) in pts): return True
    return False

def verify(m, rows):
    stones = [(x, y) for y in range(4) for x in rows[y]]
    for y in range(4):
        if len(rows[y]) > 4: return False, 'row capacity'
    if len(stones) >= 16: return False, 'not deficient'
    for s in combinations(stones, 5):
        if forbidden5(list(s)): return False, 'unsafe 5-subset'
    occ = set(stones)
    rc = [len(r) for r in rows]
    for y in range(4):
        for x in range(m):
            if (x, y) in occ or rc[y] >= 4: continue
            blocked = False
            for q4 in combinations(stones, 4):
                if forbidden5(list(q4) + [(x, y)]):
                    blocked = True; break
            if not blocked: return False, f'addable blank ({x},{y})'
    return True, len(stones)

W = {
8:[[6,0,7],[6,7,4,2],[7,1,2,5],[3,1,7,2]],
9:[[0,7,1],[2,3,1,8],[4,5,0,3],[8,5,6,4]],
10:[[2,0,7],[4,2,0,3],[8,0,9,5],[3,4,7,8]],
11:[[3,1,7],[4,3,5,7],[6,7,10,1],[9,4,7,5]],
12:[[11,8,5],[1,7,3,10],[4,9,3,0],[9,6,2,4]],
13:[[5,8,6],[11,1,8,2],[6,9,2,11],[3,1,4,9]],
14:[[2,12,4],[13,11,9,4],[11,0,12,4],[13,10,3,6]],
15:[[1,11,7],[11,12,5,4],[5,2,3,12],[11,6,4,5]],
16:[[13,4,10],[6,13,2,9],[14,10,5,3],[7,6,11,4]],
17:[[13,10,8],[8,1,5,12],[11,14,5,10],[12,11,8,7]],
18:[[12,5,17],[11,15,4,12],[11,14,3,12],[10,5,11,9]],
19:[[4,0,9],[16,6,9,5],[13,12,9,3],[10,9,5,6]],
}
WI = {
9:[[7,0,2,5],[3,6,1],[2,1,7,4],[6,4,0,8]],
10:[[7,8,2,3],[0,9,2],[5,7,4,6],[6,9,5,2]],
11:[[8,6,9,3],[2,3,5],[4,10,1,2],[0,2,5,8]],
12:[[4,3,9,8],[0,1,7],[2,4,7,1],[7,4,6,11]],
13:[[3,8,11,10],[10,0,11],[9,12,3,7],[5,4,7,8]],
14:[[9,4,10,6],[7,8,6],[13,1,5,7],[10,3,4,6]],
15:[[5,12,3,2],[5,10,3],[10,11,4,14],[5,3,12,6]],
16:[[5,12,7,6],[3,5,4],[5,3,12,4],[11,3,2,1]],
17:[[4,10,6,3],[7,5,4],[6,9,0,12],[9,5,4,10]],
}
W14 = {
8:[[4,7],[4,0,5,6],[1,2,3,0],[6,1,5,7]],
9:[[2,8],[6,8,0,5],[1,5,0,2],[2,7,3,0]],
10:[[0,4],[9,4,1,8],[5,8,2,0],[7,2,3,8]],
11:[[7,1],[3,7,9,10],[8,5,1,10],[1,4,9,3]],
12:[[4,3],[4,0,2,9],[2,1,4,7],[11,10,5,7]],
13:[[9,3],[3,4,1,8],[10,5,3,4],[7,6,1,8]],
14:[[11,10],[6,13,10,3],[12,6,5,1],[3,4,12,2]],
15:[[1,9],[1,12,7,9],[9,7,12,3],[4,7,6,5]],
16:[[1,0],[13,2,1,7],[4,9,3,8],[6,1,7,5]],
}


W12 = {11: [[], [1, 8, 9, 4], [4, 9, 2, 6], [2, 6, 7, 5]]}
W12b = {11: [[9, 1, 6, 4], [], [1, 8, 9, 2], [6, 4, 7, 3]]}

out = []
allok = True
for name, tab in (('outer15', W), ('inner15', WI), ('outer14', W14), ('small12', W12), ('small12b', W12b)):
    for ms, rows in sorted(tab.items(), key=lambda kv: int(kv[0])):
        ok, info = verify(int(ms), rows)
        allok = allok and ok and info == len([x for r in rows for x in r])
        out.append({'group': name, 'm': int(ms), 'ok': ok, 'detail': str(info)})
print(json.dumps({'witnesses': out, 'all_ok': allok}, ensure_ascii=False))
