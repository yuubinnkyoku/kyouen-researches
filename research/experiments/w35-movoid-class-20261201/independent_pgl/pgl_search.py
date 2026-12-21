"""PGL(4,5) equivalence of 2-ovoids of W(3,5).

Board: PG(3,5) points = 1-dim subspaces of F_5^4, canonical lexicographic labelling.
Lines (of the generalized quadrangle W(3,5)) = totally isotropic 2-spaces for
B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2.  2-ovoid = 52-set meeting every such line twice.

Equivalence searched: the FULL collineation group PGL(4,5) (order 29,016,000,000), not
only PSp(4,5).  A collineation of PG(3,5) need NOT preserve the isotropic lines, so the
only valid constraints on the images of a 4-point frame are LINEAR ones:
  * a1,a2,a3 span a plane P, a4 outside P;  b1,b2,b3 must span a plane, b4 outside it;
  * for every x in S n P with x = c1 a1 + c2 a2 + c3 a3, the image
    c1 b1 + c2 b2 + c3 b3 must lie in S'   (valid because g is linear);
  * the number of S-points on the PG line <a1,a2> must match that on <b1,b2>.
Frame chosen so that |S n P| is maximal (12), making the prune very strong.
Finally g is verified on all 52 points.
"""
import json, itertools, time, os
from collections import Counter

T0 = time.time()
q = 5
OUT = os.path.dirname(os.path.abspath(__file__))
PRIOR = os.path.join(OUT, "..", "..", "w35-2ovoid-class-20261201",
                     "independent_orbits", "result.json")


def norm(v):
    for c in v:
        if c % q:
            inv = pow(c, q - 2, q)
            return tuple((x * inv) % q for x in v)
    return None


# ================= 1. board =================
pts = sorted({norm(v) for v in itertools.product(range(q), repeat=4) if any(v)})
assert len(pts) == 156
index = {p: i for i, p in enumerate(pts)}
PV = [pts[i] for i in range(156)]


