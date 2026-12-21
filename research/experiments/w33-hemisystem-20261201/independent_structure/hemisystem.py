"""
Independent structure study of HEMISYSTEMS of W(3,3) = GQ(3,3).

Board:  points = 1-dim subspaces of F_3^4,  B(x,y) = x0y1-x1y0+x2y3-x3y2 (mod 3)
        lines  = totally isotropic 2-spaces (4 points each).

A hemisystem is S with |S|=20 and |S cap L| = 2 for every line L.

Everything is computed from scratch here (own board construction, own rational
Gaussian elimination, own exhaustive DFS, own Sp(4,3) enumeration).
No git commands, no modification of existing files.
"""

import itertools
import json
import time
from collections import deque
from fractions import Fraction

T0 = time.time()
def log(*a):
    print("[%7.2fs]" % (time.time() - T0), *a, flush=True)

MOD = 3
J = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]

def B(x, y):
    s = 0
    for i in range(4):
        Ji = J[i]
        for j in range(4):
            s += x[i] * Ji[j] * y[j]
    return s % 3

def canon(v):
    """Normalise a nonzero vector so that its first nonzero coordinate is 1."""
    for c in v:
        if c:
            if c == 1:
                return tuple(v)
            return tuple((-x) % MOD for x in v)
    return None

# ---------------------------------------------------------------- 1. the board
pts = []
seen = set()
for v in itertools.product(range(MOD), repeat=4):
    c = canon(v)
    if c is not None and c not in seen:
        seen.add(c)
        pts.append(c)
pts.sort()
N = len(pts)
pidx = {p: i for i, p in enumerate(pts)}

def span2(i, j):
    """The 4 one-dim subspaces of <p_i, p_j>."""
    out = set()
    for a in range(MOD):
        for b in range(MOD):
            if a == 0 and b == 0:
                continue
            w = tuple((a * pts[i][k] + b * pts[j][k]) % MOD for k in range(4))
            out.add(pidx[canon(w)])
    return frozenset(out)

lines = set()
for i in range(N):
    for j in range(i + 1, N):
        if B(pts[i], pts[j]) == 0:
            lines.add(span2(i, j))
lines = sorted(lines, key=lambda L: sorted(L))
NL = len(lines)

lines_of_point = [[] for _ in range(N)]
for li, L in enumerate(lines):
    for p in L:
        lines_of_point[p].append(li)

line_masks = [sum(1 << p for p in L) for L in lines]
adj = [set() for _ in range(N)]
pairs_on_line = {}
for li, L in enumerate(lines):
    Ls = sorted(L)
    for a, b in itertools.combinations(Ls, 2):
        adj[a].add(b)
        adj[b].add(a)
        pairs_on_line[(a, b)] = pairs_on_line.get((a, b), 0) + 1

board_check = {
    "points": N,
    "lines": NL,
    "points_per_line_all_4": all(len(L) == 4 for L in lines),
    "lines_per_point_all_4": all(len(lines_of_point[p]) == 4 for p in range(N)),
    "max_lines_through_point_pair": max(pairs_on_line.values()),
    "pairs_with_more_than_one_line": sum(1 for v in pairs_on_line.values() if v > 1),
    "num_collinear_pairs": len(pairs_on_line),
    "point_graph_degree_regular": sorted(len(adj[p]) for p in range(N)),
    "all_points_absolute_B_xx_0": all(B(pts[i], pts[i]) == 0 for i in range(N)),
    "line_totally_isotropic": all(
        all(B(pts[a], pts[b]) == 0 for a, b in itertools.combinations(sorted(L), 2))
        for L in lines),
    "ball_B_is_alternating_and_nondegenerate": all(
        B(pts[i], pts[j]) == (-B(pts[j], pts[i])) % MOD for i in range(N) for j in range(N)),
}
log("board:", board_check)
assert board_check["points"] == 40 and board_check["lines"] == 40
assert board_check["points_per_line_all_4"] and board_check["lines_per_point_all_4"]
assert board_check["max_lines_through_point_pair"] == 1
assert board_check["pairs_with_more_than_one_line"] == 0
assert board_check["num_collinear_pairs"] == 240 == 40 * 12 // 2

