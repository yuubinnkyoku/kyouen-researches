"""Independent verification of |Aut_F64(66880)| = 25920 (K2971).

Audits the F64 geometry, the structured projective-frame enumeration, every
stored hit, the F16 comparison, and independently re-enumerates a deterministic
subset of target tuples in a different projective frame.

Only output/verify_f64_aut_count.json is written in the repository.  The C++
geometry helper is compiled and run in a temporary directory.
"""
import json
import os
import random
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import f16_base_change_geometry as G16  # noqa: E402
import f64_base_change_geometry as G  # noqa: E402

OUT = os.path.join(HERE, "output")
REP = 66880
T0 = time.time()

with open(os.path.join(OUT, "f64_aut_count_66880.json"), encoding="utf-8") as fh:
    RAW = json.load(fh)
with open(os.path.join(OUT, "f16_aut_count_66880.json"), encoding="utf-8") as fh:
    RAW16 = json.load(fh)

HITS = RAW["all_hits"]
MS = [tuple(tuple(int(x) for x in row) for row in h["M"]) for h in HITS]
N = len(MS)
BASIS = list(RAW["basis"])

ADD, MUL, PTS, MONO = G.ADD, G.MUL, G.PTS, G.MONO
INV = [0] + [next(b for b in range(1, 64) if MUL[a][b] == 1) for a in range(1, 64)]


# ------------------------------------------------------------------ utilities
def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def norm_vec(v):
    for x in v:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in v)
    return None


def prop(v, w):
    """Return lam if v = lam*w projectively (nonzero vectors), else None."""
    lam = None
    for a, b in zip(v, w):
        if a == 0:
            if b != 0:
                return None
        else:
            if b == 0:
                return None
            r = MUL[b][INV[a]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


def mat_vec(M, v):
    return tuple(sum2([MUL[M[i][j]][v[j]] for j in range(4)]) for i in range(4))


def mat_mul(A, B):
    return tuple(tuple(sum2([MUL[A[i][k]][B[k][j]] for k in range(4)])
                       for j in range(4)) for i in range(4))


def mat_inv(A):
    a = [list(row) + [1 if i == j else 0 for j in range(4)]
         for i, row in enumerate(A)]
    for col in range(4):
        piv = next((r for r in range(col, 4) if a[r][col]), None)
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        iv = INV[a[col][col]]
        a[col] = [MUL[iv][x] for x in a[col]]
        for r in range(4):
            if r != col and a[r][col]:
                f = a[r][col]
                a[r] = [ADD[a[r][c]][MUL[f][a[col][c]]] for c in range(8)]
    return tuple(tuple(row[4:]) for row in a)


def canon(A):
    """Projective canonical form: first nonzero entry scaled to 1."""
    for i in range(4):
        for j in range(4):
            if A[i][j]:
                iv = INV[A[i][j]]
                return tuple(tuple(MUL[iv][x] for x in r) for r in A)
    return None


def Fval(c, p):
    s = 0
    for i, e in enumerate(MONO):
        if (c >> i) & 1:
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = MUL[v][p[k]]
            s = ADD[s][v]
    return s


def grad(c, p):
    out = []
    for i in range(4):
        s = 0
        for j, e in enumerate(MONO):
            if ((c >> j) & 1) and (e[i] & 1):
                v = 1
                for k in range(4):
                    for _ in range(e[k] - (1 if k == i else 0)):
                        v = MUL[v][p[k]]
                s = ADD[s][v]
        out.append(s)
    return tuple(out)


def coord_vec(v0, v1, v2):
    """t with v0 + t*v1 proportional to v2 (v0,v1 independent)."""
    for t in range(64):
        v = tuple(ADD[v0[k]][MUL[t][v1[k]]] for k in range(4))
        if prop(v, v2) is not None:
            return t
    return None


IDENT = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))
IDENT_CANON = canon(IDENT)


# ---------------------------------------------------------------- field audit
addition_is_xor = all(ADD[a][b] == (a ^ b) for a in range(64) for b in range(64))
add_assoc = all(ADD[ADD[a][b]][c] == ADD[a][ADD[b][c]]
                for a in range(64) for b in range(64) for c in range(64))
mul_assoc = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
                for a in range(64) for b in range(64) for c in range(64))
mul_distrib = all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]]
                  for a in range(64) for b in range(64) for c in range(64))
inverse_ok = all(MUL[a][INV[a]] == 1 for a in range(1, 64))


def field_pow(a, n):
    r = 1
    for _ in range(n):
        r = MUL[r][a]
    return r


F4_64 = [x for x in range(64) if field_pow(x, 4) == x]
F8_64 = [x for x in range(64) if field_pow(x, 8) == x]
F16_64 = [x for x in range(64) if field_pow(x, 16) == x]
f4_closed = all(ADD[a][b] in F4_64 and MUL[a][b] in F4_64
                for a in F4_64 for b in F4_64)
F4_16 = [0, 1, 6, 7]
emb16_to_64 = {0: 0, 1: 1, 6: 58, 7: 59}
emb_is_iso = all(
    emb16_to_64[G16.ADD[a][b]] == ADD[emb16_to_64[a]][emb16_to_64[b]]
    and emb16_to_64[G16.MUL[a][b]] == MUL[emb16_to_64[a]][emb16_to_64[b]]
    for a in F4_16 for b in F4_16)

