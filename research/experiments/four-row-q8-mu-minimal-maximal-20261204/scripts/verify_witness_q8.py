#!/usr/bin/env python3
"""Geometric verification of every emitted maximal-safe witness (q=8, 4 x m).

Independence: this script never reads the shape-A catalog.  For each m it
re-derives, from scratch with exact integer arithmetic,
  - every circle through a triple of board points that contains >= 8 board
    points ("dangerous circles"), and
  - every line through a pair of board points that contains >= 8 board
    points ("dangerous lines"),
then checks for each witness E (stones S = board \\ E):
  (1) |S| equals the claimed mu(4,m),
  (2) SAFETY: no dangerous circle or line contains 8 stones,
  (3) MAXIMALITY: for every empty cell e, S+e violates safety, i.e. the row
      of e has exactly 7 stones (8 collinear after adding) or some dangerous
      circle through e has exactly 7 stones (8 cocircular after adding).
Finally it checks that K0077's published m=10, 27-stone witness is safe,
maximal, and present among the emitted witnesses (positive control).
"""
import json, sys
from itertools import combinations

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b: a, b = b, a % b
    return a

def circle_through(p1, p2, p3):
    (x1,y1),(x2,y2),(x3,y3) = p1,p2,p3
    a11,a12 = x2-x1, y2-y1
    a21,a22 = x3-x1, y3-y1
    b1 = -((x2*x2-x1*x1)+(y2*y2-y1*y1))
    b2 = -((x3*x3-x1*x1)+(y3*y3-y1*y1))
    det = a11*a22 - a12*a21
    if det == 0: return None
    Dn = b1*a22 - a12*b2
    En = a11*b2 - b1*a21
    detF = -(det*(x1*x1+y1*y1) + Dn*x1 + En*y1)
    g = gcd(gcd(gcd(det,Dn),En),detF) or 1
    A,B,C,D = det//g, Dn//g, En//g, detF//g
    if A < 0: A,B,C,D = -A,-B,-C,-D
    return (A,B,C,D)

def on_circle(c, p):
    return c[0]*(p[0]*p[0]+p[1]*p[1]) + c[1]*p[0] + c[2]*p[1] + c[3] == 0

def dangerous_objects(m):
    pts = [(x,y) for x in range(m) for y in range(4)]
    circles = {}
    for i,j,k in combinations(range(len(pts)), 3):
        c = circle_through(pts[i], pts[j], pts[k])
        if c is None or c in circles: continue
        on = [p for p in pts if on_circle(c, p)]
        if len(on) >= 8: circles[c] = on
    lines = {}
    for i,j in combinations(range(len(pts)), 2):
        (x1,y1),(x2,y2) = pts[i], pts[j]
        dx, dy = x2-x1, y2-y1
        g = gcd(dx, dy) or 1
        key = (dx//g, dy//g, (dx//g)*y1 - (dy//g)*x1)
        if key in lines: continue
        on = [p for p in pts if dy*(p[0]-x1) - dx*(p[1]-y1) == 0]
        if len(on) >= 8: lines[key] = on
    return list(circles.values()), list(lines.values())

def verify_witness(m, mu, Eset, circs, lines):
    board = [(x,y) for x in range(m) for y in range(4)]
    S = [p for p in board if p not in Eset]
    if len(S) != mu: return f"size mismatch: |S|={len(S)} != mu={mu}"
    for c in circs:
        k = sum(1 for p in c if p not in Eset)
        if k >= 8: return f"unsafe circle ({k} stones): {c}"
    for L in lines:
        k = sum(1 for p in L if p not in Eset)
        if k >= 8: return f"unsafe line ({k} stones): {L}"
    for e in Eset:
        blocked = False
        row = [p for p in board if p[1] == e[1] and p not in Eset]
        if len(row) == 7: blocked = True
        if not blocked:
            for c in circs:
                if e in c and sum(1 for p in c if p not in Eset) == 7:
                    blocked = True; break
        if not blocked: return f"cell {e} not blocked (config not maximal)"
    return None

def main():
    data = json.load(open('output/mu4m_q8_results.json'))
    expected = {1:4,2:8,3:12,4:15,5:18,6:21,7:24,8:25,9:26,10:27}
    expected_wit = {4:8,5:36,6:144,7:256,8:400,9:1720,10:6400}
    all_ok = True
    summary = {}
    for m in range(1, 11):
        circs, lines = dangerous_objects(m)
        mu = data[str(m)]['mu']
        if mu != expected[m]:
            print(f"m={m}: mu mismatch {mu} != {expected[m]}"); all_ok = False
        if m <= 3:
            err = verify_witness(m, mu, set(), circs, lines)
            summary[m] = dict(circles=len(circs), lines=len(lines), witnesses=1, ok=(err is None))
            if err: print(f"m={m}: FULL BOARD FAIL: {err}"); all_ok = False
            continue
        wits = data[str(m)]['witnessesAtMax']
        if len(wits) != expected_wit[m]:
            print(f"m={m}: witness count {len(wits)} != {expected_wit[m]}"); all_ok = False
        seen = set()
        bad = 0
        for w in wits:
            Eset = frozenset(tuple(map(int, s.split(','))) for s in w)
            if Eset in seen:
                bad += 1; continue
            seen.add(Eset)
            err = verify_witness(m, mu, Eset, circs, lines)
            if err: bad += 1; print(f"m={m}: WITNESS FAIL: {err}")
        ok = (bad == 0 and len(seen) == len(wits))
        if not ok: all_ok = False
        summary[m] = dict(circles=len(circs), lines=len(lines),
                         witnesses=len(wits), distinct=len(seen), bad=bad, ok=ok)
        print(f"m={m}: circles={len(circs)} lines={len(lines)} witnesses={len(wits)} distinct={len(seen)} bad={bad} -> {'OK' if ok else 'FAIL'}")
    # positive control: K0077 published m=10 27-stone witness
    k0077_stones = [(0,0),(1,0),(2,0),(4,0),(7,0),(9,0)]
    k0077_stones += [(1,1),(3,1),(4,1),(5,1),(6,1),(8,1),(9,1)]
    k0077_stones += [(1,2),(3,2),(4,2),(5,2),(6,2),(8,2),(9,2)]
    k0077_stones += [(2,3),(3,3),(4,3),(5,3),(6,3),(7,3),(8,3)]
    board = [(x,y) for x in range(10) for y in range(4)]
    E_k = frozenset(p for p in board if p not in k0077_stones)
    circs10, lines10 = dangerous_objects(10)
    err = verify_witness(10, 27, E_k, circs10, lines10)
    wits10 = data['10']['witnessesAtMax']
    present = any(frozenset(tuple(map(int, s.split(','))) for s in w) == E_k for w in wits10)
    print(f"K0077 m=10 witness: geometric check={'OK' if err is None else err}, in-emitted-witnesses={present}")
    if err is not None or not present: all_ok = False
    json.dump(dict(summary=summary, all_ok=all_ok,
                   k0077_control=dict(geo_ok=(err is None), present=present)),
              open('output/verify_witness_q8.json','w'), indent=1)
    print("ALL_OK=%s" % all_ok)
    return 0 if all_ok else 1

if __name__ == '__main__':
    sys.exit(main())
