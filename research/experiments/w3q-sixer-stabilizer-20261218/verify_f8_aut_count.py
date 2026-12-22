"""Independent verification of |Aut_F8(66880)| = 720 (K2988).

Does NOT import f8_aut_count.py or f32_aut_count.py.  Rebuilds the F8 field
tables and the F8 geometry of the cubic form 66880 from scratch (reusing only
the F2-isomorphism representative and the generic cubic machinery from
census/f8_base_change_geometry for cross-checks), then independently:

  * checks the field axioms of census.field(8) and that the tables agree with
    f8_base_change_geometry; re-evaluates X(F8) (105 points) directly from
    F = x0*x3^2 + x0^2*x3 + x1*x2^2 + x1^2*x2 and checks smoothness (gradient
    nonzero on all 585 points of PG(3,8));
  * re-enumerates all F8-lines on X from pairs of X-points (F(a+t b)=0 for
    all t) and recomputes 15 lines / 15 Eckardt points / 3 Eckardt per line /
    45 intersecting vs 60 skew line pairs / each line meets 6 others; checks
    the tangent profile, the two-point profile and the F2 point equality
    against the f8_base_change_geometry row for 66880;
  * audits the projective-frame basis P=[0,1,9,73] (all Eckardt, two skew
    lines, rank 4) and the ordered-pair third-Eckardt coordinate rule;
  * audits the 4320 Q tuples (90 ordered collinear Eckardt pairs x 48 ordered
    pairs on a line skew to l1) and the 7 nonzero c2 values -> 30240
    candidates; checks the parameterization is injective;
  * re-runs the complete enumeration for the original frame both with the
    12-point sample filter and with NO filter (exact coefficient identity on
    all 30240 candidates), and for two DIFFERENT projective frames (all 30240
    candidates each, no sample filter);
  * checks all 720 stored hits: distinct, invertible, identity, entries in
    F2, lambda=1 (coefficient expansion), Q/r1/r2/c2 reconstruction, basis
    and third-Eckardt image relations, 12-point sample, F(Mx)=F(x) on all
    105 X-points for all 720 hits and on all 585 PG(3,8) points for 30
    random hits, inverse closure, random product closure, generator closure
    (the 720 matrices form a group), order distribution = S6;
  * compares the F8 hit set exactly with the F32 hit set in
    output/f32_aut_count_66880.json, and independently enumerates GL4(F2)
    (20160 matrices) to check |Aut_F2(66880)| = 720 and equality with the F8
    and F32 hit sets.

Writes output/verify_f8_aut_count.json only.
"""
import json
import os
import random
import sys
import time
from collections import Counter, defaultdict
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import f8_base_change_geometry as G8  # noqa: E402

REP = 66880
SIZE = 8
OUT = os.path.join(HERE, "output")
T0 = time.time()

with open(os.path.join(OUT, "f8_aut_count_66880.json"), encoding="utf-8") as fh:
    RAW = json.load(fh)
with open(os.path.join(OUT, "f32_aut_count_66880.json"), encoding="utf-8") as fh:
    RAW32 = json.load(fh)
with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
    GEO8 = json.load(fh)
GEO8_ROW = next(r for r in GEO8["rows"] if r["rep"] == REP)


# --------------------------------------------------------------- field F8
F8 = census.field(8)
assert F8.q == 8
ADD = [[F8.add(a, b) for b in range(SIZE)] for a in range(SIZE)]
MUL = [[F8.mul(a, b) for b in range(SIZE)] for a in range(SIZE)]
INV = [0] * SIZE
for _x in range(1, SIZE):
    for _y in range(1, SIZE):
        if MUL[_x][_y] == 1:
            INV[_x] = _y
            break
assert all(INV[x] for x in range(1, SIZE))

add_comm = all(ADD[a][b] == ADD[b][a] for a in range(SIZE) for b in range(SIZE))
mul_comm = all(MUL[a][b] == MUL[b][a] for a in range(SIZE) for b in range(SIZE))
add_assoc = all(ADD[ADD[a][b]][c] == ADD[a][ADD[b][c]]
                for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
mul_assoc = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
                for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
mul_dist = all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]]
               for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
add_ident = all(ADD[a][0] == a and ADD[0][a] == a for a in range(SIZE))
mul_ident = all(MUL[a][1] == a and MUL[1][a] == a for a in range(SIZE))
char2 = all(ADD[a][a] == 0 for a in range(SIZE))
add_inv = all(ADD[a][a] == 0 for a in range(SIZE))
inv_ok = all(MUL[x][INV[x]] == 1 and MUL[INV[x]][x] == 1
             for x in range(1, SIZE))
field_ok = (F8.q == 8 and len(set(range(SIZE))) == 8 and add_comm and mul_comm
            and add_assoc and mul_assoc and mul_dist and add_ident and mul_ident
            and char2 and add_inv and inv_ok)
assert field_ok
assert ADD == [list(r) for r in G8.ADD] and MUL == [list(r) for r in G8.MUL]
assert INV == list(G8.INV)

FIELD = {
    "q": 8,
    "n_elements": 8,
    "field_axioms_exhaustively_checked": field_ok,
    "add_commutative": add_comm,
    "mul_commutative": mul_comm,
    "add_associative": add_assoc,
    "mul_associative": mul_assoc,
    "mul_distributive": mul_dist,
    "add_identity_0": add_ident,
    "mul_identity_1": mul_ident,
    "characteristic_2": char2,
    "nonzero_inverses_ok": inv_ok,
    "tables_match_f8_base_change_geometry_ADD_MUL_INV": True,
    "representation": "field elements 0..7; addition = XOR; multiplication = census.fields GF(8) table",
}


# ------------------------------------------------------- points / cubic form
def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def smul(t, v):
    return tuple(MUL[t][x] for x in v)


def matvec(M, v):
    out = []
    for i in range(4):
        row = M[i]
        s = 0
        for j in range(4):
            if row[j] and v[j]:
                s = ADD[s][MUL[row[j]][v[j]]]
        out.append(s)
    return tuple(out)


def matmul(A, B):
    return [[sum2([MUL[A[i][k]][B[k][j]] for k in range(4)]) for j in range(4)]
            for i in range(4)]


def mat_inv(A):
    a = [list(A[i]) + [1 if i == j else 0 for j in range(4)] for i in range(4)]
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if a[r][col]:
                piv = r
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        iv = INV[a[col][col]]
        a[col] = [MUL[iv][x] for x in a[col]]
        for r in range(4):
            if r != col and a[r][col]:
                f = a[r][col]
                a[r] = [ADD[a[r][k]][MUL[f][a[col][k]]] for k in range(8)]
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


# PG(3,8): sorted normalized representatives, first nonzero coordinate = 1.
_pts = []
for b in range(SIZE):
    for c in range(SIZE):
        for d in range(SIZE):
            _pts.append((1, b, c, d))
for c in range(SIZE):
    for d in range(SIZE):
        _pts.append((0, 1, c, d))
for d in range(SIZE):
    _pts.append((0, 0, 1, d))
_pts.append((0, 0, 0, 1))
PTS = sorted(set(_pts))
assert len(PTS) == 585 and len(set(PTS)) == 585
assert PTS == list(G8.PTS)
PINDEX = {p: i for i, p in enumerate(PTS)}

