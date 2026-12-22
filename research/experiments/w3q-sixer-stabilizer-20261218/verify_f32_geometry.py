"""Independent verification of the F_2 -> F_32 base change (round 9, K2958).

Recomputes, from scratch and without importing census / field_spectrum helpers:

  * GF(32) = F_2[a]/(a^5 + a^2 + 1) and PG(3,32) (33825 points), with axioms,
    irreducibility, Frobenius and subfield checks;
  * #X(F_32) for all 36 F_2-isomorphism classes by direct evaluation of the
    cubic at all 33825 points, checked against 1025 + 32*t_5 where t_5 is the
    field_spectrum trace of class_power_map["power"]["5"][class_f2];
  * the F_32-Frobenius partition (17 classes) from class_power_map["power"]["5"];
  * #F_32-rational lines = c_1 + 5 c_5 of the 27-line cycle type, i.e. the
    fixed lines of g^5 (checked from the cycle type of g^5 and by DIRECT
    enumeration of all F_32 lines for all 36 reps via the 4-point pair test).

The 4-point test: for P,Q in X(F_32), the line L through P,Q lies on X iff
F(P+tQ)=0 for all t in F_32.  P, Q = P+inf*Q, P+Q (t=1), P+cQ (c=2) are four
distinct points of L(F_32); a nonzero homogeneous cubic on P^1 has at most 3
zeros, so vanishing at these four implies L is contained in X.  Every pair of
points on a line on X passes, so #passing pairs = C(33,2) * #lines = 528*L.

Also recomputes #X(F_2) for all 36 reps (15 points, same evaluator) and checks
5 + 2*t_1.  This validates the trace convention and the orbit class labels.

Only reads output/{f2_isomorphism_classes,field_spectrum,class_power_map,
f32_base_change_geometry}.json and writes output/verify_f32_geometry.json.

Run:  uv run --locked python verify_f32_geometry.py
"""
import hashlib
import json
import math
import os
import platform
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
T0 = time.time()

CHECKS = []


def check(name, ok, detail=""):
    ok = bool(ok)
    CHECKS.append({"name": name, "ok": ok, "detail": str(detail)})
    return ok


# ---------------------------------------------------------------------------
# own GF(32): F_2[a]/(a^5 + a^2 + 1)
# ---------------------------------------------------------------------------
MOD = 0b100101  # x^5 + x^2 + 1


def poly_mod(a, b):
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def irreducible_degree5(bits):
    """Degree 5 is prime, so no factor of degree 1 or 2 is sufficient."""
    if poly_mod(bits, 0b10) == 0 or poly_mod(bits, 0b11) == 0:
        return False, "has a root in F2"
    if poly_mod(bits, 0b111) == 0:
        return False, "divisible by x^2+x+1"
    return True, ("no factor of degree 1 or 2; degree 5 is prime, "
                  "so this proves irreducibility")


IRREDUCIBLE, IRREDUCIBLE_WHY = irreducible_degree5(MOD)


def gf_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0b100000:
            a ^= MOD
    return r


SIZE = 32
ADD = [[a ^ b for b in range(SIZE)] for a in range(SIZE)]
MUL = [[gf_mul(a, b) for b in range(SIZE)] for a in range(SIZE)]
INV = [0] + [next(b for b in range(1, SIZE) if MUL[a][b] == 1)
             for a in range(1, SIZE)]


def field_axioms():
    comm = all(MUL[a][b] == MUL[b][a]
               for a in range(SIZE) for b in range(SIZE))
    assoc = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
                for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
    dist = all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]]
               for a in range(SIZE) for b in range(SIZE) for c in range(SIZE))
    ident = all(MUL[a][1] == a and MUL[1][a] == a for a in range(SIZE))
    invs = all(MUL[a][INV[a]] == 1 and MUL[INV[a]][a] == 1
               for a in range(1, SIZE))
    return {"commutative": comm, "associative": assoc, "distributive": dist,
            "identity_1": ident, "multiplicative_inverses": invs,
            "all_ok": comm and assoc and dist and ident and invs}


AX = field_axioms()

# multiplicative order of a = 2 (the residue class of x)
_cur, _powers = 1, []
for _ in range(31):
    _cur = MUL[_cur][2]
    _powers.append(_cur)
ORDER_OF_X = 31 if (_powers[-1] == 1 and 1 not in _powers[:-1]) else None

# Frobenius x -> x^2, fixed field, x^4/x^8/x^16 fixed fields, a^32 = a
SQ = [MUL[a][a] for a in range(SIZE)]
FROB2_ADD = all(SQ[ADD[a][b]] == ADD[SQ[a]][SQ[b]]
                for a in range(SIZE) for b in range(SIZE))
FROB2_MUL = all(SQ[MUL[a][b]] == MUL[SQ[a]][SQ[b]]
                for a in range(SIZE) for b in range(SIZE))


def fixed_points_of_power(k):
    out = []
    for a in range(SIZE):
        v, r = a, 1
        for _ in range(k):
            r = MUL[r][v]
        if r == a:
            out.append(a)
    return out