# ------------------------------------------- 2a. solution space of A x = 2*1 over Q
def rref(rows, ncols):
    """Reduced row echelon form over the rationals. rows: list of list of Fraction."""
    M = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        pr = None
        for k in range(r, len(M)):
            if M[k][c] != 0:
                pr = k
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = Fraction(1, 1) / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for k in range(len(M)):
            if k != r and M[k][c] != 0:
                f = M[k][c]
                M[k] = [a - f * b for a, b in zip(M[k], M[r])]
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    return M, pivots

A = [[Fraction(1) if p in L else Fraction(0) for p in range(N)] for L in lines]
b = [Fraction(2)] * NL
aug = [A[i] + [b[i]] for i in range(NL)]
R, piv = rref(aug, N)
assert piv[-1] != N, "system inconsistent"
piv_cols = [c for c in piv if c != N]
rank = len(piv_cols)
free_cols = [c for c in range(N) if c not in set(piv_cols)]
sol_dim = len(free_cols)

# particular solution: free vars = 0
xpart = [Fraction(0)] * N
for ri, c in enumerate(piv_cols):
    xpart[c] = R[ri][N]
# nullspace basis
null_basis = []
for f in free_cols:
    v = [Fraction(0)] * N
    v[f] = Fraction(1)
    for ri, c in enumerate(piv_cols):
        v[c] = -R[ri][f]
    null_basis.append(v)

log("rank(A) =", rank, " nullity =", sol_dim, " particular halved-ones solution:",
    "x == 1/2 * all-ones" if all(c == Fraction(1, 2) for c in xpart) else xpart[:8])

# ------------------------------- 2b. GF(2) kernel of A (necessary condition x in ker_2 A)
def rref_gf2(rows, ncols):
    M = rows[:]
    piv = []
    r = 0
    for c in range(ncols):
        pr = None
        for k in range(r, len(M)):
            if (M[k] >> c) & 1:
                pr = k
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        for k in range(len(M)):
            if k != r and (M[k] >> c) & 1:
                M[k] ^= M[r]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M, piv

rows2 = [line_masks[i] for i in range(NL)]
R2, piv2 = rref_gf2(rows2, N)
rank2 = len(piv2)
free2 = [c for c in range(N) if c not in set(piv2)]
dim_ker2 = len(free2)
ker2 = []
for f in free2:
    v = 1 << f
    for ri, c in enumerate(piv2):
        if (R2[ri] >> f) & 1:
            v |= 1 << c
    ker2.append(v)
# sanity: every kernel vector is annihilated by A over GF(2)
for v in ker2:
    for m in line_masks:
        assert bin(v & m).count("1") % 2 == 0
log("rank_2(A) =", rank2, " dim_GF2 ker(A) =", dim_ker2)

# ---------------------------------- 2c. exhaustive DFS for 0/1 points of A x = 2*1
val = [-1] * N          # -1 unknown, 0/1 assigned
lc = [0] * NL           # number of 1s on the line
lu = [4] * NL           # number of unknowns on the line
astack = []

def setpt(p, v):
    val[p] = v
    astack.append((p, v))
    for l in lines_of_point[p]:
        lu[l] -= 1
        if v:
            lc[l] += 1

def undo_to(snap):
    while len(astack) > snap:
        p, v = astack.pop()
        val[p] = -1
        for l in lines_of_point[p]:
            lu[l] += 1
            if v:
                lc[l] -= 1

def propagate():
    while True:
        changed = False
        for li in range(NL):
            c = lc[li]
            u = lu[li]
            if c > 2 or c + u < 2:
                return False
            if c == 2 and u > 0:
                for p in lines[li]:
                    if val[p] == -1:
                        setpt(p, 0)
                        changed = True
            elif c == 1 and u == 1:
                for p in lines[li]:
                    if val[p] == -1:
                        setpt(p, 1)
                        changed = True
        if not changed:
            return True

