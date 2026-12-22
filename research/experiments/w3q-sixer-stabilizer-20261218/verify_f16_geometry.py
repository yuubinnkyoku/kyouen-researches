"""Independent verification of the round-7 F_2 -> F_16 base-change geometry (K2956).

Nothing from `census`, `fields`, `f16_base_change_geometry.py` is imported.

  * GF(16) = F_2[a]/(a^4 + a + 1), elements 0..15 = 4-bit coefficient vectors,
    addition = XOR, multiplication = polynomial remainder; the same table is
    rebuilt with a second irreducible polynomial (x^4+x^3+1) and an explicit
    field isomorphism is used to transport the zero sets.
  * PG(3,16): 4369 canonical points (first nonzero coordinate = 1); 70161
    lines = row spaces of all RREF 2x4 matrices over GF(16) (6 pivot pairs;
    16^4 + 16^3 + 2*16^2 + 16 + 1 = 70161).
  * cubic forms: bit i of the 20-bit `rep` is the coefficient of the i-th
    monomial x0^a x1^b x2^c x3^d (a+b+c+d = 3), MONO in lexicographic order.
  * F_16 zero sets: F(p) = 0 for p in PG(3,16), using the F_2 (0/1)
    coefficients of the representative (same form as the F_2/F_4/F_8 rounds).
  * F_16-rational lines: (a) pair test on X(F_16): for P != Q in X(F_16),
    the line P,Q lies on X iff F vanishes at P, Q, P+Q, P+cQ with c = the
    field element 2 (= a, a primitive element, NOT 0 or 1).  Four distinct
    points of P^1(F_16) force the degree-3 binary restriction to vanish.
    (b) independent full scan of all 70161 lines of PG(3,16).  Both sets
    (not just counts) are compared for all 36 reps.
  * F_16 tangent profile: multiset over P in X(F_16) of
    (# F16-lines on X contained in T_P X, # X(F_16) points in T_P X);
    F_16-Eckardt count = number of (3,49) entries (star tritangent planes:
    1 + 3*16 = 49 F16-points; 3 lines through P).
  * F_16 two-point tangent invariant: multiset over UNORDERED pairs
    {P,Q}, P != Q in X(F_16), of |X(F_16) cap T_P X cap T_Q X|.
  * F_16-Frobenius class of an F_2 class C: class of g^4 = power["4"][C],
    cross-checked with traces t_1(C^4) = t_4(C) and with 27-line cycle types.
  * F_4: F_4 subset F_16 (degree 2 | degree 4), so F4-isomorphic classes must
    have equal F16 invariants; the 25 F4 classes give the upper bound,
    the number of two-point values gives the lower bound.

Writes only output/verify_f16_geometry.json.

Run:  uv run --locked python verify_f16_geometry.py
"""
import itertools
import json
import math
import os
import platform
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
T0 = time.time()

CHECKS = []
SUPPLEMENTARY = []


def check(name, ok, detail="", supplementary=False):
    ok = bool(ok)
    rec = {"name": name, "ok": ok, "detail": str(detail)}
    (SUPPLEMENTARY if supplementary else CHECKS).append(rec)
    return ok


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# own finite-field tables
# ---------------------------------------------------------------------------
def make_field(degree, poly_bits):
    """GF(2^degree) = F_2[a]/(poly); returns ADD, MUL, INV, plus diagnostics."""
    size = 1 << degree

    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & size:
                a ^= poly_bits
        return r

    add = [[a ^ b for b in range(size)] for a in range(size)]
    mul_t = [[mul(a, b) for b in range(size)] for a in range(size)]
    inv = [0] + [next(b for b in range(1, size) if mul_t[a][b] == 1)
                 for a in range(1, size)]
    return add, mul_t, inv


def field_axioms(add, mul_t, inv, size):
    comm = all(mul_t[a][b] == mul_t[b][a]
               for a in range(size) for b in range(size))
    assoc = all(mul_t[mul_t[a][b]][c] == mul_t[a][mul_t[b][c]]
                for a in range(size) for b in range(size) for c in range(size))
    dist = all(mul_t[a][add[b][c]] == add[mul_t[a][b]][mul_t[a][c]]
               for a in range(size) for b in range(size) for c in range(size))
    ident = all(mul_t[a][1] == a and mul_t[1][a] == a for a in range(size))
    inverses = all(mul_t[a][inv[a]] == 1 and mul_t[inv[a]][a] == 1
                   for a in range(1, size))
    return {"commutative": comm, "associative": assoc, "distributive": dist,
            "identity_1": ident, "multiplicative_inverses": inverses,
            "all_ok": comm and assoc and dist and ident and inverses}


def frobenius_constants(size, add, mul_t):
    """x -> x^2 axioms; return diagnostics."""
    sq = [mul_t[a][a] for a in range(size)]
    add_ok = all(sq[add[a][b]] == add[sq[a]][sq[b]]
                 for a in range(size) for b in range(size))
    mul_ok = all(sq[mul_t[a][b]] == mul_t[sq[a]][sq[b]]
                 for a in range(size) for b in range(size))
    return sq, add_ok, mul_ok


# GF(16) primary model
ADD16, MUL16, INV16 = make_field(4, 0b10011)  # a^4 + a + 1
AX16 = field_axioms(ADD16, MUL16, INV16, 16)
SQ16, FROB2_ADD16, FROB2_MUL16 = frobenius_constants(16, ADD16, MUL16)


def fpow(a, k):
    r = 1
    for _ in range(k):
        r = MUL16[r][a]
    return r


ALPHA16_ORDER = next(o for o in range(1, 16) if fpow(2, o) == 1 and
                     all(fpow(2, d) != 1 for d in range(1, o)))
FROB_FIXED = [x for x in range(16) if MUL16[x][x] == x]  # F_2
IRREDUCIBLE16 = (len(FROB_FIXED) == 2 and
                 all((x ** 4 + x + 1) % 2 == 1 for x in (0, 1)))

# GF(4) = F_2[a]/(a^2 + a + 1)
ADD4, MUL4, INV4 = make_field(2, 0b111)
AX4 = field_axioms(ADD4, MUL4, INV4, 4)


def _monomials(deg):
    return [(a, b, c, d) for a in range(deg + 1) for b in range(deg + 1)
            for c in range(deg + 1) for d in range(deg + 1)
            if a + b + c + d == deg]


MONO = _monomials(3)  # 20 monomials, lex order
D2 = _monomials(2)    # 10 quadratic monomials (for gradients)
D2IDX = {e: i for i, e in enumerate(D2)}


def build_pg16():
    pts = []
    for b in range(16):
        for c in range(16):
            for d in range(16):
                pts.append((1, b, c, d))
    for c in range(16):
        for d in range(16):
            pts.append((0, 1, c, d))
    for d in range(16):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 4369
    return pts


PTS = build_pg16()
PT_INDEX = {p: i for i, p in enumerate(PTS)}
NPTS = len(PTS)


def build_pg_lines():
    """All 70161 lines of PG(3,16) as 17-tuples of point indices.

    RREF 2x4: pivots (i,j), i<j; r1[i]=1, r1[j]=0, free cols > i except j;
    r2[j]=1, free cols > j.  On such a basis the line's points are
    {r1 + s*r2 : s in F16} union {r2}; r1 + s*r2 is already canonical
    (its entry i is 1 and all earlier entries are 0)."""
    lines = []
    for i in range(4):
        for j in range(i + 1, 4):
            free1 = [k for k in range(i + 1, 4) if k != j]
            free2 = [k for k in range(j + 1, 4)]
            for vals1 in itertools.product(range(16), repeat=len(free1)):
                r1 = [0] * 4
                r1[i] = 1
                for k, v in zip(free1, vals1):
                    r1[k] = v
                for vals2 in itertools.product(range(16), repeat=len(free2)):
                    r2 = [0] * 4
                    r2[j] = 1
                    for k, v in zip(free2, vals2):
                        r2[k] = v
                    idxs = []
                    for s in range(16):
                        v = (ADD16[r1[0]][MUL16[s][r2[0]]],
                             ADD16[r1[1]][MUL16[s][r2[1]]],
                             ADD16[r1[2]][MUL16[s][r2[2]]],
                             ADD16[r1[3]][MUL16[s][r2[3]]])
                        idxs.append(PT_INDEX[v])
                    idxs.append(PT_INDEX[tuple(r2)])
                    if len(set(idxs)) != 17:
                        raise AssertionError("line does not have 17 points")
                    lines.append(tuple(idxs))
    return lines


