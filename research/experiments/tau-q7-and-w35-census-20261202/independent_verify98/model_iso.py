"""Build an independent coordinate model of W(3,5), find an explicit isomorphism to board.txt."""
import itertools, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.abspath(os.path.join(HERE, '..', '..', 'w35-close-k1-tau-20261201', 'independent_tau', 'board.txt'))

def parse_board(path):
    with open(path) as f:
        rows = [list(map(int, l.split())) for l in f if l.strip()]
    n, m = rows[0]
    lines = [tuple(sorted(r)) for r in rows[1:]]
    return n, m, lines

def nrm(v):
    for x in v:
        if x:
            inv = pow(x, -1, 5)
            return tuple((y*inv) % 5 for y in v)
    raise ValueError

def form(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % 5

# model points, lex order with x3 fastest, normalize first nonzero = 1
MP = []
for v in itertools.product(range(5), repeat=4):
    if any(v):
        w = nrm(v)
        if w not in MP:
            MP.append(w)
assert len(MP) == 156
MIDX = {v: i for i, v in enumerate(MP)}
assert all(form(x, x) == 0 for x in MP)
# model lines
ML = set()
for i in range(156):
    for j in range(i+1, 156):
        if form(MP[i], MP[j]) != 0:
            continue
        span = set()
        for a in range(5):
            for b in range(5):
                if a == 0 and b == 0:
                    continue
                span.add(MIDX[nrm(tuple((a*MP[i][t] + b*MP[j][t]) % 5 for t in range(4)))])
        if len(span) == 6:
            ML.add(tuple(sorted(span)))
ML = sorted(ML)
assert len(ML) == 156, len(ML)
mpt_lines = [[] for _ in range(156)]
for li, L in enumerate(ML):
    for p in L:
        mpt_lines[p].append(li)
assert all(len(x) == 6 for x in mpt_lines)
# model srg
mnbr = [0]*156
for li, L in enumerate(ML):
    mask = 0
    for p in L:
        mask |= 1 << p
    for p in L:
        mnbr[p] |= mask
for p in range(156):
    mnbr[p] &= ~(1 << p)
    assert bin(mnbr[p]).count('1') == 30
# lambda/mu
lam = mu = 0
for a in range(156):
    for b in range(a+1, 156):
        c = bin(mnbr[a] & mnbr[b]).count('1')
        if (mnbr[a] >> b) & 1:
            assert c == 4; lam += 1
        else:
            assert c == 6; mu += 1
assert lam == 2340 and mu == 9750

N, M, BL = parse_board(BOARD)
bnbr = [0]*N
for li, L in enumerate(BL):
    mask = 0
    for p in L:
        mask |= 1 << p
    for p in L:
        bnbr[p] |= mask
for p in range(N):
    bnbr[p] &= ~(1 << p)
    assert bin(bnbr[p]).count('1') == 30

ALL = (1 << 156) - 1
t0 = time.time()
phi = [-1]*N
psi = [-1]*156
nodes = 0

def candidates(r):
    cand = ALL
    for p in range(N):
        q = phi[p]
        if q < 0:
            continue
        if p == r:
            return 1 << q
        if (bnbr[r] >> p) & 1:
            cand &= mnbr[q]
        else:
            cand &= ~mnbr[q] & ~(1 << q)
    for p in range(N):
        if phi[p] >= 0:
            cand &= ~(1 << phi[p])
    return cand

def dfs(mapped):
    global nodes
    nodes += 1
    if mapped == N:
        return True
    best_r = -1
    best_c = None
    best_n = 10**9
    for r in range(N):
        if phi[r] >= 0:
            continue
        c = candidates(r)
        n = bin(c).count('1')
        if n < best_n:
            best_n = n; best_c = c; best_r = r
            if n <= 1:
                break
    if best_n == 0:
        return False
    c = best_c
    while c:
        lb = c & -c
        q = lb.bit_length() - 1
        c ^= lb
        phi[best_r] = q
        psi[q] = best_r
        if dfs(mapped+1):
            return True
        phi[best_r] = -1
        psi[q] = -1
    return False

# fix point 0 -> model point 0
phi[0] = 0; psi[0] = 0
ok = dfs(1)
print('iso found:', ok, 'nodes:', nodes, 'time: %.2fs' % (time.time()-t0))
assert ok

# hard verify: images of all board lines are model lines and vice versa
img_lines = set()
for L in BL:
    img = tuple(sorted(phi[p] for p in L))
    assert img in set(ML), ('bad line', L, img)
    img_lines.add(img)
assert len(img_lines) == 156
print('isomorphism verified on all 156 lines')

out = {'phi': phi, 'psi': psi, 'model_points': [list(v) for v in MP], 'model_lines': [list(L) for L in ML],
       'iso_nodes': nodes, 'iso_seconds': time.time()-t0}
with open(os.path.join(HERE, 'isomorphism.json'), 'w') as f:
    json.dump(out, f)
print('wrote isomorphism.json; phi[0..10] =', phi[:11])