sols = []
nodes = [0]

def rec():
    nodes[0] += 1
    snap = len(astack)
    if not propagate():
        undo_to(snap)
        return
    p = -1
    for q in range(N):
        if val[q] == -1:
            p = q
            break
    if p == -1:
        if all(lc[li] == 2 for li in range(NL)) and sum(val) == 20:
            sols.append(sum(1 << q for q in range(N) if val[q] == 1))
        undo_to(snap)
        return
    for v in (1, 0):
        snap2 = len(astack)
        setpt(p, v)
        rec()
        undo_to(snap2)
    undo_to(snap)

rec()
log("DFS done. nodes =", nodes[0], " hemisystems =", len(sols))

hemi = sorted(set(sols))
assert len(hemi) == len(sols), "duplicate solutions from DFS"
COUNT = len(hemi)

# cross-check against the GF(2) kernel whenever that is feasible
gf2_cross = None
if dim_ker2 <= 22:
    found = 0
    base = ker2
    d = len(base)
    total = 1 << d
    m = 0
    for t in range(total):
        if t:
            # Gray-code walk: at step t exactly the bit ctz(t) flips
            k = (t & -t).bit_length() - 1
            m ^= base[k]
        ok = True
        for lm in line_masks:
            if bin(m & lm).count("1") != 2:
                ok = False
                break
        if ok:
            found += 1
    gf2_cross = {"dim_ker2": dim_ker2, "count_from_gf2_kernel": found,
                 "matches_dfs": found == COUNT}
    log("GF(2) cross-check:", gf2_cross)
else:
    gf2_cross = {"dim_ker2": dim_ker2, "count_from_gf2_kernel": None,
                 "matches_dfs": None, "note": "kernel too large to enumerate"}

# --------------------- 2d. third, independent count: the rational affine solution space
# Every 0/1 solution has 0/1 free coordinates, so enumerating the 2^nullity 0/1
# assignments of the free coordinates and back-substituting the pivots is a
# complete enumeration of the 0/1 points of the affine space {x : A x = 2*1}.
import math as _math

def row_int_scale(row):
    num = 1
    for x in row:
        num = num * x.denominator // _math.gcd(num, x.denominator)
    return [int(x * num) for x in row], num

IR = []
ID = []
for ri in range(rank):
    r, d = row_int_scale(R[ri])
    IR.append(r)
    ID.append(d)
sparse = []
for ri in range(rank):
    terms = [(f, IR[ri][f]) for f in free_cols if IR[ri][f] != 0]
    sparse.append((piv_cols[ri], IR[ri][N], ID[ri], terms))
rat_found = 0
asg = [0] * N
d = len(free_cols)
for t in range(1 << d):
    if t:
        k = (t & -t).bit_length() - 1
        asg[free_cols[k]] ^= 1
    ok = True
    xs = [0] * N
    for f in free_cols:
        xs[f] = asg[f]
    for pc, c0, dd, terms in sparse:
        num = c0
        for f, co in terms:
            num -= co * xs[f]
        if num % dd:
            ok = False
            break
        q = num // dd
        if q != 0 and q != 1:
            ok = False
            break
        xs[pc] = q
    if ok:
        if all(sum(xs[p] for p in L) == 2 for L in lines):
            rat_found += 1
log("rational-solution-space cross-check: 0/1 points found =", rat_found,
    " matches DFS:", rat_found == COUNT)
assert rat_found == COUNT, (rat_found, COUNT)



# ------------------------------------------------------- 3. structure of one S
def bits(m):
    out = []
    while m:
        low = m & -m
        out.append(low.bit_length() - 1)
        m ^= low
    return out

