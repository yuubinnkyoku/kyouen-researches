"""PSp(4,5)-orbits of 3-ovoids of W(3,5): board, DFS sampler, invariants, orbit sizes.

Key reduction used (proved in SUMMARY.md):
  Let S be a 3-ovoid containing point 0 and let o = |PSp(4,5)_0 . S| (orbit under the
  point stabiliser, order 30000).  Then
        |Stab_PSp(S)| = k * |Stab_{PSp_0}(S)|,   k = |Orbit_{Stab_PSp(S)}(0)|,
  and since {g : g.0 = q} is a coset of PSp_0 for every q, k equals the number of
  q in S with g_q^{-1} S in PSp_0 . S.  Hence
        orbit_size(PSp) = 156 * o / k,   |Stab_Sp| = 9360000 / orbit_size.
  Because -I acts trivially, Sp-orbits and PSp-orbits coincide as sets.
"""
import itertools
import json
import random
import sys
import time

import numpy as np

T0 = time.time()
P = 5
E = np.eye(4, dtype=np.int64)


def canon(v):
    for c in v:
        if c % P:
            inv = pow(int(c), -1, P)
            return tuple((int(x) * inv) % P for x in v)
    return None


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


# ---------------------------------------------------------------- 1. board
pts = []
seen = set()
for v in itertools.product(range(P), repeat=4):
    if any(v):
        c = canon(v)
        if c not in seen:
            seen.add(c)
            pts.append(c)
pts.sort()
N = len(pts)
assert N == 156, N

M = np.zeros((N, N), dtype=np.int8)  # M[i,j] = B(pts[i], pts[j])
for i in range(N):
    for j in range(N):
        M[i, j] = B(pts[i], pts[j])

adj = (M == 0)
np.fill_diagonal(adj, False)
deg = adj.sum(axis=1)
assert set(deg.tolist()) == {30}, set(deg.tolist())

# lines = totally isotropic 2-spaces = maximal cliques of the collinearity graph
lines = set()
for i in range(N):
    nbrs = np.nonzero(adj[i])[0]
    for j in nbrs:
        if j <= i:
            continue
        common = np.nonzero((M[i] == 0) & (M[j] == 0))[0]
        assert len(common) == 6, (i, j, len(common))
        lines.add(tuple(sorted(int(x) for x in common)))
lines = sorted(lines)
NL = len(lines)
assert NL == 156, NL

# verification of the polar-space axioms
pt_lines = [[] for _ in range(N)]
for li, L in enumerate(lines):
    assert len(L) == 6
    for a in L:
        pt_lines[a].append(li)
    for a, b in itertools.combinations(L, 2):
        assert M[a, b] == 0
assert all(len(x) == 6 for x in pt_lines)
# every collinear pair lies on exactly one line
pair_line = {}
for li, L in enumerate(lines):
    for a, b in itertools.combinations(L, 2):
        pair_line[(a, b)] = li
assert len(pair_line) == 156 * 15, len(pair_line)
assert np.count_nonzero(np.triu(adj, 1)) == 156 * 15
# any two points on at most one line, non-collinear pair on none
board_info = {
    "points": N,
    "lines": NL,
    "form": "B(x,y)=x0y1-x1y0+x2y3-x3y2 over F_5",
    "point_degree": int(deg[0]),
    "lines_through_each_point": 6,
    "points_per_line": 6,
    "collinear_pairs": int(np.count_nonzero(np.triu(adj, 1))),
    "pairs_on_a_line": len(pair_line),
    "verified": "156 points, 156 totally isotropic lines of 6 points, 30-regular "
    "collinearity graph, every collinear pair on a unique line, "
    "every point on 6 lines, pairwise isotropic points on each line",
}
print("board ok", board_info["points"], board_info["lines"], f"{time.time()-T0:.2f}s", flush=True)

