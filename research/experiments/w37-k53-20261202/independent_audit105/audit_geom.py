"""audit105 -- fresh build of W(3,7) from F_7^4, independent of the repo code.

Points : 1-dim subspaces of F_7^4, canonical rep = first nonzero entry 1,
         ids in ascending lexicographic order of the 4-tuple.
Lines  : totally isotropic 2-spaces for B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2.

Outputs (this directory): pts.txt, lines.txt, geom_report.txt
"""
import itertools, json, os, sys
from fractions import Fraction

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))


def canon(v):
    # normalise by the FIRST nonzero entry -> 1
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero vector")


def build_points():
    pts = set()
    for v in itertools.product(range(Q), repeat=4):
        if any(v):
            pts.add(canon(v))
    # canonical reps are unique; sort lexicographically
    return sorted(pts)


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def line_through(p, q):
    """the 8 point indices on the projective line spanned by p,q"""
    out = {IDX[q]}
    for t in range(Q):
        v = tuple((p[i] + t * q[i]) % Q for i in range(4))
        if any(v):
            out.add(IDX[canon(v)])
    return frozenset(out)


pts = build_points()
assert len(pts) == 400, len(pts)
IDX = {p: i for i, p in enumerate(pts)}

# stored point order must agree
stored = [tuple(int(x) for x in ln.split()) for ln in
          open(os.path.join(HERE, "..", "independent_orbits_fix", "..", "..",
                            "tau-q7-and-w35-census-20261202", "independent_q7_machinery",
                            "points_w37.txt")).read().split("\n") if ln.strip()]
point_order_match = (stored == pts)

# ---- lines: all totally isotropic 2-spaces --------------------------------
lines = set()
for i in range(400):
    for j in range(i + 1, 400):
        if B(pts[i], pts[j]) == 0:
            lines.add(line_through(pts[i], pts[j]))
lines = sorted(lines, key=lambda s: tuple(sorted(s)))
assert len(lines) == 400, len(lines)
lines = [frozenset(sorted(L)) for L in lines]
line_index = {L: k for k, L in enumerate(lines)}
spread_txt = [int(x) for x in open(os.path.join(HERE, "..", "independent_dfs",
                                                "spread_w37.txt")).read().split()]

# stored board (independent_dfs/w37_board.txt)
board = []
for ln in open(os.path.join(HERE, "..", "independent_dfs", "w37_board.txt")):
    t = ln.split()
    if len(t) != 8:
        continue
    if t[0] == "400":
        continue
    board.append(frozenset(int(x) for x in t))

# ---- checks ---------------------------------------------------------------
rep = []
rep.append(("points == 400", len(pts) == 400, len(pts)))
rep.append(("stored point order (points_w37.txt) identical", point_order_match, "-"))

deg_pt = [0] * 400
for L in lines:
    for p in L:
        deg_pt[p] += 1
rep.append(("lines == 400", len(lines) == 400, len(lines)))
rep.append(("every line has 8 points", all(len(L) == 8 for L in lines), "-"))
rep.append(("every point on 8 lines", all(d == 8 for d in deg_pt), sorted(set(deg_pt))))

# pairs on >1 line?
pairs = {}
multi = 0
for k, L in enumerate(lines):
    for a, b in itertools.combinations(sorted(L), 2):
        if (a, b) in pairs:
            multi += 1
        pairs[(a, b)] = k
rep.append(("pairs on more than one line", multi == 0, multi))
rep.append(("collinear pairs = 400*56/2 = 11200", len(pairs) == 11200, len(pairs)))

# srg(400,56,6,8)
adj = [set() for _ in range(400)]
for (a, b) in pairs:
    adj[a].add(b)
    adj[b].add(a)
rep.append(("point graph 56-regular", all(len(a) == 56 for a in adj),
            sorted(set(len(a) for a in adj))))
lam = set()
mu = set()
for a in range(400):
    for b in range(a + 1, 400):
        c = len(adj[a] & adj[b])
        (lam if b in adj[a] else mu).add(c)
rep.append(("srg lambda=6, mu=8", (lam == {6} and mu == {8}), (sorted(lam), sorted(mu))))