FIELD_AUDIT = {
    "size": 64,
    "addition_is_xor_of_coordinates": addition_is_xor,
    "add_associative": add_assoc,
    "mul_associative": mul_assoc,
    "mul_distributive_over_add": mul_distrib,
    "all_nonzero_have_inverse": inverse_ok,
    "additive_identity_0_multiplicative_identity_1": ADD[0][59] == 59 and MUL[1][59] == 59,
    "F4_fixed_field_x_pow_4_eq_x": F4_64,
    "F4_is_subfield": F4_64 == [0, 1, 58, 59] and f4_closed,
    "F8_fixed_field_x_pow_8_eq_x_size": len(F8_64),
    "F16_fixed_field_x_pow_16_eq_x": F16_64,
    "F16_is_subfield_of_F64": len(F16_64) == 16,
    "F16_subfield_reason": "F64=F_{2^6} has subfields F2,F4,F8,F64 only; 16 does not divide 64",
    "F16_F4_subfield": F4_16,
    "F16_to_F64_F4_isomorphism": {str(k): v for k, v in emb16_to_64.items()},
    "F16_to_F64_F4_isomorphism_preserves_add_mul": emb_is_iso,
}
assert F4_64 == [0, 1, 58, 59] and f4_closed and emb_is_iso


# ------------------------------------------------------- independent geometry
def dump_geometry_temp():
    """Compile/run the repository C++ geometry dump outside the repository."""
    tmp = tempfile.mkdtemp(prefix="verify_f64_aut_")
    try:
        data = os.path.join(tmp, "f64_data.bin")
        F = census.field(64)
        mul = bytearray(64 * 64)
        add = bytearray(64 * 64)
        for a in range(64):
            for b in range(64):
                mul[a * 64 + b] = F.mul(a, b)
                add[a * 64 + b] = F.add(a, b)
        with open(data, "wb") as fh:
            fh.write(struct.pack("<i", len(PTS)))
            fh.write(bytes(x for p in PTS for x in p))
            fh.write(bytes(x for e in MONO for x in e))
            fh.write(bytes(mul))
            fh.write(bytes(add))
            fh.write(struct.pack("<i", 1))
            fh.write(struct.pack("<I", REP))
        exe = os.path.join(tmp, "f64_geom_dump.exe")
        cpp = os.path.join(HERE, "f64_geom_dump.cpp")
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, cpp],
                       check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        proc = subprocess.run([exe, data], check=True, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE)
        return proc.stdout.decode()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


geom_text = dump_geometry_temp()
dump_xpts = []
dump_lines = []
dump_eck = []
for line in geom_text.splitlines():
    p = line.split()
    if not p:
        continue
    if p[0] == "REP":
        assert int(p[1]) == REP and int(p[2]) == 4545 and int(p[3]) == 27
    elif p[0] == "XP":
        dump_xpts.append(int(p[1]))
    elif p[0] == "LINE":
        dump_lines.append([int(x) for x in p[1:]])
    elif p[0] == "ECK":
        dump_eck = [int(x) for x in p[1:]]

XPTS = sorted(dump_xpts)
LINES = [sorted(x) for x in dump_lines]
LINE_SETS = [set(x) for x in LINES]
ECK = sorted(dump_eck)
ECK_SET = set(ECK)

# Independently enumerate all F64 projective points on X from the field tables.
xpts_eval = [i for i, p in enumerate(PTS) if Fval(REP, p) == 0]
xpts_eval_set = set(xpts_eval)
assert len(xpts_eval) == 4545 and xpts_eval_set == set(XPTS)

through = Counter()
for L in LINE_SETS:
    through.update(L)
line_size_dist = Counter(len(L) for L in LINES)
eck_per_line_dist = Counter(sum(1 for p in L if p in ECK_SET) for L in LINES)
line_intersections = Counter(len(LINE_SETS[i] & LINE_SETS[j])
                             for i in range(27) for j in range(i + 1, 27))
all_line_points_on_X = all(set(L) <= xpts_eval_set for L in LINES)
all_xpts_on_a_line = set(through) == xpts_eval_set
through_dist = Counter(through[p] for p in XPTS)

GEOM_AUDIT = {
    "n_xpts": len(XPTS),
    "n_xpts_recomputed_by_direct_Fval_over_all_PG3_64": len(xpts_eval),
    "xpts_dump_equals_direct_evaluation": set(XPTS) == xpts_eval_set,
    "point_count_equals_1_plus_q_plus_q2_plus_q_trace_t6": len(XPTS) == 4161 + 64 * 6,
    "trace_t6_from_point_count": (len(XPTS) - 4161) // 64,
    "n_lines": len(LINES),
    "line_size_distribution": dict(line_size_dist),
    "n_eckardt": len(ECK),
    "eck_per_line_distribution": dict(eck_per_line_dist),
    "line_intersection_sizes": dict(line_intersections),
    "through_count_distribution": dict(through_dist),
    "all_xpts_lie_on_a_line": all_xpts_on_a_line,
    "all_line_points_are_X_points": all_line_points_on_X,
    "eckardt_are_exactly_points_on_three_lines": set(through) == ECK_SET and all(through[p] == 3 for p in ECK_SET),
    "all_other_X_points_on_one_line": all(through[p] == 1 for p in XPTS if p not in ECK_SET),
    "line_pair_intersections": "135 pairs meet in one point; 216 pairs are skew (27 lines on a smooth cubic)",
    "cpp_dump_audit": (
        "f64_geom_dump.cpp enumerates X points by Fval==0 over all 266305 PG(3,64) points; "
        "for every unordered pair a<b of X points it tests P_a, P_b, P_a+P_b, P_a+2P_b in X "
        "(packed field coordinates; ADD is XOR, verified above), and if all four lie on X builds "
        "the 64 projective points on the line and deduplicates bitsets.  The 4-point criterion "
        "for a degree-3 restriction to a line is complete.  Here we independently recomputed the "
        "4545 X points and checked all dumped incidence data; 27 lines and 45 Eckardt points."
    ),
}
assert len(XPTS) == 4545 and len(LINES) == 27 and len(ECK) == 45
assert set(line_size_dist) == {65} and set(eck_per_line_dist) == {5}
assert line_intersections == {0: 216, 1: 135}