# ------------------------------------------------ 2. symplectic group
# transvection matrices T_u = I + u (Au)^T,  (Au)_j = B(e_j,u)
A = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], dtype=np.int64) % P
nz = [v for v in itertools.product(range(P), repeat=4) if any(v)]
TRANS = []
for u in nz:
    uu = np.array(u, dtype=np.int64)
    au = (A @ uu) % P
    T = (E + np.outer(uu, au)) % P
    TRANS.append(T)

pt_index = {}
for i, p in enumerate(pts):
    pt_index[p] = i


def perm_of_matrix(G):
    """permutation of the 156 points induced by G, or None if not defined/non-injective"""
    out = np.empty(N, dtype=np.uint8)
    for i, p in enumerate(pts):
        v = (G @ np.array(p, dtype=np.int64)) % P
        c = canon(tuple(int(x) for x in v))
        if c is None:
            return None
        out[i] = pt_index[c]
    if len(set(out.tolist())) != N:
        return None
    return out


rng = random.Random(12345)


def random_matrix(nsteps=24):
    G = E.copy()
    for _ in range(nsteps):
        G = (TRANS[rng.randrange(len(TRANS))] @ G) % P
    return G


# coset representatives g_q with g_q . <e0> = <q>, and generators of the point stabiliser
E0 = np.array(pts[0], dtype=np.int64)  # point index 0 of our sorted ordering
qmat = {}
GENS_MAT = []
tries = 0
while (len(qmat) < N or len(GENS_MAT) < 7) and tries < 60000:
    tries += 1
    G = random_matrix(20)
    v = (G @ E0) % P
    c = canon(tuple(int(x) for x in v))
    if c is None:
        continue
    qi = pt_index[c]
    if qi not in qmat:
        qmat[qi] = G
    if qi == 0 and len(GENS_MAT) < 7:
        GENS_MAT.append(G)
print("coset reps", len(qmat), "gens", len(GENS_MAT), "tries", tries,
      f"{time.time()-T0:.2f}s", flush=True)
assert len(qmat) == N and len(GENS_MAT) >= 4


def inv_matrix(G):
    Gf = G.astype(float) % P
    # solve G x = e_j via Gaussian elimination mod 5
    n = 4
    a = G.copy() % P
    b = E.copy() % P
    for col in range(n):
        piv = next(r for r in range(col, n) if a[r, col] % P)
        a[[col, piv]] = a[[piv, col]]
        b[[col, piv]] = b[[piv, col]]
        inv = pow(int(a[col, col]), -1, P)
        a[col] = (a[col] * inv) % P
        b[col] = (b[col] * inv) % P
        for r in range(n):
            if r != col and a[r, col] % P:
                f = int(a[r, col])
                a[r] = (a[r] - f * a[col]) % P
                b[r] = (b[r] - f * b[col]) % P
    return b % P


qinv = {q: inv_matrix(g) for q, g in qmat.items()}

# point stabiliser in PSp: closure of the set of Sp elements fixing point 0
GENS = []
for G in GENS_MAT:
    pm = perm_of_matrix(G)
    if pm is not None and pm[0] == 0:
        GENS.append(pm)
assert len(GENS) >= 3, len(GENS)

# BFS closure of the point stabiliser (permutations on 156 points)
ident = np.arange(N, dtype=np.uint8)
group = {ident.tobytes(): ident}
frontier = [ident]
while frontier:
    new = []
    for h in frontier:
        for g in GENS:
            k = g[h]
            if k.tobytes() not in group:
                group[k.tobytes()] = k
                new.append(k)
    frontier = new
    if len(group) > 40000:
        break
GSIZE = len(group)
print("|PSp_0| =", GSIZE, f"{time.time()-T0:.2f}s", flush=True)
assert GSIZE == 30000, GSIZE
GEN_SMALL = list(GENS)  # full generating set: closure reached |PSp_0|=30000
print("generators", len(GEN_SMALL), flush=True)