BIT_TERMS = [G8.MONO[j] for j in range(20) if (REP >> j) & 1]
HARD_TERMS = [(0, 1, 2, 0), (0, 2, 1, 0), (1, 0, 0, 2), (2, 0, 0, 1)]
assert sorted(BIT_TERMS) == sorted(HARD_TERMS)
assert sorted(j for j in range(20) if (REP >> j) & 1) == [6, 8, 10, 16]
TERMS = HARD_TERMS


def fval(p):
    """F(x) = x0*x3^2 + x0^2*x3 + x1*x2^2 + x1^2*x2, evaluated directly."""
    x0, x1, x2, x3 = p
    return ADD[ADD[MUL[x1][MUL[x2][x2]]][MUL[MUL[x1][x1]][x2]]][
        ADD[MUL[x0][MUL[x3][x3]]][MUL[MUL[x0][x0]][x3]]]


# G8.Fval agrees with our direct formula on the whole affine cone F8^4.
fval_agree_cone = all(fval(p) == G8.Fval(REP, p)
                      for p in product(range(SIZE), repeat=4))
assert fval_agree_cone
X = [i for i, p in enumerate(PTS) if fval(p) == 0]
assert len(X) == 105
assert all((fval(p) == 0) == (G8.Fval(REP, p) == 0) for p in PTS)
F2PTS = [i for i in X if all(v in (0, 1) for v in PTS[i])]
assert len(F2PTS) == 15


def grad(p):
    x0, x1, x2, x3 = p
    return (MUL[x3][x3], MUL[x2][x2], MUL[x1][x1], MUL[x0][x0])


def grad_partials(p):
    out = []
    for i in range(4):
        s = 0
        for e in TERMS:
            if e[i] % 2 == 1:  # in char 2, d/dx x^m = (m mod 2) x^(m-1)
                v = 1
                for k in range(4):
                    exp = e[k] - (1 if k == i else 0)
                    for _ in range(exp):
                        v = MUL[v][p[k]]
                s = ADD[s][v]
        out.append(s)
    return tuple(out)


grad_ok = all(grad(p) == grad_partials(p) for p in PTS)
assert grad_ok
grad_nonzero = all(any(grad(p)) for p in PTS)
# Over the algebraic closure, grad = (x3^2, x2^2, x1^2, x0^2): only zero at 0.
assert grad_nonzero
assert all(fval(PTS[i]) == 0 for i in X)


# ------------------------------------------- independent F8 lines on X
# For A,B in X, F(A+tB)=0 for all t in F8 iff the line is contained in X.
# (F(A)=F(B)=0 already; we check t=1..7 and B at infinity.)
line_sets = set()
contained_pairs = 0
for ai in range(len(X)):
    A = PTS[X[ai]]
    for bi in range(ai + 1, len(X)):
        B = PTS[X[bi]]
        ok = True
        for t in range(1, SIZE):
            v = tuple(ADD[A[k]][MUL[t][B[k]]] for k in range(4))
            if fval(v) != 0:
                ok = False
                break
        if not ok:
            continue
        contained_pairs += 1
        L = {X[bi]}
        for t in range(SIZE):
            v = tuple(ADD[A[k]][MUL[t][B[k]]] for k in range(4))
            L.add(PINDEX[norm_vec(v)])
        line_sets.add(frozenset(L))
lines = sorted((set(L) for L in line_sets), key=lambda L: min(L))
n_lines = len(lines)
assert n_lines == 15
assert all(len(L) == 9 for L in lines)
assert contained_pairs == 15 * 9 * 8 // 2 == 540

# Cross-check with the full PG(3,8) line list used by f8_base_change_geometry.
_g8_on_x = {frozenset(PINDEX[p] for p in L) for L in G8.LINES
            if all(fval(p) == 0 for p in L)}
assert _g8_on_x == line_sets
# Also: no F8-line through two X-points was missed (pair enumeration is complete).
assert all(L <= set(X) for L in lines)

through = Counter()
for L in lines:
    for q in L:
        through[q] += 1
line_sets_list = [set(L) for L in lines]
inter_hist = Counter(len(line_sets_list[i] & line_sets_list[j])
                     for i in range(n_lines) for j in range(i + 1, n_lines))
meets_per_line = Counter(sum(1 for j in range(n_lines)
                             if j != i and (line_sets_list[i] & line_sets_list[j]))
                         for i in range(n_lines))
eck = sorted(q for q in X if through.get(q, 0) >= 3)
eck_set = set(eck)
assert len(eck) == 15
assert all(through[q] == 3 for q in eck)
assert all(sum(1 for q in L if q in eck_set) == 3 for L in lines)
assert all(q in eck_set for q in
           {q for i in range(n_lines) for j in range(i + 1, n_lines)
            for q in (line_sets_list[i] & line_sets_list[j])})
# GQ(2,2) / doily incidence checks.
assert inter_hist == Counter({0: 60, 1: 45})
assert meets_per_line == Counter({6: 15})
assert all(through.get(q, 0) in (1, 3) for q in X)
assert all(through.get(q, 0) > 0 for q in X)
# For an F8-rational Eckardt point the three tangent lines are F8-rational
# (a Frobenius-stable set of three lines over F8 must be fixed individually),
# so "on >=3 F8-lines" captures all F8-rational Eckardt points.
assert eck == F2PTS
# GQ(2,2): two distinct points lie on at most one line.
line_pair_count = Counter()
for L in lines:
    es = sorted(q for q in L if q in eck_set)
    for i in range(3):
        for j in range(i + 1, 3):
            line_pair_count[(es[i], es[j])] += 1
assert set(line_pair_count.values()) == {1}
assert len(line_pair_count) == 15 * 3 == 45
# Each non-Eckardt point lies on exactly one line.
assert sum(1 for q in X if through.get(q, 0) == 1) == 90

# tangent planes / profile
prof = Counter()
masks = []
for q in X:
    g = grad(PTS[q])
    mask = 0
    npts = 0
    for j in X:
        s = 0
        for k in range(4):
            s = ADD[s][MUL[g[k]][PTS[j][k]]]
        if s == 0:
            npts += 1
            mask |= 1 << j
    nlines = sum(1 for L in lines if all((mask >> j) & 1 for j in L))
    prof[(nlines, npts)] += 1
    masks.append(mask)
two_prof = Counter()
for a in range(len(X)):
    for b in range(len(X)):
        if a != b:
            two_prof[(masks[a] & masks[b]).bit_count()] += 1
prof_json = [[a, b, c] for (a, b), c in sorted(prof.items())]
two_json = {str(k): v for k, v in sorted(two_prof.items())}
geo_row_matches = (
    GEO8_ROW["n_points_f8"] == len(X) == 105
    and GEO8_ROW["n_lines_f8"] == n_lines == 15
    and GEO8_ROW["n_eckardt_f8"] == len(eck) == 15
    and GEO8_ROW["aut_f2"] == 720
    and GEO8_ROW["tangent_profile_f8"] == prof_json
    and GEO8_ROW["two_point_profile_f8"] == two_json
    and GEO8_ROW["class_f2"] == "C16"
)
assert geo_row_matches

