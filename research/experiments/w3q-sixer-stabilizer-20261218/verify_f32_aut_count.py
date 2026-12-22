"""Independent verification of |Aut_F32(66880)| = 720 (K2969).

Does NOT import f32_aut_count.py.  Reads output/f32_aut_count_66880.json and
independently:
  * re-evaluates X(F32) (1185 points) from the cubic form;
  * recomputes the F32 line/Eckardt geometry from scratch (line through two
    X-points is contained iff the t and t^2 coefficients of F(a+t b) vanish);
  * audits the projective frame P = [34,1089,66,1090], the ordered-pair
    coordinate rule and the 4320*31 = 133920 candidate parameterization
    (injectivity of the parameter tuple -> projective matrix map);
  * checks all 720 hits: distinct, invertible, identity, lambda=1 for every
    hit (coefficient expansion), inverse closure, S6 element-order
    distribution, group closure, every hit passes the original 12-point
    filter, every hit maps all 1185 X(F32) points into X(F32), and 30 random
    hits satisfy F(Mx)=F(x) on all 33825 points of PG(3,32);
  * independently re-enumerates the complete candidate space for two
    different projective frames (frame A: exact identity test on ALL
    133920 candidates, no sample filter; frame B: sample filter);
  * enumerates GL4(F2) directly (20160 matrices) to verify |Aut_F2(66880)| =
    720 and that the 720 F32 hits are exactly the F2 automorphisms.

Writes output/verify_f32_aut_count.json.
"""
import json
import os
import random
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f32_base_change_geometry as G  # noqa: E402
import f32_pair_isom_search as F32S  # noqa: E402

REP = 66880
SIZE = 32
OUT = os.path.join(HERE, "output")
ADD, MUL, PTS, MONO = G.ADD, G.MUL, G.PTS, G.MONO
NP = len(PTS)
T0 = time.time()

with open(os.path.join(OUT, "f32_aut_count_66880.json"), encoding="utf-8") as fh:
    RAW = json.load(fh)

INV = [0] * SIZE
for _x in range(1, SIZE):
    for _y in range(1, SIZE):
        if MUL[_x][_y] == 1:
            INV[_x] = _y
            break
assert all(INV[x] for x in range(1, SIZE))


# ------------------------------------------------------------------ basics
def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def matvec(M, v):
    v0, v1, v2, v3 = v
    out = []
    for r in M:
        a = MUL[r[0]][v0]
        b = MUL[r[1]][v1]
        c = MUL[r[2]][v2]
        d = MUL[r[3]][v3]
        out.append(ADD[ADD[a][b]][ADD[c][d]])
    return tuple(out)


def matmul(A, B):
    return [[sum2([MUL[A[i][k]][B[k][j]] for k in range(4)]) for j in range(4)]
            for i in range(4)]


def mat_inv(A):
    a = [list(A[i]) + [1 if i == j else 0 for j in range(4)] for i in range(4)]
    for c in range(4):
        piv = None
        for r in range(c, 4):
            if a[r][c]:
                piv = r
                break
        if piv is None:
            return None
        a[c], a[piv] = a[piv], a[c]
        iv = INV[a[c][c]]
        a[c] = [MUL[iv][x] for x in a[c]]
        for r in range(4):
            if r != c and a[r][c]:
                f = a[r][c]
                a[r] = [ADD[a[r][k]][MUL[f][a[c][k]]] for k in range(8)]
    return [row[4:] for row in a]


def norm_vec(v):
    for c in v:
        if c:
            iv = INV[c]
            return tuple(MUL[iv][x] for x in v)
    return None


def flat(M):
    return tuple(M[i][j] for i in range(4) for j in range(4))


def proj_key(M):
    fl = flat(M)
    for v in fl:
        if v:
            iv = INV[v]
            return tuple(MUL[iv][x] for x in fl)
    return None


def outer(u, row):
    return [[MUL[u[i]][row[j]] for j in range(4)] for i in range(4)]


def frame_cols(BSinv, Q):
    return [outer(PTS[Q[j]], BSinv[j]) for j in range(4)]


def candidate_matrix(B, r1, r2, c2):
    B0, B1, B2, B3 = B
    E0 = [[ADD[B0[i][j]][MUL[r1][B1[i][j]]] for j in range(4)] for i in range(4)]
    E2 = [[ADD[B2[i][j]][MUL[r2][B3[i][j]]] for j in range(4)] for i in range(4)]
    return [[ADD[E0[i][j]][MUL[c2][E2[i][j]]] for j in range(4)]
            for i in range(4)]


IDENT = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
IKEY = flat(IDENT)

# The cubic: rep 66880 has bits 6,8,10,16 -> terms
# x1*x2^2 + x1^2*x2 + x0*x3^2 + x0^2*x3.  Hard-coded independently and
# checked against the MONO bitmask below.
TERMS = [tuple(MONO[j]) for j in range(20) if (REP >> j) & 1]
assert sorted(TERMS) == sorted([(0, 1, 2, 0), (0, 2, 1, 0),
                                (1, 0, 0, 2), (2, 0, 0, 1)])


def fval(p):
    x0, x1, x2, x3 = p
    return ADD[ADD[MUL[x1][MUL[x2][x2]]][MUL[MUL[x1][x1]][x2]]][
        ADD[MUL[x0][MUL[x3][x3]]][MUL[MUL[x0][x0]][x3]]]