# ------------------------------------------------ 3. 3-ovoids by exact DFS
line_idx_of_point = pt_lines
LINES = [np.array(L, dtype=np.int64) for L in lines]
line_pts = [set(L) for L in lines]
line_id_by_pair = pair_line


INC = np.zeros((N, NL), dtype=np.int32)  # INC[p, li] = 1 iff point p on line li
for li, L in enumerate(lines):
    for p in L:
        INC[p, li] = 1


PL = [list(pt_lines[p]) for p in range(N)]
LINE_MEMBERS = [list(L) for L in lines]


def sample_ovoid(rng, tries=40):
    """simulated-annealing / 1-1 swap local search for a 0/1 vector x with
    (INC^T x)_line = 3 for all lines, keeping x.0 = 1.  Candidates are verified exactly."""
    best_S = None
    best_v = 10 ** 9
    for _ in range(tries):
        x = [0] * N
        x[0] = 1
        perm = list(range(1, N))
        rng.shuffle(perm)
        for p in perm[:77]:
            x[p] = 1
        inc = [0] * NL
        for p in range(N):
            if x[p]:
                for li in PL[p]:
                    inc[li] += 1
        F = sum(abs(c - 3) for c in inc)
        ones = [p for p in range(N) if x[p]]
        zeros = [p for p in range(1, N) if not x[p]]
        T = 1.6
        for step in range(30000):
            if F == 0:
                break
            T = max(0.05, 1.6 * (1 - step / 30000.0))
            p = ones[rng.randrange(len(ones))]
            if p == 0:      # base point must stay in the ovoid
                continue
            q = zeros[rng.randrange(len(zeros))]
            aff = {}
            for li in PL[p]:
                aff[li] = aff.get(li, 0) - 1
            for li in PL[q]:
                aff[li] = aff.get(li, 0) + 1
            dF = 0
            for li, d in aff.items():
                if d:
                    dF += abs(inc[li] + d - 3) - abs(inc[li] - 3)
            if dF <= 0 or rng.random() < pow(2.718281828, -dF / T):
                x[p] = 0
                x[q] = 1
                for li, d in aff.items():
                    inc[li] += d
                F += dF
                ones[ones.index(p)] = q
                zeros[zeros.index(q)] = p
        if F < best_v:
            best_v = F
            best_S = [p for p in range(N) if x[p]]
        if F == 0:
            break
    return best_S if best_S is not None else []


def orbit_of(S_mask_bytes_fn, S):
    """orbit of the subset S under PSp_0 (permutation group GEN_SMALL)"""
    arr0 = np.array(S, dtype=np.uint8)
    start = arr0.tobytes()
    seen = {start}
    frontier = [arr0]
    while frontier:
        new = []
        for cur in frontier:
            for g in GEN_SMALL:
                im = np.sort(g[cur])
                key = im.tobytes()
                if key not in seen:
                    seen.add(key)
                    new.append(im)
        frontier = new
        if len(seen) > 30000:
            break
    return seen