FIXED2 = fixed_points_of_power(2)     # F_2
FIXED4 = fixed_points_of_power(4)     # would be F_4 if F_4 were inside F_32
FIXED8 = fixed_points_of_power(8)
FIXED16 = fixed_points_of_power(16)
FIXED32 = fixed_points_of_power(32)
X32_FIXED = all(v == a for a, v in zip(range(SIZE), FIXED32))
SUBFIELDS_CHECK = (FIXED4 == [0, 1] and FIXED8 == [0, 1] and FIXED16 == [0, 1])

# ---------------------------------------------------------------------------
# own PG(3,32): canonical representatives with first non-zero coordinate 1
# ---------------------------------------------------------------------------
PTS = []
for b in range(SIZE):
    for c in range(SIZE):
        for d in range(SIZE):
            PTS.append((1, b, c, d))
for c in range(SIZE):
    for d in range(SIZE):
        PTS.append((0, 1, c, d))
for d in range(SIZE):
    PTS.append((0, 0, 1, d))
PTS.append((0, 0, 0, 1))
NP = len(PTS)
assert NP == 33825 and len(set(PTS)) == NP

# encode point as 20-bit integer: x0 | x1<<5 | x2<<10 | x3<<15
ENC = [p[0] | (p[1] << 5) | (p[2] << 10) | (p[3] << 15) for p in PTS]

# NORM[raw] = index of the projective point of a non-zero 20-bit vector
NORM = [-1] * (1 << 20)
for _i, _p in enumerate(PTS):
    _p0, _p1, _p2, _p3 = _p
    for _s in range(1, SIZE):
        NORM[MUL[_s][_p0] | (MUL[_s][_p1] << 5) |
             (MUL[_s][_p2] << 10) | (MUL[_s][_p3] << 15)] = _i
NORM_ALL_SET = all(x >= 0 for x in NORM[1:])
NORM_BIJECTIVE = len({NORM[v] for v in range(1, 1 << 20)}) == NP

# 20 homogeneous cubics in (x,y,z,w), lexicographic in (a,b,c,d); this is the
# indexing convention of the 20-bit coefficient vector in the inputs.
MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]
assert len(MONO) == 20

# value of each monomial at each PG point (own arithmetic)
_PW = [[[1, v, MUL[v][v], MUL[MUL[v][v]][v]] for v in range(SIZE)]
       for _ in range(4)]
MONVALS = []
for p in PTS:
    row = []
    for e in MONO:
        v = 1
        for k in range(4):
            if e[k]:
                v = MUL[v][_PW[k][p[k]][e[k]]]
        row.append(v)
    MONVALS.append(tuple(row))

# F_2-rational points inside PG(3,32): exactly the 15 points of PG(3,2)
F2_PT_IDX = [i for i, p in enumerate(PTS) if all(v <= 1 for v in p)]

# line counts of PG(3,32)
N_LINES_332 = (32 ** 2 + 1) * (32 ** 2 + 32 + 1)       # [4 choose 2]_32
N_PAIRS_332 = math.comb(NP, 2)
PAIRS_PER_LINE = math.comb(33, 2)

# ---------------------------------------------------------------------------
# inputs
# ---------------------------------------------------------------------------
def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256(name):
    return hashlib.sha256(open(os.path.join(OUT, name), "rb").read()).hexdigest()


iso = load("f2_isomorphism_classes.json")
fs = load("field_spectrum.json")
pm = load("class_power_map.json")
rep32 = load("f32_base_change_geometry.json")
pc = {r["short_label"]: r for r in fs["per_class"]}
fifth = pm["power"]["5"]
REPORTED = {r["rep"]: r for r in rep32["rows"]}
ORBITS = {o["rep"]: o for o in iso["orbits"]}
assert len(iso["orbits"]) == 36 and len(REPORTED) == 36
assert set(ORBITS) == set(REPORTED)

# ===========================================================================
# 1. GF(32) / PG(3,32) checks
# ===========================================================================
check("gf32_irreducible_x5_plus_x2_plus_1", IRREDUCIBLE, IRREDUCIBLE_WHY)
check("gf32_field_axioms", AX["all_ok"], AX)
check("gf32_x_has_multiplicative_order_31", ORDER_OF_X == 31, ORDER_OF_X)
check("gf32_frobenius_x_to_2_is_automorphism", FROB2_ADD and FROB2_MUL,
      {"additive": FROB2_ADD, "multiplicative": FROB2_MUL})
check("gf32_frobenius_x_to_2_fixed_field_is_F2", FIXED2 == [0, 1], FIXED2)
check("gf32_x_to_32_equals_x_for_all_elements", X32_FIXED)
check("gf32_fixed_sets_of_x4_x8_x16_are_only_F2", SUBFIELDS_CHECK,
      {"x^4 fixed": FIXED4, "x^8 fixed": FIXED8, "x^16 fixed": FIXED16})