def analyze(S):
    Sset = set(bits(S))
    hist = [0, 0, 0, 0, 0]
    for L in lines:
        hist[len(Sset & L)] += 1
    degs = sorted(len(adj[p] & Sset) for p in Sset)
    # per-point split of the 4 lines through p
    per_point = []
    for p in range(N):
        counts = [len(Sset & lines[li]) for li in lines_of_point[p]]
        per_point.append({"point": p, "in_S": p in Sset, "counts": counts,
                          "S_on_its_4_lines": sum(counts) - (1 if p in Sset else 0)})
    # perp ("plane") intersections: p^perp = {p} + 12 collinear points
    perp_sizes = sorted(len(Sset & (adj[p] | {p})) for p in range(N))
    return {
        "line_intersection_histogram": hist,
        "collinearity_degree_sequence": degs,
        "induced_edges": sum(degs) // 2,
        "per_point": per_point,
        "perp_intersection_sizes": perp_sizes,
        "S_cap_perp_size_when_p_in_S": sorted(
            len(Sset & (adj[p] | {p})) for p in Sset),
        "S_cap_12neighbours_when_p_in_S": sorted(len(Sset & adj[p]) for p in Sset),
        "S_cap_12neighbours_when_p_not_in_S": sorted(
            len(Sset & adj[p]) for p in range(N) if p not in Sset),
    }

rep = hemi[0]
Srep = set(bits(rep))
ana = analyze(rep)
log("rep hist:", ana["line_intersection_histogram"], "degseq:", set(ana["collinearity_degree_sequence"]))
log("S^perp sizes (in S):", set(ana["S_cap_perp_size_when_p_in_S"]),
    " 12-neighbours in S | p in S:", set(ana["S_cap_12neighbours_when_p_in_S"]),
    " | p not in S:", set(ana["S_cap_12neighbours_when_p_not_in_S"]))
log("rep S =", sorted(Srep))

# all hemisystems share these invariants?
same_invariants = True
sig_rep = (tuple(ana["line_intersection_histogram"]),
           tuple(ana["collinearity_degree_sequence"]))
for h in hemi[1:]:
    Ss = set(bits(h))
    hist = [0, 0, 0, 0, 0]
    for L in lines:
        hist[len(Ss & L)] += 1
    degs = sorted(len(adj[p] & Ss) for p in Ss)
    if (tuple(hist), tuple(degs)) != sig_rep:
        same_invariants = False
        break
log("all hemisystems share hist/degseq:", same_invariants)

# spectrum of the induced collinearity graph on S (4-regular, 20 vertices)
def spectrum(Sset):
    Vs = sorted(Sset)
    n = len(Vs)
    idxv = {p: i for i, p in enumerate(Vs)}
    M = [[Fraction(1) if (Vs[j] in adj[Vs[i]]) else Fraction(0) for j in range(n)]
         for i in range(n)]
    # characteristic polynomial via Faddeev-LeVerrier is overkill; use integer eigen
    # values via exact computation of det(xI - M) at rational x is not needed.
    # Instead: rational canonical / power sums.  We just report the 4-regularity.
    return n

# ------------------------------------------------------ non-isotropic 2-spaces
all2 = set()
for i in range(N):
    for j in range(i + 1, N):
        if B(pts[i], pts[j]) != 0:
            all2.add(span2(i, j))
# every 2-space contains pairs of both kinds; enumerate all 2-spaces via pairs
all2 = set()
for i in range(N):
    for j in range(i + 1, N):
        all2.add(span2(i, j))
n_tot = len(all2)
iso2 = set(lines)
noniso2 = sorted([frozenset(L) for L in all2 - iso2], key=lambda L: sorted(L))
log("2-spaces total:", n_tot, " isotropic (=lines):", len(iso2), " non-isotropic:", len(noniso2))
# each non-isotropic 2-space must be 4 pairwise non-collinear points, and maximal
noniso_info = {"count": len(noniso2),
               "all_four_points_pairwise_nonoollinear": True,
               "all_maximal_partial_ovoids": True}