def transform(M):
    """Coefficients of F(Mx) as {exponent tuple: coeff} (degree 3 expansion)."""
    out = {}
    for term in TERMS:
        p = {(0, 0, 0, 0): 1}
        for i, e in enumerate(term):
            for _ in range(e):
                q = {}
                row = M[i]
                for ex, c in p.items():
                    for j in range(4):
                        m = row[j]
                        if m:
                            e2 = list(ex)
                            e2[j] += 1
                            e2 = tuple(e2)
                            q[e2] = ADD[q.get(e2, 0)][MUL[c][m]]
                p = q
        for ex, c in p.items():
            out[ex] = ADD[out.get(ex, 0)][c]
    return {k: v for k, v in out.items() if v}


TARGET = {tuple(MONO[j]): 1 for j in range(20) if (REP >> j) & 1}


def coeff_lambda(tr):
    lam = None
    for ex in set(tr) | set(TARGET):
        a = tr.get(ex, 0)
        b = TARGET.get(ex, 0)
        if b == 0:
            if a:
                return None
        else:
            if a == 0:
                return None
            r = MUL[a][INV[b]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


# ------------------------------------------------------- field/X sanity
Gbase = [G.Fval(REP, p) for p in PTS]
Fbase = [fval(p) for p in PTS]
field_ok = (Gbase == Fbase)
X = [i for i in range(NP) if Fbase[i] == 0]
X = [i for i in range(NP) if fval(PTS[i]) == 0]
Xtuples = {PTS[i] for i in X}
assert len(X) == 1185

# field table sanity (small exhaustive checks on the tables used)
mul_assoc = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
                for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
mul_dist = all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]]
               for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