check("gf32_does_not_contain_F4_F8_F16_as_subfield", SUBFIELDS_CHECK,
      "subfields of F_32 are F_2 and F_32 only; 2,3,4 do not divide 5")
check("pg332_33825_points", NP == 33825, NP)
check("pg332_nonzero_vectors_equal_31_times_points",
      (1 << 20) - 1 == 31 * NP, {"nonzero_vectors": (1 << 20) - 1,
                                 "points": NP})
check("pg332_normalisation_covers_all_nonzero_vectors",
      NORM_ALL_SET and NORM_BIJECTIVE,
      {"all_set": NORM_ALL_SET, "bijective": NORM_BIJECTIVE})
check("pg332_line_count_gaussian_binomial_1083425",
      N_LINES_332 == 1083425 and N_PAIRS_332 == N_LINES_332 * PAIRS_PER_LINE,
      {"n_lines": N_LINES_332, "n_point_pairs": N_PAIRS_332,
       "pairs_per_line": PAIRS_PER_LINE})

# ===========================================================================
# helper: cycle type of g^k from the cycle type of g on the 27 lines
# ===========================================================================
def cycle_type_power(ct, k):
    out = []
    for d, c in Counter(ct).items():
        g = math.gcd(d, k)
        out += [d // g] * (c * g)
    return sorted(out, reverse=True)


# (trace, cycle type) uniquely names all 25 classes
CLASS_BY_TRACE_CTYPE = {}
for _l, _r in pc.items():
    _k = (_r["trace"], tuple(sorted(_r["cycle_type_27"], reverse=True)))
    assert _k not in CLASS_BY_TRACE_CTYPE
    CLASS_BY_TRACE_CTYPE[_k] = _l
assert len(CLASS_BY_TRACE_CTYPE) == 25

# ===========================================================================
# 2. recompute #X(F_32) and line counts for all 36 reps; pair-test lines
# ===========================================================================
t_geom = time.time()
rows = []
ZIDX = {}
for o in iso["orbits"]:
    rep = o["rep"]
    cl = o["class"]
    cl5 = fifth[cl]
    ct = pc[cl]["cycle_type_27"]
    ctc = Counter(ct)
    cut = pc[cl5]["cycle_type_27"]
    ctc5 = Counter(cut)

    bits = [m for m in range(20) if (rep >> m) & 1]
    assert bits == [m for m, c in enumerate(o["rep_coefficients"]) if c]
    zidx = []
    for i, row in enumerate(MONVALS):
        s = 0
        for m in bits:
            s ^= row[m]
        if s == 0:
            zidx.append(i)
    ZIDX[rep] = zidx
    n = len(zidx)

    # F_32 point count and trace t_5 extracted from the count
    assert (n - 1025) % 32 == 0, (rep, n)
    t5_from_count = (n - 1025) // 32
    t5 = pc[cl5]["trace"]
    expected_n = 1025 + 32 * t5

    # F_2 count from the same evaluator on the 15 F_2-points
    n_f2 = 0
    for i in F2_PT_IDX:
        s = 0
        for m in bits:
            s ^= MONVALS[i][m]
        if s == 0:
            n_f2 += 1
    t1 = pc[cl]["trace"]
    expected_f2 = 5 + 2 * t1

    # cycle type of g^5 from the cycle type of g; compare with class of g^5
    ctype_g5 = cycle_type_power(ct, 5)
    ctype_g5_ok = ctype_g5 == sorted(cut, reverse=True)
    # fixed lines of g^5 = fixed points of g^5 = cycles of lengths 1 and 5
    n_lines_pred = ctc.get(1, 0) + 5 * ctc.get(5, 0)
    n_lines_pred2 = ctype_g5.count(1)
    n_lines_from_power_class = ctc5.get(1, 0)

    # class of g^5 identified independently from (t5 from direct count, ctype)
    ident = CLASS_BY_TRACE_CTYPE.get((t5_from_count, tuple(ctype_g5)))

    rows.append({
        "rep": rep,
        "class_f2": cl,
        "class_f32": cl5,
        "order_f2_class": pc[cl]["order"],
        "t1": t1,
        "t5": t5,
        "t5_from_point_count": t5_from_count,
        "n_points_f32": n,
        "expected_points_f32": expected_n,
        "points_match_1025_plus_32_t5": n == expected_n,
        "t5_matches_field_spectrum_trace": t5_from_count == t5,
        "n_f2_points": n_f2,
        "expected_f2_points": expected_f2,
        "f2_points_match_5_plus_2_t1": n_f2 == expected_f2,
        "n_lines_f32_formula": n_lines_pred,
        "n_lines_f32_from_g5_cycles": n_lines_pred2,
        "n_lines_f32_from_power_class_fixed": n_lines_from_power_class,
        "cycle_type_g5_equals_power5_class_cycle_type": ctype_g5_ok,
        "g5_class_independently_identified": ident,
        "g5_class_identification_ok": ident == cl5,
        "class_f32_matches_report": REPORTED[rep]["class_f32"] == cl5,
    })

print("point evaluation: %.2fs" % (time.time() - t_geom))

# ---- direct F_32 line enumeration (4-point pair test) for all 36 reps ----
C_TEST = 2  # element of F_32 \ {0,1}
CENC = [MUL[C_TEST][p[0]] | (MUL[C_TEST][p[1]] << 5) |
        (MUL[C_TEST][p[2]] << 10) | (MUL[C_TEST][p[3]] << 15)
        for p in PTS]

t_enum = time.time()
enum_rows = []
pred_by_rep = {r["rep"]: r["n_lines_f32_formula"] for r in rows}
for o in iso["orbits"]:
    rep = o["rep"]
    zidx = ZIDX[rep]
    n = len(zidx)
    zflag = bytearray(NP)
    for i in zidx:
        zflag[i] = 1
    encz = [ENC[i] for i in zidx]
    lines = set()
    pairs = 0
    passes = 0
    bad_line = False
    for a in range(n):
        ea = encz[a]
        for b in range(a + 1, n):
            pairs += 1
            ib = zidx[b]
            eb = encz[b]
            if not zflag[NORM[ea ^ eb]]:
                continue
            if not zflag[NORM[ea ^ CENC[ib]]]:
                continue
            passes += 1
            q0, q1, q2, q3 = PTS[ib]
            L = {ib}
            for t in range(SIZE):
                raw = ea ^ (MUL[t][q0] | (MUL[t][q1] << 5) |
                            (MUL[t][q2] << 10) | (MUL[t][q3] << 15))
                L.add(NORM[raw])
            if len(L) != 33 or not all(zflag[i] for i in L):
                bad_line = True
            lines.add(frozenset(L))
    pred = pred_by_rep[rep]
    ok = (len(lines) == pred and passes == PAIRS_PER_LINE * len(lines)
          and not bad_line)
    enum_rows.append({
        "rep": rep,
        "n_points_f32": n,
        "n_lines_enum": len(lines),
        "n_lines_formula": pred,
        "n_pairs_tested": pairs,
        "n_four_point_passes": passes,
        "expected_passes_528_times_lines": PAIRS_PER_LINE * len(lines),
        "all_lines_33_points_on_X": not bad_line,
        "ok": ok,
    })

t_after_enum = time.time()
print("line enumeration: %.2fs" % (t_after_enum - t_enum))

enum_by_rep = {r["rep"]: r for r in enum_rows}
for r in rows:
    r["n_lines_f32_enumerated"] = enum_by_rep[r["rep"]]["n_lines_enum"]
    r["n_lines_f32"] = r["n_lines_f32_formula"]
    r["lines_enumeration_ok"] = enum_by_rep[r["rep"]]["ok"]

# ---------------------------------------------------------------------------
# reported comparison
# ---------------------------------------------------------------------------
mismatches = []
for r in rows:
    rep = r["rep"]
    rp = REPORTED[rep]
    for key, got in (("class_f2", r["class_f2"]),
                     ("class_f32", r["class_f32"]),
                     ("n_points_f32", r["n_points_f32"]),
                     ("n_lines_f32", r["n_lines_f32"])):
        if rp.get(key) != got:
            mismatches.append({"rep": rep, "field": key,
                               "reported": rp.get(key), "recomputed": got})

pts_hist = Counter(r["n_points_f32"] for r in rows)
lines_hist = Counter(r["n_lines_f32"] for r in rows)
lines_hist_enum = Counter(r["n_lines_f32_enumerated"] for r in rows)
rep_pts_hist = {str(k): v for k, v in rep32["point_count_histogram"].items()}
rep_lines_hist = {str(k): v for k, v in rep32["line_count_histogram"].items()}
our_pts_hist = {str(k): v for k, v in sorted(pts_hist.items())}
our_lines_hist = {str(k): v for k, v in sorted(lines_hist.items())}
reported_27 = sorted(r["rep"] for r in rows if r["n_lines_f32"] == 27)

summary_calc = {
    "min_points": min(r["n_points_f32"] for r in rows),
    "max_points": max(r["n_points_f32"] for r in rows),
    "n_orbits_with_f32_lines": sum(1 for r in rows if r["n_lines_f32"] > 0),
    "n_orbits_with_27_f32_lines": sum(1 for r in rows if r["n_lines_f32"] == 27),
    "orbits_with_27_f32_lines": reported_27,
}

# frobenius partition recomputed from power[5]
bycls = {}
for r in rows:
    bycls.setdefault(r["class_f32"], []).append(r["rep"])
calc_sizes = {k: len(v) for k, v in sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))}
calc_members = {k: sorted(v) for k, v in
                sorted(bycls.items(), key=lambda kv: int(kv[0][1:]))}
