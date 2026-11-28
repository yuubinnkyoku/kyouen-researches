import itertools, json
Q = 5
aff = [(x, y, 1) for x in range(Q) for y in range(Q)]
inf = [(1, m, 0) for m in range(Q)] + [(0, 1, 0)]
PTS = aff + inf
PIDX = {p: i for i, p in enumerate(PTS)}
LINES = set()
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            if (a,b,c) == (0,0,0): continue
            lead_inv = pow(next(v for v in (a,b,c) if v), -1, Q)
            if (a,b,c) != tuple((x*lead_inv) % Q for x in (a,b,c)): continue
            LINES.add(frozenset(i for i,p in enumerate(PTS) if (a*p[0]+b*p[1]+c*p[2]) % Q == 0))
assert len(LINES) == 31
through = [[] for _ in range(31)]
for L in LINES:
    for p in L: through[p].append(L)
def line_thru(p,q):
    for L in through[p]:
        if q in L: return L
    raise SystemExit('no line')
def is_arc(A):
    A = list(A)
    return not any(A[k] in line_thru(A[i], A[j]) for i in range(len(A)) for j in range(i+1,len(A)) for k in range(j+1,len(A)))
mp = json.load(open('labelmap.json'))['canon_to_aff']
def conic_count(mask):
    S = sorted(mp[i] for i in range(31) if (mask >> i) & 1)
    return sum(1 for c in itertools.combinations(S, 6) if is_arc(c))
reps = [('13',0x000739e7),('14',0x00273db3),('15-0',0x0023dfbc),('15-1',0x00675d5d),('15-2',0x00673e5d),('15-3',0x00675cdd),('15-4',0x006b5f27),('16-0',0x0027df7c),('16-1',0x00277dfc),('16-2',0x00ebb1dd),('16-3',0x000f7bde),('16-4',0x000f7dde),('16-5',0x000f7bfc)]
for name, m in reps:
    print(name, conic_count(m))
