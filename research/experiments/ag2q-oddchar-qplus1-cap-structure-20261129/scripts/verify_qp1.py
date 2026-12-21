#!/usr/bin/env python3
"""Independent verifier for K1423 (ag2q-oddchar-qplus1-cap-structure).

Shares no code or representation with qp1.js:
- GF(5)/GF(7) arithmetic is plain int % p (prime fields only).
- Lines are frozensets built from point pairs.
- Cap/u/complete predicates are re-derived from scratch.
- Conics are enumerated by scanning all quadratic forms and kept if the
  zero set has q+1 points and is an arc (independent of any JS structure).

Stages: s1 (census5), s2 (dfs8), all. Prints ALL: PASS (N checks).
"""
import json, os, sys, itertools

OUT = os.path.join(os.path.dirname(__file__), '..', 'out')

def load(name):
    with open(os.path.join(OUT, name)) as f:
        return json.load(f)

def build(q):
    pts = [(x, y) for y in range(q) for x in range(q)]  # id = y*q + x
    n = q * q
    # all affine lines: direction d in 0..q (d==0: vertical; else slope d-1)
    lines = []
    for d in range(q + 1):
        for c in range(q):
            if d == 0:
                l = frozenset((x, y) for y in range(q) for x in range(q) if x == c)
            else:
                s = d - 1
                l = frozenset((x, y) for y in range(q) for x in range(q)
                              if (y - s * x - c) % q == 0)
            lines.append((d, l))
    return pts, n, lines

def is_cap(S, lines):
    for _, l in lines:
        c = 0
        for p in S:
            if p in l:
                c += 1
                if c >= 3:
                    return False
    return True

def u_of(S, q, lines):
    u = 0
    for d in range(q + 1):
        decided = False
        for dd, l in lines:
            if dd != d:
                continue
            c = 0
            for p in S:
                if p in l:
                    c += 1
                    if c >= 2:
                        decided = True
                        break
            if decided:
                break
        if not decided:
            u += 1
    return u

def is_complete(S, pts, lines):
    Sset = set(S)
    # lines carrying >= 2 points of S
    secant_lines = set()
    for a, b in itertools.combinations(sorted(Sset), 2):
        for _, l in lines:
            if a in l and b in l:
                secant_lines.add(l)
    for x in pts:
        if x in Sset:
            continue
        ok = True
        for l in secant_lines:
            if x in l:
                ok = False
                break
        if ok:
            return False
    return True

def conics(q):
    # projective points, id in 0..q^2+q; affine ids match build() (y*q+x)
    # projective points as canonical representatives; affine ids match build()
    # (affine id = y*q + x), infinity ids = q*q .. q*q+q
    ppts = []
    for y in range(q):
        for x in range(q):
            ppts.append((x, y, 1))          # id y*q+x
    for a in range(q):
        ppts.append((a, 1, 0))             # id q*q+a
    ppts.append((1, 0, 0))                  # id q*q+q
    pids = {p: i for i, p in enumerate(ppts)}
    n_aff = q * q
    # lines of PG(2,q) through pairs for the arc check
    def line3(A, B):
        # cross product
        return (A[1]*B[2]-A[2]*B[1], A[2]*B[0]-A[0]*B[2], A[0]*B[1]-A[1]*B[0])
    def on(l, P):
        return (l[0]*P[0] + l[1]*P[1] + l[2]*P[2]) % q == 0
    seen = set()
    out = []
    for C in itertools.product(range(q), repeat=6):
        if all(v == 0 for v in C):
            continue
        ids = []
        for i, P in enumerate(ppts):
            X, Y, Z = P
            v = (C[0]*X*X + C[1]*Y*Y + C[2]*Z*Z + C[3]*X*Y + C[4]*X*Z + C[5]*Y*Z) % q
            if v == 0:
                ids.append(i)
        if len(ids) != q + 1:
            continue
        key = tuple(sorted(ids))
        if key in seen:
            continue
        seen.add(key)
        arc = True
        for a, b in itertools.combinations(ids, 2):
            l = line3(ppts[a], ppts[b])
            cnt = sum(1 for w in ids if on(l, ppts[w]))
            if cnt >= 3:
                arc = False
                break
        if not arc:
            continue
        seen.add(key)
        aff = frozenset(i for i in ids if i < n_aff)
        t = sum(1 for i in ids if i >= n_aff)
        out.append((frozenset(ids), aff, t))
    return out