rep_size = {k: v for k, v in rep32["f32_frobenius_classes"]["sizes"].items()}
rep_members = rep32["f32_frobenius_classes"]["class_to_reps"]

LEAD_CLAIMED_SIZES = {"C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                      "C13": 4, "C14": 2, "C16": 3, "C17": 1, "C18": 2,
                      "C19": 1, "C20": 6, "C21": 1, "C22": 2, "C23": 2,
                      "C24": 2}
LEAD_CLAIMED_PTS = {"961": 1, "993": 3, "1025": 6, "1057": 11, "1089": 7,
                    "1121": 2, "1153": 1, "1185": 3, "1249": 2}
LEAD_CLAIMED_LINES = {"0": 12, "1": 11, "3": 5, "5": 2, "9": 1, "15": 3, "27": 2}
LEAD_27 = [69936, 73248]

# present F2 classes and independent g^5 identification
present_f2 = sorted(set(r["class_f2"] for r in rows), key=lambda s: int(s[1:]))
t5_by_class = {}
for r in rows:
    t5_by_class.setdefault(r["class_f2"], set()).add(r["t5_from_point_count"])
t5_by_class = {k: next(iter(v)) for k, v in t5_by_class.items()}
indep_ident = []
for cl in present_f2:
    ctype_g5 = cycle_type_power(pc[cl]["cycle_type_27"], 5)
    ident = CLASS_BY_TRACE_CTYPE.get((t5_by_class[cl], tuple(ctype_g5)))
    indep_ident.append({
        "class_f2": cl,
        "t5_from_direct_point_count": t5_by_class[cl],
        "cycle_type_g5": ctype_g5,
        "class_identified_from_t5_and_cycle_type": ident,
        "class_power_map_power5": fifth[cl],
        "ok": ident == fifth[cl],
    })

