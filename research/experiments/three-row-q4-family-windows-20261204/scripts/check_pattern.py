# Catalog-free, Fraction-exact checker for 3xq=4 maximal safe configurations.
# Safety: no 4 stones concyclic or collinear (3 collinear + 1 off-line is fine:
# a circle meets a line in <= 2 points). Maximality: every empty cell is
# row-blocked (its row has 3 stones) or circle-blocked (a circle through
# exactly 3 stones passes through it).
from fractions import Fraction
import itertools

def circle_through(p1, p2, p3):
    (x1,y1),(x2,y2),(x3,y3) = p1,p2,p3
    det = (x2-x1)*(y3-y1) - (x3-x1)*(y2-y1)
    if det == 0: return None
    a11, a12, b1 = x2-x1, y2-y1, -((x2*x2-x1*x1)+(y2*y2-y1*y1))
    a21, a22, b2 = x3-x1, y3-y1, -((x3*x3-x1*x1)+(y3*y3-y1*y1))
    d = a11*a22 - a12*a21
    D = Fraction(b1*a22 - a12*b2, d)
    E = Fraction(a11*b2 - b1*a21, d)
    F = -(x1*x1+y1*y1) - D*x1 - E*y1
    return (D,E,F)

def on_circle(c, x, y):
    D,E,F = c
    return Fraction(x*x+y*y) + D*x + E*y + F == 0

def is_maximal_safe(stones, m):
    S = set(stones)
    assert len(S) <= 9
    def coll(p, q, r):
        return (q[0]-p[0])*(r[1]-p[1]) == (r[0]-p[0])*(q[1]-p[1])
    for quad in itertools.combinations(sorted(S), 4):
        p1,p2,p3,p4 = quad
        if coll(p1,p2,p3):
            if coll(p1,p2,p4): return False, 'collinear quad'
            continue
        c = circle_through(p1,p2,p3)
        if c and on_circle(c, p4[0], p4[1]):
            return False, 'concyclic quad'
    rowcnt = [0,0,0]
    for (x,y) in S: rowcnt[y] += 1
    if max(rowcnt) > 3: return False, 'row cap'
    unblocked = []
    for x in range(m):
        for y in range(3):
            if (x,y) in S: continue
            if rowcnt[y] == 3: continue
            blocked = False
            for trip in itertools.combinations(sorted(S), 3):
                c = circle_through(*trip)
                if c and on_circle(c, x, y):
                    blocked = True; break
            if not blocked: unblocked.append((x,y))
    if unblocked:
        return False, 'unblocked: %s' % unblocked
    return True, 'OK'
