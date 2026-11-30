#!/usr/bin/env python3
"""Independent Python re-implementation (bitmask propagation) of the W(3,5)
3-ovoid enumeration through p = point 0, used to cross-check the C program.

Board: points = 1-dim subspaces of F_5^4, B(x,y)=x0y1-x1y0+x2y3-x3y2,
lines = totally isotropic 2-spaces.  Point ordering identical to m3.c:
sort by code = x0*125+x1*25+x2*5+x3, then swap (1,0,0,0) into index 0.
"""
import sys, json
from itertools import combinations

Q = 5

def canon(v):
    v = list(v)
    for i in range(4):
        if v[i]:
            s = pow(v[i], -1, Q)
            return tuple((x * s) % Q for x in v)
    return None

def bil(a, b):
    return (a[0]*b[1] - a[1]*b[0] + a[2]*b[3] - a[3]*b[2]) % Q

def code(v):
    return v[0]*125 + v[1]*25 + v[2]*5 + v[3]

def build():
    seen = set()
    for c in range(625):
        v = [(c // (5**k)) % 5 for k in range(4)]   # v[k] has weight 5^k
        v = tuple(reversed(v))                       # now v[0] weight 125
        w = canon(v)
        if w is not None:
            seen.add(w)
    pts = sorted(seen, key=code)
    # point 0 must be (1,0,0,0)
    ti = pts.index((1, 0, 0, 0))
    if ti != 0:
        pts[0], pts[ti] = pts[ti], pts[0]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i in range(len(pts)):
        for j in range(i+1, len(pts)):
            if bil(pts[i], pts[j]) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = canon(tuple((a*pts[i][k] + b*pts[j][k]) % Q for k in range(4)))
                    span.add(idx[w])
            if len(span) != 6:
                raise SystemExit("span size != 6")
            lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    return pts, lines

PTS, LINES = build()
NP, NL = len(PTS), len(LINES)
assert NP == 156 and NL == 156, (NP, NL)
LINEMASK = [sum(1 << p for p in L) for L in LINES]
LINES_OF = [[] for _ in range(NP)]
for li, L in enumerate(LINES):
    for p in L:
        LINES_OF[p].append(li)
assert all(len(x) == 6 for x in LINES_OF)

ADJ = [0]*NP
for i in range(NP):
    for j in range(NP):
        if i != j and bil(PTS[i], PTS[j]) == 0:
            ADJ[i] |= 1 << j
assert all(a.bit_count() == 30 for a in ADJ)

# the 6 lines through p and the 5 free points on each (ascending point index)
PL = LINES_OF[0]
PFREE = [[p for p in LINES[l] if p != 0] for l in PL]
assert all(len(f) == 5 for f in PFREE)
PAIRS = list(combinations(range(5), 2))   # order matches C pairtab? sorted colex below
COLEX = [(0,1),(0,2),(1,2),(0,3),(1,3),(2,3),(0,4),(1,4),(2,4),(3,4)]
assert set(COLEX) == set(PAIRS)

def propagate(ins, free):
    while True:
        changed = False
        for l in range(NL):
            lm = LINEMASK[l]
            ci = (lm & ins).bit_count()
            cf = (lm & free).bit_count()
            if ci > 3 or ci + cf < 3:
                return None
            if cf == 0:
                continue
            if ci == 3:
                free &= ~lm; changed = True
            elif ci + cf == 3:
                ins |= (lm & free); free &= ~lm; changed = True
        if not changed:
            return (ins, free)

NODES = [0]

def dfs(ins, free, sols):
    NODES[0] += 1
    best, bestf = -1, 99
    for l in range(NL):
        cf = (LINEMASK[l] & free).bit_count()
        if 0 < cf < bestf:
            bestf, best = cf, l
    if best < 0:
        sols.append(ins)
        return
    fm = LINEMASK[best] & free
    p = (fm & -fm).bit_length() - 1
    r = propagate(ins | (1 << p), free & ~(1 << p))
    if r:
        dfs(r[0], r[1], sols)
    r = propagate(ins, free & ~(1 << p))
    if r:
        dfs(r[0], r[1], sols)

def count_config(cfg):
    d, t = [], cfg
    for _ in range(6):
        d.append(t % 10); t //= 10
    ins, free = 1 << 0, ((1 << NP) - 1) ^ 1
    ok = True
    for k in range(6):
        want = (1 << COLEX[d[k]][0]) | (1 << COLEX[d[k]][1])
        for j in range(5):
            x = PFREE[k][j]
            bit = 1 << x
            if not (free & bit):
                if bool(ins & bit) != bool(want & (1 << j)):
                    return 0, []
                continue
            free &= ~bit
            if want & (1 << j):
                ins |= bit
        r = propagate(ins, free)
        if r is None:
            return 0, []
        ins, free = r
    sols = []
    dfs(ins, free, sols)
    return len(sols), sols

def invariants(ins):
    S = ins
    lst = [i for i in range(NP) if (S >> i) & 1]
    hist = [0]*16
    cyc = 0
    E = 0
    for i in lst:
        E += (ADJ[i] & S).bit_count()
    for a in range(len(lst)):
        i = lst[a]
        for b in range(a+1, len(lst)):
            j = lst[b]
            c = (ADJ[i] & ADJ[j] & S).bit_count()
            hist[c] += 1
            cyc += c*(c-1)//2
    return {"n": len(lst), "E": E//2, "cyc4": cyc//2, "hist": hist}

if __name__ == "__main__":
    targets = [int(x) for x in sys.argv[1:]] or [0, 5]
    out = {}
    for cfg in targets:
        n, sols = count_config(cfg)
        sigs = {}
        for s in sols:
            inv = invariants(s)
            key = (inv["cyc4"], inv["E"], tuple(inv["hist"]))
            sigs[key] = sigs.get(key, 0) + 1
        out[cfg] = {"count": n, "nodes": NODES[0], "npoints": sorted({invariants(s)["n"] for s in sols}),
                    "sigs": {"%d|%d|%s" % (k[0], k[1], ",".join(map(str, k[2]))): v for k, v in sigs.items()}}
        print("config=%d count=%d nodes=%d solsizes=%s distinct_sigs=%d"
              % (cfg, n, NODES[0], out[cfg]["npoints"], len(sigs)), flush=True)
    with open("py_crosscheck.json", "w") as f:
        json.dump(out, f, indent=1)
    print("wrote py_crosscheck.json")