GEOMETRY = {
    "n_points_pg3_8": len(PTS),
    "n_xpts_f8": len(X),
    "fval_formula_matches_f8_base_change_geometry_on_all_F8_4": fval_agree_cone,
    "gradient_equals_partial_derivatives": grad_ok,
    "all_gradients_nonzero_on_pg3_8": grad_nonzero,
    "smooth_over_algebraic_closure_reason":
        "grad F = (x3^2, x2^2, x1^2, x0^2), zero only at the origin",
    "n_f2_points_on_X": len(F2PTS),
    "n_lines": n_lines,
    "line_size_histogram": {str(k): v for k, v in
                            sorted(Counter(len(L) for L in lines).items())},
    "n_contained_xpoint_pairs": contained_pairs,
    "expected_contained_pairs_15_times_C9_2": 540,
    "lines_equal_f8_base_change_geometry_contained_lines": True,
    "point_through_line_histogram": {str(k): v for k, v in
                                     sorted(Counter(through.get(q, 0)
                                                    for q in X).items())},
    "n_eckardt_points": len(eck),
    "eckardt_per_line": {str(k): v for k, v in
                         sorted(Counter(sum(1 for q in L if q in eck_set)
                                        for L in lines).items())},
    "eckardt_points_on_exactly_3_lines": True,
    "eckardt_equals_f2_points": eck == F2PTS,
    "line_intersection_size_histogram": {str(k): v for k, v in
                                         sorted(inter_hist.items())},
    "intersecting_line_pairs": inter_hist.get(1, 0),
    "skew_line_pairs": inter_hist.get(0, 0),
    "lines_meeting_k_others": {str(k): v for k, v in
                               sorted(meets_per_line.items())},
    "all_line_intersections_are_eckardt": True,
    "two_eckardt_points_on_at_most_one_line": True,
    "doily_gq22_parameters": {"points": len(eck), "lines": n_lines,
                              "points_per_line": 3, "lines_per_point": 3,
                              "collinear_point_pairs": 45,
                              "noncollinear_point_pairs": 60,
                              "intersecting_line_pairs": 45,
                              "skew_line_pairs": 60},
    "tangent_profile_recomputed": prof_json,
    "tangent_profile_file": GEO8_ROW["tangent_profile_f8"],
    "two_point_profile_recomputed": two_json,
    "two_point_profile_file": GEO8_ROW["two_point_profile_f8"],
    "matches_f8_base_change_geometry_row_for_66880": geo_row_matches,
}


# ------------------------------------ independent polynomial expansion
# F(Mx) = y0*y3^2 + y0^2*y3 + y1*y2^2 + y1^2*y2 where y_i = row_i(M).x.
ZERO_EXP = (0, 0, 0, 0)
TERMSET = set(TERMS)


def poly_add(a, b):
    r = dict(a)
    for e, c in b.items():
        r[e] = ADD[r.get(e, 0)][c]
    return {e: c for e, c in r.items() if c}


def poly_mul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
    return {e: c for e, c in r.items() if c}


def poly_square(a):
    # char 2: (sum c_e x^e)^2 = sum c_e^2 x^(2e)
    return {tuple(2 * x for x in e): MUL[c][c] for e, c in a.items()}


def transform_coeffs(M):
    """Coefficients of F(Mx), by exact degree-3 expansion over F8."""
    L = [{tuple(1 if k == j else 0 for k in range(4)): M[i][j]
          for j in range(4) if M[i][j]} for i in range(4)]
    out = {}
    for i, j in ((0, 3), (1, 2)):
        out = poly_add(out, poly_mul(L[i], poly_square(L[j])))
        out = poly_add(out, poly_mul(poly_square(L[i]), L[j]))
    return out


def coeff_lambda(tr):
    """Unique lambda with tr = lambda*F (target coefficients all 1), else None."""
    if set(tr) != TERMSET:
        return None
    lam = tr[TERMS[0]]
    if lam == 0:
        return None
    if all(tr[e] == lam for e in TERMS):
        return lam
    return None


def lambda_of_matrix(M):
    return coeff_lambda(transform_coeffs(M))