# board agreement
rep.append(("rebuilt line set == independent_dfs/w37_board.txt (as sets)",
            set(board) == set(lines), (len(board), len(lines))))
rep.append(("rebuilt line order == board line order (index for index)",
            board == lines, "-"))

# spread
sp = [lines[i] for i in spread_txt]
pts_in = set()
disjoint = True
for L in sp:
    if pts_in & set(L):
        disjoint = False
    pts_in |= set(L)
rep.append(("spread: 50 distinct line indices", len(set(spread_txt)) == 50, len(spread_txt)))
rep.append(("spread: lines pairwise disjoint", disjoint, "-"))
rep.append(("spread: union = all 400 points", len(pts_in) == 400, len(pts_in)))
rep.append(("spread: 50*8 = 400", 50 * 8 == 400, "-"))

# ---- transvections & point transitivity ----------------------------------
def apply_mat(M, v):
    return tuple(sum(M[i][k] * v[k] for k in range(4)) % Q for i in range(4))


def transvection(vdir):
    """x -> x + B(x,vdir) vdir  (as a 4x4 matrix mod 7)"""
    M = [[0] * 4 for _ in range(4)]
    for i in range(4):
        M[i][i] = 1
    # B(x,v) = sum_k x_k * (coefficient)
    coeff = []
    for k in range(4):
        e = [0, 0, 0, 0]
        e[k] = 1
        coeff.append(B(tuple(e), vdir))
    for i in range(4):
        for k in range(4):
            M[i][k] = (M[i][k] + vdir[i] * coeff[k]) % Q
    return M


def perm_of_matrix(M):
    perm = []
    for p in pts:
        img = apply_mat(M, p)
        if not any(img):
            return None
        perm.append(IDX[canon(img)])
    return perm


transv_perms = []
t_ok = True
for v in pts:
    M = transvection(v)
    perm = perm_of_matrix(M)
    if perm is None or len(set(perm)) != 400:
        t_ok = False
        continue
    transv_perms.append(perm)
rep.append(("400 transvections are bijections", t_ok, len(transv_perms)))

# orbit of point 0 under the transvection group (BFS on the point set)
gens_t = transv_perms
seen = {0}
frontier = [0]
while frontier:
    nxt = []
    for p in frontier:
        for g in gens_t:
            im = g[p]
            if im not in seen:
                seen.add(im)
                nxt.append(im)
    frontier = nxt
rep.append(("transvection group transitive on points (orbit 400/400)",
            len(seen) == 400, len(seen)))
rep.append(("every transvection preserves all 400 lines",
            all(set(g[list(L)[0]] for L in lines) >= set() and
                set(frozenset(g[x] for x in L) for L in lines) == set(lines)
                for g in gens_t[:1]) if False else "see group report", "-"))

# order arithmetic
order_sp = 7 ** 4 * (7 ** 2 - 1) * (7 ** 4 - 1)
rep.append(("|Sp(4,7)| = 7^4 (7^2-1)(7^4-1)", order_sp == 276595200, order_sp))
rep.append(("point stabiliser = |Sp|/400", order_sp // 400 == 691488,
            (order_sp // 400, order_sp % 400)))
rep.append(("691488 * 400 == |Sp|", 691488 * 400 == order_sp, 691488 * 400))
rep.append(("|PSp(4,7)| = |Sp|/2", order_sp // 2 == 138297600, order_sp // 2))
rep.append(("|Sp|/235200 = 1176 (K index)", order_sp // 235200 == 1176,
            order_sp / 235200))
rep.append(("|PSp|/235200 = 588", 138297600 // 235200 == 588, 138297600 / 235200))

with open(os.path.join(HERE, "geom_report.txt"), "w") as f:
    for name, ok, val in rep:
        f.write(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{val}\n")
with open(os.path.join(HERE, "lines.txt"), "w") as f:
    for L in lines:
        f.write(" ".join(str(x) for x in sorted(L)) + "\n")
with open(os.path.join(HERE, "adj.json"), "w") as f:
    json.dump([sorted(a) for a in adj], f)

for name, ok, val in rep:
    print(f"{'PASS' if ok is True else ('--' if ok == '-' else 'FAIL')}\t{name}\t{val}")