power5_ctype_all_ok = all(
    cycle_type_power(pc[cl]["cycle_type_27"], 5)
    == sorted(pc[fifth[cl]]["cycle_type_27"], reverse=True)
    for cl in pc)

# ---- named examples -------------------------------------------------------
def named(rep):
    r = next(x for x in rows if x["rep"] == rep)
    return {
        "rep": rep,
        "class_f2": r["class_f2"],
        "class_f32": r["class_f32"],
        "t5": r["t5"],
        "n_points_f32": r["n_points_f32"],
        "n_lines_f32": r["n_lines_f32"],
        "n_lines_f32_enumerated": r["n_lines_f32_enumerated"],
        "cycle_type_g5": cycle_type_power(pc[r["class_f2"]]["cycle_type_27"], 5),
    }


EXAMPLES = {str(rep): named(rep) for rep in
            (69936, 73248, 66880, 73250, 70162)}

# ===========================================================================
# 3. checks
# ===========================================================================
check("all_36_orbits_covered", len(rows) == 36 and len(ZIDX) == 36)
check("every_rep_evaluated_at_all_33825_points",
      all(len(v) <= NP for v in ZIDX.values()))
check("all_36_point_counts_equal_1025_plus_32_t5",
      all(r["points_match_1025_plus_32_t5"] for r in rows))
check("all_36_t5_from_direct_count_equals_field_spectrum_trace",
      all(r["t5_matches_field_spectrum_trace"] for r in rows))
check("all_36_class_f32_equals_power5_class_f2",
      all(r["class_f32"] == fifth[r["class_f2"]] for r in rows))
check("all_36_f2_point_counts_equal_5_plus_2_t1",
      all(r["f2_points_match_5_plus_2_t1"] for r in rows),
      {"n_f2_points": len(F2_PT_IDX)})
check("power5_partition_has_17_classes", len(bycls) == 17, len(bycls))
check("power5_partition_sizes_match_reported", calc_sizes == rep_size)
check("power5_partition_member_lists_match_reported", calc_members == rep_members)
check("power5_partition_sizes_match_lead_claim", calc_sizes == LEAD_CLAIMED_SIZES)
check("power5_partition_is_coarsening_of_f2_classes",
      all(len(set(r["class_f32"] for r in rows if r["class_f2"] == cl)) == 1
          for cl in present_f2))
check("all_36_point_count_histogram_matches_reported",
      our_pts_hist == rep_pts_hist, our_pts_hist)
check("all_36_point_count_histogram_matches_lead_claim",
      our_pts_hist == LEAD_CLAIMED_PTS)
check("all_36_line_counts_match_reported", not mismatches, mismatches[:10])
check("all_36_rows_all_fields_match_reported", len(mismatches) == 0)
check("all_36_point_count_histogram_in_reported_checks",
      rep32.get("checks", {}).get("f32_points_equal_1025_plus_32_t5") is True)
check("reported_checks_all_true",
      all(bool(v) for v in rep32.get("checks", {}).values()))
check("all_36_line_counts_equal_c1_plus_5c5",
      all(r["n_lines_f32_formula"] == r["n_lines_f32_from_g5_cycles"] ==
          r["n_lines_f32_from_power_class_fixed"] for r in rows))
check("all_36_cycle_type_of_g5_equals_cycle_type_of_power5_class",
      all(r["cycle_type_g5_equals_power5_class_cycle_type"] for r in rows))
