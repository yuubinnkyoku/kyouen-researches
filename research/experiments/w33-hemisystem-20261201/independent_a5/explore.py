"""Exploratory: board, hemisystems, Sp(4,3) generation. Independent computation."""
import itertools, time, sys

MOD = 3

def norm(v):
    for i in range(4):
        if v[i]:
            if v[i] == 2:
                return tuple((2*x) % 3 for x in v)
            return tuple(v)
    raise ValueError("zero vector")

def B(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % 3

t0 = time.time()

# ---- points ----
points = []
seen = set()
for v in itertools.product(range(3), repeat=4):
    if v == (0, 0, 0, 0):
        continue
    w = norm(v)
    if w not in seen:
        seen.add(w)
        points.append(w)
assert len(points) == 40
pidx = {v: i for i, v in enumerate(points)}
print("points", len(points))

# ---- lines: totally isotropic 2-spaces ----
lines_set = set()
for i in range(40):
    for j in range(i+1, 40):
        if B(points[i], points[j]) == 0:
            u, v = points[i], points[j]
            w1 = norm(tuple((u[k]+v[k]) % 3 for k in range(4)))
            w2 = norm(tuple((u[k]+2*v[k]) % 3 for k in range(4)))
            line = frozenset((i, j, pidx[w1], pidx[w2]))
            assert len(line) == 4
            lines_set.add(line)
lines = [tuple(sorted(l)) for l in sorted(lines_set, key=lambda s: tuple(sorted(s)))]
assert len(lines) == 40
line_masks = [sum(1 << i for i in line) for line in lines]
print("lines", len(lines))
# verify each line totally isotropic and each point on 4 lines
for line in lines:
    for a in range(4):
        for b in range(a+1, 4):
            assert B(points[line[a]], points[line[b]]) == 0
inc = [0]*40
for line in lines:
    for p in line:
        inc[p] += 1
assert all(c == 4 for c in inc)
print("incidence ok, point on 4 lines")
print("board time", round(time.time()-t0, 2))

# ---- enumerate hemisystems: 0/1 solutions, each line sums to 2 ----
solutions = []
sys.setrecursionlimit(10000)

def search(ones, zeros):
    while True:
        changed = False
        for lm in line_masks:
            c1 = (lm & ones).bit_count()
            un = lm & ~(ones | zeros)
            u = un.bit_count()
            if c1 > 2 or c1 + u < 2:
                return
            if u == 0:
                if c1 != 2:
                    return
                continue
            if c1 == 2:
                zeros |= un
                changed = True
            elif c1 + u == 2:
                ones |= un
                changed = True
        if not changed:
            break
    best = None
    bestu = 5
    for lm in line_masks:
        un = lm & ~(ones | zeros)
        u = un.bit_count()
        if u and u < bestu:
            bestu = u
            best = lm
    if best is None:
        if ones.bit_count() == 20 and all((lm & ones).bit_count() == 2 for lm in line_masks):
            solutions.append(ones)
        return
    c1 = (best & ones).bit_count()
    need = 2 - c1
    un_pts = [i for i in range(40) if (best >> i) & 1 and not (((ones | zeros) >> i) & 1)]
    for comb in itertools.combinations(un_pts, need):
        cs = set(comb)
        no, nz = ones, zeros
        for i in un_pts:
            if i in cs:
                no |= 1 << i
            else:
                nz |= 1 << i
        search(no, nz)

t1 = time.time()
search(0, 0)
search_time = time.time()-t1
solutions = sorted(set(solutions))
print("hemisystems", len(solutions), "time", round(search_time, 2))
assert len(solutions) == 432
# verify
for s in solutions:
    assert s.bit_count() == 20
    assert all((lm & s).bit_count() == 2 for lm in line_masks)
# complements
sset = set(solutions)
assert all(s in sset for s in ((~s) & ((1<<40)-1) for s in solutions))
print("complement closed")

# ---- symplectic matrices ----
def mat_from_entries(entries):
    return bytes([x % 3 for x in entries])

def T(v):
    """Transvection x -> x + B(x,v) v, as row-major matrix."""
    Bs = [v[1] % 3, (-v[0]) % 3, v[3] % 3, (-v[2]) % 3]  # B(e_j, v)
    cols = []
    for j in range(4):
        col = [0, 0, 0, 0]
        col[j] = 1
        c = Bs[j]
        for k in range(4):
            col[k] = (col[k] + c*v[k]) % 3
        cols.append(col)
    ent = []
    for r in range(4):
        for c in range(4):
            ent.append(cols[c][r])
    return bytes(ent)

I = bytes([1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1])

def swap():
    # e0->e2, e1->e3, e2->e0, e3->e1
    cols = [(0,0,1,0), (0,0,0,1), (1,0,0,0), (0,1,0,0)]
    ent = []
    for r in range(4):
        for c in range(4):
            ent.append(cols[c][r])
    return bytes(ent)

def diag(d):
    return bytes([d[0],0,0,0, 0,d[1],0,0, 0,0,d[2],0, 0,0,0,d[3]])

def mul(A, B):
    a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14,a15 = A
    b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15 = B
    return bytes((
        (a0*b0+a1*b4+a2*b8+a3*b12) % 3,
        (a0*b1+a1*b5+a2*b9+a3*b13) % 3,
        (a0*b2+a1*b6+a2*b10+a3*b14) % 3,
        (a0*b3+a1*b7+a2*b11+a3*b15) % 3,
        (a4*b0+a5*b4+a6*b8+a7*b12) % 3,
        (a4*b1+a5*b5+a6*b9+a7*b13) % 3,
        (a4*b2+a5*b6+a6*b10+a7*b14) % 3,
        (a4*b3+a5*b7+a6*b11+a7*b15) % 3,
        (a8*b0+a9*b4+a10*b8+a11*b12) % 3,
        (a8*b1+a9*b5+a10*b9+a11*b13) % 3,
        (a8*b2+a9*b6+a10*b10+a11*b14) % 3,
        (a8*b3+a9*b7+a10*b11+a11*b15) % 3,
        (a12*b0+a13*b4+a14*b8+a15*b12) % 3,
        (a12*b1+a13*b5+a14*b9+a15*b13) % 3,
        (a12*b2+a13*b6+a14*b10+a15*b14) % 3,
        (a12*b3+a13*b7+a14*b11+a15*b15) % 3,
    ))

def is_symplectic(g):
    # g^T M g == M, M = [[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]]
    M = ((0,1,0,0),(2,0,0,0),(0,0,0,1),(0,0,2,0))
    for i in range(4):
        for j in range(4):
            s = 0
            for k in range(4):
                for l in range(4):
                    s += g[4*i+k] * M[k][l] * g[4*j+l]
            if s % 3 != M[i][j] % 3:
                return False
    return True

def close(gens):
    seen = {I}
    frontier = [I]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                h = mul(x, g)
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        frontier = new
    return seen

e = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
base = [T(v) for v in e]
for g in base + [swap(), diag((2,2,1,1)), diag((1,1,2,2))]:
    assert is_symplectic(g), "gen not symplectic"
print("gens symplectic ok")

candidate_sets = [
    ("basis4", base),
    ("basis4+T(e0+e2)", base + [T((1,0,1,0))]),
    ("basis4+T(e0+e2)+T(e0+e3)", base + [T((1,0,1,0)), T((1,0,0,1))]),
    ("basis4+T(sums4)+swap", base + [T((1,0,1,0)), T((1,0,0,1)), T((0,1,1,0)), T((0,1,0,1)), swap()]),
    ("basis4+T(sums4)+swap+diag", base + [T((1,0,1,0)), T((1,0,0,1)), T((0,1,1,0)), T((0,1,0,1)), swap(), diag((2,2,1,1))]),
]
for name, gens in candidate_sets:
    t2 = time.time()
    G = close(gens)
    print(name, "order", len(G), "time", round(time.time()-t2, 2))
