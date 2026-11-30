"""Stage E: group action of Sp(4,5) on W(3,5), setwise stabilisers.

Generators (row convention: M[i] = image of the basis vector e_i, so a vector
x acts as x' = x M, i.e. x'_j = sum_i x_i M[i][j]):

  T1 x0-x1, T2 x1+x0, T3 x2-x3, T4 x3+x2   (symplectic transvections)
  D1 diag(2,3,1,1), D2 diag(1,1,2,3)        (torus)
  S  (x0,x1,x2,x3)->(x2,x3,x0,x1)           (Witt/index swap)
  W  (x0,x1,x2,x3)->(x1,-x0,x2,x3)          (block rotation, in Sp(2,5))

Every matrix is checked against M J M^T = J, J = [[0,1,0,0],[-1,0,0,0],
[0,0,0,1],[0,0,-1,0]] (so that B(x,y) = x^T J y).

Usage: python stage_e.py
"""
import json
import random
import time

from struct_core import BOP, LINES, NLINES, NPTS, REPS, line_counts, load_ovoid, write_json

M = 5
J = [[0, 1, 0, 0], [4, 0, 0, 0], [0, 0, 0, 1], [0, 0, 4, 0]]
ORDER_SP45 = 5 ** 4 * (5 ** 2 - 1) * (5 ** 4 - 1)   # 9,360,000


def eye():
    return [[1 if i == j else 0 for j in range(4)] for i in range(4)]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % M for j in range(4)]
            for i in range(4)]


def mvec(A, v):
    return [sum(A[i][k] * v[k] for k in range(4)) % M for i in range(4)]


def imvec(A, v):
    """image of the point vector v under the row action x -> x M (M[i] = image of e_i)"""
    return [sum(A[k][j] * v[k] for k in range(4)) % M for j in range(4)]


def mT(A):
    return [[A[j][i] for j in range(4)] for i in range(4)]


