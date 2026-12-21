#!/usr/bin/env python3
"""Independent Python verification for the mu(4,m) q=8 lane.

Part A (catalog): derive the >=8-point circles of the 4 x m board from scratch
(triples of board points -> integer-coefficient circle -> count board points).
The K0077 local shape is a check, not an input.

Part B (m=1..7): complete enumeration of valid empty-cell sets E
  safety:   every catalog circle has >=1 point in E
  blocking: every e in E lies on a catalog circle with exactly 1 point in E
            (for m<=7 rows never block: a row has <=7 cells)
  E must lie inside the circle union for m<=7 (cells outside the union can
  never be blocked).  m=1..6: all 2^|union| subsets.  m=7: subsets of size
  <= CAP7=8 (the injection lemma bounds |E| by the number of circles = 4;
  the cap gives slack; sizes > 8 are excluded and this is disclosed).

Part C (m=8..10): independent composition-based column DFS over E with the
same bijection (row exact <=> |E cap row| = m-7; witness circles |E cap C|=1).
NOTE: this DFS applies NO injection-bound filter on compositions, so it also
empirically double-checks the bound used by the primary enumerator.
Usage: brute_mu4m_q8.py dfs M TMIN TMAX [ROWFILTER]
  ROWFILTER in {0,1,2,3}: only compositions whose LOWEST non-exact row is
  ROWFILTER are explored (clean partition of composition space for chunking).
"""
import sys, json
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

def catalog_for(m):
    pts = [(x,y) for x in range(m) for y in range(4)]
    seen = {}
    for i,j,k in combinations(range(len(pts)), 3):
        c = circle_through(pts[i], pts[j], pts[k])
        if c is None or c in seen: continue
        on = [p for p in pts if c[0]*(p[0]*p[0]+p[1]*p[1])+c[1]*p[0]+c[2]*p[1]+c[3] == 0]
        if len(on) >= 8: seen[c] = on
    return list(seen.values())

def shapeA(t):
    return [(t+1,0),(t+2,0),(t,1),(t+3,1),(t,2),(t+3,2),(t+1,3),(t+2,3)]

def check_catalog(mmax=12):
    ok = True
    for m in range(1, mmax+1):
        cat = catalog_for(m)
        exp = [shapeA(t) for t in range(0, m-3)]
        got = sorted(sorted(c) for c in cat)
        want = sorted(sorted(e) for e in exp)
        match = (got == want)
        if not match: ok = False
        print(f"catalog m={m}: {len(cat)} circles, match_shapeA={match}")
    print("CATALOG_ALL_MATCH=%s" % ok)
    return ok

def brute_small(m, cap=None):
    cat = [shapeA(t) for t in range(0, m-3)]
    union, index = [], {}
    for c in cat:
        for p in c:
            if p not in index:
                index[p] = len(union); union.append(p)
    U = len(union)
    circ_masks = []
    for c in cat:
        mask = 0
        for p in c: mask |= 1 << index[p]
        circ_masks.append(mask)
    cell_circles = [[t for t in range(len(cat)) if (circ_masks[t] >> i) & 1] for i in range(U)]
    hist = {}
    sizes = range(0, U+1) if cap is None else range(0, min(cap, U)+1)
    for size in sizes:
        for comb in combinations(range(U), size):
            mask = 0
            for i in comb: mask |= 1 << i
            cnt = [bin(mask & cm).count('1') for cm in circ_masks]
            if 0 in cnt: continue
            ok = True
            for i in comb:
                if not any(cnt[t] == 1 for t in cell_circles[i]): ok = False; break
            if not ok: continue
            hist[size] = hist.get(size, 0) + 1
    maxE = max(hist) if hist else 0
    return dict(m=m, union=U, maxE=maxE, mu=4*m-maxE, hist=hist)

def dfs_compositions(m, tmin, tmax, rowfilter=-1):
    cat = [shapeA(t) for t in range(0, m-3)]
    nC = len(cat)
    cell_circ = [[None]*4 for _ in range(m)]
    for x in range(m):
        for y in range(4):
            cell_circ[x][y] = tuple(t for t in range(nC)
                                    if any(p == (x,y) for p in cat[t]))
    lo = m-7
    out = {}
    for s0 in range(lo, m+1):
     for s1 in range(lo, m+1):
      for s2 in range(lo, m+1):
       for s3 in range(lo, m+1):
        sizes = (s0,s1,s2,s3)
        total = sum(sizes)
        if sizes == (lo,lo,lo,lo): continue
        if not (tmin <= total <= tmax): continue
        nonexact = [y for y in range(4) if sizes[y] > lo]
        if rowfilter >= 0 and (not nonexact or min(nonexact) != rowfilter): continue
        exact = tuple(s == lo for s in sizes)
        rowcnt = [0,0,0,0]
        cnt = [0]*nC
        sole = [-1]*nC
        needwit = []
        placed = []
        valid = 0
        def hope_ok():
            for (cx,cy) in needwit:
                if not any(cnt[t] == 1 and sole[t] == cx*4+cy for t in cell_circ[cx][cy]):
                    return False
            return True
        def rec(x):
            nonlocal valid
            if x == m:
                if any(c == 0 for c in cnt): return
                if rowcnt != list(sizes): return
                for (cx,cy) in needwit:
                    if not any(cnt[t] == 1 and sole[t] == cx*4+cy for t in cell_circ[cx][cy]):
                        return
                valid += 1
                return
            for sub in range(16):
                rows = [y for y in range(4) if sub >> y & 1]
                if any(rowcnt[y] + 1 > sizes[y] for y in rows): continue
                if any(rowcnt[y] + (m - x) < sizes[y] for y in range(4)): continue
                touched = []
                for y in rows:
                    rowcnt[y] += 1
                    placed.append((x,y))
                    if not exact[y]: needwit.append((x,y))
                    for t in cell_circ[x][y]:
                        cnt[t] += 1
                        sole[t] = x*4+y if cnt[t] == 1 else -1
                        touched.append(t)
                dead = False
                tc = x - 3
                if 0 <= tc < nC and cnt[tc] == 0: dead = True
                if not dead and not hope_ok(): dead = True
                if not dead: rec(x+1)
                for y in rows:
                    rowcnt[y] -= 1
                    placed.pop()
                    if not exact[y]: needwit.pop()
                for t in touched:
                    cnt[t] -= 1
                    sole[t] = -1
                pset = set(placed)
                for t in set(touched):
                    if cnt[t] == 1:
                        for (px,py) in cat[t]:
                            if (px,py) in pset:
                                sole[t] = px*4+py; break
        rec(0)
        if valid: out[total] = out.get(total, 0) + valid
    return out

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'catalog':
        check_catalog()
    elif mode == 'small':
        res = {}
        for m in range(1, 8):
            cap = None if m <= 6 else 8
            res[m] = brute_small(m, cap=cap)
            print(f"m={m}: mu={res[m]['mu']} maxE={res[m]['maxE']} hist={res[m]['hist']}")
        json.dump(res, open('output/brute_small_py.json','w'), indent=1)
    elif mode == 'dfs':
        m, tmin, tmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        rf = int(sys.argv[5]) if len(sys.argv) > 5 else -1
        out = dfs_compositions(m, tmin, tmax, rf)
        print(json.dumps({'m':m, 'tmin':tmin, 'tmax':tmax, 'rowfilter':rf, 'byTotal': out}))