def Bm(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


MAT = [[Bm(x, y) for y in pts] for x in pts]


def spanmask(vectors):
    m = 0
    for co in itertools.product(range(q), repeat=len(vectors)):
        if not any(co):
            continue
        v = [0, 0, 0, 0]
        for c, vec in zip(co, vectors):
            if c:
                for t in range(4):
                    v[t] += c * vec[t]
        m |= 1 << index[norm(tuple(x % q for x in v))]
    return m


popcount = int.bit_count

# GQ lines (totally isotropic 2-spaces)
iso = set()
for i in range(156):
    for j in range(i + 1, 156):
        if MAT[i][j] == 0:
            iso.add(spanmask([PV[i], PV[j]]))
iso = sorted(iso)
line_of_pair = {}
for li, mk in enumerate(iso):
    members = [x for x in range(156) if mk >> x & 1]
    for a, b in itertools.combinations(members, 2):
        line_of_pair.setdefault((a, b), []).append(li)
# all PG lines as bitmasks
pgl_mask = {}
for a in range(156):
    for b in range(a + 1, 156):
        pgl_mask[(a, b)] = spanmask([PV[a], PV[b]])
planes = [sum(1 << j for j in range(156) if MAT[i][j] == 0) for i in range(156)]  # p^perp
planes_u = sorted(set(planes))
plane_S = {}                                            # per example later

board = {
    "points": 156, "lines": len(iso), "planes": len(planes_u),
    "pg_lines_total": len(pgl_mask),
    "field": "F_5", "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 (mod 5)",
    "labelling": "canonical lexicographic (first nonzero coord scaled to 1, reps sorted)",
    "all_gq_lines_size_6": all(popcount(m) == 6 for m in iso),
    "all_planes_size_31": all(popcount(m) == 31 for m in planes_u),
    "all_points_on_6_gq_lines": all(sum(1 for m in iso if m >> p & 1) == 6 for p in range(156)),
    "isotropic_pairs": sum(1 for i in range(156) for j in range(i + 1, 156) if MAT[i][j] == 0),
    "each_isotropic_pair_on_one_gq_line": all(len(v) == 1 for v in line_of_pair.values()),
    "alternating": all(MAT[i][i] == 0 for i in range(156)),
    "skew_symmetric": all(MAT[i][j] == -MAT[j][i] % q for i in range(156) for j in range(156)),
}
board["each_pg_pair_on_one_pg_line"] = all(
    popcount(pgl_mask[(a, b)]) == 6 for a, b in itertools.combinations(range(0, 156, 31), 2))
board["verified"] = (board["points"] == 156 and board["lines"] == 156 and board["planes"] == 156
                     and board["all_gq_lines_size_6"] and board["all_planes_size_31"]
                     and board["all_points_on_6_gq_lines"] and board["isotropic_pairs"] == 2340
                     and board["each_isotropic_pair_on_one_gq_line"] and board["alternating"]
                     and board["skew_symmetric"])

# ================= 2. examples =================
prior = json.load(open(PRIOR, encoding="utf-8"))
ex = prior["examples"]
names = [e["name"] for e in ex]
sets_ = {e["name"]: frozenset(e["points"]) for e in ex}
psp_orbit = {e["name"]: e["orbit_id"] for e in ex}
masks = {n: sum(1 << x for x in sets_[n]) for n in names}
examples = []
for e in ex:
    n = e["name"]
    hist = Counter(popcount(m & masks[n]) for m in iso)
    examples.append({"name": n, "psp_orbit_id": psp_orbit[n], "size": len(sets_[n]),
                     "line_histogram": {str(k): v for k, v in sorted(hist.items())},
                     "is_2ovoid": len(sets_[n]) == 52 and dict(hist) == {2: 156}})
assert all(x["is_2ovoid"] for x in examples)

# ================= 3. linear algebra =================
def inv4(rows):
    m = [[rows[i][j] % q for j in range(4)] + [1 if i == j else 0 for j in range(4)]
         for i in range(4)]
    for col in range(4):
        piv = next(r for r in range(col, 4) if m[r][col])
        m[col], m[piv] = m[piv], m[col]
        iv = pow(m[col][col], q - 2, q)
        m[col] = [(x * iv) % q for x in m[col]]
        for r in range(4):
            if r != col and m[r][col]:
                f = m[r][col]
                m[r] = [(a - f * b) % q for a, b in zip(m[r], m[col])]
    return [row[4:] for row in m]


def rank(rows):
    m = [[x % q for x in r] for r in rows]
    rk = 0
    for col in range(4):
        piv = next((r for r in range(rk, len(m)) if m[r][col]), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        iv = pow(m[rk][col], q - 2, q)
        m[rk] = [(x * iv) % q for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][col]:
                f = m[r][col]
                m[r] = [(a - f * b) % q for a, b in zip(m[r], m[rk])]
        rk += 1
    return rk


SCL = [[0] * 156 for _ in range(q)]
for c in range(1, q):
    for i in range(156):
        SCL[c][i] = index[norm(tuple((c * x) % q for x in PV[i]))]
SCAL = [[None] * 156 for _ in range(q)]          # true (unnormalised) scalar multiples
for c in range(1, q):
    for i in range(156):
        SCAL[c][i] = tuple((c * x) % q for x in PV[i])


def aside(S):
    Sset = sorted(S)
    Smask = sum(1 << x for x in Sset)
    # plane with the largest number of S-points
    best = max(planes_u, key=lambda m: (popcount(m & Smask), -m))
    plane = best
    inP = [x for x in Sset if plane >> x & 1]
    # a1,a2,a3 : three independent points of S n plane (greedy lexicographic)
    a1 = inP[0]
    a2 = next(x for x in inP[1:] if MAT[a1][x] != 0)          # not on the GQ-line a1a2
    a3 = next(x for x in inP if rank([PV[a1], PV[a2], PV[x]]) == 3)
    a4 = min(x for x in Sset if not (plane >> x & 1))
    assert rank([PV[a1], PV[a2], PV[a3], PV[a4]]) == 4
    Mi = inv4([PV[a1], PV[a2], PV[a3], PV[a4]])
    coeffs = {}
    for x in Sset:
        xv = PV[x]
        coeffs[x] = tuple(sum(xv[i] * Mi[i][j] for i in range(4)) % q for j in range(4))
    parts = [coeffs[x] for x in Sset if coeffs[x][3] == 0 and x not in (a1, a2, a3)]
    parts = [c for c in parts if any(c[:3])]
    return dict(a1=a1, a2=a2, a3=a3, a4=a4, coeffs=coeffs, parts=parts,
                plane=plane, n_in_plane=len(inP), Smask=Smask,
                line_count=popcount(pgl_mask[(min(a1, a2), max(a1, a2))] & Smask))


def find_maps(S, Sp, FR, limit=10000):
    """all g in PGL(4,5) with g(S) = Sp."""
    Sp_mask = sum(1 << x for x in Sp)
    Sp_list = sorted(Sp)
    a1, a2, a3, a4 = FR["a1"], FR["a2"], FR["a3"], FR["a4"]
    parts = FR["parts"]
    coeffs = FR["coeffs"]
    lc = FR["line_count"]
    allc = list(coeffs.items())
    partterms = [[(k, c[k]) for k in range(3) if c[k]] for c in parts]
    nparts = len(partterms)
    maps = []
    stats = {"lvl1": 0, "lvl2": 0, "lvl3": 0, "lvl4": 0, "lvl4b": 0}
    for b1 in Sp_list:
        stats["lvl1"] += 1
        P1 = PV[b1]
        for b2 in Sp_list:
            if b2 == b1:
                continue
            key = (b1, b2) if b1 < b2 else (b2, b1)
            if popcount(pgl_mask[key] & Sp_mask) != lc:
                continue
            stats["lvl2"] += 1
            P2 = PV[b2]
            for b3 in Sp_list:
                if b3 == b1 or b3 == b2:
                    continue
                if pgl_mask[key] >> b3 & 1:          # b3 on <b1,b2> : not a basis
                    continue
                bs = (b1, b2, b3)
                # prune: the linear image of every x in S n P must lie in S'
                ok = True
                for terms in partterms:
                    acc = [0, 0, 0, 0]
                    for k, c in terms:
                        v = SCAL[c][bs[k]]
                        for t in range(4):
                            acc[t] += v[t]
                    j = index.get(norm(tuple(x % q for x in acc)), -1)
                    if j < 0 or not (Sp_mask >> j & 1):
                        ok = False
                        break
                if not ok:
                    continue
                stats["lvl3"] += 1
                P3 = PV[b3]
                for b4 in Sp_list:
                    if rank([P1, P2, P3, PV[b4]]) != 4:
                        continue
                    stats["lvl4"] += 1
                    P4 = PV[b4]
                    good = True
                    for x, c in allc:
                        c0, c1, c2, c3 = c
                        y = ((c0 * P1[0] + c1 * P2[0] + c2 * P3[0] + c3 * P4[0]) % q,
                             (c0 * P1[1] + c1 * P2[1] + c2 * P3[1] + c3 * P4[1]) % q,
                             (c0 * P1[2] + c1 * P2[2] + c2 * P3[2] + c3 * P4[2]) % q,
                             (c0 * P1[3] + c1 * P2[3] + c2 * P3[3] + c3 * P4[3]) % q)
                        j = index.get(norm(y), -1)
                        if j < 0 or not (Sp_mask >> j & 1):
                            good = False
                            break
                    if good:
                        maps.append((b1, b2, b3, b4))
                        if len(maps) >= limit:
                            stats["lvl4b"] = len(maps)
                            return maps, stats
    stats["lvl4b"] = len(maps)
    return maps, stats


J = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]


def gmatrix(fa, fb):
    """matrix M (row-major, M[t][s]) of the collineation with a_i -> b_i."""
    A = [[PV[fa[j]][i] for j in range(4)] for i in range(4)]      # A[i][j] = (a_j)_i
    B_ = [[PV[fb[j]][i] for j in range(4)] for i in range(4)]
    Ai = inv4([PV[fa[j]] for j in range(4)])                       # rows of A^{-1}
    Ainv = [[Ai[j][i] for j in range(4)] for i in range(4)]
    return [[sum(B_[i][k] * Ainv[k][j] for k in range(4)) % q for j in range(4)]
            for i in range(4)]


def is_symplectic(M):
    MT = [[M[s][t] for s in range(4)] for t in range(4)]
    tmp = [[sum(MT[i][k] * J[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]
    N = [[sum(tmp[i][k] * M[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]
    nz = [(i, j) for i in range(4) for j in range(4) if J[i][j]]
    lam = N[nz[0][0]][nz[0][1]] * pow(J[nz[0][0]][nz[0][1]], q - 2, q) % q
    if lam == 0:
        return False
    return all(N[i][j] == lam * J[i][j] % q for i in range(4) for j in range(4))


# ================= 4. PGL invariants =================
pgl_inv = {}
for n in names:
    S = sets_[n]
    Sm = masks[n]
    ph = Counter(popcount(m & Sm) for m in planes_u)
    lin = Counter(popcount(m & Sm) for m in pgl_mask.values())
    ptypes = {}
    for p in S:
        ptypes[p] = tuple(sorted(popcount(m & Sm) for m in planes_u if m >> p & 1))
    pgl_inv[n] = {
        "plane_intersection_hist": {str(k): v for k, v in sorted(ph.items())},
        "pg_line_intersection_hist": {str(k): v for k, v in sorted(lin.items())},
        "distinct_point_types_by_plane_incidence": len(set(ptypes.values())),
        "induced_gq_collinearity_graph": {
            "vertices": 52, "edges": 156,
            "degrees": {str(k): v for k, v in sorted(Counter(
                sum(1 for y in S if y != x and MAT[x][y] == 0) for x in S).items())},
            "triangles": 0},
    }

# ================= 5. decisions =================
FR = {n: aside(sets_[n]) for n in names}
print("frames:", {n: (FR[n]["a1"], FR[n]["a2"], FR[n]["a3"], FR[n]["a4"],
                       FR[n]["n_in_plane"], len(FR[n]["parts"])) for n in names}, round(time.time() - T0, 2))

stabiliser, stab_stats, stab_maps = {}, {}, {}
for n in names:
    ms, st = find_maps(sets_[n], sets_[n], FR[n])
    stabiliser[n] = len(ms)
    stab_stats[n] = st
    stab_maps[n] = ms
    print("stabiliser", n, len(ms), st, round(time.time() - T0, 2))

pairs = {}
for n1, n2 in itertools.combinations(names, 2):
    rec = {"psp_orbits": [psp_orbit[n1], psp_orbit[n2]],
           "same_psp_orbit": psp_orbit[n1] == psp_orbit[n2]}
    if pgl_inv[n1]["plane_intersection_hist"] != pgl_inv[n2]["plane_intersection_hist"]:
        rec.update(equivalent=False, reason="plane intersection multiset differs", maps_found=0)
    else:
        ms, st = find_maps(sets_[n1], sets_[n2], FR[n1])
        rec.update(equivalent=bool(ms), maps_found=len(ms), search=st)
        if ms:
            fa = (FR[n1]["a1"], FR[n1]["a2"], FR[n1]["a3"], FR[n1]["a4"])
            M = gmatrix(fa, ms[0])
            rec["witness_frame_images"] = list(ms[0])
            rec["witness_matrix_rows"] = M
            rec["witness_is_symplectic_similitude"] = is_symplectic(M)
            img = {index[norm(tuple(sum(M[t][s] * PV[x][s] for s in range(4)) % q
                                    for t in range(4)))] for x in sets_[n1]}
            rec["witness_verifies_gS_equals_Sp"] = img == set(sets_[n2])
            rec["consistent_with_stabiliser"] = (len(ms) == stabiliser[n1] == stabiliser[n2])
    pairs[f"{n1}|{n2}"] = rec
    print(n1, n2, rec["equivalent"], rec.get("maps_found"),
          rec.get("witness_is_symplectic_similitude"), round(time.time() - T0, 2))

# ================= 6. classes =================
parent = {n: n for n in names}


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


for key, rec in pairs.items():
    if rec["equivalent"]:
        a, b = key.split("|")
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
classes = {}
for n in names:
    classes.setdefault(find(n), []).append(n)
class_list = sorted(classes.values(), key=lambda v: names.index(v[0]))
perturbed = [n for n in names if stabiliser[n] > 0]
print("classes:", class_list)

draft = {
    "board": board, "examples": examples, "pgl_invariants": pgl_inv,
    "pgl_stabiliser_orders": stabiliser, "stabiliser_search_stats": stab_stats,
    "pairs": pairs,
    "classes": [[{"members": cl, "psp_orbits": sorted({psp_orbit[m] for m in cl}),
                  "pgl_stabiliser_order": stabiliser[cl[0]]}][0] for cl in class_list],
}
json.dump(draft, open(os.path.join(OUT, "_draft.json"), "w", encoding="utf-8"), indent=1)
print("draft written", round(time.time() - T0, 2), "classes", len(class_list))
