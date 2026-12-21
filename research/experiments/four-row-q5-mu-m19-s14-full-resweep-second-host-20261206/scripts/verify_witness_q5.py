#!/usr/bin/env python3
# verify_witness_q5.py — catalog-free geometric verifier for q=5 maximal safe
# configurations on the 4 x m board (Fraction-exact, from-scratch derivation
# of every circle/line; no code shared with the Node search).
#
#   verify_witness_q5.py <witnesses.jsonl> [limit]
#
# Each JSONL line: {"m": m, "rows": [[x,...],[x,...],[x,...],[x,...]], ...}
# Checks, per witness:
#   * structure: rows sorted, distinct, in [0,m), row sizes <= 4 (L1);
#   * safety: no 5 stones on one circle (all triples -> exact circumcircle,
#     count stones on it) and no 5 stones on one line (all pairs -> line);
#   * maximality: every empty cell c is blocked: some line through c carries
#     >= 4 stones (adding c makes 5 collinear) or some circle through c
#     carries >= 4 stones (adding c makes 5 concyclic).  Blocking circles are
#     found from scratch as the circumcircles of {c} + each stone pair, which
#     is complete: any 5-point violation containing c lies on a circle/line
#     determined by c and two of the stones (3 distinct points on a circle are
#     never collinear; a line through c and one stone covers collinear cases).
import sys, json
from fractions import Fraction
from itertools import combinations

def circle_through(p, q, r):
    d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    if d == 0:
        return None
    ax, ay = p; bx, by = q; cx, cy = r
    d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
    ux = Fraction((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by), d2)
    uy = Fraction((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax), d2)
    r2 = (ax-ux)**2 + (ay-uy)**2
    return (ux, uy, r2)

def on_circle(c, u):
    return (c[0]-u[0])**2 + (c[1]-u[1])**2 == u[2]

def on_line(c, p, q):
    return (q[0]-p[0])*(c[1]-p[1]) == (q[1]-p[1])*(c[0]-p[0])

def verify(w):
    m = w["m"]
    rows = w["rows"]
    assert len(rows) == 4, "not 4 rows"
    stones = []
    for y, r in enumerate(rows):
        assert r == sorted(r), f"row {y} not sorted"
        assert len(set(r)) == len(r), f"row {y} has duplicates"
        for x in r:
            assert 0 <= x < m, f"stone out of board: ({x},{y})"
            stones.append((x, y))
    n = len(stones)
    for y, r in enumerate(rows):
        assert len(r) <= 4, f"row {y} has {len(r)} stones (L1 cap 4)"
    S = set(stones)
    # safety: circles
    seen = set()
    for p, q, r in combinations(stones, 3):
        u = circle_through(p, q, r)
        if u is None or u in seen:
            continue
        seen.add(u)
        cnt = sum(1 for s in stones if on_circle(s, u))
        if cnt >= 5:
            return False, f"unsafe: circle {u} carries {cnt} stones"
    # safety: lines
    for p, q in combinations(stones, 2):
        cnt = sum(1 for s in stones if on_line(s, p, q))
        if cnt >= 5:
            return False, f"unsafe: line through {p},{q} carries {cnt} stones"
    # maximality
    for y in range(4):
        for x in range(m):
            c = (x, y)
            if c in S:
                continue
            blocked = False
            # line blocks: horizontal row y with exactly 4 stones
            if len(rows[y]) == 4:
                blocked = True
            if not blocked:
                for p, q in combinations(stones, 2):
                    if on_line(c, p, q):
                        cnt = sum(1 for s in stones if on_line(s, p, q))
                        if cnt >= 4:
                            blocked = True
                            break
            if not blocked:
                for p, q in combinations(stones, 2):
                    if on_line(c, p, q):
                        continue  # collinear triple has no circle
                    u = circle_through(c, p, q)
                    cnt = sum(1 for s in stones if on_circle(s, u))
                    if cnt >= 4:
                        blocked = True
                        break
            if not blocked:
                return False, f"not maximal: empty cell {c} can be added safely"
    return True, "safe+maximal"

def main():
    file = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    n = ok = 0
    fails = []
    with open(file) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if limit is not None and n >= limit:
                break
            w = json.loads(line)
            try:
                good, msg = verify(w)
            except AssertionError as e:
                good, msg = False, str(e)
            n += 1
            if good:
                ok += 1
            else:
                fails.append({"m": w["m"], "rows": w["rows"], "msg": msg})
    print(json.dumps({"verify": "geometric-q5", "file": file, "n": n,
                      "pass": ok, "fail": n - ok, "fails": fails[:10]}))
    sys.exit(0 if ok == n and n > 0 else 1)

main()