def minv(A):
    """inverse mod 5 by Gauss-Jordan"""
    n = 4
    aug = [[A[i][j] % M for j in range(n)] + [1 if i == j else 0 for j in range(n)]
           for i in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if aug[r][c] % M:
                piv = r
                break
        assert piv is not None
        aug[c], aug[piv] = aug[piv], aug[c]
        inv = pow(aug[c][c], -1, M)
        aug[c] = [(x * inv) % M for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c]:
                f = aug[r][c]
                aug[r] = [(aug[r][k] - f * aug[c][k]) % M for k in range(2 * n)]
    return [row[n:] for row in aug]


def flat(A):
    return tuple(A[i][j] for i in range(4) for j in range(4))


def unflat(t):
    return [[t[4 * i + j] for j in range(4)] for i in range(4)]


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % M


def transvection(u):
    """matrix (rows = images of the basis vectors) of x -> x + B(x,u) u"""
    A = []
    for i in range(4):
        e = [1 if k == i else 0 for k in range(4)]
        f = bform(e, u)
        A.append([(e[j] + f * u[j]) % M for j in range(4)])
    return A


def gens():
    e0, e1, e2, e3 = [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]
    mix1 = [1, 0, 1, 0]
    mix2 = [0, 1, 0, 1]
    D1 = eye(); D1[0][0] = 2; D1[1][1] = 3
    D2 = eye(); D2[2][2] = 2; D2[3][3] = 3
    S = [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]
    W = eye(); W[0] = [0, 4, 0, 0]; W[1] = [1, 0, 0, 0]
    names = ["tau_e0", "tau_e1", "tau_e2", "tau_e3", "tau_e0+e2", "tau_e1+e3",
             "D1", "D2", "S", "W"]
    mats = [transvection(e0), transvection(e1), transvection(e2), transvection(e3),
            transvection(mix1), transvection(mix2), D1, D2, S, W]
    return list(zip(names, mats))


def is_symplectic(A):
    return mm(mm(A, J), mT(A)) == [[x % M for x in row] for row in J]


def kcanon(v):
    for i in range(4):
        if v[i] % M:
            inv = pow(v[i] % M, -1, M)
            return tuple((x * inv) % M for x in v)
    raise ValueError("zero vector")


IDX = {r: i for i, r in enumerate(REPS)}


def perm_of(A):
    out = []
    for p in range(NPTS):
        w = imvec(A, list(REPS[p]))
        out.append(IDX[kcanon(w)])
    return out


def orbit_of_points(perms, start):
    seen = {start}
    frontier = [start]
    while frontier:
        new = []
        for x in frontier:
            for pm in perms:
                y = pm[x]
                if y not in seen:
                    seen.add(y)
                    new.append(y)
        frontier = new
    return seen


def mat_action_on_set(A, S):
    """images of the points of S under A, as a frozenset (no injectivity check)"""
    return frozenset(IDX[kcanon(imvec(A, list(REPS[p])))] for p in S)


def stabilizes(A, S):
    img = mat_action_on_set(A, S)
    return len(img) == len(S) and img == S


def word_matrices(gmats, depth=3):
    """all products of generators and their inverses, length 1..depth"""
    elems = {flat(A): A for A in gmats}
    for A in gmats:
        elems[flat(minv(A))] = minv(A)
    base = list(elems.values())
    frontier = list(base)
    allmats = dict(elems)
    for _ in range(depth - 1):
        new = []
        for A in frontier:
            for B in base:
                P = mm(A, B)
                k = flat(P)
                if k not in allmats:
                    allmats[k] = P
                    new.append(P)
        frontier = new
    return list(allmats.values())


def subgroup_order(gmats_list, cap=200000):
    """order of the group generated by the given matrices (BFS over matrices)"""
    if not gmats_list:
        return 1, False
    ident = flat(eye())
    seen = {ident}
    frontier = [eye()]
    while frontier:
        new = []
        for A in frontier:
            for B in gmats_list:
                P = mm(A, B)
                k = flat(P)
                if k not in seen:
                    seen.add(k)
                    if len(seen) > cap:
                        return len(seen), False
                    new.append(P)
        frontier = new
    return len(seen), True


def orbit_of_set(perms_list, S, cap=20000, time_cap=30.0):
    """orbit of the point set S under the group generated by the given perms"""
    t0 = time.time()
    s0 = frozenset(S)
    seen = {s0}
    frontier = [s0]
    while frontier:
        if len(seen) > cap or time.time() - t0 > time_cap:
            return len(seen), False, seen
        new = []
        for T in frontier:
            for pm in perms_list:
                img = frozenset(pm[p] for p in T)
                if img not in seen:
                    seen.add(img)
                    new.append(img)
        frontier = new
    return len(seen), True, seen


def analyse(name, S, gmats, perms, others=()):
    S = frozenset(S)
    out = {"name": name, "size": len(S),
           "line_hist": {str(k): v for k, v in sorted(line_counts(S).items())}}
    t0 = time.time()
    words = word_matrices(gmats, depth=3)
    stab = [A for A in words if stabilizes(A, S)]
    out["n_words_tested"] = len(words)
    out["n_words_stabilising"] = len(stab)
    out["order_of_generated_stabiliser_lower_bound"], done = subgroup_order(stab)
    out["stabiliser_subgroup_complete"] = done
    out["word_test_seconds"] = round(time.time() - t0, 2)
    t0 = time.time()
    osize, complete, orbit_sets = orbit_of_set(perms, S, cap=20000, time_cap=25.0)
    out["orbit_lower_bound"] = osize
    out["orbit_complete"] = complete
    out["orbit_seconds"] = round(time.time() - t0, 2)
    if complete:
        out["stabiliser_order_exact_if_Sp45"] = ORDER_SP45 / osize
    else:
        out["stabiliser_order_upper_bound"] = round(ORDER_SP45 / osize, 3)
    out["members_of_orbit"] = [sorted(t) for t in others
                               if t in orbit_sets] if complete else None
    out["which_others_in_orbit"] = [i for i, t in enumerate(others) if t in orbit_sets]
    return out


def stage_e():
    gl = gens()
    gmats = [A for _, A in gl]
    out = {"generators": [n for n, _ in gl],
           "all_generators_symplectic": all(is_symplectic(A) for A in gmats),
           "order_Sp45_formula": ORDER_SP45}
    perms = [perm_of(A) for A in gmats]
    out["point_orbit_size"] = len(orbit_of_points(perms, 0))
    nbr = sorted({q for q in range(NPTS) if any(q in LINES[bi] for bi in BOP[0])} - {0})
    out["n_neighbours_of_point"] = len(nbr)
    q = nbr[0]
    # orbit of the ordered pair (0,q) projected on the second coordinate
    seen = {(0, q)}
    frontier = [(0, q)]
    while frontier:
        new = []
        for (a, b) in frontier:
            for pm in perms:
                st = (pm[a], pm[b])
                if st not in seen:
                    seen.add(st)
                    new.append(st)
        frontier = new
    out["ordered_pair_orbit_size"] = len(seen)
    # point-stabiliser orbits via the projection of the orbit of (0, x)
    orbsets = {}
    for x in range(NPTS):
        if x == 0:
            continue
        seen2 = {(0, x)}
        frontier = [(0, x)]
        while frontier:
            new = []
            for (a, b) in frontier:
                for pm in perms:
                    st = (pm[a], pm[b])
                    if st not in seen2:
                        seen2.add(st)
                        new.append(st)
            frontier = new
        sz = len({b for (a, b) in seen2 if a == 0})
        orbsets.setdefault(sz, []).append(x)
    out["point_stabiliser_orbit_sizes"] = sorted(orbsets)
    out["point_stabiliser_orbit_representatives"] = {
        str(k): v[:5] for k, v in sorted(orbsets.items())}

    O = frozenset(load_ovoid())
    sb = json.load(open("stage_b.json", encoding="utf-8"))
    ov3 = [frozenset(s) for s in sb["three_ovoids"]]
    sb2 = json.load(open("stage_second.json", encoding="utf-8"))
    news = [frozenset(s) for s in sb2["any_new"]]

    out["two_ovoid"] = analyse("stored_2ovoid", O, gmats, perms, others=new)
    if ov3:
        out["three_ovoid"] = analyse("3ovoid", ov3[0], gmats, perms)
    # pairwise set comparison and simple invariants for the 2-ovoids
    def inv(S):
        S = set(S)
        adj = {p: set() for p in S}
        for L in LINES:
            pr = sorted(S & L)
            if len(pr) == 2:
                adj[pr[0]].add(pr[1])
                adj[pr[1]].add(pr[0])
        tris = 0
        common = {}
        for a in S:
            na = adj[a]
            for b in S:
                if a < b:
                    c = len(na & adj[b])
                    common[c] = common.get(c, 0) + 1
            tris += sum(1 for _ in ()) # placeholder
        triangles = sum(len(adj[a] & adj[b]) for a in S for b in adj[a] if a < b) // 3
        return dict(degrees=sorted({len(adj[p]) for p in S}),
                    n_edges=sum(len(adj[p]) for p in S) // 2,
                    common_neighbour_hist={str(k): v for k, v in sorted(common.items())},
                    triangles=triangles)
    out["invariants_of_2ovoids"] = [dict(index=("stored" if i == 0 else f"new{i}"),
                                         **inv(S))
                                    for i, S in enumerate([O] + news)]
    out["set_comparison"] = [dict(index=i, size_inter=len(O & S),
                                  line_hist_of_inter={str(k): v for k, v in
                                                      sorted(line_counts(O & S).items())},
                                  equal_sets=(O == S))
                             for i, S in enumerate(news)]
    out["n_new_2ovoids_found"] = len(news)
    write_json("stage_e.json", out)
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("invariants_of_2ovoids",)}, indent=1))
    return out


if __name__ == "__main__":
    stage_e()