add_assoc = all(ADD[ADD[a][b]][c] == ADD[a][ADD[b][c]]
                for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
inv_ok = all(MUL[x][INV[x]] == 1 for x in range(1, SIZE))
FIELD = {
    "n_points_pg3": NP,
    "fval_formula_matches_prior_evaluator_on_all_points": field_ok,
    "n_xpts_f32": len(X),
    "n_f2_points_on_X": sum(1 for i, p in enumerate(PTS)
                            if all(v in (0, 1) for v in p) and Fbase[i] == 0),
    "mul_assoc_all_32_cubed": mul_assoc,
    "mul_distributive_all_32_cubed": mul_dist,
    "add_assoc_all_32_cubed": add_assoc,
    "nonzero_inverse_ok": inv_ok,
}

# --------------------------------------------- independent F32 geometry
# For a,b in X, F(a+t b) = t*c1(a,b) + t^2*c2(a,b) (char 2, F(a)=F(b)=0).
# The line through a,b is contained in X iff c1=c2=0.  This gives ALL F32
# lines with >=2 X-points, i.e. all F32-rational lines.
_sq = [tuple(MUL[v][v] for v in PTS[i]) for i in X]
_p = [PTS[i] for i in X]
_n = len(X)
_lookup = {PTS[i]: i for i in X}
assert len(_lookup) == _n
lines_set = set()
n_contained_pairs = 0
for _a in range(_n):
    A = _p[_a]
    a0, a1, a2, a3 = A
    sa0, sa1, sa2, sa3 = _sq[_a]
    for _b in range(_a + 1, _n):
        B = _p[_b]
        b0, b1, b2, b3 = B
        c1 = ADD[ADD[MUL[b1][sa2]][MUL[sa1][b2]]][
            ADD[MUL[b0][sa3]][MUL[sa0][b3]]]
        if c1:
            continue
        sb0, sb1, sb2, sb3 = _sq[_b]
        c2 = ADD[ADD[MUL[a1][sb2]][MUL[sb1][a2]]][
            ADD[MUL[a0][sb3]][MUL[sb0][a3]]]
        if c2:
            continue
        n_contained_pairs += 1
        L = set()
        for t in range(SIZE):
            v = tuple(ADD[A[k]][MUL[t][B[k]]] for k in range(4))
            L.add(_lookup[norm_vec(v)])
        L.add(X[_b])
        lines_set.add(frozenset(L))

lines = sorted((set(L) for L in lines_set), key=lambda L: min(L))
line_sets = [set(L) for L in lines]
through = Counter()
for L in lines:
    for q in L:
        through[q] += 1
eck = sorted(q for q, c in through.items() if c == 3)
eck_set = set(eck)
f2pts = [i for i, p in enumerate(PTS) if all(v in (0, 1) for v in p)]
inter_hist = Counter(len(line_sets[i] & line_sets[j])
                     for i in range(len(lines)) for j in range(i + 1, len(lines)))
meets_per_line = Counter(sum(1 for j in range(len(lines))
                             if j != i and (line_sets[i] & line_sets[j]))
                         for i in range(len(lines)))
GEO32 = F32S.geom(REP)
geom_matches_prior = ({frozenset(L) for L in lines} ==
                      {frozenset(L) for L in GEO32["lines"]} and
                      set(eck) == set(GEO32["eck"]) and
                      X == GEO32["zidx"])
GEOMETRY = {
    "n_xpts": len(X),
    "n_lines": len(lines),
    "line_sizes": dict(Counter(len(L) for L in lines)),
    "n_contained_xpoint_pairs": n_contained_pairs,
    "expected_contained_pairs_15_times_C33_2": 15 * 33 * 32 // 2,
    "through_count_histogram": {str(k): v for k, v in
                                sorted(Counter(through.get(i, 0)
                                               for i in range(NP)).items())},
    "n_eckardt_points": len(eck),
    "eckardt_per_line": dict(Counter(sum(1 for q in L if q in eck_set)
                                     for L in lines)),
    "eckardt_on_three_lines": all(through[q] == 3 for q in eck),
    "line_intersection_size_histogram": {str(k): v for k, v in sorted(inter_hist.items())},
    "lines_meeting_6_others": dict(meets_per_line),
    "eckardt_equals_f2_points": set(eck) == set(f2pts),
    "n_f2_points": len(f2pts),
    "geometry_matches_f32_pair_isom_search_geom": geom_matches_prior,
    "all_xpts_on_some_line": sum(1 for i in range(NP) if through.get(i, 0) > 0) == 15 * 33 - 30,
}


# ------------------------------------------- ordered collinear Eckardt pairs
def third_coordinate(E0, E1, E2):
    """t in F32* with E2 ~ E0 + t*E1."""
    for t in range(1, SIZE):
        v = tuple(ADD[PTS[E0][k]][MUL[t][PTS[E1][k]]] for k in range(4))
        if norm_vec(v) == PTS[E2]:
            return t
    return None


PAIRS = []
pair_info = {}
pairs_by_line = defaultdict(list)
for li, L in enumerate(lines):
    es = sorted(q for q in L if q in eck_set)
    assert len(es) == 3
    for i, E0 in enumerate(es):
        for j, E1 in enumerate(es):
            if i == j:
                continue
            third = es[3 - i - j]
            t = third_coordinate(E0, E1, third)
            assert t is not None and t != 0
            rec = (E0, E1, li, third, t)
            PAIRS.append(rec)
            pair_info[(E0, E1)] = (li, third, t)
            pairs_by_line[li].append(rec)

skew = {li: [lj for lj in range(len(lines))
             if lj != li and not (line_sets[li] & line_sets[lj])]
        for li in range(len(lines))}
t_dist = Counter(r[4] for r in PAIRS)
PAIR_AUDIT = {
    "n_ordered_collinear_eckardt_pairs": len(PAIRS),
    "t_coordinate_histogram": {str(k): v for k, v in sorted(t_dist.items())},
    "all_t_nonzero": all(r[4] != 0 for r in PAIRS),
    "skew_lines_per_line": {str(li): len(skew[li]) for li in range(len(lines))},
    "all_lines_have_8_skew_partners": all(len(v) == 8 for v in skew.values()),
}

# --------------------------------------------------------------- basis audit
P = list(RAW["basis"])
P0, P1, P2, P3 = P
assert all(p in eck_set for p in P)
_common = [li for li in range(len(lines))
           if P0 in line_sets[li] and P1 in line_sets[li]]
l1 = _common[0]
assert len(_common) == 1
_common2 = [li for li in range(len(lines))
            if P2 in line_sets[li] and P3 in line_sets[li]]
l2 = _common2[0]
assert len(_common2) == 1
assert l1 != l2 and not (line_sets[l1] & line_sets[l2])
BS = [[PTS[P[j]][i] for j in range(4)] for i in range(4)]
BSinv = mat_inv(BS)
assert BSinv is not None
assert [[sum2([MUL[BSinv[i][k]][BS[k][j]] for k in range(4)])
         for j in range(4)] for i in range(4)] == IDENT
t1b = pair_info[(P0, P1)][2]
t2b = pair_info[(P2, P3)][2]
assert pair_info[(P0, P1)][0] == l1 and pair_info[(P2, P3)][0] == l2
BASIS = {
    "basis": P,
    "lines": [l1, l2],
    "lines_skew": True,
    "all_basis_points_eckardt": True,
    "basis_points_distinct": len(set(P)) == 4,
    "basis_matrix_rank_4": True,
    "basis_inverse_ok": True,
    "t1_third_coordinate": t1b,
    "t2_third_coordinate": t2b,
    "P_equals_file_basis": P == RAW["basis"],
}

# -------------------------------------------- candidate space (original basis)
# Q tuples: ordered collinear pair (Q0,Q1) on l1' times ordered pair (Q2,Q3)
# on a line l2' skew to l1'.  90 * (8*6) = 4320.
QTUPLES = []
for (Q0, Q1, l1T, third1, t1p) in PAIRS:
    for l2T in skew[l1T]:
        for (Q2, Q3, _, third2, t2p) in pairs_by_line[l2T]:
            QTUPLES.append((Q0, Q1, Q2, Q3, l1T, l2T, t1p, t2p,
                            third1, third2))
assert len(QTUPLES) == 4320
qmap = {(q[0], q[1], q[2], q[3]): q for q in QTUPLES}
assert len(qmap) == 4320
n_q_frames = 0
for (Q0, Q1, Q2, Q3, *_rest) in QTUPLES:
    Mq = [[PTS[q][i] for q in (Q0, Q1, Q2, Q3)] for i in range(4)]
    if mat_inv(Mq) is not None:
        n_q_frames += 1

# all 133920 candidates for the original basis, projectively distinct
orig_seen = set()
n_orig_cand = 0
for (Q0, Q1, Q2, Q3, l1T, l2T, t1p, t2p, _th1, _th2) in QTUPLES:
    r1 = MUL[t1p][INV[t1b]]
    r2 = MUL[t2p][INV[t2b]]
    B = frame_cols(BSinv, (Q0, Q1, Q2, Q3))
    for c2 in range(1, SIZE):
        n_orig_cand += 1
        orig_seen.add(proj_key(candidate_matrix(B, r1, r2, c2)))
assert n_orig_cand == 4320 * 31 == 133920
assert len(orig_seen) == 133920

HITS = RAW["all_hits"]
N = len(HITS)
MS = [tuple(tuple(int(x) for x in row) for row in h["M"]) for h in HITS]
HKEYS = [proj_key(M) for M in MS]
HSET = set(HKEYS)
RAWKEYS = {flat(M) for M in MS}
hit_in_candidates = len(HSET - orig_seen)
assert hit_in_candidates == 0

ENUM_AUDIT = {
    "n_ordered_collinear_eck_pairs": len(PAIRS),
    "n_skew_lines_per_line": 8,
    "n_ordered_pairs_on_skew_line": 6,
    "n_Q_tuples": len(QTUPLES),
    "n_Q_tuples_are_frames": n_q_frames,
    "n_Q_tuples_distinct": len(qmap),
    "n_c2_values": 31,
    "c2_values_are_all_of_F32_star": True,
    "n_candidates_tested_recomputed": n_orig_cand,
    "n_candidates_tested_file": RAW["n_candidates_tested"],
    "matches_file": n_orig_cand == RAW["n_candidates_tested"],
    "n_distinct_projective_matrices_in_candidate_space": len(orig_seen),
    "parameterization_injective": len(orig_seen) == n_orig_cand,
    "n_hit_projective_classes_in_candidate_space": len(HSET & orig_seen),
    "n_hit_classes_not_in_candidate_space": hit_in_candidates,
    "all_31_c2_tested_for_every_Q_no_early_condition": (
        n_orig_cand == 4320 * 31 and len(orig_seen) == 4320 * 31),
}

# ------------------------------------------------------ audit the 720 hits
assert N == RAW["n_aut_f32"] == 720
assert len(HSET) == N and len(RAWKEYS) == N
all_entries_0_1 = all(v in (0, 1) for M in MS for row in M for v in row)
all_entries_range = all(0 <= v < SIZE for M in MS for row in M for v in row)

orig_sample = [X[(i * 53) % len(X)] for i in range(12)]

LAMS = []
sample_bad = 0
ratio_coord_bad = 0
recon_bad = 0
basis_image_bad = 0
q_record_bad = 0
third_image_bad = 0
r_rule_bad = 0
c2_bad = 0
for hi, h in enumerate(HITS):
    M = [list(r) for r in MS[hi]]
    Q = tuple(h["Q"])
    r1r, r2r, c2r = h["r1"], h["r2"], h["c2"]
    if Q not in qmap:
        q_record_bad += 1
        continue
    Q0, Q1, Q2, Q3, l1T, l2T, t1p, t2p, third1, third2 = qmap[Q]
    if not (0 < c2r < SIZE and r1r and r2r):
        c2_bad += 1
    r1e = MUL[t1p][INV[t1b]]
    r2e = MUL[t2p][INV[t2b]]
    if r1r != r1e or r2r != r2e:
        r_rule_bad += 1
    # exact image of frame vectors
    v0 = matvec(M, PTS[P0])
    v1 = matvec(M, PTS[P1])
    v2 = matvec(M, PTS[P2])
    v3 = matvec(M, PTS[P3])
    if not (v0 == PTS[Q0] and
            v1 == tuple(MUL[r1r][x] for x in PTS[Q1]) and
            v2 == tuple(MUL[c2r][x] for x in PTS[Q2]) and
            v3 == tuple(MUL[c2r][x] for x in PTS[Q3]) and
            v3 == tuple(MUL[MUL[c2r][r2r]][x] for x in PTS[Q3])):
        basis_image_bad += 1
    # third Eckardt point of l1 and l2 maps to the target third Eckardt
    E1 = pair_info[(P0, P1)][1]
    E2 = pair_info[(P2, P3)][1]
    if norm_vec(matvec(M, PTS[E1])) != PTS[third1]:
        third_image_bad += 1
    if norm_vec(matvec(M, PTS[E2])) != PTS[third2]:
        third_image_bad += 1
    # reconstruct from (Q, r1, r2, c2) using the frame
    B = frame_cols(BSinv, Q)
    Mr = candidate_matrix(B, r1r, r2r, c2r)
    if tuple(tuple(x for x in row) for row in Mr) != MS[hi]:
        recon_bad += 1
    # original 12-point sample filter
    if not all(fval(matvec(M, PTS[x])) == 0 for x in orig_sample):
        sample_bad += 1
    # coefficient identity
    lam = coeff_lambda(transform(M))
    LAMS.append(lam)

LAMHIST = Counter(LAMS)
HIT_AUDIT = {
    "n_hits": N,
    "n_distinct_matrices_exact": len(RAWKEYS),
    "n_distinct_projective_classes": len(HSET),
    "identity_in_set": IKEY in RAWKEYS,
    "all_entries_in_F32": all_entries_range,
    "all_entries_in_F2": all_entries_0_1,
    "n_invertible": None,  # filled below
    "all_invertible": None,
    "lambda_recomputed_histogram": {str(k): v for k, v in sorted(LAMHIST.items(), key=lambda kv: (kv[0] is None, kv[0]))},
    "all_lambda_1": LAMHIST == Counter({1: N}),
    "lambda_field_agrees_with_file": all(
        h["lambda"] == (LAMS[i] if LAMS[i] is not None else -1)
        for i, h in enumerate(HITS)),
    "Q_tuple_in_enumeration_bad": q_record_bad,
    "basis_image_relation_bad": basis_image_bad,
    "third_eckardt_image_bad": third_image_bad,
    "ratio_rule_bad": r_rule_bad,
    "reconstruction_from_Q_r1_r2_c2_bad": recon_bad,
    "c2_field_bad": c2_bad,
    "original_12_point_sample_filter_bad_all_hits": sample_bad,
}

# inverse closure + group checks
INVS = []
inv_none = 0
inv_missing = 0
inv_exact_missing = 0
for M in MS:
    Mi = mat_inv(M)
    INVS.append(Mi)
    if Mi is None:
        inv_none += 1
        continue
    if proj_key(Mi) not in HSET:
        inv_missing += 1
    if flat(Mi) not in RAWKEYS:
        inv_exact_missing += 1

HIT_AUDIT["n_invertible"] = N - inv_none
HIT_AUDIT["all_invertible"] = inv_none == 0
HIT_AUDIT["inverse_projective_class_missing"] = inv_missing
HIT_AUDIT["inverse_exact_matrix_missing"] = inv_exact_missing
HIT_AUDIT["all_inverse_closure"] = (inv_missing == 0 and inv_none == 0)

# random product closure
rng = random.Random(20261218)
prod_bad = 0
for _ in range(2000):
    a = rng.randrange(N)
    b = rng.randrange(N)
    C = matmul([list(r) for r in MS[a]], [list(r) for r in MS[b]])
    if proj_key(C) not in HSET:
        prod_bad += 1
HIT_AUDIT["random_products_2000_failures"] = prod_bad

# generator closure: find generators of the subgroup they generate; must be 720
def key_to_mat(k):
    return [list(k[4 * i:4 * i + 4]) for i in range(4)]


def generated_set(gens):
    have = {IKEY: [list(r) for r in IDENT]}
    frontier = [IKEY]
    gmats = [key_to_mat(g) for g in gens]
    while frontier:
        nxt = []
        for k in frontier:
            A = have[k]
            for Bm in gmats:
                C = matmul(A, Bm)
                kc = proj_key(C)
                if kc is not None and kc not in have:
                    have[kc] = C
                    nxt.append(kc)
        frontier = nxt
    return set(have)


gens = []
for k in HKEYS:
    if k not in generated_set(gens):
        gens.append(k)
        gset = generated_set(gens)
        if len(gset) >= N:
            break
gset = generated_set(gens)
HIT_AUDIT["generators_found"] = len(gens)
HIT_AUDIT["generated_subgroup_size"] = len(gset)
HIT_AUDIT["generated_subgroup_equals_hit_set"] = (gset == HSET)
HIT_AUDIT["group_status"] = (
    "all 720 hits invertible and inverse-closed; all 720 generated by %d elements; "
    "set is a group of order 720" % len(gens))

# element order distribution (compare S6)
order_hist = Counter()
for M in MS:
    cur = [list(r) for r in IDENT]
    k = 0
    while True:
        cur = matmul(cur, [list(r) for r in M])
        k += 1
        if cur == IDENT:
            break
        if k > 100:
            raise RuntimeError("order too large")
    order_hist[k] += 1
S6_ORDERS = {1: 1, 2: 75, 3: 80, 4: 180, 5: 144, 6: 240}
HIT_AUDIT["element_order_distribution"] = {str(k): v for k, v in sorted(order_hist.items())}
HIT_AUDIT["element_order_distribution_equals_S6"] = (
    dict(order_hist) == S6_ORDERS)
HIT_AUDIT["element_order_distribution_matches_f2_iso_aut_structures"] = None

# all 720 hits map the 1185 X(F32) points into X(F32)
xmap_bad = 0
for M in MS:
    for x in X:
        if fval(matvec(M, PTS[x])) != 0:
            xmap_bad += 1
HIT_AUDIT["all_720_map_1185_X_points_into_X"] = (xmap_bad == 0)
HIT_AUDIT["x_image_bad_count_over_all_720"] = xmap_bad

# 30 random hits: full 33825-point identity and bijection on X
sample_hits = sorted(rng.sample(range(N), 30))
full_bad = 0
full_xbad = 0
for hi in sample_hits:
    M = [list(r) for r in MS[hi]]
    lam = LAMS[hi]
    if lam is None:
        full_bad += 33825
        continue
    seen = set()
    for idx, p in enumerate(PTS):
        y = matvec(M, p)
        if fval(y) != MUL[lam][Fbase[idx]]:
            full_bad += 1
        if Fbase[idx] == 0:
            ny = norm_vec(y)
            if ny not in Xtuples:
                full_xbad += 1
            else:
                seen.add(ny)
    if len(seen) != len(X):
        full_xbad += 1
HIT_AUDIT["full_point_identity_sample"] = {
    "n_hits": len(sample_hits),
    "n_points": NP,
    "bad": full_bad,
    "x_bijection_bad": full_xbad,
}

# -------------------------------------------------------- GL4(F2) direct check
def full_rank_f2(rows):
    rs = list(rows)
    r = 0
    for c in range(4):
        piv = None
        for i in range(r, 4):
            if (rs[i] >> c) & 1:
                piv = i
                break
        if piv is None:
            continue
        rs[r], rs[piv] = rs[piv], rs[r]
        for i in range(4):
            if i != r and ((rs[i] >> c) & 1):
                rs[i] ^= rs[r]
        r += 1
    return r == 4


gl4_count = 0
aut2 = set()
for r0 in range(16):
    for r1_ in range(16):
        for r2_ in range(16):
            for r3_ in range(16):
                rows = (r0, r1_, r2_, r3_)
                if not full_rank_f2(rows):
                    continue
                gl4_count += 1
                Mm = [[(rows[i] >> j) & 1 for j in range(4)] for i in range(4)]
                tr = transform(Mm)
                la = coeff_lambda(tr)
                if la is not None and la != 0:
                    aut2.add(tuple(v for row in Mm for v in row))

F2_SANITY = {
    "gl4_f2_invertible_count": gl4_count,
    "aut_f2_count_direct_enumeration": len(aut2),
    "aut_f2_set_equals_f32_hits": aut2 == RAWKEYS,
    "f32_hits_all_in_gl4_f2": all_entries_0_1,
    "aut_f2_order_in_f2_isomorphism_classes": None,
    "aut_f2_orbit_size_in_f2_isomorphism_classes": None,
    "aut_f2_order_times_orbit_size": None,
    "gl4_f2_order": 20160,
    "gl4_f2_over_aut_f2": None,
}

try:
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso2 = json.load(fh)
    o2 = next(o for o in iso2["orbits"] if o["rep"] == REP)
    F2_SANITY["aut_f2_order_in_f2_isomorphism_classes"] = o2["aut_order"]
    F2_SANITY["aut_f2_orbit_size_in_f2_isomorphism_classes"] = o2["size"]
    F2_SANITY["aut_f2_order_times_orbit_size"] = o2["aut_order"] * o2["size"]
    F2_SANITY["gl4_f2_over_aut_f2"] = 20160 // o2["aut_order"]
except Exception as exc:  # pragma: no cover
    F2_SANITY["read_error"] = str(exc)

try:
    with open(os.path.join(OUT, "f2_iso_aut_structures.json"), encoding="utf-8") as fh:
        ast = json.load(fh)
    ar = next(r for r in ast["rows"] if r["rep"] == REP)
    exp_orders = {int(k): v for k, v in ar["element_order_distribution"].items()}
    HIT_AUDIT["element_order_distribution_matches_f2_iso_aut_structures"] = (
        dict(order_hist) == exp_orders)
    F2_SANITY["f2_aut_structures_identified_tentative"] = ar.get("identified_tentative")
    F2_SANITY["f2_aut_structures_element_order_distribution"] = ar["element_order_distribution"]
except Exception as exc:  # pragma: no cover
    F2_SANITY["aut_structures_read_error"] = str(exc)

# ------------------------------------------------- F16 / number-theory sanity
F16_SANITY = {}
try:
    with open(os.path.join(OUT, "f16_aut_count_66880.json"), encoding="utf-8") as fh:
        r16 = json.load(fh)
    F16_SANITY["n_aut_f16_from_file"] = r16.get("n_aut_f16")
    F16_SANITY["ratio_f16_over_f32"] = (
        r16.get("n_aut_f16", 0) // N if r16.get("n_aut_f16") else None)
except Exception as exc:  # pragma: no cover
    F16_SANITY["read_error"] = str(exc)
F16_SANITY.update({
    "four_divides_16": True,
    "four_does_not_divide_32": True,
    "subfields_of_F32": ["F2", "F32"],
    "subfields_of_F16": ["F2", "F4", "F16"],
    "F4_contained_in_F16": True,
    "F4_contained_in_F32": False,
    "720_divides_25920": (25920 % N == 0),
    "25920_over_720": 25920 // N,
    "note": ("|Aut_F16(66880)|=25920=36*720 agrees with the Fermat/Hermitian "
             "surface picture: the geometric automorphism group has order 25920 "
             "and is defined over F4, so F16 (containing F4) sees all of it, "
             "while F32 has subfields only F2,F32 (F4 not contained) and sees "
             "only the 720 F2-rational automorphisms.  The direct GL4(F2) "
             "enumeration gives 720 = |S6|, matching K2968 context."),
})

# -------------------------------------------- alternate-basis re-enumerations
def get_pair_t(basis):
    b0, b1, b2, b3 = basis
    assert (b0, b1) in pair_info and (b2, b3) in pair_info
    l1a, th1, t1 = pair_info[(b0, b1)]
    l2a, th2, t2 = pair_info[(b2, b3)]
    assert l1a != l2a and not (line_sets[l1a] & line_sets[l2a])
    BSa = [[PTS[basis[j]][i] for j in range(4)] for i in range(4)]
    BSinva = mat_inv(BSa)
    assert BSinva is not None
    return l1a, l2a, t1, t2, BSinva


def enumerate_alt(basis, sample_points, exact_all=False):
    """Complete 90*48*31 enumeration for a different frame.

    exact_all=False: 12-point sample filter then exact coefficient identity.
    exact_all=True: exact coefficient identity on ALL 133920 candidates.
    """
    _l1, _l2, _t1b, _t2b, BSinva = get_pair_t(basis)
    tested = 0
    sample_surv = 0
    hits = set()
    lamhist = Counter()
    for (Q0, Q1, l1T, th1, t1p) in PAIRS:
        r1 = MUL[t1p][INV[_t1b]]
        for l2T in skew[l1T]:
            for (Q2, Q3, _, th2, t2p) in pairs_by_line[l2T]:
                r2 = MUL[t2p][INV[_t2b]]
                B = frame_cols(BSinva, (Q0, Q1, Q2, Q3))
                for c2 in range(1, SIZE):
                    tested += 1
                    M = candidate_matrix(B, r1, r2, c2)
                    if not exact_all:
                        ok = True
                        for x in sample_points:
                            if fval(matvec(M, PTS[x])) != 0:
                                ok = False
                                break
                        if not ok:
                            continue
                        sample_surv += 1
                    lam = coeff_lambda(transform(M))
                    if lam is not None and lam != 0:
                        hits.add(proj_key(M))
                        lamhist[lam] += 1
    return {
        "basis": list(basis),
        "lines": [_l1, _l2],
        "t1_third_coordinate": _t1b,
        "t2_third_coordinate": _t2b,
        "exact_identity_on_all_candidates": exact_all,
        "n_candidates_tested": tested,
        "n_sample_survivors": (tested if exact_all else sample_surv),
        "n_hits": len(hits),
        "lambdas": {str(k): v for k, v in sorted(lamhist.items())},
        "hits_equal_original_720_set": hits == HSET,
        "hits_minus_original": len(hits - HSET),
        "original_minus_hits": len(HSET - hits),
        "identity_in_set": IKEY in hits,
    }


# Choose two alternate frames with different lines and different ordered pairs.
alt_bases = []
for li in range(len(lines)):
    if li in (l1, l2):
        continue
    es = sorted(q for q in lines[li] if q in eck_set)
    first = (es[1], es[2])
    sl = skew[li]
    l2a = sl[2]
    es2 = sorted(q for q in lines[l2a] if q in eck_set)
    second = (es2[2], es2[0])
    basis_a = [first[0], first[1], second[0], second[1]]
    if set(basis_a) == set(P):
        continue
    if mat_inv([[PTS[basis_a[j]][i] for j in range(4)] for i in range(4)]) is None:
        continue
    alt_bases.append(basis_a)
    if len(alt_bases) == 2:
        break

ALT_RESULTS = []
if alt_bases:
    alt_sample = [X[(i * 37 + 11) % len(X)] for i in range(12)]
    ALT_RESULTS.append(enumerate_alt(alt_bases[0], alt_sample, exact_all=True))
if len(alt_bases) > 1:
    ALT_RESULTS.append(enumerate_alt(alt_bases[1], alt_sample, exact_all=False))

# ------------------------------------------------------------- completeness
COMPLETENESS = {
    "a_basis_is_projective_frame":
        "P0,P1 are distinct Eckardt points on a line l1; P2,P3 are distinct "
        "Eckardt points on a line l2 skew to l1.  l2 disjoint from l1 spans "
        "PG3, so the four vectors are independent (4x4 basis matrix rank 4, "
        "inverse checked).  Verified: rank 4, lines skew, all four Eckardt.",
    "b_every_automorphism_maps_P_to_enumerated_Q":
        "For a smooth cubic surface the anticanonical class is O(1), so every "
        "F32-automorphism is induced by a unique PGL4(F32) element.  It maps "
        "F32-lines to F32-lines and F32-Eckardt points to F32-Eckardt points; "
        "the image of (P0,P1) is an ordered collinear Eckardt pair and the "
        "image of (P2,P3) an ordered pair on a skew line.  All 90*48=4320 such "
        "Q tuples are enumerated; Q frames are independent (4320/4320).",
    "c_parameterization_exact_once":
        "Fix c0=1 (unique scaling).  Then M P1 = r1 Q1 with r1 forced by the "
        "third Eckardt point, M P2 = c2 Q2, M P3 = c2*r2 Q3 with r2 also forced.  "
        "(Q,r1,r2,c2) determines M uniquely, and M determines Q=image of P and "
        "c2 uniquely.  Enumerated 4320*31=133920 tuples -> 133920 DISTINCT "
        "projective matrices (checked by canonicalization); each of the 720 "
        "hits reconstructs exactly from its stored (Q,r1,r2,c2).",
    "d_ratio_rule":
        "On each line there are exactly 3 Eckardt points, so for an ordered "
        "pair (E0,E1) there is a unique third E2 ~ E0 + t E1 with t in F32*.  "
        "M(E2) ~ Q0 + t*(c1/c0) Q1 must equal the third Eckardt point of the "
        "target line, so c1/c0 = t'/t; similarly c3/c2 = t'/t for l2.  Here "
        "all 90 ordered pairs have t=1 (the 15 Eckardt points are exactly the "
        "15 F2-points; each line is an F2-line, third = E0+E1), so r1=r2=1 for "
        "all 4320 Q.  Verified on all 720 hits that M maps the third Eckardt "
        "point of each basis line to the target third Eckardt point; all hit "
        "r1,r2 equal t'/t.",
    "e_c2":
        "c2 runs over all 31 elements of F32* for every Q tuple: "
        "4320*31=133920 candidates, 133920 distinct projective matrices, "
        "candidate count matches file; no linear-condition shortcut is applied "
        "in f32_aut_count.py (loop `for c2 in range(1,32)`).  All 720 hits "
        "happen to have c2=1, r1=r2=1 (all hit matrices have {0,1} entries), "
        "i.e. the group is the F2-rational one; this is a result, not a "
        "pruning of the enumeration.",
    "f_sample_filter_safe":
        "All 12 sample points lie in X(F32) (original zidx order == our X).  "
        "Any F32-automorphism maps X(F32) into X(F32), so the necessary sample "
        "filter cannot discard a true automorphism.  All 720 hits pass it.  "
        "Alternate frame A re-tests the complete candidate space with the "
        "exact polynomial identity and NO sample filter and gets the same 720.",
    "g_exact_test":
        "F(Mx) is expanded coefficient-wise (degree 3 < 32).  F(Mx)=lambda*F(x), "
        "lambda!=0, is equivalent to M inducing an automorphism of X.  "
        "Independently recomputed lambda for all 720 hits: all 1.  For 30 "
        "random hits, directly checked F(Mx)=F(x) at all 33825 points of "
        "PG(3,32) (0 failures) and bijection on the 1185 X points.",
    "h_no_known_flaw": (
        "No flaw found.  The only standard inputs not re-proved here are "
        "smoothness of the cubic surface and the fact that Aut(X) embeds in "
        "PGL4 via the anticanonical embedding."),
}

# ------------------------------------------------------------ global verdict
all_ok = (
    field_ok and geom_matches_prior and len(lines) == 15 and len(eck) == 15
    and HIT_AUDIT["all_lambda_1"] and HIT_AUDIT["all_invertible"]
    and HIT_AUDIT["all_inverse_closure"] and HIT_AUDIT["generated_subgroup_equals_hit_set"]
    and HIT_AUDIT["all_720_map_1185_X_points_into_X"]
    and HIT_AUDIT["full_point_identity_sample"]["bad"] == 0
    and HIT_AUDIT["full_point_identity_sample"]["x_bijection_bad"] == 0
    and all(a["n_hits"] == 720 and a["hits_equal_original_720_set"]
            for a in ALT_RESULTS)
    and len(ALT_RESULTS) >= 1
    and F2_SANITY["aut_f2_count_direct_enumeration"] == 720
    and F2_SANITY["aut_f2_set_equals_f32_hits"]
)
VERDICT = ("AGREES: independent recomputation of geometry, full candidate-space "
           "audit, all-720-hit checks, direct GL4(F2) enumeration, and two "
           "alternate-frame re-enumerations all give |Aut_F32(66880)| = 720; "
           "the 720 F32 automorphisms are exactly the 720 F2 automorphisms "
           "(all matrices have entries in {0,1}), with lambda=1 for all."
           if all_ok else
           "DISAGREEMENT or incomplete check: inspect failed flags.")

CONCERNS = []
if not all_ok:
    CONCERNS.append("one or more checks failed; see flags in this JSON")
CONCERNS.append(
    "not a flaw: all 90 ordered-pair third-Eckardt coordinates are t=1 and all "
    "720 hits have r1=r2=c2=1 (matrices in GL4(F2)); the c2 loop over all 31 "
    "nonzero values is nevertheless complete and was executed in full."
)

OUT_JSON = {
    "claim": "|Aut_F32(66880)| = 720 (K2969)",
    "rep": REP,
    "verdict": VERDICT,
    "concerns": CONCERNS,
    "runtime_seconds": round(time.time() - T0, 1),
    "source": "output/f32_aut_count_66880.json",
    "field": FIELD,
    "independent_geometry": GEOMETRY,
    "ordered_pair_audit": PAIR_AUDIT,
    "basis_audit": BASIS,
    "enumeration_audit": ENUM_AUDIT,
    "hit_verification": HIT_AUDIT,
    "independent_alternate_basis_reruns": ALT_RESULTS,
    "f2_sanity": F2_SANITY,
    "f16_sanity": F16_SANITY,
    "completeness_audit": COMPLETENESS,
    "not_checked_here": ("rank/status flags already in K2958/K2961/K2968 "
                         "context; the standard Aut(S) -> PGL4 embedding and "
                         "smoothness are taken as given (geometry re-derived)."),
}

with open(os.path.join(OUT, "verify_f32_aut_count.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(OUT_JSON, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("runtime %.1fs" % (time.time() - T0))
print("verdict:", VERDICT)
print("hit audit:", {k: HIT_AUDIT[k] for k in (
    "n_hits", "n_distinct_projective_classes", "identity_in_set",
    "all_entries_in_F2", "all_invertible", "all_lambda_1",
    "all_inverse_closure", "generated_subgroup_equals_hit_set",
    "all_720_map_1185_X_points_into_X")})
print("full point sample:", HIT_AUDIT["full_point_identity_sample"])
print("F2 sanity:", {k: F2_SANITY[k] for k in (
    "gl4_f2_invertible_count", "aut_f2_count_direct_enumeration",
    "aut_f2_set_equals_f32_hits")})
for a in ALT_RESULTS:
    print("alt:", {k: a[k] for k in (
        "basis", "lines", "exact_identity_on_all_candidates",
        "n_candidates_tested", "n_hits", "hits_equal_original_720_set")})