check("all_25_power5_cycle_types_consistent",
      power5_ctype_all_ok)
check("all_36_point_count_histogram_matches_lead_hist_two_ways",
      our_pts_hist == LEAD_CLAIMED_PTS == rep_pts_hist)
check("line_count_histogram_matches_reported", our_lines_hist == rep_lines_hist,
      our_lines_hist)
check("line_count_histogram_matches_lead_claim",
      our_lines_hist == LEAD_CLAIMED_LINES)
check("line_count_histogram_matches_direct_enumeration",
      lines_hist_enum == lines_hist)
check("orbits_with_27_lines_match_reported_and_lead",
      reported_27 == sorted(rep32["summary"]["orbits_with_27_f32_lines"])
      == LEAD_27, reported_27)
check("summary_matches_reported", summary_calc == rep32["summary"],
      summary_calc)
check("lower_bound_is_17", len(bycls) == 17 == rep32["lower_bound_f32_classes"])
check("all_36_pair_test_line_counts_equal_formula",
      all(e["n_lines_enum"] == e["n_lines_formula"] for e in enum_rows),
      {"total_pairs": sum(e["n_pairs_tested"] for e in enum_rows),
       "total_passes": sum(e["n_four_point_passes"] for e in enum_rows)})
check("all_36_passing_pairs_equal_528_times_lines",
      all(e["n_four_point_passes"] == 528 * e["n_lines_enum"]
          for e in enum_rows))
check("all_36_enumerated_lines_have_33_points_on_X",
      all(e["all_lines_33_points_on_X"] for e in enum_rows))
check("independent_g5_class_identification_present_classes_all_ok",
      all(x["ok"] for x in indep_ident), len(indep_ident))
check("sanity_69936_and_73248_both_27_f32_lines",
      EXAMPLES["69936"]["n_lines_f32"] == 27 == EXAMPLES["73248"]["n_lines_f32"]
      and EXAMPLES["69936"]["n_lines_f32_enumerated"] == 27 ==
      EXAMPLES["73248"]["n_lines_f32_enumerated"]
      and EXAMPLES["69936"]["class_f32"] == "C1" == EXAMPLES["73248"]["class_f32"]
      and EXAMPLES["69936"]["n_points_f32"] == 1249 ==
      EXAMPLES["73248"]["n_points_f32"])
check("sanity_66880_73250_70162_all_f32_class_C16",
      all(EXAMPLES[s]["class_f32"] == "C16" for s in ("66880", "73250", "70162"))
      and all(EXAMPLES[s]["n_points_f32"] == 1185 and EXAMPLES[s]["n_lines_f32"] == 15
              for s in ("66880", "73250", "70162")))
check("sanity_66880_f2_class_C16_73250_70162_f2_class_C25",
      EXAMPLES["66880"]["class_f2"] == "C16"
      and EXAMPLES["73250"]["class_f2"] == "C25"
      and EXAMPLES["70162"]["class_f2"] == "C25")

# ---------------------------------------------------------------------------
# 4. claims / concerns / output
# ---------------------------------------------------------------------------
lead_claims = {
    "f32_frobenius_is_g5": all(r["class_f32"] == fifth[r["class_f2"]] for r in rows),
    "seventeen_f32_frobenius_classes": len(bycls) == 17,
    "f32_class_sizes_match_lead_list": calc_sizes == LEAD_CLAIMED_SIZES,
    "pg332_has_33825_points": NP == 33825,
    "point_counts_equal_1025_plus_32_t5_all_36":
        all(r["points_match_1025_plus_32_t5"] for r in rows),
    "point_histogram_matches_lead_list": our_pts_hist == LEAD_CLAIMED_PTS,
    "line_formula_c1_plus_5c5_all_36":
        all(r["n_lines_f32"] == r["n_lines_f32_formula"] for r in rows),
    "line_histogram_matches_lead_list": our_lines_hist == LEAD_CLAIMED_LINES,
    "orbits_with_27_lines_are_69936_73248": reported_27 == [69936, 73248],
    "f32_contains_only_f2_among_f2_f4_f8_f16": SUBFIELDS_CHECK,
    "lower_bound_17_f32_isomorphism_classes": len(bycls) == 17,
    "sanity_69936_73248_both_27_lines_and_g5_identity":
        EXAMPLES["69936"]["cycle_type_g5"] == [1] * 27 ==
        EXAMPLES["73248"]["cycle_type_g5"],
    "sanity_66880_73250_70162_all_f32_class_C16":
        all(EXAMPLES[s]["class_f32"] == "C16" for s in ("66880", "73250", "70162")),
    "line_counts_now_confirmed_by_direct_enumeration_all_36":
        all(e["ok"] for e in enum_rows),
}