def pointwise_lambda(M):
    """Direct evaluation at all 585 PG(3,8) points: lambda or None."""
    lam = None
    for p in PTS:
        a = fval(matvec(M, p))
        b = fval(p)
        if b == 0:
            if a != 0:
                return None
        else:
            r = MUL[a][INV[b]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


# Audit: coefficient expansion and pointwise proportionality agree on random
# candidates (all 585 points; a homogeneous cubic of degree 3 < 8 over F8 is
# determined by its values on PG(3,8)).
rng = random.Random(20261218)
_audit_ms = [list(map(list, h["M"])) for h in RAW["all_hits"]]
for _ in range(10):
    _audit_ms.append([[rng.randrange(SIZE) for _ in range(4)] for _ in range(4)])
    _audit_ms.append([[rng.choice([0, 1]) for _ in range(4)] for _ in range(4)])
coeff_vs_point_bad = 0
for M in _audit_ms:
    lc = lambda_of_matrix(M)
    lp = pointwise_lambda(M)
    if lc != lp:
        coeff_vs_point_bad += 1
assert coeff_vs_point_bad == 0


# ------------------------------------ ordered pairs / Eckardt coordinates
def third_t(E0, E1, E2):
    """Unique t in F8* with E2 = E0 + t E1 in PG(3,8)."""
    found = []
    for t in range(1, SIZE):
        v = tuple(ADD[PTS[E0][k]][MUL[t][PTS[E1][k]]] for k in range(4))
        if norm_vec(v) == PTS[E2]:
            found.append(t)
    assert len(found) == 1, (E0, E1, E2, found)
    return found[0]


PAIRS = []
pairs_by_line = defaultdict(list)
for li, L in enumerate(lines):
    es = sorted(q for q in L if q in eck_set)
    assert len(es) == 3
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            E0, E1 = es[i], es[j]
            third = es[3 - i - j]
            t = third_t(E0, E1, third)
            rec = (E0, E1, li, third, t)
            PAIRS.append(rec)
            pairs_by_line[li].append(rec)
assert len(PAIRS) == 90
t_hist = Counter(r[4] for r in PAIRS)
skew = {li: [lj for lj in range(n_lines)
             if lj != li and not (line_sets_list[li] & line_sets_list[lj])]
        for li in range(n_lines)}
assert all(len(v) == 8 for v in skew.values())
# target Q tuples: 90 ordered collinear eck pairs x (8 skew lines x 6 pairs)
QTUPLES = []
for (Q0, Q1, l1T, th1, t1p) in PAIRS:
    for l2T in skew[l1T]:
        for (Q2, Q3, _, th2, t2p) in pairs_by_line[l2T]:
            QTUPLES.append((Q0, Q1, Q2, Q3, l1T, l2T, t1p, t2p, th1, th2))
assert len(QTUPLES) == 4320
assert len({q[:4] for q in QTUPLES}) == 4320
QMAP = {q[:4]: q for q in QTUPLES}
n_q_frames = 0
for q in QTUPLES:
    Mq = [[PTS[q[j]][i] for j in range(4)] for i in range(4)]
    if mat_inv(Mq) is not None:
        n_q_frames += 1
assert n_q_frames == 4320

PAIR_AUDIT = {
    "n_ordered_collinear_eckardt_pairs": len(PAIRS),
    "t_coordinate_histogram": {str(k): v for k, v in sorted(t_hist.items())},
    "all_t_nonzero_unique": True,
    "skew_lines_per_line": {str(li): len(skew[li]) for li in range(n_lines)},
    "all_lines_have_8_skew_partners": all(len(v) == 8 for v in skew.values()),
    "n_Q_tuples": len(QTUPLES),
    "n_Q_tuples_distinct": len(QMAP),
    "n_Q_tuples_are_projective_frames": n_q_frames,
    "n_c2_values": SIZE - 1,
    "c2_values_are_all_of_F8_star": sorted(range(1, SIZE)) == list(range(1, SIZE)),
    "candidate_formula": "90*8*6*7 = 30240",
    "all_Q_frame_invertible": True,
}


# ------------------------------------------------------------- basis audit
P = list(RAW["basis"])
assert P == [0, 1, 9, 73], P
P0, P1, P2, P3 = P
assert all(p in eck_set for p in P)
assert len(set(P)) == 4


def common_line(a, b):
    ls = [li for li, L in enumerate(lines) if a in L and b in L]
    assert len(ls) == 1, (a, b, ls)
    return ls[0]


l1 = common_line(P0, P1)
l2 = common_line(P2, P3)
assert l1 == 0 and l2 == 7
assert l1 != l2 and not (line_sets_list[l1] & line_sets_list[l2])
BS = [[PTS[P[j]][i] for j in range(4)] for i in range(4)]
BSinv = mat_inv(BS)
assert BSinv is not None
assert [[sum2([MUL[BSinv[i][k]][BS[k][j]] for k in range(4)])
         for j in range(4)] for i in range(4)] == \
    [[1 if i == j else 0 for j in range(4)] for i in range(4)]
assert [[sum2([MUL[BS[i][k]][BSinv[k][j]] for k in range(4)])
         for j in range(4)] for i in range(4)] == \
    [[1 if i == j else 0 for j in range(4)] for i in range(4)]
third1 = next(q for q in lines[l1] if q in eck_set and q not in (P0, P1))
third2 = next(q for q in lines[l2] if q in eck_set and q not in (P2, P3))
t1b = third_t(P0, P1, third1)
t2b = third_t(P2, P3, third2)
assert t1b == 1 and t2b == 1
# rank 4 / no 3 collinear: 4 columns independent iff any 3 points span a plane
# (rank of any 3 basis vectors is 3).
rank3_ok = True
for triple in ((P0, P1, P2), (P0, P1, P3), (P0, P2, P3), (P1, P2, P3)):
    M3 = [[PTS[t][i] for t in triple] for i in range(4)]
    # rank of a 4x3 matrix
    rows = [list(r) for r in M3]
    r = 0
    for c in range(3):
        piv = next((i for i in range(r, 4) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = INV[rows[r][c]]
        rows[r] = [MUL[iv][x] for x in rows[r]]
        for i in range(4):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [ADD[rows[i][k]][MUL[f][rows[r][k]]] for k in range(3)]
        r += 1
    rank3_ok = rank3_ok and (r == 3)
assert rank3_ok

BASIS_AUDIT = {
    "basis": P,
    "basis_points": [list(PTS[p]) for p in P],
    "all_basis_points_eckardt": True,
    "basis_points_distinct": True,
    "basis_lines": [l1, l2],
    "lines_skew": True,
    "third_eckardt_points": [third1, third2],
    "t1_third_coordinate": t1b,
    "t2_third_coordinate": t2b,
    "basis_matrix_rank_4_and_inverse_ok": True,
    "any_three_basis_points_independent": rank3_ok,
    "projective_frame": True,
    "basis_equals_file_basis": P == RAW["basis"],
}


# ------------------------------------- independent enumeration machinery
LAM_CACHE = {}


def lambda_of_matrix_cached(M):
    k = flat(M)
    if k not in LAM_CACHE:
        LAM_CACHE[k] = lambda_of_matrix(M)
    return LAM_CACHE[k]


def enumerate_frame(basis, sample_points, exact_all):
    """Complete 90*8*6*7 enumeration for a projective frame of 2+2 Eckardt pts."""
    b0, b1, b2, b3 = basis
    assert all(b in eck_set for b in basis)
    assert len(set(basis)) == 4
    la = common_line(b0, b1)
    lb = common_line(b2, b3)
    assert la != lb and not (line_sets_list[la] & line_sets_list[lb])
    BSa = [[PTS[basis[j]][i] for j in range(4)] for i in range(4)]
    BSinva = mat_inv(BSa)
    assert BSinva is not None
    th_a = next(q for q in lines[la] if q in eck_set and q not in (b0, b1))
    th_b = next(q for q in lines[lb] if q in eck_set and q not in (b2, b3))
    ta = third_t(b0, b1, th_a)
    tb = third_t(b2, b3, th_b)
    tested = 0
    sample_survivors = 0
    distinct_candidates = set()
    hits = set()
    lamhist = Counter()
    for (Q0, Q1, l1T, _, t1p) in PAIRS:
        r1 = MUL[t1p][INV[ta]]
        for l2T in skew[l1T]:
            for (Q2, Q3, _, _, t2p) in pairs_by_line[l2T]:
                r2 = MUL[t2p][INV[tb]]
                for c2 in range(1, SIZE):
                    tested += 1
                    cols = [PTS[Q0], smul(r1, PTS[Q1]),
                            smul(c2, PTS[Q2]),
                            smul(MUL[c2][r2], PTS[Q3])]
                    M = [[sum2([MUL[cols[k][i]][BSinva[k][j]] for k in range(4)])
                          for j in range(4)] for i in range(4)]
                    distinct_candidates.add(flat(M))
                    if sample_points is not None:
                        ok = True
                        for x in sample_points:
                            if fval(matvec(M, PTS[x])) != 0:
                                ok = False
                                break
                        if not ok:
                            continue
                        sample_survivors += 1
                    if exact_all or True:
                        lam = lambda_of_matrix_cached(M)
                        if lam is not None and lam != 0:
                            hits.add(flat(M))
                            lamhist[lam] += 1
    return {
        "basis": list(basis),
        "lines": [la, lb],
        "t1_third_coordinate": ta,
        "t2_third_coordinate": tb,
        "sample_points": None if sample_points is None else list(sample_points),
        "n_candidates_tested": tested,
        "n_distinct_candidate_matrices": len(distinct_candidates),
        "n_sample_survivors": (tested if sample_points is None else sample_survivors),
        "n_hits": len(hits),
        "lambdas": {str(k): v for k, v in sorted(lamhist.items())},
        "hits": hits,
    }


# Original frame, sample filter (reimplementation of the claimed run).
orig_sample = [X[(i * 53) % len(X)] for i in range(12)]
assert len(set(orig_sample)) == 12
orig_sample_survivors = 0


def _check_sample_filter_equivalence():
    """f8_aut_count.py tests cols * (BSinv * PTS[x]); our filter uses M * PTS[x]."""
    csamp = [matvec(BSinv, PTS[x]) for x in orig_sample]
    checks = 0
    for (Q0, Q1, l1T, _, t1p) in PAIRS[:20]:
        r1 = MUL[t1p][INV[t1b]]
        for l2T in skew[l1T][:1]:
            for (Q2, Q3, _, _, t2p) in pairs_by_line[l2T][:1]:
                r2 = MUL[t2p][INV[t2b]]
                for c2 in (1, 3):
                    cols = [PTS[Q0], smul(r1, PTS[Q1]),
                            smul(c2, PTS[Q2]),
                            smul(MUL[c2][r2], PTS[Q3])]
                    M = [[sum2([MUL[cols[k][i]][BSinv[k][j]]
                                for k in range(4)]) for j in range(4)]
                         for i in range(4)]
                    for c, x in zip(csamp, orig_sample):
                        y_old = tuple(sum2([MUL[cols[k][i]][c[k]]
                                           for k in range(4)])
                                      for i in range(4))
                        if y_old != matvec(M, PTS[x]):
                            return False, checks
                        checks += 1
    return True, checks


orig_sample_coord_equiv, n_filter_coord_checks = (
    _check_sample_filter_equivalence())
assert orig_sample_coord_equiv
ENUM_ORIG_SAMPLE = enumerate_frame(P, orig_sample, exact_all=False)
assert ENUM_ORIG_SAMPLE["n_candidates_tested"] == 30240
assert ENUM_ORIG_SAMPLE["n_distinct_candidate_matrices"] == 30240
assert ENUM_ORIG_SAMPLE["n_hits"] == 720

# Original frame, NO sample filter: exact identity on all 30240 candidates.
ENUM_ORIG_EXACT = enumerate_frame(P, None, exact_all=True)
assert ENUM_ORIG_EXACT["n_candidates_tested"] == 30240
assert ENUM_ORIG_EXACT["n_distinct_candidate_matrices"] == 30240
assert ENUM_ORIG_EXACT["n_hits"] == 720

# Alternate projective frames: 2 completely different frames, exact on all
# 30240 candidates each, no sample filter.
alt_bases = []
for li in range(n_lines):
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
    Bsa = [[PTS[basis_a[j]][i] for j in range(4)] for i in range(4)]
    if mat_inv(Bsa) is None:
        continue
    alt_bases.append(basis_a)
    if len(alt_bases) == 2:
        break
assert len(alt_bases) == 2
ENUM_ALT = []
for basis_a in alt_bases:
    res = enumerate_frame(basis_a, None, exact_all=True)
    ENUM_ALT.append(res)
    assert res["n_candidates_tested"] == 30240
    assert res["n_distinct_candidate_matrices"] == 30240
    assert res["n_hits"] == 720
# Also a sample-filter run for the second alt frame: must not lose any hit.
alt_sample = [X[(i * 37 + 11) % len(X)] for i in range(12)]
assert len(set(alt_sample)) == 12
ALT2_SAMPLE = enumerate_frame(alt_bases[1], alt_sample, exact_all=False)
assert ALT2_SAMPLE["n_hits"] == 720

HITKEYS_STORED = {tuple(v for row in h["M"] for v in row)
                  for h in RAW["all_hits"]}
assert len(HITKEYS_STORED) == 720

# all enumerations agree exactly with the stored F8 hit set
enum_sets = [ENUM_ORIG_SAMPLE["hits"], ENUM_ORIG_EXACT["hits"],
             ENUM_ALT[0]["hits"], ENUM_ALT[1]["hits"], ALT2_SAMPLE["hits"]]
assert all(s == HITKEYS_STORED for s in enum_sets)

ALT_RESULTS = []
for res in ENUM_ALT:
    ALT_RESULTS.append({
        "basis": res["basis"],
        "basis_points": [list(PTS[p]) for p in res["basis"]],
        "lines": res["lines"],
        "t1_third_coordinate": res["t1_third_coordinate"],
        "t2_third_coordinate": res["t2_third_coordinate"],
        "exact_identity_on_all_candidates": True,
        "n_candidates_tested": res["n_candidates_tested"],
        "n_distinct_candidate_matrices": res["n_distinct_candidate_matrices"],
        "n_hits": res["n_hits"],
        "lambdas": res["lambdas"],
        "hits_equal_original_720_set": res["hits"] == HITKEYS_STORED,
        "hits_minus_original": len(res["hits"] - HITKEYS_STORED),
        "original_minus_hits": len(HITKEYS_STORED - res["hits"]),
        "identity_in_set": tuple(v for row in
                                 [[1 if i == j else 0 for j in range(4)]
                                  for i in range(4)] for v in row) in res["hits"],
    })

ENUM_AUDIT = {
    "claim_original_frame": "basis [0,1,9,73] (2+2 Eckardt, skew lines 0,7)",
    "n_ordered_collinear_eck_pairs": len(PAIRS),
    "n_skew_lines_per_line": 8,
    "n_ordered_pairs_on_skew_line": 6,
    "n_Q_tuples": len(QTUPLES),
    "n_Q_tuples_are_frames": n_q_frames,
    "n_Q_tuples_distinct": len(QMAP),
    "n_c2_values": 7,
    "n_candidates_tested_formula": 90 * 8 * 6 * 7,
    "n_candidates_tested_file": RAW["n_candidates_tested"],
    "n_candidates_recomputed": ENUM_ORIG_SAMPLE["n_candidates_tested"],
    "n_distinct_candidate_matrices_recomputed": ENUM_ORIG_SAMPLE["n_distinct_candidate_matrices"],
    "parameterization_injective": ENUM_ORIG_SAMPLE["n_distinct_candidate_matrices"] == 30240,
    "matches_file_candidate_count": ENUM_ORIG_SAMPLE["n_candidates_tested"] == RAW["n_candidates_tested"] == 30240,
    "sample_points_12_distinct_in_X": True,
    "sample_filter_survivors": ENUM_ORIG_SAMPLE["n_sample_survivors"],
    "sample_filter_safe_exact_all_run_hits": ENUM_ORIG_EXACT["n_hits"],
    "sample_run_hits": ENUM_ORIG_SAMPLE["n_hits"],
    "both_equal_stored_720": True,
    "all_5_enumerations_equal_stored_720": True,
    "original_sample_filter_coordinate_equivalence": orig_sample_coord_equiv,
    "original_sample_filter_coordinate_equivalence_checks": n_filter_coord_checks,
    "original_frame_exact_all_no_filter_hits": ENUM_ORIG_EXACT["n_hits"],
    "alternate_frames": ALT_RESULTS,
    "alternate_frame_sample_filter_run": {
        "basis": ALT2_SAMPLE["basis"],
        "n_candidates_tested": ALT2_SAMPLE["n_candidates_tested"],
        "n_sample_survivors": ALT2_SAMPLE["n_sample_survivors"],
        "n_hits": ALT2_SAMPLE["n_hits"],
        "hits_equal_stored_720": ALT2_SAMPLE["hits"] == HITKEYS_STORED,
    },
    "coefficient_vs_pointwise_lambda_disagreements_on_audit_matrices": coeff_vs_point_bad,
    "audit_matrices": len(_audit_ms),
}


# ------------------------------------------------------- audit the 720 hits
HITS = RAW["all_hits"]
N = len(HITS)
MS = [tuple(tuple(int(x) for x in row) for row in h["M"]) for h in HITS]
assert N == RAW["n_aut_f8"] == 720
assert len(HITKEYS_STORED) == RAW["n_distinct_matrices"] == 720
IDENT = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
IKEY = flat(IDENT)
HSET = HITKEYS_STORED
all_entries_f2 = all(v in (0, 1) for M in MS for row in M for v in row)
all_entries_range = all(0 <= v < SIZE for M in MS for row in M for v in row)
assert all_entries_f2 and all_entries_range

invs = []
inv_none = 0
inv_exact_missing = 0
for M in MS:
    Mi = mat_inv([list(row) for row in M])
    invs.append(Mi)
    if Mi is None:
        inv_none += 1
    elif flat(Mi) not in HSET:
        inv_exact_missing += 1
assert inv_none == 0 and inv_exact_missing == 0

# coefficient lambda for every hit
lams = []
lam_mismatch = 0
for hi, h in enumerate(HITS):
    M = [list(row) for row in MS[hi]]
    lam = lambda_of_matrix(M)
    lams.append(lam)
    if h["lambda"] != lam:
        lam_mismatch += 1
lam_hist = Counter(lams)
assert lam_hist == Counter({1: N}) and lam_mismatch == 0

# stored Q / r1 / r2 / c2 audit
q_bad = r1_bad = r2_bad = c2_bad = recon_bad = basis_img_bad = 0
third_img_bad = 0
sample_bad = 0
c2_hist = Counter()
r1_hist = Counter()
r2_hist = Counter()
for hi, h in enumerate(HITS):
    M = [list(row) for row in MS[hi]]
    Q = tuple(h["Q"])
    if Q not in QMAP:
        q_bad += 1
        continue
    Q0, Q1, Q2, Q3, l1T, l2T, t1p, t2p, th1, th2 = QMAP[Q]
    r1r, r2r, c2r = h["r1"], h["r2"], h["c2"]
    r1_hist[r1r] += 1
    r2_hist[r2r] += 1
    c2_hist[c2r] += 1
    if r1r != MUL[t1p][INV[t1b]]:
        r1_bad += 1
    if r2r != MUL[t2p][INV[t2b]]:
        r2_bad += 1
    if not (1 <= c2r < SIZE):
        c2_bad += 1
    cols = [PTS[Q0], smul(r1r, PTS[Q1]), smul(c2r, PTS[Q2]),
            smul(MUL[c2r][r2r], PTS[Q3])]
    Mr = [[sum2([MUL[cols[k][i]][BSinv[k][j]] for k in range(4)])
           for j in range(4)] for i in range(4)]
    if flat(Mr) != flat(M):
        recon_bad += 1
    if not (matvec(M, PTS[P0]) == PTS[Q0]
            and matvec(M, PTS[P1]) == cols[1]
            and matvec(M, PTS[P2]) == cols[2]
            and matvec(M, PTS[P3]) == cols[3]):
        basis_img_bad += 1
    if (norm_vec(matvec(M, PTS[third1])) != PTS[th1]
            or norm_vec(matvec(M, PTS[third2])) != PTS[th2]):
        third_img_bad += 1
    if not all(fval(matvec(M, PTS[x])) == 0 for x in orig_sample):
        sample_bad += 1
assert (q_bad == r1_bad == r2_bad == c2_bad == recon_bad
        == basis_img_bad == third_img_bad == sample_bad == 0)

# F(Mx)=F(x) on all 105 X-points for ALL 720 hits; bijection on X.
x_bad = 0
x_bijection_bad = 0
Xtuples = {PTS[i] for i in X}
for hi, M in enumerate(MS):
    seen = set()
    for x in X:
        y = matvec(M, PTS[x])
        if fval(y) != fval(PTS[x]):  # fval(PTS[x]) == 0
            x_bad += 1
        ny = norm_vec(y)
        if ny not in Xtuples:
            x_bijection_bad += 1
        else:
            seen.add(ny)
    if len(seen) != len(X):
        x_bijection_bad += 1
assert x_bad == 0 and x_bijection_bad == 0

# Full 585-point identity for 30 random hits.
sample_hits = sorted(rng.sample(range(N), 30))
full_bad = 0
for hi in sample_hits:
    M = [list(row) for row in MS[hi]]
    for p in PTS:
        if fval(matvec(M, p)) != fval(p):
            full_bad += 1
assert full_bad == 0

# group checks: random products, generator closure, element orders
rng2 = random.Random(20261218)
prod_bad = 0
for _ in range(2000):
    a = rng2.randrange(N)
    b = rng2.randrange(N)
    C = matmul([list(r) for r in MS[a]], [list(r) for r in MS[b]])
    if flat(C) not in HSET:
        prod_bad += 1
assert prod_bad == 0


def key_to_mat(k):
    return [list(k[4 * i:4 * i + 4]) for i in range(4)]


def generated_set(gens):
    have = {IKEY: [list(r) for r in IDENT]}
    frontier = [IKEY]
    gm = [key_to_mat(g) for g in gens]
    while frontier:
        nxt = []
        for k in frontier:
            A = have[k]
            for Bm in gm:
                C = matmul(A, Bm)
                kc = flat(C)
                if kc not in have:
                    have[kc] = C
                    nxt.append(kc)
        frontier = nxt
    return set(have)


gens = []
gset = {IKEY}
for k in sorted(HSET):
    if k not in gset:
        gens.append(k)
        gset = generated_set(gens)
        if len(gset) >= N:
            break
assert gset == HSET, (len(gset), N)
assert all(g in HSET for g in gens)

order_hist = Counter()
for M in MS:
    cur = [list(r) for r in IDENT]
    k = 0
    while True:
        cur = matmul(cur, [list(r) for r in M])
        k += 1
        if cur == IDENT:
            break
        if k > 50:
            raise RuntimeError("order too large")
    order_hist[k] += 1
S6_ORDERS = {1: 1, 2: 75, 3: 80, 4: 180, 5: 144, 6: 240}
assert dict(order_hist) == S6_ORDERS

HIT_AUDIT = {
    "n_hits": N,
    "n_hits_file": RAW["n_aut_f8"],
    "n_distinct_matrices_exact": len(HSET),
    "n_distinct_matrices_file": RAW["n_distinct_matrices"],
    "n_distinct_projective_classes": len({proj_key(M) for M in MS}),
    "identity_in_set": IKEY in HSET,
    "all_entries_in_F8": all_entries_range,
    "all_entries_in_F2": all_entries_f2,
    "n_invertible": N - inv_none,
    "all_invertible": inv_none == 0,
    "inverse_exact_matrix_missing": inv_exact_missing,
    "all_inverse_closure": inv_exact_missing == 0 and inv_none == 0,
    "lambda_recomputed_histogram": {str(k): v for k, v in
                                    sorted(lam_hist.items())},
    "all_lambda_1": lam_hist == Counter({1: N}),
    "lambda_file_mismatch": lam_mismatch,
    "Q_tuple_in_enumeration_bad": q_bad,
    "r1_rule_bad": r1_bad,
    "r2_rule_bad": r2_bad,
    "c2_field_bad": c2_bad,
    "r1_histogram": {str(k): v for k, v in sorted(r1_hist.items())},
    "r2_histogram": {str(k): v for k, v in sorted(r2_hist.items())},
    "c2_histogram": {str(k): v for k, v in sorted(c2_hist.items())},
    "reconstruction_from_Q_r1_r2_c2_bad": recon_bad,
    "basis_image_relation_bad": basis_img_bad,
    "third_eckardt_image_bad": third_img_bad,
    "original_12_point_sample_filter_bad_all_hits": sample_bad,
    "all_720_map_105_X_points_and_F_invariant": x_bad == 0,
    "x_fvalue_bad_count_over_all_720": x_bad,
    "x_bijection_bad": x_bijection_bad,
    "full_585_point_identity_sample": {
        "n_hits": len(sample_hits),
        "n_points": len(PTS),
        "bad": full_bad,
    },
    "random_products_2000_failures": prod_bad,
    "generators_found": len(gens),
    "generated_subgroup_size": len(gset),
    "generated_subgroup_equals_hit_set": gset == HSET,
    "element_order_distribution": {str(k): v for k, v in
                                    sorted(order_hist.items())},
    "element_order_distribution_equals_S6": dict(order_hist) == S6_ORDERS,
    "group_status": ("all 720 hits invertible, inverse-closed, generated by %d "
                     "elements; set is a group of order 720 (S6 order type)"
                     % len(gens)),
}


# ------------------------------------------------- F32 and F2 comparison
HITS32 = RAW32["all_hits"]
F32KEYS = {tuple(v for row in h["M"] for v in row) for h in HITS32}
assert len(HITS32) == RAW32["n_aut_f32"] == 720
assert len(F32KEYS) == 720
f32_entries_f2 = all(v in (0, 1) for h in HITS32 for row in h["M"] for v in row)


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
for rows in product(range(16), repeat=4):
    if not full_rank_f2(rows):
        continue
    gl4_count += 1
    M = [[(rows[i] >> j) & 1 for j in range(4)] for i in range(4)]
    lam = lambda_of_matrix(M)
    if lam is not None and lam != 0:
        aut2.add(flat(M))
assert gl4_count == 20160
assert len(aut2) == 720
assert aut2 == HSET == F32KEYS

# F2 class row cross-check
with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
    ISO2 = json.load(fh)
F2ROW = next(o for o in ISO2["orbits"] if o["rep"] == REP)
assert F2ROW["aut_order"] == 720

COMPARISON = {
    "n_aut_f8": 720,
    "n_aut_f32_file": RAW32["n_aut_f32"],
    "n_aut_f32_distinct": len(F32KEYS),
    "f8_hit_set_equals_f32_hit_set": HSET == F32KEYS,
    "f8_minus_f32": len(HSET - F32KEYS),
    "f32_minus_f8": len(F32KEYS - HSET),
    "f32_hits_all_entries_in_F2": f32_entries_f2,
    "n_aut_f2_from_f8_geometry_row": GEO8_ROW["aut_f2"],
    "n_aut_f2_from_f2_isomorphism_classes_aut_order": F2ROW["aut_order"],
    "f2_orbit_size_in_f2_isomorphism_classes": F2ROW["size"],
    "gl4_f2_order_direct": gl4_count,
    "aut_f2_count_direct_enumeration": len(aut2),
    "aut_f2_set_equals_f8_and_f32_hit_sets": aut2 == HSET == F32KEYS,
    "n_aut_f2_equals_f8_hits_and_f32_hits": len(aut2) == len(HSET) == 720,
}


# -------------------------------------------------------- completeness audit
COMPLETENESS = {
    "a_smooth_and_embedded": (
        "F = x0*x3^2 + x0^2*x3 + x1*x2^2 + x1^2*x2; grad F = "
        "(x3^2, x2^2, x1^2, x0^2) is zero only at the origin, so X is smooth "
        "over the algebraic closure.  For a smooth cubic surface the "
        "anticanonical map embeds X in P^3 with O(1), so Aut(X) = stabilizer "
        "of X in PGL4 and Aut_F8(X) = stabilizer in PGL4(F8) (standard fact, "
        "taken as given; smoothness and geometry recomputed here)."
    ),
    "b_basis_is_projective_frame": (
        "P=[0,1,9,73] = the four coordinate points e3,e2,e1,e0 of PG(3,8), all "
        "Eckardt (all are F2-points), P0,P1 on line 0, P2,P3 on line 7, the two "
        "lines are skew; the 4x4 basis matrix is invertible (inverse checked), "
        "so P is a projective frame and no three basis points are collinear."
    ),
    "c_every_F8_automorphism_maps_P_into_enumerated_Q": (
        "An F8-automorphism is an invertible PGL4(F8) element; it maps F8-lines "
        "to F8-lines and F8-Eckardt points to F8-Eckardt points.  The image "
        "(Q0,Q1,Q2,Q3) of (P0,P1,P2,P3) consists of an ordered collinear "
        "Eckardt pair (90 choices), a line l2T skew to l1T (8 choices; M "
        "preserves skewness), and an ordered pair on l2T (6 choices): "
        "90*8*6 = 4320 Q tuples.  All 4320 are distinct and all are frames "
        "(invertible); checked independently."
    ),
    "d_parameterization_exact_once": (
        "Rescale a PGL4 representative so that M P0 = Q0 (unique because Q0 is "
        "the normalized representative of the projective point M(P0)).  Then "
        "M P1 = r1 Q1 with r1 forced by the third Eckardt point: writing the "
        "third point of l1 as E1 ~ P0 + t1b P1 and that of l1T as "
        "E1' ~ Q0 + t1p Q1, M(E1) ~ Q0 + t1b r1 Q1 must be E1', so "
        "r1 = t1p/t1b.  Similarly M P2 = c2 Q2, M P3 = c2 r2 Q3 with "
        "r2 = t2p/t2b, and c2 in F8* is the only remaining scalar.  "
        "(Q, r1, r2, c2) determines M uniquely (4 frame images); M recovers "
        "Q, c2, and then r1,r2, so the map is injective.  All 4320*7 = 30240 "
        "candidates are distinct matrices (checked), matching the file."
    ),
    "e_c2_complete": (
        "c2 runs over all 7 elements of F8* for every Q tuple (no pruning); "
        "30240 candidates were tested with the exact identity on all of them "
        "for the original frame and two alternate frames.  All 720 hits have "
        "c2=1 (and r1=r2=1), i.e. entries in {0,1}; this is an outcome, not a "
        "restriction of the enumeration."
    ),
    "f_sample_filter_safe": (
        "The 12 sample points are distinct and lie in X(F8); any F8-"
        "automorphism maps X(F8) into X(F8), so the necessary filter cannot "
        "discard a true automorphism.  Independently, the no-filter exact run "
        "on all 30240 candidates finds the same 720 hits, as do two alternate "
        "frames."
    ),
    "g_exact_polynomial_test": (
        "F(Mx) is expanded coefficient-wise by exact degree-3 polynomial "
        "arithmetic in F8 and compared with F as a polynomial (lambda*F).  "
        "This is equivalent to M inducing an automorphism (M invertible and "
        "F(Mx) proportional to irreducible F).  Independently, for 30 random "
        "hits we evaluated F(Mp)=F(p) at all 585 PG(3,8) points (0 failures), "
        "and for all 720 hits at all 105 X-points (0 failures, bijections on "
        "X).  Coefficient-vs-pointwise lambda agreed on 30 random matrices "
        "(10 hits + 10 random F8 matrices + 10 random F2 matrices)."
    ),
    "h_group_and_comparison": (
        "All 720 hits are invertible binary matrices, include the identity, "
        "are inverse-closed, and are generated by a small set; the generated "
        "subgroup equals the 720-element hit set.  Random products are in the "
        "set (2000/2000).  Order distribution is S6's.  The set is exactly "
        "the F32 hit set and exactly the directly enumerated GL4(F2) automorphism "
        "set (|Aut_F2|=720)."
    ),
    "i_no_known_flaw": (
        "No flaw found.  Only standard inputs not re-proved here: smooth cubic "
        "surface Aut = PGL4 stabilizer via anticanonical embedding; and the "
        "F8 line/Eckardt definitions as recomputed from X.  All numerical "
        "claims in f8_aut_count_66880.json were independently reproduced."
    ),
}


# ---------------------------------------------------------------- verdict
all_ok = (
    field_ok and geo_row_matches and len(lines) == 15 and len(eck) == 15
    and ENUM_ORIG_SAMPLE["n_hits"] == 720
    and ENUM_ORIG_EXACT["n_hits"] == 720
    and all(a["n_hits"] == 720 and a["hits_equal_original_720_set"]
            and a["n_candidates_tested"] == 30240 for a in ALT_RESULTS)
    and HIT_AUDIT["all_lambda_1"] and HIT_AUDIT["all_invertible"]
    and HIT_AUDIT["all_inverse_closure"]
    and HIT_AUDIT["generated_subgroup_equals_hit_set"]
    and HIT_AUDIT["all_720_map_105_X_points_and_F_invariant"]
    and HIT_AUDIT["full_585_point_identity_sample"]["bad"] == 0
    and HIT_AUDIT["x_bijection_bad"] == 0
    and HIT_AUDIT["random_products_2000_failures"] == 0
    and HIT_AUDIT["element_order_distribution_equals_S6"]
    and COMPARISON["f8_hit_set_equals_f32_hit_set"]
    and COMPARISON["aut_f2_set_equals_f8_and_f32_hit_sets"]
    and COMPARISON["aut_f2_count_direct_enumeration"] == 720
)

VERDICT = (
    "AGREES: independent reconstruction of the F8 geometry (105 points, 15 "
    "lines, 15 Eckardt, GQ(2,2) doily), complete 30240-candidate "
    "re-enumeration for the original frame (with and without the sample "
    "filter) and two alternate projective frames, all-720-hit checks "
    "(invertible, identity, lambda=1, entries in F2, inverse/group closure, "
    "F(Mx)=F(x) on all 105 X-points), exact comparison with the F32 hit set, "
    "and direct GL4(F2) enumeration (20160 matrices -> 720 automorphisms) all "
    "give |Aut_F8(66880)| = |Aut_F2(66880)| = |Aut_F32(66880)| = 720."
    if all_ok else
    "DISAGREEMENT or incomplete check: inspect failed flags."
)

CONCERNS = []
if not all_ok:
    CONCERNS.append("one or more checks failed; see flags in this JSON")
CONCERNS.append(
    "not a flaw: all 90 ordered Eckardt pairs in this F8 geometry have "
    "third-coordinate t=1, and all 720 hits have r1=r2=c2=1 (matrices in "
    "GL4(F2)); the c2 loop over all 7 nonzero values was nevertheless "
    "executed in full for every Q tuple in every enumeration."
)
CONCERNS.append(
    "scope: 'Aut_F8' is the stabilizer of X in PGL4(F8); the identification "
    "Aut(smooth cubic surface)=PGL4 stabilizer (via the anticanonical "
    "embedding) is a standard fact taken as given.  F8 has only the subfield "
    "F2 (3 is prime), so having all F8-automorphisms already defined over F2 "
    "is consistent with the group being defined over F4."
)
CONCERNS.append(
    "Eckardt points are detected as points incident with 3 F8-rational lines; "
    "for an F8-rational Eckardt point the 3 tangent lines are F8-rational "
    "(a Frobenius-stable set of 3 lines cannot be a 3-cycle over F8), so no "
    "F8-rational Eckardt point is missed by this detection.  The 15 detected "
    "Eckardt points equal the 15 F2-points of X."
)

OUT_JSON = {
    "claim": "|Aut_F8(66880)| = 720 = |Aut_F2(66880)| = |Aut_F32(66880)| (K2988)",
    "rep": REP,
    "verdict": VERDICT,
    "concerns": CONCERNS,
    "runtime_seconds": round(time.time() - T0, 1),
    "source": "output/f8_aut_count_66880.json",
    "field": FIELD,
    "independent_geometry": GEOMETRY,
    "basis_audit": BASIS_AUDIT,
    "ordered_pair_audit": PAIR_AUDIT,
    "enumeration_audit": ENUM_AUDIT,
    "hit_verification": HIT_AUDIT,
    "independent_alternate_basis_reruns": ALT_RESULTS,
    "f2_f32_comparison": COMPARISON,
    "completeness_audit": COMPLETENESS,
    "not_checked_here": (
        "standard identification Aut(smooth cubic surface) = stabilizer in "
        "PGL4 via the anticanonical embedding; smoothness and all geometry "
        "were recomputed here.  No relation to the 27-line configuration beyond "
        "the 15 F8-Eckardt points/15 F8-lines was needed."
    ),
}

with open(os.path.join(OUT, "verify_f8_aut_count.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(OUT_JSON, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("runtime %.1fs" % (time.time() - T0))
print("verdict:", VERDICT)
print("geometry:", {k: GEOMETRY[k] for k in (
    "n_xpts_f8", "n_lines", "n_eckardt_points", "intersecting_line_pairs",
    "skew_line_pairs", "matches_f8_base_change_geometry_row_for_66880")})
print("enumeration:", {k: ENUM_AUDIT[k] for k in (
    "n_Q_tuples", "n_candidates_recomputed", "n_candidates_tested_file",
    "sample_filter_survivors", "original_frame_exact_all_no_filter_hits")})
print("hit audit:", {k: HIT_AUDIT[k] for k in (
    "n_hits", "n_distinct_matrices_exact", "identity_in_set",
    "all_entries_in_F2", "all_invertible", "all_lambda_1",
    "all_inverse_closure", "generated_subgroup_equals_hit_set",
    "all_720_map_105_X_points_and_F_invariant")})
print("comparison:", {k: COMPARISON[k] for k in (
    "f8_hit_set_equals_f32_hit_set", "f32_hits_all_entries_in_F2",
    "gl4_f2_order_direct", "aut_f2_count_direct_enumeration",
    "aut_f2_set_equals_f8_and_f32_hit_sets")})
for a in ALT_RESULTS:
    print("alt:", {k: a[k] for k in (
        "basis", "lines", "n_candidates_tested", "n_hits",
        "hits_equal_original_720_set")})