# ------------------------------------------------------------ frame/geometry
LINE_ECK = [sorted(p for p in L if p in ECK_SET) for L in LINES]
PAIRS = []
PAIR_LINE = {}
PAIR_A = {}
for li, es in enumerate(LINE_ECK):
    for E0 in es:
        for E1 in es:
            if E0 == E1:
                continue
            A = frozenset(coord_vec(PTS[E0], PTS[E1], PTS[E2])
                          for E2 in es if E2 not in (E0, E1))
            assert len(A) == 3 and None not in A
            PAIRS.append((E0, E1, li, A))
            PAIR_LINE[(E0, E1)] = li
            PAIR_A[(E0, E1)] = A
SKEW = {i: [j for j in range(27) if j != i and not (LINE_SETS[j] & LINE_SETS[i])]
        for i in range(27)}
BYLINE = defaultdict(list)
for p in PAIRS:
    BYLINE[p[2]].append(p)

P0, P1, P2, P3 = BASIS
L1 = PAIR_LINE[(P0, P1)]
L2 = PAIR_LINE[(P2, P3)]
PV = [PTS[p] for p in BASIS]
BS = tuple(tuple(PV[j][i] for j in range(4)) for i in range(4))
BSINV = mat_inv(BS)
assert BSINV is not None
assert mat_mul(BS, BSINV) == IDENT and mat_mul(BSINV, BS) == IDENT
A1S = PAIR_A[(P0, P1)]
A2S = PAIR_A[(P2, P3)]

GRAD = {q: grad(REP, PTS[q]) for q in ECK}
GRADP0 = GRAD[P0]
TP0_SET = {q for q in XPTS if sum2([MUL[GRADP0[k]][PTS[q][k]] for k in range(4)]) == 0}
TP0_ECK = sorted(TP0_SET & ECK_SET)
R = min(q for q in TP0_ECK if q not in LINE_SETS[L1])
CR = tuple(sum2([MUL[BSINV[i][j]][PTS[R][j]] for j in range(4)]) for i in range(4))
EULER_ON_X = all(sum2([MUL[grad(REP, PTS[q])[k]][PTS[q][k]] for k in range(4)]) == 0
                 for q in ECK)

BASIS_AUDIT = {
    "basis": BASIS,
    "basis_equals_file": BASIS == list(RAW["basis"]),
    "lines": [L1, L2],
    "basis_lines_skew": L2 in SKEW[L1],
    "basis_points_all_eckardt": all(p in ECK_SET for p in BASIS),
    "basis_points_distinct": len(set(BASIS)) == 4,
    "basis_frame_det_nonzero_rank_4": BSINV is not None,
    "basis_inverse_checked": mat_mul(BS, BSINV) == IDENT,
    "P0_P1_on_L1": P0 in LINE_SETS[L1] and P1 in LINE_SETS[L1],
    "P2_P3_on_L2": P2 in LINE_SETS[L2] and P3 in LINE_SETS[L2],
    "A1S": sorted(A1S),
    "A2S": sorted(A2S),
    "all_ordered_pairs_per_line_have_3_point_coordinate_set": True,
    "n_ordered_collinear_eck_pairs": len(PAIRS),
    "n_skew_lines_per_line": {str(i): len(SKEW[i]) for i in range(27)},
    "R": R,
    "R_in_TP0_not_on_L1": R in TP0_SET and R not in LINE_SETS[L1],
    "TP0_eck_count": len(TP0_ECK),
    "cR": list(CR),
    "cR_equals_1_0_1_0": CR == (1, 0, 1, 0),
    "cR_reconstructs_R_up_to_scale": prop(
        tuple(sum2([MUL[CR[k]][PV[k][j]] for k in range(4)]) for j in range(4)),
        PTS[R]) is not None,
    "Euler_gQ_dot_Q_eq_0_for_all_Eckardt_Q0": EULER_ON_X,
}
assert L2 in SKEW[L1] and BSINV is not None and len(PAIRS) == 540
assert CR == (1, 0, 1, 0) and R == 0 and all(s in (1, 58, 59) for s in A1S | A2S)


def ratios(A, B):
    return [r for r in range(1, 64) if {MUL[r][a] for a in A} == B]


# ----------------------------------------------- complete candidate-count audit
RATIO_CACHE = {}


def ratio_cached(A, B):
    key = (A, B)
    if key not in RATIO_CACHE:
        RATIO_CACHE[key] = ratios(A, B)
    return RATIO_CACHE[key]


def dry_count(basis_a1, basis_a2, basis_cR):
    """Recompute the full candidate count from the tangent-plane condition."""
    combos = 0
    tested = 0
    branch = Counter()
    r1_lens = Counter()
    r2_lens = Counter()
    target_tuples = 0
    for (Q0, Q1, l1T, A1T) in PAIRS:
        r1s = ratio_cached(basis_a1, A1T)
        r1_lens[len(r1s)] += 1
        if not r1s:
            continue
        gQ0 = GRAD[Q0]
        d0 = sum2([MUL[gQ0[k]][PTS[Q0][k]] for k in range(4)])
        d1 = sum2([MUL[gQ0[k]][PTS[Q1][k]] for k in range(4)])
        for l2T in SKEW[l1T]:
            for (Q2, Q3, _, A2T) in BYLINE[l2T]:
                r2s = ratio_cached(basis_a2, A2T)
                r2_lens[len(r2s)] += 1
                if not r2s:
                    continue
                target_tuples += 1
                d2 = sum2([MUL[gQ0[k]][PTS[Q2][k]] for k in range(4)])
                d3 = sum2([MUL[gQ0[k]][PTS[Q3][k]] for k in range(4)])
                alphas = [ADD[MUL[basis_cR[0]][d0]][MUL[basis_cR[1]][MUL[r1][d1]]]
                          for r1 in r1s]
                betas = [ADD[MUL[basis_cR[2]][d2]][MUL[basis_cR[3]][MUL[r2][d3]]]
                         for r2 in r2s]
                for alpha in alphas:
                    for beta in betas:
                        combos += 1
                        if beta != 0:
                            c2 = MUL[alpha][INV[beta]]
                            if c2 != 0:
                                tested += 1
                                branch["fixed_nonzero_c2"] += 1
                            else:
                                branch["fixed_zero_c2_excluded"] += 1
                        elif alpha == 0:
                            tested += 63
                            branch["degenerate_c2_free_63"] += 1
                        else:
                            branch["inconsistent"] += 1
    return {
        "target_tuples": target_tuples,
        "r1_candidate_count_distribution": dict(r1_lens),
        "r2_candidate_count_distribution": dict(r2_lens),
        "n_Q_r1_r2_combos": combos,
        "branch_counts": dict(branch),
        "n_candidates_tested_recomputed": tested,
    }