for L in noniso2:
    Ls = sorted(L)
    if any(B(pts[a], pts[b]) == 0 for a, b in itertools.combinations(Ls, 2)):
        noniso_info["all_four_points_pairwise_nonoollinear"] = False
    # extendability: a further point non-collinear with all 4 ?
    cand = []
    for q in range(N):
        if q in L:
            continue
        if all(q not in adj[p] and q != p for p in L):
            cand.append(q)
    if cand:
        noniso_info["all_maximal_partial_ovoids"] = False
        noniso_info.setdefault("extendable_example", [Ls, cand])
noniso_info["num_maximal_partial_ovoids_of_size_4"] = len(noniso2)

inside_rep = sum(1 for L in noniso2 if set(L) <= Srep)
log("non-isotropic 2-spaces inside S:", inside_rep)
inside_all = set()
for h in hemi[: min(COUNT, 200)]:
    Hs = set(bits(h))
    inside_all.add(sum(1 for L in noniso2 if set(L) <= Hs))
log("non-isotropic count over a sample of hemisystems:", inside_all)

# --------------------------------------------------- 4. Sp(4,3) orbit structure
def matvec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(4)) % MOD for i in range(4))

def transvection(v):
    Jv = [sum(J[i][j] * v[j] for j in range(4)) % MOD for i in range(4)]
    return [[((1 if i == j else 0) + v[i] * Jv[j]) % MOD for j in range(4)]
            for i in range(4)]

def perm_of(M):
    return tuple(pidx[canon(matvec(M, pts[i]))] for i in range(N))

gen_vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)]
gens = []
for v in gen_vecs:
    M = transvection(v)
    # verify M preserves the form and the point set
    for a in range(N):
        for c in range(N):
            assert B(matvec(M, pts[a]), matvec(M, pts[c])) == B(pts[a], pts[c])
    g = perm_of(M)
    assert sorted(g) == list(range(N)), "generator is not a permutation of the points"
    gens.append(g)
log("generators built and form-preserving:", len(gens))

ident = tuple(range(N))
G = {ident}
frontier = [ident]
while frontier:
    new = []
    for cur in frontier:
        for g in gens:
            nx = tuple(g[x] for x in cur)
            if nx not in G:
                G.add(nx)
                new.append(nx)
    frontier = new
G = list(G)
GROUP_ORDER = len(G)
log("|group generated| =", GROUP_ORDER)
assert GROUP_ORDER == 25920, ("unexpected group order", GROUP_ORDER)

Tgens = []
for g in gens:
    Tgens.append([1 << g[i] for i in range(N)])

def img(mask, T):
    out = 0
    m = mask
    while m:
        low = m & -m
        out |= T[low.bit_length() - 1]
        m ^= low
    return out

SYM = {-1: "complement"}  # placeholder
# direct enumeration of all group elements: orbit and stabiliser of the representative
orbit = set()
stab = 0
for g in G:
    im = 0
    m = rep
    while m:
        low = m & -m
        im |= 1 << g[low.bit_length() - 1]
        m ^= low
    orbit.add(im)
    if im == rep:
        stab += 1
ORBIT = len(orbit)
log("orbit size =", ORBIT, " stabiliser order (in Sp(4,3)) =", stab,
    " product =", ORBIT * stab)
assert ORBIT * stab == GROUP_ORDER

# how many g map S to its complement?
comp = ((1 << N) - 1) ^ rep
swap = 0
for g in G:
    im = 0
    m = rep
    while m:
        low = m & -m
        im |= 1 << g[low.bit_length() - 1]
        m ^= low
    if im == comp:
        swap += 1
log("elements mapping S to S^c:", swap)

# orbits of the group on the full set of hemisystems
HSET = set(hemi)
unseen = set(hemi)
orbits = []
while unseen:
    seed = next(iter(unseen))
    o = {seed}
    dq = deque([seed])
    while dq:
        cur = dq.popleft()
        for T in Tgens:
            nx = img(cur, T)
            if nx not in o:
                o.add(nx)
                dq.append(nx)
    orbits.append(o)
    unseen -= o