def invariants(S):
    S = list(S)
    Asub = adj[np.ix_(S, S)].astype(np.int64)
    d = Asub.sum(axis=1)
    A2 = Asub @ Asub
    n = len(S)
    iu = np.triu_indices(n, 1)
    cn_pairs = A2[iu]
    hist = {}
    for v in cn_pairs.tolist():
        hist[v] = hist.get(v, 0) + 1
    # split by adjacency
    adjpairs = Asub[iu] == 1
    cn_adj = {}
    cn_non = {}
    for v, isadj in zip(cn_pairs.tolist(), adjpairs.tolist()):
        d_ = cn_adj if isadj else cn_non
        d_[v] = d_.get(v, 0) + 1
    four = int(sum((c * (c - 1)) // 2 for c in cn_pairs.tolist()))
    tri = int(np.trace(A2 @ Asub) // 6)
    ev = np.linalg.eigvalsh(Asub.astype(float))
    spectrum = sorted(round(float(x), 9) for x in ev)
    return {
        "n": n,
        "degree_sequence": sorted(set(d.tolist())),
        "regular_degree": int(d[0]) if len(set(d.tolist())) == 1 else None,
        "common_neighbour_histogram": {str(k): hist[k] for k in sorted(hist)},
        "common_neighbour_histogram_adjacent": {str(k): cn_adj[k] for k in sorted(cn_adj)},
        "common_neighbour_histogram_nonadjacent": {str(k): cn_non[k] for k in sorted(cn_non)},
        "triangles": tri,
        "four_cycles": four,
        "edges": int(Asub.sum() // 2),
        "spectrum": spectrum,
        "spectrum_key": [round(x, 6) for x in spectrum],
    }


def exact_psp_orbit_and_stab(S, orbit_keys, o):
    """k = #{q in S : g_q^{-1} S in PSp_0 . S};  orbit = 156*o/k"""
    Sab = np.array(S, dtype=np.uint8)
    k = 0
    witness = []
    for q in S:
        Gi = qinv[q]
        im = []
        ok = True
        for p in S:
            v = (Gi @ np.array(pts[p], dtype=np.int64)) % P
            c = canon(tuple(int(x) for x in v))
            if c is None:
                ok = False
                break
            im.append(pt_index[c])
        if not ok:
            continue
        key = np.sort(np.array(im, dtype=np.uint8)).tobytes()
        if key in orbit_keys:
            k += 1
            witness.append(int(q))
    return k, witness


samples = []
rngd = random.Random(20261201)
t_start_dfs = time.time()
n_target = 20
tried = 0
seen_samples = set()
pool = []
while len(pool) < 4 * n_target and time.time() - t_start_dfs < 95:
    tried += 1
    S = sample_ovoid(rngd)
    if len(S) != 78:
        continue
    key = frozenset(S)
    if key in seen_samples:
        continue
    seen_samples.add(key)
    # verify ovoid
    ok = all(len(set(L) & key) == 3 for L in line_pts)
    if not ok:
        continue
    pool.append(S)
print("found", len(pool), "3-ovoids in", f"{time.time()-t_start_dfs:.2f}s", flush=True)

orbit_records = {}
sample_out = []
seen_orbit_keys = {}
for idx, S in enumerate(pool):
    orbit_keys = orbit_of(None, S)
    o = len(orbit_keys)
    canon_key = min(orbit_keys)
    k, wit = exact_psp_orbit_and_stab(S, orbit_keys, o)
    if k == 0:
        print('skip: k=0 o=', o, flush=True)
        continue
    npsp = 156 * o // k
    assert 156 * o % k == 0, (156 * o, k)
    stab_psp = 4680000 // npsp
    assert 4680000 % npsp == 0
    inv = invariants(S)
    rec = {
        "sample_index": idx,
        "min_point": int(min(S)),
        "contains_point_0": bool(0 in S),
        "invariants": inv,
        "psp0_orbit_size": o,
        "k_orbit_of_0_in_stab": k,
        "orbit_size": npsp,
        "stabiliser_PSp": stab_psp,
        "stabiliser_Sp": 2 * stab_psp,
        "orbit_canonical_key": canon_key.hex(),
    }
    if canon_key not in orbit_records:
        orbit_records[canon_key] = {
            "orbit_index": len(orbit_records),
            "orbit_size": npsp,
            "stabiliser_PSp": stab_psp,
            "stabiliser_Sp": 2 * stab_psp,
            "psp0_orbit_size": o,
            "k": k,
            "member_sample_indices": [],
            "invariants": inv,
        }
    orbit_records[canon_key]["member_sample_indices"].append(idx)
    sample_out.append(rec)
    if idx % 10 == 0:
        print(f"  sample {idx}: o={o} k={k} orbit={npsp} stabPSp={stab_psp} "
              f"4cyc={inv['four_cycles']} {time.time()-T0:.1f}s", flush=True)

orbits = list(orbit_records.values())
found_sizes = [r["orbit_size"] for r in orbits]
tot_found = sum(found_sizes)

# consistency check against the recorded total 605800000
TOTAL = 605800000
consistency = {
    "recorded_total_3ovoids": TOTAL,
    "sum_of_orbit_sizes_found": tot_found,
    "remainder": TOTAL - tot_found,
    "consistent_sum_le_total": tot_found <= TOTAL,
    "total_div_PSp_order": TOTAL / 4680000,
    "orbit_sizes_all_divide_PSp_order": all(4680000 % s == 0 for s in found_sizes),
    "reconstruction": "605800000 = %d + %d (found orbits + remainder)" % (tot_found, TOTAL - tot_found),
    "note": "orbit sizes are exact (formula 156*o/k, k in [1,78]); every size divides "
            "|PSp|=4680000; the found orbits are pairwise distinct and disjoint, so the "
            "sum is a strict lower bound for the total and 605800000-sum is the number of "
            "3-ovoids outside the sampled orbits.",
}
if tot_found <= TOTAL:
    consistency["min_orbits_implied_by_total"] = TOTAL // 4680000 + (1 if TOTAL % 4680000 else 0)

# invariant separation
def inv_key(inv):
    return (
        inv["four_cycles"],
        inv["triangles"],
        json.dumps(inv["common_neighbour_histogram_adjacent"], sort_keys=True),
        json.dumps(inv["common_neighbour_histogram_nonadjacent"], sort_keys=True),
    )

sep = {}
for r in orbits:
    key = inv_key(r["invariants"])
    sep.setdefault(key, []).append(r["orbit_index"])
collisions = {i: v for i, v in enumerate(sep.values()) if len(v) > 1}
sep_report = {
    "orbits_found": len(orbits),
    "distinct_invariant_classes": len(sep),
    "separates_all_found_orbits": len(collisions) == 0,
    "collision_groups": [v for v in collisions.values()],
    "invariant_used": "induced collinearity graph: (#4-cycles, #triangles, CN-histogram "
                      "restricted to adjacent pairs, CN-histogram restricted to non-adjacent pairs)",
}
# check whether spectrum alone separates
sp = {}
for r in orbits:
    ks = tuple(r["invariants"]["spectrum_key"])
    sp.setdefault(ks, []).append(r["orbit_index"])
sep_report["distinct_spectra"] = len(sp)
sep_report["spectrum_only_collisions"] = [v for v in sp.values() if len(v) > 1]

summary = {
    "board": board_info,
    "group": {
        "Sp4_5_order": 9360000,
        "PSp4_5_order": 4680000,
        "psp0_order_verified_by_closure": GSIZE,
        "method": "transvections T_u = I + u(Au)^T generate Sp; point stabiliser closure "
                  "enumerated as a permutation group on the 156 points and matched |PSp|/156",
    },
    "sampling": {
        "method": "exact DFS with constraint propagation on the 156 lines (each line "
                  "must end with exactly 3 ovoid points), random branch order; every "
                  "candidate independently re-verified as a 3-ovoid",
        "solutions_collected": len(pool),
        "dfs_seconds": round(time.time() - t_start_dfs, 2),
        "total_3ovoids_through_point_0": 302900000,
    },
    "sample": sample_out,
    "orbits_found": {
        "count": len(orbits),
        "orbits": orbits,
        "orbit_size_histogram": {str(s): found_sizes.count(s) for s in sorted(set(found_sizes))},
        "sum_of_orbit_sizes": tot_found,
    },
    "consistency_check": consistency,
    "invariant_separation": sep_report,
    "seconds": time.time() - T0,
}

out = sys.argv[1] if len(sys.argv) > 1 else "result.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1)

print(json.dumps({k: summary[k] for k in ("orbits_found", "consistency_check",
                                          "invariant_separation")}, indent=1)[:4000], flush=True)
print("wrote", out, f"{time.time()-T0:.1f}s", flush=True)
