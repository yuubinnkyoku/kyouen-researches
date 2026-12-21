#!/usr/bin/env python3
r"""Independent (affine-model verification of the PG(2,5) s=4 structure results.

Independent implementation of:
  (A) frame construction  S(F) = F U diag(F) U {harmonic conjugates}
  (B) orbit15-4 construction S(l, v, X) = X U U_{y in l\X}(vy \ {v,y})
  (C) conic counts of the two line_hist-tied size-15 orbit reps (20 vs 22)

Points: affine model, 25 points (x,y,1) + 5 points at infinity (1,m,0) +
(0,1,0).  Lines via (a,b,c): ax+by+cz=0.  A labeling map to the canonical
model of the published kit is built and fail-closed checked (line images).
"""
import itertools, json, sys

Q = 5
# affine-model points
aff = [(x, y, 1) for x in range(Q) for y in range(Q)]  # 25
inf = [(1, m, 0) for m in range(Q)] + [(0, 1, 0)]      # 6
PTS = aff + inf
assert len(PTS) == 31
PIDX = {p: i for i, p in enumerate(PTS)}

def canon(v):
    lead = next(c for c in v if c)
    inv = pow(lead, -1, Q)
    return tuple((c * inv) % Q for c in v)

def model_rep(v):
    """representative of the projective point v in the affine model
    (infinity points are (1,m,0) for m in 0..4 and (0,1,0))"""
    x, y, z = v
    if z % Q:
        iz = pow(z, -1, Q)
        return ((x*iz) % Q, (y*iz) % Q, 1)
    if x % Q:
        ix = pow(x, -1, Q)
        return (1, (y*ix) % Q, 0)
    return (0, 1, 0)

def pidx_of(v):
    return PIDX[model_rep(v)]

def line_of(a, b, c):
    return frozenset(i for i, p in enumerate(PTS) if (a*p[0] + b*p[1] + c*p[2]) % Q == 0)

LINES = []
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            if (a, b, c) == (0, 0, 0): continue
            if (a, b, c) != canon((a, b, c)): continue
            L = line_of(a, b, c)
            if len(L) != 6: sys.exit('line size fail')
            LINES.append(L)
assert len(LINES) == 31, len(LINES)
LINES = [frozenset(L) for L in LINES]
LINES_LIST = [sorted(L) for L in LINES]
LINE_SET = set(LINES)

through = [[] for _ in range(31)]
for L in LINES:
    for p in L: through[p].append(L)
assert all(len(t) == 6 for t in through)

def line_thru(p, q):
    for L in through[p]:
        if q in L: return L
    sys.exit('no line %d %d' % (p, q))

def is_safe(S, s=4):
    return all(len(L & S) <= s for L in LINES)

def is_maximal(S, s=4):
    if not is_safe(S, s): return False
    for p in range(31):
        if p in S: continue
        if is_safe(S | {p}, s): return False
    return True

def is_arc(A):
    A = list(A)
    for i in range(len(A)):
        for j in range(i+1, len(A)):
            for k in range(j+1, len(A)):
                if A[k] in line_thru(A[i], A[j]): return False
    return True

def harm(Ai, Bi, e):
    """harmonic conjugate of e w.r.t. points A,B on line AB (e != A,B)."""
    A, B = PTS[Ai], PTS[Bi]
    # find u,w with e ~ u*A + w*B
    for u in range(Q):
        for w in range(Q):
            if (u, w) == (0, 0): continue
            v = tuple((u*A[r] + w*B[r]) % Q for r in range(3))
            if any(c for c in v) and model_rep(v) == PTS[e]:
                y = tuple((u*A[r] - w*B[r]) % Q for r in range(3))
                if not any(y): sys.exit('harm degenerate')
                return pidx_of(y)
    sys.exit('harm solve fail')