def s1():
    q = 5
    pts, n, lines = build(q)
    data = load('census5.json')
    checks = []
    perSize = {k: {'caps': 0, 'complete': 0, 'uHist': {}} for k in range(1, 7)}
    s6joint = {}
    for k in range(1, 7):
        for c in itertools.combinations(pts, k):
            if not is_cap(c, lines):
                continue
            u = u_of(c, q, lines)
            comp = is_complete(c, pts, lines)
            perSize[k]['caps'] += 1
            perSize[k]['uHist'][u] = perSize[k]['uHist'].get(u, 0) + 1
            if comp:
                perSize[k]['complete'] += 1
            if k == 6:
                key = f"{u},{1 if comp else 0}"
                s6joint[key] = s6joint.get(key, 0) + 1
    data_ps = {}
    for k, v in data['perSize'].items():
        data_ps[int(k)] = {'caps': v['caps'], 'complete': v['complete'],
                           'uHist': {int(a): b for a, b in v['uHist'].items()}}
    checks.append(('census5 perSize caps/complete/uHist recomputed',
                    {k: perSize[k] for k in range(1, 7)} == data_ps))
    # size-6: every cap is exactly an external conic section (independent conics)
    cons = conics(q)
    # convert affine PG ids to point tuples for comparison with build() pts
    ext = [frozenset(pts[i] for i in aff) for _, aff, t in cons if t == 0]
    checks.append(('census5 independent conic count 3100', len(cons) == 3100))
    checks.append(('census5 external sections 1000', len(ext) == 1000))
    extset = set(ext)
    s6sec = 0
    for c in itertools.combinations(pts, 6):
        if is_cap(c, lines) and frozenset(c) in extset:
            s6sec += 1
    checks.append(('census5 size-6 caps all equal an external section',
                    s6sec == 1000 and data['size6']['externalSectionEqual'] == 1000))
    checks.append(('census5 size6 joint {"0,1": 1000}', s6joint == {'0,1': 1000}))
    # minimal complete cap size 5
    checks.append(('census5 no complete caps of size <= 4',
                    all(perSize[k]['complete'] == 0 for k in range(1, 5))))
    return checks

def s2():
    q = 7
    pts, n, lines = build(q)
    data = load('dfs8.json')
    checks = []
    # independent DFS over size-8 caps
    pair_line = {}
    for a, b in itertools.combinations(range(n), 2):
        pa, pb = pts[a], pts[b]
        for _, l in lines:
            if pa in l and pb in l:
                pair_line[(a, b)] = l
                break
    total = 0; complete = 0; u0 = 0
    def rec(start, cur, blocked):
        nonlocal total, complete, u0
        if len(cur) == 8:
            total += 1
            S = tuple(pts[i] for i in cur)
            if u_of(S, q, lines) == 0:
                u0 += 1
            if is_complete(S, pts, lines):
                complete += 1
            return
        for p in range(start, n):
            bit = 1 << p
            if blocked & bit:
                continue
            nb = blocked
            bad = False
            for r in cur:
                l = pair_line[(r, p) if r < p else (p, r)]
                if l is None:
                    continue
                # count current points on this line: if >=2 already plus p -> 3
                cnt = 1
                for s in cur:
                    if pts[s] in l:
                        cnt += 1
                if cnt >= 3:
                    bad = True
                    break
            if bad:
                continue
            # blocked update: points that would create a 3-collinear
            for r in cur:
                l = pair_line[(r, p) if r < p else (p, r)]
                for i in range(n):
                    if pts[i] in l:
                        nb |= 1 << i
            cur.append(p)
            rec(p + 1, cur, nb)
            cur.pop()
    rec(0, [], 0)
    checks.append(('dfs8 independent total 6174', total == 6174 == data['totalSize8Caps']))
    checks.append(('dfs8 all u=0', u0 == 6174 and data['uHist'] == {'0': 6174}))
    checks.append(('dfs8 all complete', complete == 6174 == data['completeCount']))
    cons = conics(q)
    ext = set(frozenset(pts[i] for i in aff) for _, aff, t in cons if t == 0)
    checks.append(('dfs8 independent conic count 16758', len(cons) == 16758))
    # every recorded DFS witness is an external section
    wit_ok = all(frozenset(pts[i] for i in w['pts']) in ext for w in data['witnesses'])
    checks.append(('dfs8 witnesses are external sections', wit_ok and len(data['witnesses']) == 40))
    return checks

def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else 'all'
    checks = []
    if stage in ('s1', 'all'):
        checks += s1()
    if stage in ('s2', 'all'):
        checks += s2()
    npass = 0
    for name, ok in checks:
        print(('PASS ' if ok else 'FAIL ') + name)
        if ok:
            npass += 1
    print(f"ALL: {'PASS' if npass == len(checks) else 'FAIL'} ({len(checks)} checks)")
    sys.exit(0 if npass == len(checks) else 1)

if __name__ == '__main__':
    main()