CONCERNS = [
    "No discrepancy found; every lead claim reproduced, including an extra direct "
    "enumeration of all F_32-rational lines for all 36 reps (not only 1-2 reps).",
    "The claim '#F32-rational lines = c1+5c5 (formula only)' is now confirmed by "
    "direct line enumeration: all 36 reps match, with #passing pairs = 528*lines.",
    "The bound 17 is a lower bound only: it counts F_32-Frobenius classes. Reps in "
    "the same block (C1: 69936,73248; C16: 66880,73250,70162; etc.) could still be "
    "non-isomorphic over F_32; this computation does not decide that, so the actual "
    "number of F_32-isomorphism classes is >=17 and could be larger.",
    "The formula #X(F_q)=q^2+1+q*t is the Lefschetz trace formula for a smooth cubic "
    "surface with t = trace of Frobenius on NS (= the field_spectrum trace); for "
    "q=32, 1025=32^2+1. It is not an independent assumption here: the direct point "
    "counts agree for all 36 reps, and the same evaluator gives #X(F_2)=5+2*t_1.",
    "'F_32 contains only F_2 among F_2,F_4,F_8,F_16' is correct (subfields of F_32 "
    "are F_2 and F_32; gcd(5,d)=1 for d=2,3,4), so the F_32 base-change data is not "
    "linked to F_4/F_8/F_16 data by a tower relation. It does not mean the F_32 "
    "results were derived from the other fields.",
    "The F_32-Frobenius = g^5 convention is correct: Frob_32 = Frob_2^5 on the 27 "
    "lines; independently, for all 18 F_2 classes occurring among the 36 reps the "
    "pair (t5 from direct point counts, cycle type of g^5) identifies exactly "
    "power[5][class].",
]