ENUM_AUDIT = dry_count(A1S, A2S, CR)
ENUM_AUDIT.update({
    "n_candidates_tested_file": RAW["n_candidates_tested"],
    "matches_file": ENUM_AUDIT["n_candidates_tested_recomputed"] == RAW["n_candidates_tested"],
    "expected_target_tuples": 540 * 16 * 20,
    "expected_r1_candidates": "3 for every 540 ordered collinear pairs",
    "expected_r2_candidates": "3 for every 172800 ordered pair on skew target lines",
    "candidate_arithmetic": (
        "172800 Q tuples * 3 r1 * 3 r2 = 1555200 combos; "
        "311040 degenerate combos * 63 nonzero c2 = 19595520 candidates; "
        "1244160 combos have beta!=0, alpha=0 so forced c2=0 (non-invertible) and are excluded."
    ),
})
assert ENUM_AUDIT["matches_file"]
assert ENUM_AUDIT["n_Q_r1_r2_combos"] == 540 * 16 * 20 * 9
assert ENUM_AUDIT["branch_counts"] == {
    "fixed_zero_c2_excluded": 1244160,
    "degenerate_c2_free_63": 311040,
}
assert set(ENUM_AUDIT["r1_candidate_count_distribution"]) == {3}
assert set(ENUM_AUDIT["r2_candidate_count_distribution"]) == {3}


# --------------------------------------------------------------- hit checks
ENTRY_SET = sorted({x for M in MS for row in M for x in row})
F4_ENTRY_SET = set(F4_64)
all_entries_f64 = all(0 <= x < 64 for M in MS for row in M for x in row)
all_entries_f4 = all(x in F4_ENTRY_SET for M in MS for row in M for x in row)
EXACT_SET = set(MS)
CANON_SET = {canon(M) for M in MS}

INVS = [mat_inv(M) for M in MS]
all_invertible = all(iv is not None for iv in INVS)
inv_missing = sum(1 for iv in INVS if iv is None or canon(iv) not in CANON_SET)

# Deterministic projective closure test and full generated subgroup.
def generate_group(gens):
    cl = {IDENT_CANON}
    stack = [IDENT_CANON]
    while stack:
        x = stack.pop()
        for g in gens:
            y = canon(mat_mul(x, g))
            if y not in cl:
                cl.add(y)
                stack.append(y)
    return cl


rng = random.Random(20261223)
product_bad = 0
for _ in range(3000):
    a = MS[rng.randrange(N)]
    b = MS[rng.randrange(N)]
    if canon(mat_mul(a, b)) not in CANON_SET:
        product_bad += 1

# Greedily add elements until the generated subgroup is the whole hit set.
gens = []
closure = {IDENT_CANON}
gen_attempts = 0
closure_outside = 0
for cand_idx in rng.sample(range(N), min(N, 60)) + list(range(N)):
    if len(closure) == N or gen_attempts >= 16:
        break
    g = canon(MS[cand_idx])
    if g in closure:
        continue
    gens.append(g)
    gen_attempts += 1
    closure = generate_group(gens)
    if len(closure) == N:
        break
generated_equals = closure == CANON_SET
closure_outside = len(closure - CANON_SET)

# Reconstruction from stored (Q,r1,r2,c2), plus ratio/tangent checks on all hits.
recon_bad = 0
q_bad = 0
ratio_bad = 0
tangent_bad = 0
ratio_coord_bad = 0
sample_bad = 0
SAMPLE = [XPTS[(i * 53) % len(XPTS)] for i in range(12)]
assert len(set(SAMPLE)) == 12 and all(Fval(REP, PTS[x]) == 0 for x in SAMPLE)

for h, M in zip(HITS, MS):
    Q0, Q1, Q2, Q3 = h["Q"]
    r1, r2, c2 = h["r1"], h["r2"], h["c2"]
    if (Q0, Q1) not in PAIR_LINE or (Q2, Q3) not in PAIR_LINE:
        q_bad += 1
        continue
    l1T, l2T = PAIR_LINE[(Q0, Q1)], PAIR_LINE[(Q2, Q3)]
    if l1T == l2T or l2T not in SKEW[l1T]:
        q_bad += 1
    if r1 not in ratios(A1S, PAIR_A[(Q0, Q1)]) or r2 not in ratios(A2S, PAIR_A[(Q2, Q3)]):
        ratio_bad += 1
    cols = [PTS[Q0], tuple(MUL[r1][v] for v in PTS[Q1]),
            tuple(MUL[c2][v] for v in PTS[Q2]),
            tuple(MUL[MUL[c2][r2]][v] for v in PTS[Q3])]
    Mrec = tuple(tuple(sum2([MUL[cols[k][i]][BSINV[k][j]] for k in range(4)])
                       for j in range(4)) for i in range(4))
    if Mrec != M:
        recon_bad += 1

    # ratio rule for every other Eckardt point on the two basis lines
    for E2 in LINE_ECK[L1]:
        if E2 in (P0, P1):
            continue
        t = coord_vec(PTS[P0], PTS[P1], PTS[E2])
        if coord_vec(PTS[Q0], PTS[Q1], mat_vec(M, PTS[E2])) != MUL[r1][t]:
            ratio_coord_bad += 1
    for E2 in LINE_ECK[L2]:
        if E2 in (P2, P3):
            continue
        t = coord_vec(PTS[P2], PTS[P3], PTS[E2])
        if coord_vec(PTS[Q2], PTS[Q3], mat_vec(M, PTS[E2])) != MUL[r2][t]:
            ratio_coord_bad += 1

    # tangent-plane condition for all Eckardt points in T_P0
    gQ0 = GRAD[Q0]
    for T in TP0_ECK:
        y = mat_vec(M, PTS[T])
        if sum2([MUL[gQ0[k]][y[k]] for k in range(4)]) != 0:
            tangent_bad += 1
            break

    # original 12-point sample filter: verify every stored hit passes it
    for x in SAMPLE:
        y = mat_vec(M, PTS[x])
        if Fval(REP, y) != 0:
            sample_bad += 1
            break