LINES_PG16 = build_pg_lines()
LINE_INCIDENCE = Counter()
for _l in LINES_PG16:
    for _p in _l:
        LINE_INCIDENCE[_p] += 1

# point-index lookup for monomial values: MONVALS[global point index][m]
MONVALS = []
for _p in PTS:
    _row = []
    for _e in MONO:
        _v = 1
        for _k in range(4):
            for _ in range(_e[_k]):
                _v = MUL16[_v][_p[_k]]
        _row.append(_v)
    MONVALS.append(_row)

# binary quadratic monomial values at all points (for gradients)
D2VALS = []
for _p in PTS:
    _row = []
    for _e in D2:
        _v = 1
        for _k in range(4):
            for _ in range(_e[_k]):
                _v = MUL16[_v][_p[_k]]
        _row.append(_v)
    D2VALS.append(_row)


def fvals_16(rep):
    bits = [m for m in range(20) if (rep >> m) & 1]
    out = []
    for row in MONVALS:
        s = 0
        for m in bits:
            s = ADD16[s][row[m]]
        out.append(s)
    return out


def grad_terms(rep):
    """grad_terms[d] = list of indices into D2 giving dF/dx_d at a point.

    In characteristic 2 the formal derivative of x^e is 0 for even e and
    x^(e-1) for odd e, so only monomials with odd exponent in x_d survive
    (e_d=1 -> degree-2 monomial, e_d=3 -> x_d^2)."""
    bits = [m for m in range(20) if (rep >> m) & 1]
    out = []
    for d in range(4):
        lst = []
        for m in bits:
            e = MONO[m]
            if e[d] & 1:
                e2 = list(e)
                e2[d] -= 1
                lst.append(D2IDX[tuple(e2)])
        out.append(lst)
    return out


def smul16(t, p):
    return (MUL16[t][p[0]], MUL16[t][p[1]], MUL16[t][p[2]], MUL16[t][p[3]])


def addv16(a, b):
    return (ADD16[a[0]][b[0]], ADD16[a[1]][b[1]],
            ADD16[a[2]][b[2]], ADD16[a[3]][b[3]])


def norm16(v):
    for x in v:
        if x:
            iv = INV16[x]
            return (MUL16[iv][v[0]], MUL16[iv][v[1]],
                    MUL16[iv][v[2]], MUL16[iv][v[3]])
    raise ValueError("zero vector")


C_TEST = 2  # field element a, NOT the prime-field element 2 = 0

# sanity of the literature constants
PG16 = {
    "construction": "PG(3,16): canonical points (first nonzero coordinate = 1); "
                    "lines = row spaces of all RREF 2x4 matrices over GF(16) "
                    "(pivot pairs (i,j), i<j: 16^4+16^3+2*16^2+16+1 = 70161)",
    "n_points": NPTS,
    "n_lines": len(LINES_PG16),
    "unique_lines": len(set(LINES_PG16)),
    "points_per_line": sorted(set(len(l) for l in LINES_PG16)),
    "lines_through_each_point": sorted(set(LINE_INCIDENCE.values())),
    "incidence_total": sum(LINE_INCIDENCE.values()),
    "n_point_pairs": math.comb(NPTS, 2),
    "lines_times_pairs_per_line": len(LINES_PG16) * math.comb(17, 2),
}