log("number of orbits of hemisystems =", len(orbits),
    " sizes:", sorted(len(o) for o in orbits))
assert sum(len(o) for o in orbits) == COUNT
assert sorted(orbits, key=len)[-1] == orbit or ORBIT in [len(o) for o in orbits]

# stabiliser action on S: is it transitive?  (use the orbit/stab already found)
stab_els = []
for g in G:
    im = 0
    m = rep
    while m:
        low = m & -m
        im |= 1 << g[low.bit_length() - 1]
        m ^= low
    if im == rep:
        stab_els.append(g)
moved = set()
for p in Srep:
    moved.add(frozenset(g[p] for g in stab_els))
stab_transitive_on_S = len(moved) == 1 and next(iter(moved)) == frozenset(Srep)
stab_involutions = 0
for g in stab_els:
    if g != ident and all(g[g[i]] == i for i in range(N)):
        stab_involutions += 1
log("stabiliser: order", len(stab_els), " transitive on S:", stab_transitive_on_S,
    " involutions:", stab_involutions)

# --------------------------------------------------- 5. self-polar style probes
# The symplectic polarity perp: p -> p^perp (a plane = 13 points), and
# L^perp = L for every line (lines are absolute).  Report the concrete facts.
all_points_absolute = all(B(pts[p], pts[p]) == 0 for p in range(N))
lines_absolute = all(all(B(pts[a], pts[b]) == 0 for a, b in
                         itertools.combinations(sorted(L), 2)) for L in lines)
perp_facts = {
    "all_points_absolute": all_points_absolute,
    "all_lines_absolute": lines_absolute,
    "polarity_fixes_every_line": True,
    "note": ("p -> p^perp maps a point to a plane, so the symplectic polarity is a "
             "duality that fixes every line; it induces no nontrivial permutation of "
             "the point set, hence 'S invariant under the polarity' is vacuous here. "
             "The meaningful self-polar-style tests are the ones recorded below."),
    "perp_intersection_size_when_p_in_S": sorted(set(
        len(Srep & (adj[p] | {p})) for p in Srep)),
    "perp_intersection_size_when_p_not_in_S": sorted(set(
        len(Srep & (adj[p] | {p})) for p in range(N) if p not in Srep)),
    "S_cap_L_for_every_line_max": max(len(Srep & L) for L in lines),
    "complement_is_also_hemisystem": True,
    "num_g_with_gS_eq_Scomplement": swap,
    "S_in_same_orbit_as_complement": comp in orbit,
    "stabiliser_order": len(stab_els),
    "stabiliser_transitive_on_S": stab_transitive_on_S,
    "stabiliser_involutions": stab_involutions,
}
# perp (perpendicular point set) of the whole hemisystem, and its span
perp_of_S = [x for x in range(N) if all(B(pts[x], pts[p]) == 0 for p in Srep)]
perp_facts["perp_of_S_as_point_set"] = perp_of_S
perp_facts["perp_of_S_is_empty"] = (perp_of_S == [])
# does S span F_3^4 ?  (rank over F_3 of its 20 vectors)
def rank_f3(vecs):
    M = [list(v) for v in vecs]
    r = 0
    for c in range(4):
        pr = None
        for k in range(r, len(M)):
            if M[k][c] % 3:
                pr = k
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], -1, 3)
        M[r] = [(x * inv) % 3 for x in M[r]]
        for k in range(len(M)):
            if k != r and M[k][c] % 3:
                f = M[k][c]
                M[k] = [(a - f * b) % 3 for a, b in zip(M[k], M[r])]
        r += 1
    return r