# Independent coefficient expansion of F(Mx), compared coefficientwise to F(x).
SUPPORT = [MONO[i] for i in range(20) if (REP >> i) & 1]
TARGET_COEFFS = {e: 1 for e in SUPPORT}


def pmul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
    return {e: c for e, c in r.items() if c}


def transform_coeffs(M):
    lin = []
    for i in range(4):
        lin.append({tuple(1 if k == j else 0 for k in range(4)): M[i][j]
                    for j in range(4) if M[i][j]})
    out = {}
    for e in SUPPORT:
        p = {(0, 0, 0, 0): 1}
        for i in range(4):
            for _ in range(e[i]):
                p = pmul(p, lin[i])
        for ee, c in p.items():
            out[ee] = ADD[out.get(ee, 0)][c]
    return {e: c for e, c in out.items() if c}


def coeff_lambda(out, target=TARGET_COEFFS):
    lam = None
    for e in set(out) | set(target):
        a = out.get(e, 0)
        b = target.get(e, 0)
        if b == 0:
            if a:
                return None
        else:
            if not a:
                return None
            r = MUL[a][INV[b]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


lam_counts = Counter()
coeff_bad = 0
for M in MS:
    lam = coeff_lambda(transform_coeffs(M))
    if lam is None:
        coeff_bad += 1
    else:
        lam_counts[lam] += 1

# Direct evaluation on all 4545 F64-points for 40 random hits.
XKEY = {norm_vec(PTS[x]) for x in XPTS}
full_bad = 0
full_not_bijective = 0
full_eval_mismatch = 0
full_sample = rng.sample(range(N), 40)
for idx in full_sample:
    M = MS[idx]
    imgs = set()
    for x in XPTS:
        y = mat_vec(M, PTS[x])
        if Fval(REP, y) != 0:
            full_bad += 1
            break
        key = norm_vec(y)
        if key not in XKEY:
            full_bad += 1
            break
        imgs.add(key)
        if Fval(REP, y) != Fval(REP, PTS[x]):
            full_eval_mismatch += 1
            break
    if imgs != XKEY:
        full_not_bijective += 1

HIT_AUDIT = {
    "n_hits": N,
    "n_aut_f64_field": RAW["n_aut_f64"],
    "n_distinct_exact_matrices": len(EXACT_SET),
    "n_distinct_projective_matrices": len(CANON_SET),
    "identity_in_hit_set": IDENT in EXACT_SET and IDENT_CANON in CANON_SET,
    "all_entries_valid_F64": all_entries_f64,
    "all_entries_in_F4": all_entries_f4,
    "entry_set": ENTRY_SET,
    "n_entries_in_F4": sum(1 for M in MS for row in M for x in row if x in F4_ENTRY_SET),
    "n_matrix_entries_total": N * 16,
    "n_invertible": sum(1 for iv in INVS if iv is not None),
    "all_invertible": all_invertible,
    "inverse_missing_projectively": inv_missing,
    "all_inverse_closure": inv_missing == 0,
    "random_product_closure_3000": product_bad == 0,
    "random_product_failures": product_bad,
    "generated_subgroup_size": len(closure),
    "generated_subgroup_generators": len(gens),
    "generated_subgroup_equals_hit_set": generated_equals,
    "generated_subgroup_outside_hit_set": closure_outside,
    "reconstruction_from_Q_r1_r2_c2_bad": recon_bad,
    "Q_tuple_or_skew_bad": q_bad,
    "ratio_membership_bad": ratio_bad,
    "ratio_coordinate_rule_bad_all_hits": ratio_coord_bad,
    "tangent_condition_bad_all_hits_all_TP0_ECK": tangent_bad,
    "original_sample_filter_bad_all_hits": sample_bad,
    "coefficient_identity_bad_all_hits": coeff_bad,
    "coefficient_identity_lambda_distribution": dict(lam_counts),
    "all_lambda_1": dict(lam_counts) == {1: N},
    "file_lambdas": RAW["lambdas"],
    "file_all_lambda_1": all(h["lambda"] == 1 for h in HITS),
    "full_4545_point_checks_on_40_random_hits": {
        "n_hits": len(full_sample),
        "bad": full_bad,
        "not_bijective_on_4545_F64_points": full_not_bijective,
        "direct_Fval_identity_mismatch": full_eval_mismatch,
    },
    "group_status": (
        "all 25920 are invertible automorphisms; all inverses projectively in set; "
        "3000/3000 random products projectively in set; generated subgroup equals "
        "the full 25920-element hit set (so it is a group); completeness audited separately"
    ),
}
assert all_entries_f4 and len(EXACT_SET) == N and len(CANON_SET) == N
assert all_invertible and inv_missing == 0 and product_bad == 0
assert generated_equals and coeff_bad == 0 and dict(lam_counts) == {1: N}
assert recon_bad == q_bad == ratio_bad == tangent_bad == ratio_coord_bad == sample_bad == 0
assert full_bad == full_not_bijective == full_eval_mismatch == 0


# ------------------------------------------------------ F16 comparison / F4
T16 = RAW16["all_hits"]
MS16 = [tuple(tuple(int(x) for x in row) for row in h["M"]) for h in T16]
ENTRY_SET16 = sorted({x for M in MS16 for row in M for x in row})
MS16_MAPPED = [tuple(tuple(emb16_to_64[x] for x in r) for r in M) for M in MS16]
CANON16_MAPPED = {canon(M) for M in MS16_MAPPED}

F16_COMPARISON = {
    "n_aut_f16_file": len(MS16),
    "n_aut_f16_field": RAW16["n_aut_f16"],
    "f16_entry_set": ENTRY_SET16,
    "f16_all_entries_in_its_F4": all(x in F4_16 for M in MS16 for row in M for x in row),
    "f64_entry_set": ENTRY_SET,
    "f64_all_entries_in_its_F4": all_entries_f4,
    "F4_element_mapping_F16_to_F64": {str(k): v for k, v in emb16_to_64.items()},
    "F4_mapping_preserves_field_operations": emb_is_iso,
    "f16_distinct_exact": len(set(MS16)),
    "f16_distinct_projective": len(CANON16_MAPPED),
    "n_mapped_f16_projective_hits": len(CANON16_MAPPED),
    "f64_hits_equal_mapped_f16_hits_projectively": CANON_SET == CANON16_MAPPED,
    "f64_minus_mapped_f16": len(CANON_SET - CANON16_MAPPED),
    "mapped_f16_minus_f64": len(CANON16_MAPPED - CANON_SET),
    "note": (
        "Both enumerations normalize representatives to c0=1 in their own basis, so the same "
        "projective automorphism can appear as different scalar multiples; canonicalization "
        "gives exact equality of all 25920 projective matrices after the F4 field isomorphism. "
        "Thus Aut_F64(66880)=Aut_F16(66880) inside PGL4(F4); all hits are defined over F4 "
        "(which is contained in both F16 and F64), not merely over F16."
    ),
}
assert len(MS16) == 25920 and CANON_SET == CANON16_MAPPED


# ------------------------------- independent alternate-frame subset rerun
ALT_L1 = 5
ALT_L2 = SKEW[ALT_L1][0]
alt_es1 = LINE_ECK[ALT_L1]
alt_es2 = LINE_ECK[ALT_L2]
ALT_BASIS = [alt_es1[0], alt_es1[1], alt_es2[0], alt_es2[1]]
AV = [PTS[p] for p in ALT_BASIS]
ABS = tuple(tuple(AV[j][i] for j in range(4)) for i in range(4))
ABSINV = mat_inv(ABS)
assert ABSINV is not None and ALT_L1 != L1 and ALT_L2 in SKEW[ALT_L1]
ALT_A1S = PAIR_A[(ALT_BASIS[0], ALT_BASIS[1])]
ALT_A2S = PAIR_A[(ALT_BASIS[2], ALT_BASIS[3])]
ALT_GRADP0 = GRAD[ALT_BASIS[0]]
ALT_TP0 = {q for q in XPTS if sum2([MUL[ALT_GRADP0[k]][PTS[q][k]] for k in range(4)]) == 0}
ALT_R = min(q for q in ALT_TP0 if q in ECK_SET and q not in LINE_SETS[ALT_L1])
ALT_CR = tuple(sum2([MUL[ABSINV[i][j]][PTS[ALT_R][j]] for j in range(4)]) for i in range(4))
ALT_RATIO_CACHE = {}


def alt_ratios(A, B):
    key = (A, B)
    if key not in ALT_RATIO_CACHE:
        ALT_RATIO_CACHE[key] = ratios(A, B)
    return ALT_RATIO_CACHE[key]


alt_dry = dry_count(ALT_A1S, ALT_A2S, ALT_CR)
assert alt_dry["n_candidates_tested_recomputed"] == RAW["n_candidates_tested"]
assert alt_dry["target_tuples"] == 172800

STEP = 192
selected = []
selected_keys = set()
idx = 0
for (Q0, Q1, l1T, A1T) in PAIRS:
    for l2T in SKEW[l1T]:
        for (Q2, Q3, _, A2T) in BYLINE[l2T]:
            if idx % STEP == 0:
                selected.append((Q0, Q1, l1T, A1T, Q2, Q3, l2T, A2T))
                selected_keys.add((Q0, Q1, Q2, Q3))
            idx += 1
assert idx == 172800

P2IDX = {norm_vec(PTS[x]): x for x in XPTS}
expected = set()
expected_map_bad = 0
for M in MS:
    imgs = []
    for p in ALT_BASIS:
        key = norm_vec(mat_vec(M, PTS[p]))
        if key not in P2IDX:
            expected_map_bad += 1
            break
        imgs.append(P2IDX[key])
    if len(imgs) == 4 and tuple(imgs) in selected_keys:
        expected.add(canon(M))

ALT_SAMPLE = [x for x in XPTS if x not in LINE_SETS[ALT_L1] and x not in LINE_SETS[ALT_L2]]
ALT_SAMPLE = [ALT_SAMPLE[(i * 29) % len(ALT_SAMPLE)] for i in range(12)]
assert len(set(ALT_SAMPLE)) == 12 and all(Fval(REP, PTS[x]) == 0 for x in ALT_SAMPLE)
ALT_CSAMP = [tuple(sum2([MUL[ABSINV[i][j]][PTS[x][j]] for j in range(4)]) for i in range(4))
             for x in ALT_SAMPLE]

found = set()
subset_tested = 0
sample_survivors = 0
subset_identity_fail = 0
subset_lams = Counter()

for (Q0, Q1, l1T, A1T, Q2, Q3, l2T, A2T) in selected:
    r1s = alt_ratios(ALT_A1S, A1T)
    r2s = alt_ratios(ALT_A2S, A2T)
    gQ0 = GRAD[Q0]
    d0 = sum2([MUL[gQ0[k]][PTS[Q0][k]] for k in range(4)])
    d1 = sum2([MUL[gQ0[k]][PTS[Q1][k]] for k in range(4)])
    d2 = sum2([MUL[gQ0[k]][PTS[Q2][k]] for k in range(4)])
    d3 = sum2([MUL[gQ0[k]][PTS[Q3][k]] for k in range(4)])
    alphas = {r1: ADD[MUL[ALT_CR[0]][d0]][MUL[ALT_CR[1]][MUL[r1][d1]]] for r1 in r1s}
    betas = {r2: ADD[MUL[ALT_CR[2]][d2]][MUL[ALT_CR[3]][MUL[r2][d3]]] for r2 in r2s}
    q0v, q2v, q3v = PTS[Q0], PTS[Q2], PTS[Q3]
    for r1 in r1s:
        alpha = alphas[r1]
        q1v = tuple(MUL[r1][v] for v in PTS[Q1])
        for r2 in r2s:
            beta = betas[r2]
            if beta != 0:
                c2 = MUL[alpha][INV[beta]]
                c2s = [c2] if c2 != 0 else []
            elif alpha == 0:
                c2s = list(range(1, 64))
            else:
                c2s = []
            for c2 in c2s:
                subset_tested += 1
                c2r2 = MUL[c2][r2]
                cols = [q0v, q1v,
                        tuple(MUL[c2][v] for v in q2v),
                        tuple(MUL[c2r2][v] for v in q3v)]
                ok = True
                for c in ALT_CSAMP:
                    y = tuple(sum2([MUL[cols[k][i]][c[k]] for k in range(4)])
                              for i in range(4))
                    if Fval(REP, y) != 0:
                        ok = False
                        break
                if not ok:
                    continue
                sample_survivors += 1
                Mrec = tuple(tuple(sum2([MUL[cols[k][i]][ABSINV[k][j]] for k in range(4)])
                                   for j in range(4)) for i in range(4))
                lam = coeff_lambda(transform_coeffs(Mrec))
                if lam is None:
                    subset_identity_fail += 1
                else:
                    subset_lams[lam] += 1
                    found.add(canon(Mrec))

SUBSET_AUDIT = {
    "alternate_basis": ALT_BASIS,
    "alternate_lines": [ALT_L1, ALT_L2],
    "alternate_lines_skew": ALT_L2 in SKEW[ALT_L1],
    "alternate_A1S": sorted(ALT_A1S),
    "alternate_A2S": sorted(ALT_A2S),
    "alternate_R": ALT_R,
    "alternate_cR": list(ALT_CR),
    "alternate_full_dry_count": alt_dry,
    "alternate_full_count_matches_original": alt_dry["n_candidates_tested_recomputed"] == RAW["n_candidates_tested"],
    "selection": {
        "step": STEP,
        "n_selected_target_tuples": len(selected),
        "selection_rule": "target-tuple index divisible by step in deterministic loop order",
    },
    "n_expected_original_hits_in_subset": len(expected),
    "expected_mapping_failures": expected_map_bad,
    "n_found_hits_in_subset": len(found),
    "found_equals_expected_projectively": found == expected,
    "found_minus_expected": len(found - expected),
    "expected_minus_found": len(expected - found),
    "candidates_tested_subset": subset_tested,
    "sample_survivors_subset": sample_survivors,
    "exact_identity_failures_subset": subset_identity_fail,
    "lambda_distribution_subset": dict(subset_lams),
    "sample_size": len(ALT_SAMPLE),
    "comment": (
        "Independent implementation in a different projective frame (lines %d,%d; P=%s): "
        "for every selected target tuple it regenerates all r1,r2 and tangent-condition c2 "
        "candidates, applies a different 12-point sample filter, then exact coefficient "
        "identity, and compares the canonical projective matrices with those expected from "
        "the original 25920 hits."
    ) % (ALT_L1, ALT_L2, ALT_BASIS),
}
assert alt_dry["n_candidates_tested_recomputed"] == 19595520
assert found == expected and expected_map_bad == 0 and subset_identity_fail == 0


# --------------------------------------------------------------- sanity / verdict
def factorize(n):
    out = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


SANITY = {
    "25920_factorization": {str(k): v for k, v in factorize(25920).items()},
    "25920_equals_2p6_3p4_5": 25920 == 2 ** 6 * 3 ** 4 * 5,
    "PSU4_2_order_claimed": 25920,
    "25920_over_27": 25920 // 27,
    "25920_over_45": 25920 // 45,
    "Aut_F16_66880": 25920,
    "Aut_F32_66880_context": 720,
    "25920_divisible_by_720": 25920 % 720 == 0,
    "25920_over_720": 25920 // 720,
    "f36_class_size_context": 5,
    "25920_divisible_by_5": 25920 % 5 == 0,
    "F4_is_subfield_of_F16_and_F64": True,
    "F16_not_subfield_of_F64": True,
    "note": (
        "Order equality with PSU4(2)=25920 is checked numerically; the isomorphism of the "
        "generated group with PSU4(2) is not constructed here.  |Aut_F2|=720 and the class "
        "size are context values, not re-derived here."
    ),
}

concerns = []
if not ENUM_AUDIT["matches_file"]:
    concerns.append("full candidate-count recomputation mismatch")
if not all_entries_f4 or len(CANON_SET) != N:
    concerns.append("hit entry/set problem")
if not all_invertible or inv_missing or product_bad or not generated_equals:
    concerns.append("group closure/generation failure")
if recon_bad or q_bad or ratio_bad or ratio_coord_bad or tangent_bad or sample_bad:
    concerns.append("hit reconstruction/ratio/tangent/sample audit failure")
if coeff_bad or dict(lam_counts) != {1: N}:
    concerns.append("coefficient identity failure")
if full_bad or full_not_bijective or full_eval_mismatch:
    concerns.append("full 4545-point check failure")
if CANON_SET != CANON16_MAPPED:
    concerns.append("F16/F64 projective hit-set mismatch")
if not SUBSET_AUDIT["found_equals_expected_projectively"]:
    concerns.append("alternate-frame subset mismatch")
if alt_dry["n_candidates_tested_recomputed"] != RAW["n_candidates_tested"]:
    concerns.append("alternate-frame candidate-count mismatch")

VERDICT = "AGREES: all independent checks pass; no discrepancies" if not concerns else "DISCREPANCIES: " + "; ".join(concerns)

RESULT = {
    "claim": "|Aut_F64(66880)| = 25920 (K2971)",
    "rep": REP,
    "verdict": VERDICT,
    "concerns": concerns,
    "runtime_seconds": round(time.time() - T0, 1),
    "field_audit": FIELD_AUDIT,
    "geometry_audit": GEOM_AUDIT,
    "basis_audit": BASIS_AUDIT,
    "enumeration_audit": ENUM_AUDIT,
    "hit_verification": HIT_AUDIT,
    "f16_comparison": F16_COMPARISON,
    "independent_alternate_frame_subset": SUBSET_AUDIT,
    "sanity": SANITY,
    "completeness_audit": {
        "a_basis_is_projective_frame": (
            "P0,P1 are distinct Eckardt points on line L1; P2,P3 are distinct Eckardt points on "
            "a line L2 skew to L1.  Two distinct points on each of two skew lines give four "
            "linearly independent vectors in 4-space (matrix rank 4 and inverse checked), so "
            "P is a projective frame."
        ),
        "b_every_automorphism_appears": (
            "For a smooth cubic surface, Aut(X) is the stabilizer of X in PGL4(F64) (from the "
            "anticanonical embedding).  It permutes F64-lines and F64-Eckardt points, so the "
            "image of (P0,P1,P2,P3) is an ordered collinear Eckardt pair and an ordered pair on "
            "a skew line: one of 540*16*20=172800 enumerated Q tuples."
        ),
        "c_parameterization_covers_exactly_once": (
            "Scale M so c0=1.  Then c1=r1 and c3=c2*r2, with r1,r2 forced by the 3-point "
            "coordinate sets of the remaining Eckardt points on the two lines.  The tangent "
            "condition at R gives alpha+c2*beta=0.  Here cR=(1,0,1,0), so R=P0+P2, "
            "alpha=gQ0.Q0=0 (Euler on X) and beta=gQ0.Q2.  Thus beta!=0 forces c2=0 "
            "(excluded), while beta=0 allows all 63 nonzero c2.  Reconstruction from "
            "(Q,r1,r2,c2) matches every stored hit exactly; all 25920 projective matrices are distinct."
        ),
        "d_linear_tangent_condition": (
            "R is the minimum-index Eckardt point in T_P0 outside L1; for this basis "
            "R=0, cR=(1,0,1,0).  All 13 Eckardt points in T_P0 satisfy the tangent condition "
            "for every stored hit (0 failures), and TP0 is independently computed from the gradient."
        ),
        "e_ratio_rule": (
            "E2 ~ P0+t P1 => M E2 ~ Q0+t*r1 Q1; checked for every other Eckardt point on L1,L2 "
            "for all 25920 hits (0 failures), and every r1/r2 candidate set has size 3 for every "
            "ordered line pair.  Stored r1,r2 all belong to the appropriate candidate sets."
        ),
        "f_sample_filter_safe": (
            "All 12 deterministic sample points lie on X(F64); an automorphism sends X(F64) into "
            "X(F64), so a true automorphism cannot be discarded by this necessary filter.  All "
            "25920 stored hits were rechecked against the original 12-point filter (0 failures). "
            "The alternate-frame rerun uses a different 12-point sample sample and exact identity."
        ),
        "g_polynomial_identity_exact": (
            "F_rep is homogeneous degree 3 in four variables, with degree 3<64 in each variable. "
            "The coefficient expansion of F(Mx) is exact over F64; comparing all 20 coefficients "
            "with F(x) gives lambda=1 for every hit.  For 40 random hits we also evaluated "
            "F(Mx)=F(x) directly at all 4545 points of X(F64) and checked bijection on X (0 failures)."
        ),
        "h_f16_comparison": (
            "All F16 hits also have entries in the F4 subfield; under the unique field isomorphism "
            "between the F4 subfields, their canonical projective matrices equal the F64 hit set "
            "exactly.  Since F4 is contained in both F16 and F64, this identifies Aut_F64 with "
            "Aut_F16 and with the F4-defined geometric automorphism group of order 25920."
        ),
        "i_no_known_flaw": (
            "No flaw found in the enumeration or in the claim.  Standard inputs not re-proved from "
            "first principles: smoothness/nondegeneracy of the cubic and the fact Aut(X) embeds "
            "in PGL4 via the anticanonical embedding.  Completeness of the C++ line dump is "
            "audited from its exhaustive 4-point pair test and verified against direct Fval."
        ),
    },
}

with open(os.path.join(OUT, "verify_f64_aut_count.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(RESULT, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("VERDICT:", VERDICT)
print("hits", N, "distinct", len(EXACT_SET), "canon", len(CANON_SET),
      "entries", ENTRY_SET)
print("candidate count", ENUM_AUDIT["n_candidates_tested_recomputed"],
      "branches", ENUM_AUDIT["branch_counts"])
print("coeff", dict(lam_counts), "invs", inv_missing, "products bad", product_bad,
      "generated", len(closure), len(gens))
print("ratio", ratio_coord_bad, "tangent", tangent_bad, "sample", sample_bad,
      "full", full_bad, full_not_bijective, full_eval_mismatch)
print("F16 mapped equality", CANON_SET == CANON16_MAPPED)
print("alt subset", len(selected), "tested", subset_tested, "expected/found",
      len(expected), len(found), "equal", found == expected)
print("runtime %.1fs" % (time.time() - T0))
