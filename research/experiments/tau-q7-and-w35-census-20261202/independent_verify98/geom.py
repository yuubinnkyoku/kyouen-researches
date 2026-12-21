"""Fresh structural verification of the W(3,5) board: parse, srg checks, all spreads."""
import json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.abspath(os.path.join(HERE, '..', '..', 'w35-close-k1-tau-20261201', 'independent_tau', 'board.txt'))
OUT = HERE

def parse_board(path):
    with open(path) as f:
        rows = [list(map(int, l.split())) for l in f if l.strip()]
    n, m = rows[0]
    lines = [tuple(sorted(r)) for r in rows[1:]]
    assert len(lines) == m
    return n, m, lines

N, M, LINES = parse_board(BOARD)
assert N == M == 156
assert all(len(L) == 6 for L in LINES)
assert len(set(LINES)) == 156

# incidence
pt_lines = [[] for _ in range(N)]
line_pts = [list(L) for L in LINES]
line_mask = [sum(1 << p for p in L) for L in LINES]
for li, L in enumerate(LINES):
    for p in L:
        pt_lines[p].append(li)
assert all(len(x) == 6 for x in pt_lines), 'point degree'

# pair counts: lambda / mu
pair = {}
for li, L in enumerate(LINES):
    for i in range(6):
        for j in range(i+1, 6):
            a, b = L[i], L[j]
            pair[(a, b)] = pair.get((a, b), 0) + 1
from collections import Counter
assert set(pair.values()) <= {1}
assert len(pair) == 156*30//2
lam = 0
mu = 0
for a in range(N):
    for b in range(a+1, N):
        c = 0
        for li in pt_lines[a]:
            if b in line_pts[li]:
                c += 1
        assert c <= 1
        common = len(set(pt_lines[a]) & set(pt_lines[b]))
        assert common <= 1
        # number of common neighbours
        na = set()
        for li in pt_lines[a]:
            na.update(line_pts[li])
        na.discard(a)
        nb = set()
        for li in pt_lines[b]:
            nb.update(line_pts[li])
        nb.discard(b)
        cc = len(na & nb)
        if c == 1:
            lam += 1
        else:
            mu += 1
        if c == 1:
            assert cc == 4, (a, b, cc)
        else:
            assert cc == 6, (a, b, cc)
lam //= 2  # each collinear pair counted twice? no: c==1 counted once per unordered pair; but a,b loop counts each once
# fix accounting: loop over unordered pairs gives each once
lam = mu = 0
for a in range(N):
    na = set()
    for li in pt_lines[a]:
        na.update(line_pts[li])
    na.discard(a)
    for b in range(a+1, N):
        nb = set()
        for li in pt_lines[b]:
            nb.update(line_pts[li])
        nb.discard(b)
        if b in na:
            assert len(na & nb) == 4
            lam += 1
        else:
            assert len(na & nb) == 6
            mu += 1
print('srg checks: collinear pairs', lam, 'expected', 156*30//2, '; noncollinear pairs', mu, 'expected', 156*125//2)
assert lam == 156*30//2
assert mu == 156*125//2

# ---------------- all spreads ----------------
FULL = (1 << N) - 1
t0 = time.time()
spreads = []
nodes = 0

def dfs(covered, chosen):
    global nodes
    nodes += 1
    if covered == FULL:
        spreads.append(tuple(sorted(chosen)))
        return
    # uncovered point with fewest available lines
    best_p = -1
    best = None
    unc = FULL & ~covered
    while unc:
        lb = unc & -unc
        p = lb.bit_length() - 1
        unc ^= lb
        cand = [li for li in pt_lines[p] if line_mask[li] & covered == 0]
        if best is None or len(cand) < len(best):
            best = cand
            best_p = p
            if len(best) <= 1:
                break
    for li in best:
        dfs(covered | line_mask[li], chosen + [li])

dfs(0, [])
print('spread enumeration: count =', len(spreads), 'nodes =', nodes, 'time = %.2fs' % (time.time()-t0))

# each line in how many spreads
in_spread = [0]*M
for S in spreads:
    for li in S:
        in_spread[li] += 1
print('spread membership multiset:', Counter(in_spread))
assert len(set(spreads)) == len(spreads)

# verify each spread is a partition
for S in spreads:
    cov = 0
    for li in S:
        assert len(S) == 26
        assert cov & line_mask[li] == 0
        cov |= line_mask[li]
    assert cov == FULL

data = {
    'n': N, 'm': M,
    'num_spreads': len(spreads),
    'spread_enumeration_nodes': nodes,
    'line_spread_memberships': in_spread,
    'membership_histogram': dict(Counter(in_spread)),
    'first_spread': list(spreads[0]),
    'spreads': [list(s) for s in spreads],
}
with open(os.path.join(OUT, 'structural.json'), 'w') as f:
    json.dump(data, f)
print('first spread:', spreads[0])
print('wrote structural.json')