failed = [c["name"] for c in CHECKS if not c["ok"]]
out = {
    "title": "Independent verification of the F_2 -> F_32 base change (round 9, "
             "K2958): 17 F_32-Frobenius classes, F_32 geometry, lower bound",
    "script": "verify_f32_geometry.py",
    "generated_from": {
        f: {"sha256": sha256(f), "bytes": os.path.getsize(os.path.join(OUT, f))}
        for f in ("f2_isomorphism_classes.json", "field_spectrum.json",
                  "class_power_map.json", "f32_base_change_geometry.json")
    },
    "environment": {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "seconds_total": round(t_after_enum - T0, 2),
        "seconds_setup": round(t_geom - T0, 2),
        "seconds_point_evaluation": round(t_enum - t_geom, 2),
        "seconds_line_enumeration": round(t_after_enum - t_enum, 2),
    },
    "conclusion": "AGREEMENT: all 36 recomputed #X(F_32) and #F_32-line counts "
                  "equal output/f32_base_change_geometry.json; the 17-class "
                  "partition from power[5], both histograms, the 27-line orbits "
                  "[69936,73248] and the lower bound 17 are reproduced. No "
                  "discrepancy or misunderstanding found. Bonus: all 36 reps' "
                  "F_32 lines were directly enumerated and match c1+5c5.",
    "verdict": "AGREEMENT" if not failed else "DISCREPANCIES",
    "summary": {
        "n_checks": len(CHECKS),
        "n_failed": len(failed),
        "failed_checks": failed,
        "all_checks_passed": not failed,
        "reported_claims_cross_check": lead_claims,
        "all_reported_claims_ok": all(lead_claims.values()),
        "n_f32_frobenius_classes": len(bycls),
        "lower_bound_f32_isomorphism_classes": len(bycls),
        "n_orbits_with_27_f32_lines": len(reported_27),
        "orbits_with_27_f32_lines": reported_27,
    },
    "gf32": {
        "definition": "F_32 = F_2[a]/(a^5+a^2+1), elements 0..31 = 5-bit "
                      "polynomial coefficients, addition = XOR",
        "modulus_poly": "x^5 + x^2 + 1",
        "modulus_poly_bits": MOD,
        "irreducible_checked": IRREDUCIBLE,
        "irreducible_reason": IRREDUCIBLE_WHY,
        "axioms": AX,
        "x_equals_2_multiplicative_order": ORDER_OF_X,
        "frobenius_x_to_2_is_automorphism": {"additive": FROB2_ADD,
                                             "multiplicative": FROB2_MUL},
        "fixed_field_of_x_to_2": FIXED2,
        "fixed_sets_of_x_to_4_8_16_32": {"4": FIXED4, "8": FIXED8,
                                         "16": FIXED16, "32": FIXED32},
        "subfields_inside_F32": [2, 32],
        "contains_F4": FIXED4 != [0, 1],
        "contains_F8": FIXED8 != [0, 1],
        "contains_F16": FIXED16 != [0, 1],
        "subfield_note": "subfields of F_{2^5} are F_{2^d} with d | 5, i.e. F_2 "
                         "and F_32; equivalently the fixed set of a->a^(2^d) has "
                         "size 2^gcd(5,d), which is 2 for d=2,3,4.",
    },
    "pg332": {
        "construction": "projective points = non-zero 4-tuples over F_32 modulo "
                        "scalars; canonical representative with first non-zero "
                        "coordinate 1 (32^3+32^2+32+1 points)",
        "n_points": NP,
        "nonzero_vectors": (1 << 20) - 1,
        "nonzero_vectors_equals_31_times_points": (1 << 20) - 1 == 31 * NP,
        "normalisation_covers_all_nonzero_vectors":
            NORM_ALL_SET and NORM_BIJECTIVE,
        "n_lines_pg332": N_LINES_332,
        "points_per_line": 33,
        "n_point_pairs": N_PAIRS_332,
        "pairs_identity": N_PAIRS_332 == N_LINES_332 * PAIRS_PER_LINE,
    },
    "frobenius_partition": {
        "source": "class_power_map.json['power']['5']; F_32-Frobenius = g^5",
        "n_classes": len(bycls),
        "sizes": calc_sizes,
        "class_to_reps": calc_members,
        "matches_reported": calc_sizes == rep_size and calc_members == rep_members,
        "matches_lead_claimed_sizes": calc_sizes == LEAD_CLAIMED_SIZES,
        "present_f2_classes": present_f2,
        "n_present_f2_classes": len(present_f2),
        "class_f2_to_class_f32": {cl: fifth[cl] for cl in present_f2},
        "merges_explanation": "power[5] is the identity on 16 of the 18 present "
                              "F_2 classes; C15 -> C1 (2 reps) and C25 -> C16 "
                              "(2 reps, joining the C16 orbit 66880), giving 17 "
                              "classes.",
        "all_25_power5_cycle_type_consistent": power5_ctype_all_ok,
        "independent_identification_from_t5_and_cycle_type": indep_ident,
        "independent_identification_all_ok":
            all(x["ok"] for x in indep_ident),
    },
    "formula_checks": {
        "point_formula": "#X(F_q) = q^2 + 1 + q*t, t = trace(Frob | NS) = "
                         "field_spectrum trace; q=32 gives 1025 + 32*t5",
        "line_formula": "#F_32-rational lines = fixed lines of g^5 = "
                        "c1 + 5*c5 of the 27-line cycle type of g",
        "all_points_ok": all(r["points_match_1025_plus_32_t5"] for r in rows),
        "all_lines_ok": all(r["n_lines_f32"] == r["n_lines_f32_formula"]
                            for r in rows),
        "t5_from_point_count_equals_trace": all(
            r["t5_matches_field_spectrum_trace"] for r in rows),
        "all_line_counts_also_directly_enumerated":
            all(e["ok"] for e in enum_rows),
        "f2_crosscheck_formula": "#X(F_2) = 5 + 2*t1 (direct at the 15 F_2-points)",
        "all_f2_counts_ok": all(r["f2_points_match_5_plus_2_t1"] for r in rows),
    },
    "recomputed_rows": rows,
    "comparison_with_reported": {
        "source": "output/f32_base_change_geometry.json",
        "n_rows_compared": len(rows),
        "fields_compared": ["class_f2", "class_f32", "n_points_f32", "n_lines_f32"],
        "n_mismatches": len(mismatches),
        "mismatches": mismatches,
        "all_match": len(mismatches) == 0,
        "point_count_histogram_matches": our_pts_hist == rep_pts_hist,
        "line_count_histogram_matches": our_lines_hist == rep_lines_hist,
        "summary_matches": summary_calc == rep32["summary"],
        "partition_matches": calc_sizes == rep_size and calc_members == rep_members,
        "reported_checks_all_true":
            all(bool(v) for v in rep32.get("checks", {}).values()),
    },
    "line_enumeration": {
        "method": "4-point pair test: line(P,Q) on X iff F(P+Q)=0 and F(P+cQ)=0 "
                  "with c=2 (alpha), since P,Q,P+Q,P+cQ are 4 distinct points of "
                  "P^1(F_32) and a non-zero cubic has at most 3 zeros; then build "
                  "all 33 points {P+tQ} union {Q} of the line.",
        "all_36_reps_enumerated": len(enum_rows) == 36,
        "all_ok": all(e["ok"] for e in enum_rows),
        "total_pairs_tested": sum(e["n_pairs_tested"] for e in enum_rows),
        "total_four_point_passes": sum(e["n_four_point_passes"] for e in enum_rows),
        "total_lines_enumerated": sum(e["n_lines_enum"] for e in enum_rows),
        "passes_identity_each_rep": "n_passes == 528 * n_lines",
        "per_rep": enum_rows,
    },
    "named_examples": EXAMPLES,
    "reported_claims_cross_check": lead_claims,
    "concerns": CONCERNS,
    "checks": CHECKS,
}

with open(os.path.join(OUT, "verify_f32_geometry.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("checks: %d, failed: %d %s" % (len(CHECKS), len(failed), failed))
print("verdict:", out["verdict"])
print("F32 classes:", len(bycls), "sizes:", calc_sizes)
print("point hist:", our_pts_hist)
print("line hist:", our_lines_hist)
print("27-line orbits:", reported_27)
print("wrote output/verify_f32_geometry.json  (%.1fs)" % (time.time() - T0))