def construct_SF(F):
    S = set(F)
    diag = []
    for (i, j, k, l) in [(0,1,2,3), (0,2,1,3), (0,3,1,2)]:
        e = line_thru(F[i], F[j]) & line_thru(F[k], F[l])
        assert len(e) == 1
        e = next(iter(e)); diag.append(e); S.add(e)
    for i in range(4):
        for j in range(i+1, 4):
            L = line_thru(F[i], F[j])
            e = [d for d in diag if d in L]
            assert len(e) == 1
            S.add(harm(F[i], F[j], e[0]))
    return frozenset(S)

def main():
    # (A) frames
    frames = [c for c in itertools.combinations(range(31), 4) if is_arc(c)]
    print('frames:', len(frames))
    assert len(frames) == 15500
    results = set()
    for F in frames:
        S = construct_SF(F)
        assert len(S) == 13, (F, len(S))
        if not is_safe(S) or not is_maximal(S):
            sys.exit('A FAIL safe/maximal %s' % (F,))
        results.add(S)
    print('A: distinct S(F):', len(results), 'all safe+maximal: OK')
    assert len(results) == 15500

    # (B) orbit15-4 construction
    tri = 0; bsets = set()
    for L in LINES:
        lp = sorted(L)
        for v in range(31):
            if v in L: continue
            for X in itertools.combinations(lp, 3):
                X = frozenset(X); Y = [p for p in lp if p not in X]
                S = set(X)
                for y in Y:
                    M = line_thru(v, y)
                    S |= (M - {v, y})
                tri += 1
                S = frozenset(S)
                assert len(S) == 15
                if not is_safe(S) or not is_maximal(S):
                    sys.exit('B FAIL %s %s %s' % (L, v, X))
                bsets.add(S)
    print('B: (l,v,X) triples:', tri, 'distinct:', len(bsets), 'all safe+maximal OK')
    assert tri == 15500 and len(bsets) == 15500

    # (C) conic counts for the two tied reps, in affine labeling.
    # canonical-model reps mapped below; compute counts for the mapped sets.
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            maps = json.load(f)
        c2a = maps['canon_to_aff']

    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            maps = json.load(f)
        c2a = maps['canon_to_aff']
        # fail-closed: every canonical line maps onto an affine line
        cpts = []
        for a in range(Q):
            for b in range(Q):
                for c in range(Q):
                    if (a,b,c) == (0,0,0): continue
                    if not (a == 1 or (a == 0 and b == 1) or (a == 0 and b == 0 and c == 1)): continue
                    cpts.append((a,b,c))
        for a in range(Q):
            for b in range(Q):
                for c in range(Q):
                    if (a,b,c) == (0,0,0): continue
                    if (a,b,c) != tuple((x*pow(next(v for v in (a,b,c) if v), -1, Q)) % Q for x in (a,b,c)): continue
                    cl = frozenset(c2a[i] for i,p in enumerate(cpts) if (a*p[0]+b*p[1]+c*p[2]) % Q == 0)
                    if cl not in LINE_SET: sys.exit('LINE IMAGE FAIL %s' % ((a,b,c),))
        print('labeling line-image check: PASS (31/31)')

        def to_aff_set(mask):
            return frozenset(c2a[i] for i in range(31) if (mask >> i) & 1)
        for name, mask in [('15-2', 0x00673e5d), ('15-3', 0x00675cdd), ('15-4', 0x006b5f27), ('13', 0x000739e7)]:
            S = to_aff_set(mask)
            ok = is_safe(S) and is_maximal(S) and len(S) == (15 if name != '13' else 13)
            if name == '15-4':
                # check the (l,v,X) decomposition exists and is unique-ish: l = unique 3-secant
                sec3 = [L for L in LINES if len(L & S) == 3]
                assert len(sec3) == 1, ('sec3', len(sec3))
            if name == '13':
                # check S = construct_SF of the mapped canonical frame {6,8,16,18}
                F = [c2a[i] for i in [6, 8, 16, 18]]
                assert construct_SF(F) == S, 'A: mapped frame does not reproduce rep'
            # conic count (6-arcs contained)
            n = sum(1 for c in itertools.combinations(sorted(S), 6) if is_arc(c))
            print('C:', name, 'safe+max:', ok, 'conics(6-arcs) contained:', n)
    print('ALL_PY_CHECKS_PASS')

main()