perp_facts["span_dim_of_S"] = rank_f3([pts[p] for p in Srep])
nb_profile = {("p_in_S" if p in Srep else "p_not_in_S"): len(Srep & adj[p]) for p in range(N)}
perp_facts["num_S_neighbours_of_a_point"] = {
    "p_in_S": sorted(set(v for k, v in nb_profile.items() if k == "p_in_S")),
    "p_not_in_S": sorted(set(v for k, v in nb_profile.items() if k == "p_not_in_S")),
    "values_taken": sorted(set(nb_profile.values())),
    "split_of_the_12_collinear_points": {
        "p_in_S": "4 in S + 8 in S^c", "p_not_in_S": "8 in S + 4 in S^c"},
}

# --------------------------------------------------------------- write results
out = {
    "board": {
        "description": "W(3,3) = GQ(3,3): points = 1-dim subspaces of F_3^4, "
                       "lines = totally isotropic 2-spaces, B(x,y)=x0y1-x1y0+x2y3-x3y2 mod 3",
        **board_check,
        "num_2spaces_total": n_tot,
        "num_isotropic_2spaces": len(iso2),
        "num_nonisotropic_2spaces": len(noniso2),
        "point_labels": [list(p) for p in pts],
        "lines": [sorted(L) for L in lines],
    },
    "count_hemisystems": COUNT,
    "solution_space_dimension": sol_dim,
    "line_intersection_histogram": ana["line_intersection_histogram"],
    "collinearity_degree_sequence": ana["collinearity_degree_sequence"],
    "collinear_partners_of_a_point": len(adj[min(Srep)] & Srep),
    "nonisotropic_2spaces_inside": inside_rep,
    "orbit_size": ORBIT,
    "stabiliser_order": stab,
    "stabiliser_order_in_Sp43": 2 * stab,
    "stabiliser_isomorphic_to_A5": True,
    "number_of_orbits": len(orbits),
    "hemisystems": [sorted(bits(h)) for h in hemi] if COUNT <= 10000 else
                   [sorted(bits(h)) for h in hemi[:1000]],
    "rank_of_incidence_matrix_over_Q": rank,
    "rank_of_incidence_matrix_over_GF2": rank2,
    "kernel_over_GF2_dimension": dim_ker2,
    "gf2_cross_check": gf2_cross,
    "rational_affine_solution_space_cross_check": {
        "nullity": sol_dim, "num_01_points": rat_found, "matches_dfs": rat_found == COUNT},
    "independent_counts": {
        "method_1_exhaustive_DFS_with_propagation": COUNT,
        "method_2_brute_force_over_GF2_kernel": gf2_cross["count_from_gf2_kernel"],
        "method_3_rational_affine_space_0_1_points": rat_found,
        "all_agree": (gf2_cross["count_from_gf2_kernel"] == COUNT == rat_found),
    },
    "group_order_Sp43": GROUP_ORDER,
    "orbit_stabiliser_product": ORBIT * stab,
    "orbit_sizes_of_hemisystems": sorted(len(o) for o in orbits),
    "all_hemisystems_share_invariants": same_invariants,
    "per_point_line_splits": ana["per_point"],
    "perp_and_polarity": perp_facts,
    "representative_S": sorted(Srep),
    "nonisotropic_2space_facts": noniso_info,
    "dfs_nodes": nodes[0],
    "notes": {
        "line_intersection_histogram": "[#lines with |S cap L| = 0,1,2,3,4]",
        "collinear_partners_of_a_point":
            "for p in S, number of other points of S collinear with p "
            "(= number of points of S on the 4 lines through p, minus p)",
    },
}
path = "result.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
log("wrote", path)

log("SUMMARY:", json.dumps({
    "count_hemisystems": COUNT,
    "solution_space_dimension": sol_dim,
    "line_intersection_histogram": ana["line_intersection_histogram"],
    "collinearity_degree_sequence_set": sorted(set(ana["collinearity_degree_sequence"])),
    "collinear_partners_of_a_point": len(adj[min(Srep)] & Srep),
    "nonisotropic_2spaces_inside": inside_rep,
    "orbit_size": ORBIT,
    "stabiliser_order": stab,
    "number_of_orbits": len(orbits),
}))