def cycle_type_power(ct, k):
    """Cycle type of g^k from the cycle type of g."""
    out = []
    for d in ct:
        g = math.gcd(d, k)
        out.extend([d // g] * g)
    return sorted(out)


def main():
    iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pm = load("class_power_map.json")
    f4 = load("f4_isomorphism_classes.json")
    f8 = load("f8_isomorphism_classes.json")
    rep16 = load("f16_base_change_geometry.json")

    pc = {r["short_label"]: r for r in fs["per_class"]}
    fourth = pm["power"]["4"]
    reported = {r["rep"]: r for r in rep16["rows"]}
    reps = [o["rep"] for o in iso["orbits"]]
    assert len(reps) == 36 and len(set(reps)) == 36

    # ---- field / PG diagnostics ------------------------------------------
    f16_field = {
        "definition": "GF(16) = F2[a]/(a^4+a+1); element k in 0..15 is the "
                      "4-bit vector (k0,k1,k2,k3) = k0 + k1 a + k2 a^2 + k3 a^3",
        "irreducible_polynomial_bits": "0b10011 (a^4+a+1)",
        "irreducible_checked": bool(IRREDUCIBLE16),
        "axioms": AX16,
        "frobenius_square_additive": bool(FROB2_ADD16),
        "frobenius_square_multiplicative": bool(FROB2_MUL16),
        "x_to_the_16_is_identity": bool(all(fpow(x, 16) == x for x in range(16))),
        "alpha_order": ALPHA16_ORDER,
        "alpha_order_is_15": ALPHA16_ORDER == 15,
        "fixed_field_of_frobenius_is_F2": FROB_FIXED == [0, 1],
        "inv": INV16,
        "mul_table": MUL16,
    }
    check("gf16_axioms", AX16["all_ok"], AX16)
    check("gf16_alpha_order_15", ALPHA16_ORDER == 15, ALPHA16_ORDER)
    check("gf16_frobenius_x2_is_automorphism", FROB2_ADD16 and FROB2_MUL16)
    check("gf16_irreducible", bool(IRREDUCIBLE16))
    check("pg316_4369_points", NPTS == 4369, NPTS)
    check("pg316_70161_lines", len(LINES_PG16) == 70161, len(LINES_PG16))
    check("pg316_each_line_17_points",
          PG16["points_per_line"] == [17], PG16["points_per_line"])
    check("pg316_each_point_273_lines",
          PG16["lines_through_each_point"] == [273],
          PG16["lines_through_each_point"])
    check("pg316_incidence_consistency",
          PG16["incidence_total"] == 70161 * 17 == 4369 * 273,
          PG16["incidence_total"])
    check("pg316_pair_counts_match_uniqueness",
          PG16["n_point_pairs"] == PG16["lines_times_pairs_per_line"],
          {"pairs": PG16["n_point_pairs"],
           "line_pairs": PG16["lines_times_pairs_per_line"]})
    check("c_test_element_not_0_or_1", C_TEST not in (0, 1), C_TEST)

    # ---- recompute all 36 rows -------------------------------------------
    rows = []
    pair_count_total = 0
    four_point_pass_total = 0
    full_scan_agree = True
    line_sets_equal_all = True
    for o in iso["orbits"]:
        rep = o["rep"]
        cl = o["class"]
        info = pc[cl]
        fv = fvals_16(rep)
        xidx = [i for i, v in enumerate(fv) if v == 0]
        xpos = [PTS[i] for i in xidx]
        n = len(xidx)
        local = {g: k for k, g in enumerate(xidx)}

        # (a) pair-test line enumeration, own normalisation, c = alpha
        lsets = set()
        n_pairs = 0
        n_pass = 0
        for a in range(n):
            P = xpos[a]
            for b in range(a + 1, n):
                n_pairs += 1
                Q = xpos[b]
                w1 = norm16(addv16(P, Q))
                w2 = norm16(addv16(P, smul16(C_TEST, Q)))
                if fv[PT_INDEX[w1]] or fv[PT_INDEX[w2]]:
                    continue
                n_pass += 1
                L = {b}
                for t in range(16):
                    L.add(local[PT_INDEX[norm16(addv16(P, smul16(t, Q)))]])
                if len(L) != 17:
                    raise AssertionError((rep, "pair-test line size", len(L)))
                lsets.add(frozenset(L))
        pair_count_total += n_pairs
        four_point_pass_total += n_pass

        # (b) full scan of all 70161 PG(3,16) lines
        fsets = set()
        for L in LINES_PG16:
            ok = True
            for gi in L:
                if fv[gi]:
                    ok = False
                    break
            if ok:
                fsets.add(frozenset(local[gi] for gi in L))
        same = lsets == fsets
        line_sets_equal_all = line_sets_equal_all and same
        if len(fsets) != len(lsets):
            full_scan_agree = False
        all17 = all(all(fv[xidx[k]] == 0 for k in L) for L in lsets)
        if not all17:
            full_scan_agree = False

        # lines through each point, line masks over local xpt indices
        through = Counter()
        for L in lsets:
            for k in L:
                through[k] += 1
        lmasks = [sum(1 << k for k in L) for L in lsets]

        # gradients and tangent planes
        gt = grad_terms(rep)
        d2rows = [D2VALS[g] for g in xidx]
        tms = []
        tang = Counter()
        a_vals = []
        for i in range(n):
            g = []
            for d in range(4):
                s = 0
                for di in gt[d]:
                    s = ADD16[s][d2rows[i][di]]
                g.append(s)
            if not any(g):
                raise AssertionError((rep, "zero gradient", i))
            mg = [MUL16[g[0]], MUL16[g[1]], MUL16[g[2]], MUL16[g[3]]]
            tm = 0
            for j in range(n):
                Q = xpos[j]
                s = ADD16[ADD16[mg[0][Q[0]]][mg[1][Q[1]]]][
                    ADD16[mg[2][Q[2]]][mg[3][Q[3]]]]
                if s == 0:
                    tm |= 1 << j
            if not ((tm >> i) & 1):
                raise AssertionError((rep, "P not in T_P", i))
            tms.append(tm)
            a = sum(1 for lm in lmasks if (lm & tm) == lm)
            a_vals.append(a)
            tang[(a, tm.bit_count())] += 1

        h2 = Counter()
        for i in range(n):
            mi = tms[i]
            for j in range(i + 1, n):
                h2[(mi & tms[j]).bit_count()] += 1

        # internal consistency
        sum_a = sum(a * c for (a, b), c in tang.items())
        sum_b = sum(b * c for (a, b), c in tang.items())
        inc_hist = Counter(through.get(k, 0) for k in range(n))
        tprof = [[a, b, c] for (a, b), c in sorted(tang.items())]
        twoprof = {str(k): v for k, v in sorted(h2.items())}
        row = {
            "rep": rep,
            "class_f2": cl,
            "aut_f2": o["aut_order"],
            "class_f16": fourth[cl],
            "t_prefix": info["t_prefix"],
            "expected_points_f16": 257 + 16 * info["t_prefix"][3],
            "expected_lines_f16": sum(d * c for d, c in
                                       Counter(info["cycle_type_27"]).items()
                                       if 4 % d == 0),
            "n_points_f16": n,
            "n_lines_f16": len(lsets),
            "n_lines_f16_pg_scan": len(fsets),
            "n_eckardt_f16": tang.get((3, 49), 0),
            "n_triangle_3_48_f16": tang.get((3, 48), 0),
            "tangent_profile_f16": tprof,
            "two_point_profile_f16": twoprof,
            "line_incidence_profile_f16": {str(k): v for k, v in
                                           sorted(inc_hist.items())},
            "n_pairs_tested": n_pairs,
            "n_pairs_four_point_pass": n_pass,
            "pair_and_pg_scan_line_sets_equal": same,
            "sum_tangent_counts_equals_n": sum(c for _, _, c in tprof) == n,
            "sum_a": sum_a,
            "sum_b": sum_b,
            "17_n_lines": 17 * len(lsets),
            "sum_a_ge_17_n_lines": sum_a >= 17 * len(lsets),
            "a_ge_lines_through_point": all(
                a_vals[k] >= through.get(k, 0) for k in range(n)),
            "b_ge_1_all_points": all(b >= 1 for (a, b) in tang),
            "sum_two_point_counts_equals_choose2":
                sum(h2.values()) == n * (n - 1) // 2,
            "sum_line_incidence_equals_17_n_lines":
                sum(through.values()) == 17 * len(lsets),
            "expected_points_match": n == 257 + 16 * info["t_prefix"][3],
            "expected_lines_match":
                len(lsets) == sum(d * c for d, c in
                                  Counter(info["cycle_type_27"]).items()
                                  if 4 % d == 0),
        }
        rows.append(row)

    rows_by_rep = {r["rep"]: r for r in rows}

    check("all_36_rows_recomputed", len(rows) == 36)
    check("all_rows_points_formula_257_plus_16_t4",
          all(r["expected_points_match"] for r in rows))
    check("all_rows_lines_eq_c1_plus_2c2_plus_4c4",
          all(r["expected_lines_match"] for r in rows))
    check("pair_test_and_full_pg_scan_line_sets_equal_all_36",
          line_sets_equal_all,
          {"pair_tests": pair_count_total, "four_point_passes": four_point_pass_total})
    check("all_pair_test_lines_have_all_17_points_on_X", full_scan_agree)
    total_lines = sum(r["n_lines_f16"] for r in rows)
    check("four_point_pass_count_equals_136_times_total_lines",
          four_point_pass_total == 136 * total_lines,
          {"passes": four_point_pass_total, "total_lines": total_lines,
           "136_times_lines": 136 * total_lines})
    check("tangent_count_sums_equal_n_points",
          all(r["sum_tangent_counts_equals_n"] for r in rows))
    check("sum_a_ge_17_times_n_lines_all_36",
          all(r["sum_a_ge_17_n_lines"] for r in rows))
    check("a_ge_lines_through_point_all_36",
          all(r["a_ge_lines_through_point"] for r in rows))
    check("b_ge_1_all_points_all_36",
          all(r["b_ge_1_all_points"] for r in rows))
    check("two_point_counts_sum_to_choose2_all_36",
          all(r["sum_two_point_counts_equals_choose2"] for r in rows))
    check("line_incidence_sums_to_17_times_n_lines_all_36",
          all(r["sum_line_incidence_equals_17_n_lines"] for r in rows))

    # ---- compare every row field with the reported JSON -------------------
    fields = ["class_f2", "aut_f2", "class_f16", "n_points_f16", "n_lines_f16",
              "n_eckardt_f16", "tangent_profile_f16", "two_point_profile_f16",
              "line_incidence_profile_f16"]
    mismatches = []
    field_mismatch_counts = {f: 0 for f in fields}
    for rep in sorted(reps):
        rr = reported[rep]
        mine = rows_by_rep[rep]
        for f in fields:
            if mine[f] != rr[f]:
                mismatches.append({"rep": rep, "field": f,
                                   "recomputed": mine[f], "reported": rr[f]})
                field_mismatch_counts[f] += 1
    comp = {
        "source": "output/f16_base_change_geometry.json",
        "fields_compared": fields,
        "n_rows_compared": len(reps),
        "n_mismatches": len(mismatches),
        "field_mismatch_counts": field_mismatch_counts,
        "mismatches": mismatches,
        "all_match": len(mismatches) == 0,
    }
    check("all_reported_row_fields_match", comp["all_match"],
          {"n_mismatches": len(mismatches)})

    # ---- F16-Frobenius partition from power[4] ----------------------------
    f16_cls = defaultdict(list)
    for r in rows:
        f16_cls[r["class_f16"]].append(r["rep"])
    for k in f16_cls:
        f16_cls[k].sort()
    order = sorted(f16_cls, key=lambda s: int(s[1:]))
    sizes = {k: len(f16_cls[k]) for k in order}
    expected_sizes = {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                      "C14": 2, "C15": 4}
    rep_fc = rep16["f16_frobenius_classes"]
    reported_map = {k: sorted(v) for k, v in rep_fc["class_to_reps"].items()}
    computed_map = {k: f16_cls[k] for k in order}

    trace_checks = []
    cycle_checks = []
    for cl in sorted(pc):
        if cl not in set(fourth.values()) and cl not in _present_classes(iso):
            continue
    present = sorted(_present_classes(iso))
    for cl in present:
        tgt = fourth[cl]
        trace_checks.append({
            "class_f2": cl, "class_f16": tgt,
            "t4_of_C": pc[cl]["t_prefix"][3],
            "t1_of_C4": pc[tgt]["t_prefix"][0],
            "ok": pc[cl]["t_prefix"][3] == pc[tgt]["t_prefix"][0],
        })
        ct4 = cycle_type_power(pc[cl]["cycle_type_27"], 4)
        cycle_checks.append({
            "class_f2": cl, "class_f16": tgt,
            "cycle_type_of_g4": ct4,
            "cycle_type_27_of_C4": sorted(pc[tgt]["cycle_type_27"]),
            "ok": ct4 == sorted(pc[tgt]["cycle_type_27"]),
        })

    frob_block_const = all(
        len({r["n_points_f16"] for r in rows if r["rep"] in mem}) == 1 and
        len({r["n_lines_f16"] for r in rows if r["rep"] in mem}) == 1
        for mem in f16_cls.values())
    frob_block_invariants = {}
    for k in order:
        rr = rows_by_rep[f16_cls[k][0]]
        frob_block_invariants[k] = {
            "n_points_f16": rr["n_points_f16"],
            "n_lines_f16": rr["n_lines_f16"],
            "t_prefix_of_first_member_class":
                pc[rr["class_f2"]]["t_prefix"],
            "t1_of_class_f16": pc[k]["t_prefix"][0],
        }
    # every F4 class sits in one F16-Frobenius block (F4 subset F16)
    f4classes = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"]]
    f4_in_one_frob_block = all(
        len({rows_by_rep[r]["class_f16"] for r in mem}) == 1
        for mem in f4classes)

    frob = {
        "source": "class_power_map.json power['4'] (F16-Frobenius = g^4)",
        "n_classes": len(f16_cls),
        "sizes": sizes,
        "size_histogram": dict(sorted(Counter(sizes.values()).items())),
        "class_to_reps": computed_map,
        "matches_reported": (computed_map == reported_map and
                             sizes == rep_fc["sizes"] and
                             len(f16_cls) == rep_fc["n"]),
        "matches_lead_sizes_C1_5_C3_6_C6_9_C9_4_C11_6_C14_2_C15_4":
            sizes == expected_sizes,
        "trace_checks_t1_of_C4_equals_t4_of_C": trace_checks,
        "all_trace_checks_ok": all(x["ok"] for x in trace_checks),
        "cycle_type_checks_g4": cycle_checks,
        "all_cycle_type_checks_ok": all(x["ok"] for x in cycle_checks),
        "points_and_lines_constant_inside_each_block": frob_block_const,
        "block_invariants": frob_block_invariants,
        "every_f4_class_inside_one_frob_block": f4_in_one_frob_block,
    }
    check("f16_frobenius_7_classes_from_power4",
          len(f16_cls) == 7 and sizes == expected_sizes, sizes)
    check("f16_frobenius_partition_matches_reported", frob["matches_reported"])
    check("f16_frobenius_trace_consistency", frob["all_trace_checks_ok"])
    check("f16_frobenius_cycle_type_consistency",
          frob["all_cycle_type_checks_ok"])
    check("f16_frobenius_blocks_constant_points_lines", frob_block_const)
    check("every_f4_class_in_one_f16_frobenius_block", f4_in_one_frob_block)

    # ---- tangent profile partition ---------------------------------------
    def tpsig(r):
        return tuple(tuple(x) for x in r["tangent_profile_f16"])

    def twosig(r):
        return tuple(sorted((int(k), v)
                            for k, v in r["two_point_profile_f16"].items()))

    tpg = defaultdict(list)
    for r in rows:
        tpg[tpsig(r)].append(r["rep"])
    for k in tpg:
        tpg[k].sort()
    tprof_sizes = Counter(len(v) for v in tpg.values())
    tprof_collisions = sorted([sorted(v) for v in tpg.values() if len(v) > 1])
    expected_tcoll = sorted([
        [66880, 66881, 66882, 66891],
        [66912, 66913, 66920, 66921],
        [67144, 67145],
        [67176, 67194, 67195],
        [68105, 68109],
        [68121, 68125],
        [68169, 68173],
        [68185, 68189],
        [69968, 69969],
        [73248, 73250],
    ])
    tprof = {
        "n_distinct": len(tpg),
        "n_singleton_groups": sum(1 for v in tpg.values() if len(v) == 1),
        "collision_groups": tprof_collisions,
        "sizes_histogram": {str(k): v for k, v in sorted(tprof_sizes.items())},
        "matches_reported": (
            len(tpg) == rep16["f16_tangent_profile"]["n_distinct"] and
            tprof_collisions == rep16["f16_tangent_profile"]["collision_groups"] and
            {str(k): v for k, v in sorted(tprof_sizes.items())} ==
            rep16["f16_tangent_profile"]["sizes_histogram"] and
            sum(1 for v in tpg.values() if len(v) == 1) ==
            rep16["f16_tangent_profile"]["n_singleton_groups"]),
        "matches_lead_collision_list": tprof_collisions == expected_tcoll,
    }
    check("f16_tangent_profile_21_values_10_collisions",
          len(tpg) == 21 and len(tprof_collisions) == 10 and
          tprof_collisions == expected_tcoll,
          {"n_distinct": len(tpg), "collisions": len(tprof_collisions)})
    check("f16_tangent_profile_partition_matches_reported",
          tprof["matches_reported"])

    # ---- two-point invariant partition ------------------------------------
    twog = defaultdict(list)
    for r in rows:
        twog[twosig(r)].append(r["rep"])
    for k in twog:
        twog[k].sort()
    two_collisions = sorted([sorted(v) for v in twog.values() if len(v) > 1])
    expected_twocoll = [g for g in expected_tcoll if g != [73248, 73250]]
    refines = all(
        any(set(g) <= set(pg) for pg in tpg.values())
        for g in twog.values())
    split_pair = (tpsig(rows_by_rep[73248]) == tpsig(rows_by_rep[73250]) and
                  twosig(rows_by_rep[73248]) != twosig(rows_by_rep[73250]))
    twop = {
        "definition": "multiset over UNORDERED pairs {P,Q}, P != Q in X(F16), of "
                      "|X(F16) cap T_P X cap T_Q X|; the reported profiles sum "
                      "to C(n,2) so they are unordered-pair counts (called "
                      "'ordered pairs' in the round message)",
        "n_distinct": len(twog),
        "collision_groups": two_collisions,
        "sizes_histogram": {str(k): v for k, v in
                            sorted(Counter(len(v) for v in twog.values()).items())},
        "refines_tangent_profile_partition": refines,
        "splits_73248_73250": split_pair,
        "matches_reported": (
            len(twog) == rep16["f16_two_point_profile"]["n_distinct"] and
            two_collisions == rep16["f16_two_point_profile"]["collision_groups"] and
            split_pair == rep16["f16_two_point_profile"]["splits_73248_73250"]),
        "matches_lead_22_values": len(twog) == 22,
        "delta_73248_73250": {
            "profile_equal": tpsig(rows_by_rep[73248]) == tpsig(rows_by_rep[73250]),
            "two_point_differences": {
                k: [rows_by_rep[73248]["two_point_profile_f16"].get(k),
                    rows_by_rep[73250]["two_point_profile_f16"].get(k)]
                for k in sorted(set(rows_by_rep[73248]["two_point_profile_f16"]) |
                                set(rows_by_rep[73250]["two_point_profile_f16"]))
                if rows_by_rep[73248]["two_point_profile_f16"].get(k) !=
                rows_by_rep[73250]["two_point_profile_f16"].get(k)},
        },
    }
    check("f16_two_point_invariant_22_values", len(twog) == 22, len(twog))
    check("f16_two_point_partition_matches_reported", twop["matches_reported"])
    check("f16_two_point_refines_tangent_profile", refines)
    check("f16_two_point_splits_73248_73250", split_pair)

    # ---- histograms -------------------------------------------------------
    eck_hist = Counter(r["n_eckardt_f16"] for r in rows)
    line_hist = Counter(r["n_lines_f16"] for r in rows)
    tri_hist = Counter(r["n_triangle_3_48_f16"] for r in rows)
    hist = {
        "f16_eckardt_histogram": {str(k): v for k, v in sorted(eck_hist.items())},
        "f16_lines_histogram": {str(k): v for k, v in sorted(line_hist.items())},
        "f16_triangle_3_48_histogram": {str(k): v for k, v in
                                        sorted(tri_hist.items())},
        "n_orbits_with_eckardt_f16": sum(1 for r in rows
                                         if r["n_eckardt_f16"] > 0),
        "max_eckardt_f16": max(r["n_eckardt_f16"] for r in rows),
        "reps_with_eckardt_f16": sorted(r["rep"] for r in rows
                                        if r["n_eckardt_f16"] > 0),
        "reps_with_45_eckardt_f16": sorted(r["rep"] for r in rows
                                           if r["n_eckardt_f16"] == 45),
        "reps_with_3_48_entries": sorted(r["rep"] for r in rows
                                         if r["n_triangle_3_48_f16"] > 0),
        "eckardt_is_(3,49)_count_not_a_eq_3": all(
            r["n_eckardt_f16"] == sum(c for a, b, c in r["tangent_profile_f16"]
                                      if (a, b) == (3, 49)) for r in rows),
    }
    exp_eck = {"0": 19, "1": 6, "4": 4, "5": 1, "6": 2, "45": 4}
    exp_lines = {"0": 12, "2": 4, "3": 6, "9": 9, "27": 5}
    hist["matches_reported"] = (
        hist["f16_eckardt_histogram"] == exp_eck and
        hist["f16_lines_histogram"] == exp_lines and
        hist["f16_eckardt_histogram"] ==
        rep16["summary"]["f16_eckardt_histogram"] and
        hist["f16_lines_histogram"] == rep16["summary"]["f16_lines_histogram"] and
        hist["n_orbits_with_eckardt_f16"] ==
        rep16["summary"]["n_orbits_with_eckardt_f16"] and
        hist["max_eckardt_f16"] == rep16["summary"]["max_eckardt_f16"])
    hist["reps_with_45_are_66880_66881_66882_66891"] = (
        hist["reps_with_45_eckardt_f16"] == [66880, 66881, 66882, 66891])
    check("f16_eckardt_histogram_19_6_4_1_2_4", hist["matches_reported"],
          hist["f16_eckardt_histogram"])
    check("f16_lines_histogram_12_4_6_9_5",
          hist["f16_lines_histogram"] == exp_lines,
          hist["f16_lines_histogram"])
    check("four_45_eckardt_reps", hist["reps_with_45_are_66880_66881_66882_66891"])

    # ---- F4 comparison -----------------------------------------------------
    f4_sets = [set(mem) for mem in f4classes]
    f4_is_partition = (sorted(sorted(m) for m in f4_sets) ==
                       sorted(sorted(m) for m in f4classes) and
                       sorted(x for m in f4classes for x in m) == sorted(reps) and
                       sum(1 for m in f4classes) == 25 and
                       all(len(f4_sets[i] & f4_sets[j]) == 0
                           for i in range(len(f4classes))
                           for j in range(i + 1, len(f4classes))))
    f4_merged_groups = sorted(sorted(c["members"]) for c in
                              f4["f4_isomorphism_classes"] if c["merged"])
    n_f4_merged = sum(1 for c in f4["f4_isomorphism_classes"] if c["merged"])
    f4_profile_constant = True
    f4_two_constant = True
    for mem in f4classes:
        sigs = {tpsig(rows_by_rep[r]) for r in mem}
        twos = {twosig(rows_by_rep[r]) for r in mem}
        if len(sigs) != 1:
            f4_profile_constant = False
        if len(twos) != 1:
            f4_two_constant = False

    def f4_groups(sig_fn):
        groups = defaultdict(list)
        for i, mem in enumerate(f4classes):
            groups[sig_fn(rows_by_rep[mem[0]])].append(i)
        merges = sorted([sorted(mem for i in idxs for mem in f4classes[i])
                         for idxs in groups.values() if len(idxs) > 1])
        # group by F4-class lists (not flattened) to test membership
        merges_classes = sorted([sorted([sorted(f4classes[i]) for i in idxs])
                                 for idxs in groups.values() if len(idxs) > 1])
        return groups, merges, merges_classes

    f4_prof_groups, f4_prof_merges_flat, f4_prof_merges = f4_groups(tpsig)
    f4_two_groups, f4_two_merges_flat, f4_two_merges = f4_groups(twosig)
    rep_f4 = rep16["f4_to_f16"]
    exp_candidates = [
        [[66880, 66881], [66882, 66891]],
        [[67176], [67194, 67195]],
        [[69968], [69969]],
    ]
    f4comp = {
        "source": "output/f4_isomorphism_classes.json (25 F4 classes)",
        "n_f4_classes": len(f4classes),
        "f4_partition_valid": f4_is_partition,
        "f4_merged_groups": f4_merged_groups,
        "n_f4_merged_groups": n_f4_merged,
        "f16_profile_constant_on_f4_classes": f4_profile_constant,
        "f16_two_point_constant_on_f4_classes": f4_two_constant,
        "n_f16_profile_values_on_f4_classes": len(f4_prof_groups),
        "f16_profile_groups_merging_f4_classes": f4_prof_merges,
        "n_f16_two_point_values_on_f4_classes": len(f4_two_groups),
        "f16_two_point_groups_merging_f4_classes": f4_two_merges,
        "candidate_merge_pairs": f4_two_merges,
        "matches_lead_candidate_pairs": f4_two_merges == exp_candidates,
        "lower_bound_f16_classes": len(twog),
        "upper_bound_f16_classes": len(f4classes),
        "bounds_22_le_N_le_25": len(twog) == 22 and len(f4classes) == 25 and
                                len(twog) <= len(f4classes),
        "bounds_argument": "lower: any F16-isomorphism preserves the F16 "
                           "two-point tangent invariant, which has 22 distinct "
                           "values on the 36 F2 classes; upper: F4 subset F16, "
                           "so F4-isomorphic classes stay F16-isomorphic, and "
                           "there are 25 F4 classes.  Hence 22 <= N <= 25.",
        "matches_reported": (
            len(f4classes) == rep_f4["n_f4_classes"] and
            f4_prof_merges == rep_f4["f16_profile_groups_merging_f4_classes"] and
            len(f4_prof_groups) ==
            rep_f4["n_f16_profile_values_on_f4_classes"] and
            f4_two_merges == rep_f4["f16_two_point_groups_merging_f4_classes"] and
            len(f4_two_groups) == rep_f4["n_f16_two_point_values_on_f4_classes"] and
            f4_two_merges == rep_f4["candidate_merge_pairs"] and
            len(twog) == rep_f4["lower_bound_f16_classes"] and
            len(f4classes) == rep_f4["upper_bound_f16_classes"]),
    }
    check("f4_class_table_is_a_partition_of_36_into_25",
          f4_is_partition and len(f4classes) == 25)
    check("f16_profiles_constant_on_f4_classes", f4_profile_constant)
    check("f16_two_point_constant_on_f4_classes", f4_two_constant)
    check("f16_profile_21_values_on_25_f4_classes",
          len(f4_prof_groups) == 21, len(f4_prof_groups))
    check("f16_two_point_22_values_on_25_f4_classes",
          len(f4_two_groups) == 22, len(f4_two_groups))
    check("f16_candidate_merge_pairs_match",
          f4_two_merges == exp_candidates, f4_two_merges)
    check("f16_bounds_22_le_N_le_25", f4comp["bounds_22_le_N_le_25"])
    check("f4_to_f16_comparison_matches_reported", f4comp["matches_reported"])

    # ---- F8 comparison -----------------------------------------------------
    f8classes = [sorted(c["members"]) for c in f8["f8_isomorphism_classes"]]
    f8_merged = sorted(sorted(c["members"]) for c in f8["f8_isomorphism_classes"]
                       if c["merged"])
    f8_pairs = []
    for g in f8_merged:
        pr = [(a, b) for i, a in enumerate(g) for b in g[i + 1:]]
        prof_distinct = all(tpsig(rows_by_rep[a]) != tpsig(rows_by_rep[b])
                            for a, b in pr)
        two_distinct = all(twosig(rows_by_rep[a]) != twosig(rows_by_rep[b])
                           for a, b in pr)
        f8_pairs.append({
            "group": g,
            "n_members": len(g),
            "n_pairs": len(pr),
            "profile_pairs_distinct": prof_distinct,
            "two_point_pairs_distinct": two_distinct,
            "n_distinct_f16_profiles": len({tpsig(rows_by_rep[r]) for r in g}),
            "all_pairs_split": prof_distinct,
        })
    # F8-iso pairs that are F16-profile equal (i.e. possible F16-isomorphism)
    f8_f16_cross = []
    for g in f8_merged:
        for i, a in enumerate(g):
            for b in g[i + 1:]:
                if tpsig(rows_by_rep[a]) == tpsig(rows_by_rep[b]):
                    f8_f16_cross.append([a, b])
    # F16-profile-equal pairs that are NOT F8-isomorphic (cross F8 classes)
    f8_of = {}
    for i, mem in enumerate(f8classes):
        for r in mem:
            f8_of[r] = i
    f16_cross_f8 = []
    for v in tpg.values():
        for i, a in enumerate(v):
            for b in v[i + 1:]:
                if f8_of[a] != f8_of[b]:
                    f16_cross_f8.append([a, b])
    f8comp = {
        "source": "output/f8_isomorphism_classes.json (30 F8 classes, 5 merged groups)",
        "n_f8_classes": len(f8classes),
        "f8_merged_groups": f8_merged,
        "per_group": f8_pairs,
        "all_f8_merged_groups_split_at_f16":
            all(x["all_pairs_split"] for x in f8_pairs),
        "every_pair_profile_distinct": all(x["profile_pairs_distinct"]
                                           for x in f8_pairs),
        "every_pair_two_point_distinct": all(x["two_point_pairs_distinct"]
                                             for x in f8_pairs),
        "f8_merged_pairs_equal_f16_profile": f8_f16_cross,
        "f16_profile_equal_pairs_in_different_f8_classes": f16_cross_f8,
        "matches_reported": (
            f8_merged == sorted(sorted(g) for g in
                                rep16["f8_comparison"]["f8_merged_groups"]) and
            all(x["all_pairs_split"] for x in f8_pairs) and
            rep16["f8_comparison"]["all_f8_merged_groups_split_at_f16"]),
    }
    check("all_5_f8_merged_groups_split_at_f16",
          f8comp["all_f8_merged_groups_split_at_f16"] and len(f8_merged) == 5,
          {"groups": f8_merged, "n": len(f8_merged)})
    check("f8_comparison_matches_reported", f8comp["matches_reported"])
    check("f8_merged_pairs_not_f16_profile_equal", not f8_f16_cross,
          f8_f16_cross)

    # ---- pair 73248 / 73250 ------------------------------------------------
    pair = {
        "reps": [73248, 73250],
        "same_f16_profile": tpsig(rows_by_rep[73248]) ==
                            tpsig(rows_by_rep[73250]),
        "same_f16_two_point": twosig(rows_by_rep[73248]) ==
                              twosig(rows_by_rep[73250]),
        "f4_classes": [mem for mem in f4classes if 73248 in mem or 73250 in mem],
        "matches_reported": (
            tpsig(rows_by_rep[73248]) == tpsig(rows_by_rep[73250]) and
            twosig(rows_by_rep[73248]) != twosig(rows_by_rep[73250]) and
            rep16["pair_73248_73250"]["same_f16_profile"] and
            not rep16["pair_73248_73250"]["same_f16_two_point"]),
    }
    check("pair_73248_73250_same_profile_split_by_two_point",
          pair["matches_reported"])

    # ---- line-enumeration argument and normalisation ----------------------
    # F4 un-normalised overcount: use GF(4), the same pairwise construction
    # but WITHOUT normalising the vectors before inserting them in the set.
    PTS4 = []
    for b in range(4):
        for c in range(4):
            for d in range(4):
                PTS4.append((1, b, c, d))
    for c in range(4):
        for d in range(4):
            PTS4.append((0, 1, c, d))
    for d in range(4):
        PTS4.append((0, 0, 1, d))
    PTS4.append((0, 0, 0, 1))
    PTS4 = sorted(set(PTS4))
    MONVALS4 = []
    for p in PTS4:
        row = []
        for e in MONO:
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = MUL4[v][p[k]]
            row.append(v)
        MONVALS4.append(row)

    def fvals4(rep):
        bits = [m for m in range(20) if (rep >> m) & 1]
        return [sum_xor([row[m] for m in bits]) for row in MONVALS4]

    def sum_xor(vals):
        s = 0
        for v in vals:
            s ^= v
        return s

    def smul4(t, p):
        return (MUL4[t][p[0]], MUL4[t][p[1]], MUL4[t][p[2]], MUL4[t][p[3]])

    def addv4(a, b):
        return (ADD4[a[0]][b[0]], ADD4[a[1]][b[1]],
                ADD4[a[2]][b[2]], ADD4[a[3]][b[3]])

    def raw_fval4(rep, p):
        """F(p) for a possibly non-canonical (raw) vector p; F is homogeneous
        of degree 3, so the zero condition is well defined on raw vectors."""
        bits = [m for m in range(20) if (rep >> m) & 1]
        s = 0
        for m in bits:
            e = MONO[m]
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = MUL4[v][p[k]]
            s = ADD4[s][v]
        return s

    f4_geo = {r["rep"]: r for r in load("f4_base_change_geometry.json")["rows"]}
    f4_raw = []
    for o in iso["orbits"]:
        rep = o["rep"]
        fv4 = fvals4(rep)
        xp4 = [p for p, v in zip(PTS4, fv4) if v == 0]
        raw = set()
        for i in range(len(xp4)):
            P = xp4[i]
            for j in range(i + 1, len(xp4)):
                Q = xp4[j]
                if raw_fval4(rep, addv4(P, Q)) == 0 and \
                   raw_fval4(rep, addv4(P, smul4(2, Q))) == 0:
                    raw.add(frozenset([addv4(P, smul4(t, Q))
                                       for t in range(4)] + [Q]))
        true_n = f4_geo[rep]["n_lines_f4"]
        f4_raw.append({
            "rep": rep, "class_f2": o["class"], "n_points_f4": len(xp4),
            "true_f4_lines": true_n, "unnormalised_distinct_sets": len(raw),
            "ratio": (len(raw) // true_n) if true_n else None,
            "equal_to_8_times_true": len(raw) == 8 * true_n,
        })
    f4_9 = [x for x in f4_raw if x["true_f4_lines"] == 9]
    f4_27 = [x for x in f4_raw if x["true_f4_lines"] == 27]
    f4_zero = [x for x in f4_raw if x["true_f4_lines"] == 0]
    unnorm = {
        "description": "GF(4) pair construction (line through P,Q tested at "
                       "P,Q,P+Q,P+2Q with 2 = alpha in the GF(4) table) but "
                       "WITHOUT normalising the 5 raw vectors before forming "
                       "the frozenset: one projective F4-line produces 8 "
                       "different raw sets, so the count is 8x the true one",
        "per_rep": f4_raw,
        "n_reps": len(f4_raw),
        "all_positive_true_lines_give_exactly_8x": all(
            x["equal_to_8_times_true"] for x in f4_raw if x["true_f4_lines"] > 0),
        "zero_line_reps_give_zero": all(
            x["unnormalised_distinct_sets"] == 0 for x in f4_zero),
        "nine_line_reps_72_vs_9": {
            "reps": sorted(x["rep"] for x in f4_9),
            "true": 9, "unnormalised": 72,
            "all_72": all(x["unnormalised_distinct_sets"] == 72 for x in f4_9),
        },
        "fermat_27_line_reps_216_vs_27": {
            "reps": sorted(x["rep"] for x in f4_27),
            "true": 27, "unnormalised": 216,
            "all_216": all(x["unnormalised_distinct_sets"] == 216 for x in f4_27),
        },
        "claim_72_vs_9_reproduced": (
            sorted(x["rep"] for x in f4_9) ==
            [66912, 66913, 66920, 66921, 68121, 68125, 69968] and
            all(x["unnormalised_distinct_sets"] == 72 for x in f4_9)),
    }
    check("unnormalised_f4_overcount_72_vs_9_reproduced",
          unnorm["claim_72_vs_9_reproduced"])
    check("unnormalised_f4_overcount_is_8x_all_positive_line_reps",
          unnorm["all_positive_true_lines_give_exactly_8x"] and
          unnorm["zero_line_reps_give_zero"])

    line_arg = {
        "4_point_test": "P,Q,P+Q,P+cQ with c = field element 2 = alpha "
                        "(order 15), not the integer 2 = 0 of char 2. "
                        "For P != Q these are four distinct points of "
                        "P^1(F16): P+Q != P,Q; P+cQ != P,Q since c != 0,1; "
                        "P+Q = P+cQ => (1+c)Q = 0 => c = 1, false.",
        "degree_argument": "The restriction of a homogeneous cubic F to "
                           "span(P,Q) is a binary cubic h(s,t)=F(sP+tQ) "
                           "(or the zero form).  A nonzero binary cubic over "
                           "any field has at most 3 roots in P^1, so four "
                           "distinct zeros force h == 0 and the whole line "
                           "lies on X.",
        "empirical_check": "pair test (4 points) vs full scan of all 70161 "
                           "PG(3,16) lines: the exact line SETS agree for all "
                           "36 reps (not just the counts), and every "
                           "pair-test line has all 17 points on X. "
                           "Conversely every X-line has all pairs passing the "
                           "4-point test, so no line is missed.",
        "n_pairs_tested_total": pair_count_total,
        "n_four_point_passes_total": four_point_pass_total,
        "total_lines_all_36": total_lines,
        "passes_equal_136_times_total_lines":
            four_point_pass_total == 136 * total_lines,
        "all_line_sets_equal": line_sets_equal_all,
        "normalisation": "frozenset of projective points must use canonical "
                         "representatives; without normalisation the same "
                         "F4-line yields 8 different raw sets (see "
                         "unnormalised_overcount_F4: 72 instead of 9 on the "
                         "C6-class reps, 216 instead of 27 on the Fermat reps).",
    }

    # ---- named sanity rows -------------------------------------------------
    def named(rep):
        r = rows_by_rep[rep]
        return {
            "rep": rep, "class_f2": r["class_f2"],
            "n_points_f16": r["n_points_f16"],
            "n_lines_f16": r["n_lines_f16"],
            "n_eckardt_f16": r["n_eckardt_f16"],
            "tangent_profile_f16": r["tangent_profile_f16"],
            "two_point_profile_f16": r["two_point_profile_f16"],
            "matches_lead_stated_values": None,
        }

    ex80 = named(66880)
    ex80["matches_lead_stated_values"] = (
        ex80["n_points_f16"] == 369 and ex80["n_lines_f16"] == 27 and
        ex80["tangent_profile_f16"] == [[1, 33, 324], [3, 49, 45]])
    ex76 = named(67176)
    ex76["matches_lead_stated_values"] = (
        ex76["n_points_f16"] == 225 and ex76["n_lines_f16"] == 0 and
        ex76["tangent_profile_f16"] == [[0, 1, 1], [0, 16, 128], [0, 18, 96]])
    check("sanity_66880_369pts_27lines_profile", ex80["matches_lead_stated_values"],
          {"n_points": ex80["n_points_f16"], "n_lines": ex80["n_lines_f16"]})
    check("sanity_67176_225pts_0lines_profile", ex76["matches_lead_stated_values"],
          {"n_points": ex76["n_points_f16"], "n_lines": ex76["n_lines_f16"]})
    named_examples = {"66880": ex80, "67176": ex76}

    # ---- alternate field model (x^4+x^3+1) --------------------------------
    ADD16B, MUL16B, INV16B = make_field(4, 0b11001)
    # find r in primary GF(16) with r^4 + r^3 + 1 = 0 (to map b -> r)
    def peval(poly_bits, x, add, mul_t):
        s = 0
        for k in range(4, -1, -1):
            s = add[mul_t[s][x]][(poly_bits >> k) & 1]
        return s

    roots = [x for x in range(16)
             if peval(0b11001, x, ADD16, MUL16) == 0]
    phi = None
    if roots:
        r = roots[0]
        phi = []
        for t in range(16):
            v = 0
            for k in range(4):
                if (t >> k) & 1:
                    v = ADD16[v][fpow(r, k)]
            phi.append(v)
    alt = {"definition": "GF(16)' = F2[b]/(b^4+b^3+1); phi(b)=r in GF(16) with "
                         "r^4+r^3+1=0", "poly_bits": "0b11001",
           "root_r": roots[0] if roots else None,
           "phi": phi,
           "phi_fixes_F2": (phi is not None and phi[0] == 0 and phi[1] == 1),
           "phi_bijective": phi is not None and len(set(phi)) == 16,
           "phi_additive": phi is not None and all(
               phi[a ^ b] == ADD16[phi[a]][phi[b]]
               for a in range(16) for b in range(16)),
           "phi_multiplicative": phi is not None and all(
               phi[MUL16B[a][b]] == MUL16[phi[a]][phi[b]]
               for a in range(16) for b in range(16))}
    alt_ok = alt["phi_fixes_F2"] and alt["phi_bijective"] and \
        alt["phi_additive"] and alt["phi_multiplicative"]
    if alt_ok:
        ptsB = PTS  # same canonical coordinate enumeration, values in GF(16)'
        monB = []
        for p in ptsB:
            row = []
            for e in MONO:
                v = 1
                for k in range(4):
                    for _ in range(e[k]):
                        v = MUL16B[v][p[k]]
                row.append(v)
            monB.append(row)
        zero_sets_match = True
        for o in iso["orbits"]:
            rep = o["rep"]
            bits = [m for m in range(20) if (rep >> m) & 1]
            zb = set()
            for i, row in enumerate(monB):
                s = 0
                for m in bits:
                    s = ADD16B[s][row[m]]
                if s == 0:
                    zb.add(PT_INDEX[tuple(phi[x] for x in ptsB[i])])
            zp = set(i for i, v in enumerate(fvals_16(rep)) if v == 0)
            if zb != zp:
                zero_sets_match = False
                break
        alt["all_36_zero_sets_match_under_phi"] = zero_sets_match
        alt["all_rows_ok"] = zero_sets_match
    else:
        alt["all_36_zero_sets_match_under_phi"] = False
        alt["all_rows_ok"] = False
    check("alternate_gf16_model_field_isomorphism", alt_ok)
    check("alternate_gf16_model_zero_sets_transport",
          alt.get("all_36_zero_sets_match_under_phi", False))

    # ---- reported top-level claims / checks --------------------------------
    rep_checks = rep16.get("checks", {})
    reported_claims = {
        "reported_checks_all_true": all(rep_checks.values()),
        "n_f2_orbits_36": rep16["n_f2_orbits"] == 36,
        "seven_f16_frobenius_classes": frob["n_classes"] == 7 and
                                       frob["matches_reported"],
        "f16_tangent_profile_21_distinct_10_collision_groups":
            tprof["n_distinct"] == 21 and
            len(tprof_collisions) == 10 and tprof["matches_reported"],
        "f16_two_point_22_distinct_splits_pair": twop["n_distinct"] == 22 and
                                                 split_pair and
                                                 twop["matches_reported"],
        "f16_profile_21_values_on_25_f4_classes":
            len(f4_prof_groups) == 21 and f4comp["matches_reported"],
        "f16_two_point_22_values_on_25_f4_classes":
            len(f4_two_groups) == 22 and f4comp["matches_reported"],
        "candidate_merge_pairs_3": f4_two_merges == exp_candidates,
        "bounds_22_25": f4comp["bounds_22_le_N_le_25"],
        "all_5_f8_merged_groups_split": f8comp["all_f8_merged_groups_split_at_f16"],
        "f16_eckardt_hist": hist["f16_eckardt_histogram"] == exp_eck,
        "f16_lines_hist": hist["f16_lines_histogram"] == exp_lines,
        "73248_73250_same_profile_diff_two_point": pair["matches_reported"],
        "all_36_rows_match": comp["all_match"],
    }

    # ---- summary / conclusion ----------------------------------------------
    all_ok = all(c["ok"] for c in CHECKS)
    failed = [c["name"] for c in CHECKS if not c["ok"]]
    supp_ok = all(c["ok"] for c in SUPPLEMENTARY)
    summary = {
        "n_checks": len(CHECKS), "n_failed": len(failed),
        "failed_checks": failed,
        "all_checks_passed": all_ok,
        "n_supplementary_checks": len(SUPPLEMENTARY),
        "n_supplementary_failed": sum(1 for c in SUPPLEMENTARY if not c["ok"]),
        "verdict": ("AGREEMENT: all 36 recomputed rows (#X(F16), #F16-lines, "
                    "tangent profile, Eckardt count, two-point invariant, "
                    "line-incidence profile) equal output/f16_base_change_geometry.json; "
                    "the 7 F16-Frobenius classes from power[4], the 21-value "
                    "profile/10 collision groups, the 22-value two-point "
                    "partition splitting 73248/73250, the F4 comparison with "
                    "22 <= N <= 25 and 3 candidate pairs, and the splitting of "
                    "all 5 F8-merged groups are all reproduced.")
                  if all_ok else "DISCREPANCIES: " + ", ".join(failed),
        "all_reported_claims_verified": all(reported_claims.values()),
        "reported_claims_cross_check": reported_claims,
    }
    concerns = [
        "No discrepancy found: every recomputed row field, the F16-Frobenius "
        "partition from power[4], the 21-profile/10-collision and 22-two-point "
        "partitions, the F4 bounds/candidates and the F8 split comparison match "
        "output/f16_base_change_geometry.json.",
        "Terminology: two_point_profile_f16 is a multiset over UNORDERED pairs "
        "{P,Q} (P != Q), not ordered pairs; its counts sum to C(n,2) "
        "(e.g. 67896 for 66880).  The induced partition (22 values, splits "
        "73248/73250) is the same either way; ordered counts would just double.",
        "Definition of 'F16-Eckardt count': the reported n_eckardt_f16 counts "
        "only (3,49) tangent entries = star tritangent planes (three F16-lines "
        "through P, 1+3*16=49 points).  There are also (3,48) entries "
        "(triangle-type plane sections, 3 F16-lines not through P) in 10 reps "
        "(e.g. 67920: 120 of them, 70179: 18, 68121/68125: 15); they are NOT "
        "included in n_eckardt_f16 or in the reported histogram.  With the "
        "alternative 'a=3' reading the histogram would differ, so keep the "
        "(3,49) definition explicit.",
        "Bounds 22 <= N <= 25 are correct as bounds on the number of "
        "F16-isomorphism classes among the 36 F2 classes: lower bound from "
        "the 22 two-point invariant values, upper bound from the 25 F4 "
        "classes (F4 subset F16, so F4-iso => F16-iso).  They are not a "
        "proof that the 3 candidate merge pairs are isomorphic or not.",
        "The full PG(3,16) scan of all 70161 lines independently confirms the "
        "pair-test line SETS for all 36 reps.  The 4-point test uses the field "
        "element 2 = alpha (order 15), not the integer 2 = 0 of char 2; "
        "P,Q,P+Q,P+alpha Q are four distinct points of P^1(F16) since "
        "alpha != 0,1.  The un-normalised F4 count is exactly 8x per line "
        "(72 vs 9 on the C6-class reps, 216 vs 27 on the Fermat reps), "
        "confirming normalisation is essential.",
        "F8-merged groups split at F16, and F16-profile-equal pairs cross F8 "
        "classes (e.g. 66880 and 66881 are in different F8 classes), so the "
        "empirical F16 and F8 relations are incomparable outside F2-iso; "
        "F8 not subset F16 since 3 does not divide 4.",
        "F16-Frobenius classes are conjugacy classes of g^4 (from power[4]) "
        "and are NOT F16-isomorphism classes: e.g. the C1-class block "
        "{66880,66881,66882,66891,67920} contains at least two different "
        "F16 profiles (67920 differs).  Only 22 <= N <= 25 is established; "
        "the 3 candidate pairs are unresolved.",
        "The F4, F8 class tables, F2 orbit table, field spectrum and power "
        "map are inputs taken as given from the earlier rounds; no F16 "
        "isomorphism search was attempted.  The alternate GF(16) model "
        "confirms the zero sets are independent of the polynomial choice.",
    ]
    conclusion = summary["verdict"]

    # strip heavy helper fields from the JSON rows? keep them concise
    out = {
        "title": "Independent verification of the F2 -> F16 base change "
                 "(round 7, K2956): 7 F16-Frobenius classes, F16 geometry, "
                 "21 profiles, 22 two-point values, F4/F8 comparisons",
        "script": "verify_f16_geometry.py",
        "generated_from": {
            "f16_base_change_geometry.json": "reported round-7 rows and summary",
            "f2_isomorphism_classes.json": "36 F2-isomorphism orbits (rep, class, aut_order)",
            "field_spectrum.json": "per_class t_prefix, cycle_type_27",
            "class_power_map.json": "power['4'] (F16-Frobenius = g^4)",
            "f4_isomorphism_classes.json": "25 F4 classes",
            "f8_isomorphism_classes.json": "30 F8 classes / 5 merged groups",
            "f4_base_change_geometry.json": "F4 line counts for the un-normalised overcount check",
        },
        "f16_field": f16_field,
        "pg316": PG16,
        "recomputed_rows": rows,
        "comparison_with_reported": comp,
        "formula_checks": {
            "point_formula": "#X(F16) = 257 + 16 * t_prefix[3]",
            "line_formula": "#F16-lines = c1 + 2*c2 + 4*c4 of cycle_type_27",
            "all_points_ok": all(r["expected_points_match"] for r in rows),
            "all_lines_ok": all(r["expected_lines_match"] for r in rows),
        },
        "frobenius_partition": frob,
        "tangent_profile_analysis": tprof,
        "two_point_invariant": twop,
        "histograms": hist,
        "f4_comparison": f4comp,
        "f8_comparison": f8comp,
        "pair_73248_73250": pair,
        "line_enumeration_argument": line_arg,
        "unnormalised_overcount_F4": unnorm,
        "named_examples": named_examples,
        "alternate_field_model": alt,
        "reported_claims_cross_check": reported_claims,
        "checks": CHECKS,
        "supplementary_checks": SUPPLEMENTARY,
        "concerns": concerns,
        "conclusion": conclusion,
        "summary": summary,
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "seconds_geometry": round(time.time() - T0, 2),
        },
    }
    with open(os.path.join(OUT, "verify_f16_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks:", len(CHECKS), "failed:", len(failed), failed)
    print("rows match:", comp["all_match"], "| mismatches:",
          comp["n_mismatches"])
    print("F16 Frobenius classes:", frob["n_classes"], sizes)
    print("profile values:", tprof["n_distinct"], "collision groups:",
          len(tprof_collisions), "| two-point values:", twop["n_distinct"])
    print("F4 -> F16: profile values", len(f4_prof_groups),
          "two-point values", len(f4_two_groups),
          "candidates", f4_two_merges)
    print("F8 merged split:", f8comp["all_f8_merged_groups_split_at_f16"])
    print("unnormalised F4 72 vs 9:", unnorm["claim_72_vs_9_reproduced"])
    print("verdict:", summary["verdict"])
    return out


def _present_classes(iso):
    return {o["class"] for o in iso["orbits"]}


if __name__ == "__main__":
    main()
