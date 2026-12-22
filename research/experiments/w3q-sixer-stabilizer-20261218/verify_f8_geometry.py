"""Independent verification of the round-5 F_2 -> F_8 base-change geometry (K2954).

Everything geometric is recomputed from scratch; `census` / `fields` are NOT
imported:

  * GF(8) = F_2[a]/(a^3 + a + 1), elements 0..7 = 3-bit coefficient vectors;
    addition is XOR; multiplication table built by polynomial remainder;
  * PG(3,8): points are canonical projective vectors (first nonzero entry = 1),
    lines are the row spaces of the 4745 RREF 2x4 matrices over GF(8);
  * cubic forms: bit i of a 20-bit `rep` is the coefficient of the i-th
    monomial x0^a x1^b x2^c x3^d, where
        MONO = [(a,b,c,d) : a+b+c+d = 3]  in lexicographic order
    (same convention as f2_isomorphism_classes.json);
  * tangent plane at P in X(F8): formal gradient g = (dF/dx0,...,dF/dx3)(P),
    T_P X = {q : g.q = 0} (all 36 reps are smooth, g != 0 at every point);
  * F8 tangent profile = multiset over P in X(F8) of
        (# F8-rational lines on X contained in T_P, # X(F8) points in T_P);
  * F8-Eckardt points = points whose profile entry is (3,25): a star
    tritangent plane has 1 + 3*8 = 25 F8-points;
  * F8 two-point invariant = multiset over ORDERED pairs P != Q in X(F8) of
        |X(F8) cap T_P X cap T_Q X|,
    computed with local bit masks (bit k = k-th point of X(F8));
  * F8-Frobenius class of an F2 class C: the class of g^3 = power["3"][C]
    (class_power_map.json); checked against cycle types and traces as well.

Compared with:
  output/f8_base_change_geometry.json   (all 36 rows and all summary fields)
  output/f2_isomorphism_classes.json    (36 reps, classes, aut orders)
  output/field_spectrum.json            (t_prefix[2], cycle_type_27)
  output/class_power_map.json           (power["3"])
  output/f4_isomorphism_classes.json    (9 merged F4 groups)

Writes only output/verify_f8_geometry.json.

Run:  uv run --locked python verify_f8_geometry.py
"""
import json
import math
import os
import platform
import sys
import time
from collections import Counter, defaultdict
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

T0 = time.time()
CHECKS = []
SUPPLEMENTARY_CHECKS = []


def check(name, ok, detail="", supplementary=False):
    ok = bool(ok)
    rec = {"name": name, "ok": ok, "detail": detail}
    (SUPPLEMENTARY_CHECKS if supplementary else CHECKS).append(rec)
    return ok


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# GF(8) = F2[a]/(a^3 + a + 1), elements 0..7 are 3-bit coefficient vectors
# ---------------------------------------------------------------------------
IRR_POLY = 0b1011  # a^3 + a + 1


def _gf_mul(a, b):
    """Polynomial multiplication mod a^3 + a + 1 (bit a^k = coeff of a^k)."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= IRR_POLY
    return r


MUL = [[_gf_mul(a, b) for b in range(8)] for a in range(8)]
INV = [0] + [next(b for b in range(1, 8) if MUL[a][b] == 1) for a in range(1, 8)]
POW = [[1] * 4 for _ in range(8)]
for _v in range(8):
    for _k in range(1, 4):
        POW[_v][_k] = MUL[POW[_v][_k - 1]][_v]

_f_comm = all(MUL[a][b] == MUL[b][a] for a in range(8) for b in range(8))
_f_assoc = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
               for a in range(8) for b in range(8) for c in range(8))
_f_dist = all(MUL[a][b ^ c] == (MUL[a][b] ^ MUL[a][c])
              for a in range(8) for b in range(8) for c in range(8))
_f_ident = all(MUL[a][1] == a and MUL[1][a] == a for a in range(8))
_f_inv = all(MUL[a][INV[a]] == 1 for a in range(1, 8))
_SQ = [MUL[a][a] for a in range(8)]
_f_frob2_add = all(_SQ[a ^ b] == (_SQ[a] ^ _SQ[b]) for a in range(8) for b in range(8))
_f_frob2_mul = all(_SQ[MUL[a][b]] == MUL[_SQ[a]][_SQ[b]]
                   for a in range(8) for b in range(8))
_f_frob8 = all(_SQ[_SQ[_SQ[a]]] == a for a in range(8))  # x -> x^8 is identity
_alpha_powers = []
_p = 1
for _k in range(1, 8):
    _p = MUL[_p][2]
    _alpha_powers.append(_p)
_f_alpha_order7 = (_alpha_powers[-1] == 1 and 1 not in _alpha_powers[:-1]
                   and len(set(_alpha_powers)) == 7)
# x^3+x+1 has no root in F2 (values at 0 and 1 are 1); degree 3 => irreducible.
_f_irreducible = all((x ** 3 + x + 1) % 2 == 1 for x in (0, 1))

f8_field = {
    "definition": "GF(8) = F2[a]/(a^3+a+1); element k in 0..7 is the bit vector "
                  "(k0,k1,k2) = k0 + k1*a + k2*a^2; addition = XOR",
    "irreducible_polynomial_bits": "0b1011 (a^3+a+1); no roots in F2, degree 3",
    "irreducible_checked": _f_irreducible,
    "mul_table": MUL,
    "inv": INV,
    "alpha_order": 7,
    "frobenius_square_is_field_automorphism": _f_frob2_add and _f_frob2_mul,
    "x_to_the_8_is_identity": _f_frob8,
    "axioms_checked": {
        "commutative": _f_comm, "associative": _f_assoc, "distributive": _f_dist,
        "multiplicative_identity": _f_ident, "multiplicative_inverse": _f_inv,
        "frobenius_square_automorphism": _f_frob2_add and _f_frob2_mul,
        "x8_identity": _f_frob8,
    },
}
check("field.polynomial_irreducible", _f_irreducible,
      "a^3+a+1 has no roots in F2; degree 3 => irreducible")
check("field.F8_axioms",
      _f_comm and _f_assoc and _f_dist and _f_ident and _f_inv,
      "commutativity/associativity/distributivity/identity/inverse on all 8^2 or 8^3 tuples")
check("field.frobenius_square_is_automorphism", _f_frob2_add and _f_frob2_mul,
      "x -> x^2 preserves XOR and multiplication (verified on all pairs)")
check("field.x_to_the_8_is_identity", _f_frob8,
      "x^8 = x for all x in F8 (so the F8 Frobenius is g^3 with g the F2 Frobenius)")
check("field.alpha_has_order_7", _f_alpha_order7,
      "powers of a=2 run through all 7 nonzero elements")


# ---------------------------------------------------------------------------
# PG(3,8): points and lines
# ---------------------------------------------------------------------------
def normalize(vec):
    for x in vec:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in vec)
    raise ValueError("zero vector")


def build_points():
    pts = []
    for i in range(4):
        for rest in product(range(8), repeat=3 - i):
            pts.append(tuple([0] * i + [1] + list(rest)))
    return pts


POINTS = build_points()


def build_lines(points):
    """Lines = row spaces of all RREF 2x4 matrices over F8 (4745 of them)."""
    idx = {p: i for i, p in enumerate(points)}
    lines = []
    seen = set()
    for i, j in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
        free = ([(0, c) for c in range(i + 1, 4) if c != j]
                + [(1, c) for c in range(j + 1, 4)])
        for vals in product(range(8), repeat=len(free)):
            r0 = [0, 0, 0, 0]
            r1 = [0, 0, 0, 0]
            r0[i] = 1
            r1[j] = 1
            for (r, c), v in zip(free, vals):
                (r0 if r == 0 else r1)[c] = v
            pidx = set()
            for t in range(8):
                vec = tuple(r0[k] ^ MUL[t][r1[k]] for k in range(4))
                pidx.add(idx[normalize(vec)])
            pidx.add(idx[normalize(tuple(r1))])
            assert len(pidx) == 9, (i, j, vals, pidx)
            fset = frozenset(pidx)
            assert fset not in seen, ("duplicate line", i, j, vals)
            seen.add(fset)
            lines.append(tuple(sorted(pidx)))
    return lines


LINES = build_lines(POINTS)
N_POINTS = len(POINTS)
N_LINES = len(LINES)
LINE_MASKS = []
for _line in LINES:
    _m = 0
    for _p in _line:
        _m |= 1 << _p
    LINE_MASKS.append(_m)

_deg = [0] * N_POINTS
_pair_seen = set()
_pair_dupes = 0
for _line in LINES:
    for _p in _line:
        _deg[_p] += 1
    for _x in range(len(_line)):
        for _y in range(_x + 1, len(_line)):
            _key = (_line[_x], _line[_y])
            if _key in _pair_seen:
                _pair_dupes += 1
            _pair_seen.add(_key)
_incidence_total = sum(_deg)

pg38 = {
    "n_points": N_POINTS,
    "n_lines": N_LINES,
    "points_per_line": sorted({len(l) for l in LINES}),
    "lines_through_each_point": sorted(set(_deg)),
    "unique_line_through_each_pair_of_points": (_pair_dupes == 0
                                                 and len(_pair_seen) == N_POINTS * (N_POINTS - 1) // 2),
    "incidence_total": _incidence_total,
    "n_point_pairs": len(_pair_seen),
    "construction": "points: first nonzero projective coordinate = 1; "
                    "lines: row spaces of all RREF 2x4 matrices over F8 "
                    "(6 pivot pairs; 4096+512+64+64+8+1 = 4745)",
}
check("pg38.point_count_585", N_POINTS == 585, "585 = 1+8+64+512")
check("pg38.line_count_4745", N_LINES == 4745,
      "4745 = (8^2+1)(8^2+8+1); RREF enumeration")
check("pg38.every_line_has_9_points", sorted({len(l) for l in LINES}) == [9], "")
check("pg38.every_point_on_73_lines", sorted(set(_deg)) == [73],
      "73 = 8^2+8+1 lines through a point of PG(3,8)")
check("pg38.unique_line_through_each_pair", _pair_dupes == 0
      and len(_pair_seen) == 585 * 584 // 2,
      "%d pairs = 4745 * C(9,2) = 170820" % (585 * 584 // 2,))
check("pg38.incidence_total_42705", _incidence_total == 42705 == 585 * 73 == 4745 * 9, "")


# ---------------------------------------------------------------------------
# Cubic forms: 20-bit rep <-> lexicographic degree-3 monomials
# ---------------------------------------------------------------------------
MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]


def monomial_value(exps, pt):
    v = 1
    for k in range(4):
        v = MUL[v][POW[pt[k]][exps[k]]]
    return v


# value of every degree-3 monomial at every point
MONVAL = [[monomial_value(e, p) for p in POINTS] for e in MONO]
# degree-2 monomials (for gradients) and derivative index tables
DEG2 = [e for e in product(range(4), repeat=4) if sum(e) == 2]
DEG2_IDX = {e: i for i, e in enumerate(DEG2)}
DEG2VAL = [[monomial_value(e, p) for p in POINTS] for e in DEG2]
DERIV = [[None] * 4 for _ in range(20)]
for _i, _e in enumerate(MONO):
    for _j in range(4):
        if _e[_j] & 1:
            _ee = list(_e)
            _ee[_j] -= 1
            DERIV[_i][_j] = DEG2_IDX[tuple(_ee)]


def eval_form_at(bits, vec):
    """Evaluate the homogeneous cubic at an arbitrary vector in F8^4."""
    s = 0
    for i in bits:
        s ^= monomial_value(MONO[i], vec)
    return s


def form_values(bits):
    out = [0] * N_POINTS
    for i in bits:
        row = MONVAL[i]
        for p in range(N_POINTS):
            out[p] ^= row[p]
    return out


def gradient_at(bits, pidx):
    g = [0, 0, 0, 0]
    for i in bits:
        e = MONO[i]
        for j in range(4):
            if e[j] & 1:
                g[j] ^= DEG2VAL[DERIV[i][j]][pidx]
    return tuple(g)


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------
iso = load("f2_isomorphism_classes.json")
fs = load("field_spectrum.json")
pm = load("class_power_map.json")
reported = load("f8_base_change_geometry.json")
f4 = load("f4_isomorphism_classes.json")

PC = {r["short_label"]: r for r in fs["per_class"]}
ISO_ORBITS = iso["orbits"]
REP_ISO = {o["rep"]: o for o in ISO_ORBITS}
CUBE = pm["power"]["3"]

# validate the input 36-orbit table and the 20-bit convention
_bits_vs_coeffs = all(
    [1 if (o["rep"] >> i) & 1 else 0 for i in range(20)] == o["rep_coefficients"]
    for o in ISO_ORBITS)
check("input.rep_bit_convention_matches_rep_coefficients", _bits_vs_coeffs,
      "bit i of rep = rep_coefficients[i] for all 36 orbits")
check("input.36_distinct_reps",
      len({o["rep"] for o in ISO_ORBITS}) == 36 == len(ISO_ORBITS), "")
check("input.len_MONO_20", len(MONO) == 20 and len(DEG2) == 10, "")

# ---------------------------------------------------------------------------
# Recompute all 36 rows from scratch
# ---------------------------------------------------------------------------
t_geom = time.time()
recomputed_rows = []
_extra = {}
for o in ISO_ORBITS:
    rep = o["rep"]
    cl = o["class"]
    bits = [i for i in range(20) if (rep >> i) & 1]

    fvals = form_values(bits)
    xpts = [i for i, v in enumerate(fvals) if v == 0]
    xmask = 0
    for p in xpts:
        xmask |= 1 << p

    xlines = [li for li, lm in enumerate(LINE_MASKS) if (lm & xmask) == lm]
    loc = {p: k for k, p in enumerate(xpts)}
    nx = len(xpts)
    xline_masks = []
    for li in xlines:
        lm = 0
        for p in LINES[li]:
            lm |= 1 << loc[p]
        xline_masks.append(lm)

    tang = Counter()
    masks = []
    grad_nonzero = True
    euler_ok = True
    for k, p in enumerate(xpts):
        g = gradient_at(bits, p)
        if not any(g):
            grad_nonzero = False
        pv = POINTS[p]
        eul = 0
        for j in range(4):
            eul ^= MUL[g[j]][pv[j]]
        if eul != 0:
            euler_ok = False
        mask = 0
        for kk, q in enumerate(xpts):
            qv = POINTS[q]
            s = 0
            for j in range(4):
                s ^= MUL[g[j]][qv[j]]
            if s == 0:
                mask |= 1 << kk
        masks.append(mask)
        a = sum(1 for lm in xline_masks if (lm & mask) == lm)
        b = mask.bit_count()
        tang[(a, b)] += 1

    tw = Counter()
    for i in range(nx):
        mi = masks[i]
        for k in range(nx):
            if k != i:
                tw[(mi & masks[k]).bit_count()] += 1

    eck = tang.get((3, 25), 0)
    row = {
        "rep": rep,
        "class_f2": cl,
        "aut_f2": o["aut_order"],
        "class_f8": CUBE[cl],
        "n_points_f8": nx,
        "n_lines_f8": len(xlines),
        "n_eckardt_f8": eck,
        "tangent_profile_f8": [[a, b, n] for (a, b), n in sorted(tang.items())],
        "two_point_profile_f8": {str(k): v for k, v in sorted(tw.items())},
    }
    recomputed_rows.append(row)

    # finite-difference cross-check of the formal gradient (DFT over F8*):
    # for h(t) = F(P + t v) = c1 t + c2 t^2 + c3 t^3, c1 = sum_t t^-1 h(t)
    # must equal g(P) . v.  Check on a deterministic sample per rep.
    fd_ok = True
    for s in range(min(3, len(xpts))):
        pidx = xpts[(s * 37) % len(xpts)]
        pv = POINTS[pidx]
        g = gradient_at(bits, pidx)
        for v in ((1, 0, 0, 0), (1, 2, 3, 4), (0, 1, 2, 0)):
            c1 = 0
            for t in range(1, 8):
                vec = tuple(pv[j] ^ MUL[t][v[j]] for j in range(4))
                c1 ^= MUL[INV[t]][eval_form_at(bits, vec)]
            gv = 0
            for j in range(4):
                gv ^= MUL[g[j]][v[j]]
            if c1 != gv:
                fd_ok = False
    _extra[rep] = {"xpts": xpts, "xlines": xlines, "grad_nonzero": grad_nonzero,
                   "euler_ok": euler_ok, "fd_gradient_ok": fd_ok,
                   "xline_masks": xline_masks, "tang_masks": masks, "tang": tang, "tw": tw}

t_geom = time.time() - t_geom
geo = {r["rep"]: _extra[r["rep"]] for r in recomputed_rows}
byrep = {r["rep"]: r for r in recomputed_rows}

# ---------------------------------------------------------------------------
# Compare my recomputed rows with output/f8_base_change_geometry.json
# ---------------------------------------------------------------------------
REPORTED_ROWS = {r["rep"]: r for r in reported["rows"]}
FIELDS = ["class_f2", "class_f8", "aut_f2", "n_points_f8", "n_lines_f8",
          "n_eckardt_f8", "tangent_profile_f8", "two_point_profile_f8"]
mismatches = []
for r in recomputed_rows:
    rr = REPORTED_ROWS.get(r["rep"])
    if rr is None:
        mismatches.append({"rep": r["rep"], "field": "<row missing in reported>"})
        continue
    for f in FIELDS:
        if r[f] != rr[f]:
            mismatches.append({"rep": r["rep"], "field": f,
                               "recomputed": r[f], "reported": rr[f]})
check("rows.same_36_reps_as_reported",
      set(REPORTED_ROWS) == set(r["rep"] for r in recomputed_rows),
      "reported n=%d; recomputed n=%d" % (len(reported["rows"]), len(recomputed_rows)))
check("rows.all_fields_match_reported", not mismatches,
      "%d field mismatches among %d rows x %d fields"
      % (len(mismatches), len(recomputed_rows), len(FIELDS)))

# formulas from field_spectrum.json  (t_prefix[2] = trace of g^3; cycle_type_27)
formula_rows = []
points_formula_ok = True
lines_formula_ok = True
for r in recomputed_rows:
    cl = r["class_f2"]
    info = PC[cl]
    t3 = info["t_prefix"][2]
    ct = Counter(info["cycle_type_27"])
    exp_pts = 65 + 8 * t3
    exp_lines = sum(d * n for d, n in ct.items() if 3 % d == 0)
    exp_lines_direct = ct.get(1, 0) + 3 * ct.get(3, 0)
    okp = (r["n_points_f8"] == exp_pts)
    okl = (r["n_lines_f8"] == exp_lines == exp_lines_direct)
    points_formula_ok &= okp
    lines_formula_ok &= okl
    formula_rows.append({
        "rep": r["rep"], "class_f2": cl, "t_prefix": info["t_prefix"],
        "t3": t3, "n_points_f8": r["n_points_f8"], "expected_points": exp_pts,
        "points_ok": okp, "cycle_type_27": info["cycle_type_27"],
        "expected_lines": exp_lines, "n_lines_f8": r["n_lines_f8"],
        "lines_ok": okl,
    })
check("formulas.points_eq_65_plus_8_t3_all_36", points_formula_ok,
      "65+8*t_prefix[2] per class vs enumerated X(F8) points")
check("formulas.lines_eq_fixed_lines_of_g_cubed_all_36", lines_formula_ok,
      "#1-cycles + 3*#3-cycles of cycle_type_27 vs enumerated F8-lines")

# smoothness / gradient / Euler / finite-difference checks
grad_all = all(geo[r["rep"]]["grad_nonzero"] for r in recomputed_rows)
euler_all = all(geo[r["rep"]]["euler_ok"] for r in recomputed_rows)
fd_all = all(geo[r["rep"]]["fd_gradient_ok"] for r in recomputed_rows)
check("rows.gradient_nonzero_at_all_X(F8)_points_all_36", grad_all,
      "smoothness; formal gradient != 0 at every F8-rational point")
check("rows.euler_identity_g_dot_P_eq_0_all_36", euler_all,
      "for homogeneous cubic in char 2: g(P).P = F(P) = 0")
check("rows.gradient_verified_by_finite_difference", fd_all,
      "c1 = sum_{t in F8*} t^-1 F(P+t v) equals g(P).v on sampled (rep,P,v)")
check("rows.eckardt_is_(3,25)_count_all_36",
      all(r["n_eckardt_f8"] == dict(((a, b), n) for a, b, n in r["tangent_profile_f8"]).get((3, 25), 0)
          for r in recomputed_rows), "")
check("rows.two_point_profiles_sum_to_n(n-1)_all_36",
      all(sum(r["two_point_profile_f8"].values()) == r["n_points_f8"] * (r["n_points_f8"] - 1)
          for r in recomputed_rows),
      "ordered pairs P != Q: 14520 for n=121, 10920 for n=105, ...")


# ---------------------------------------------------------------------------
# F8-Frobenius partition: fibers of power["3"] on the 36 F2-isomorphism classes
# ---------------------------------------------------------------------------
rep_class = {o["rep"]: o["class"] for o in ISO_ORBITS}
present_classes = sorted(set(rep_class.values()), key=lambda s: int(s[1:]))

my_groups = defaultdict(list)
for o in ISO_ORBITS:
    my_groups[CUBE[o["class"]]].append(o["rep"])
my_group_reps = {k: sorted(v) for k, v in
                 sorted(my_groups.items(), key=lambda kv: int(kv[0][1:]))}
my_group_sizes = {k: len(v) for k, v in my_group_reps.items()}

rep_fc = reported["f8_frobenius_classes"]
check("frobenius.n_classes_12", len(my_groups) == 12 == rep_fc["n"],
      "fibers of power[3] on 36 reps: %d classes" % len(my_groups))
check("frobenius.sizes_match_reported", my_group_sizes == rep_fc["sizes"],
      json.dumps(my_group_sizes, sort_keys=True))
check("frobenius.class_to_reps_match_reported",
      my_group_reps == rep_fc["class_to_reps"],
      "12 classes, sizes 2x6, 3x2, 4x3, 6x1")
check("frobenius.fibers_are_well_defined",
      all(rep_class[r] in present_classes for r in rep_class)
      and len({rep_class[r] for r in rep_class}) == 18,
      "36 reps cover 18 F2-Frobenius classes; fibers of C -> power[3][C]")
check("frobenius.reported_rows_class_f8_eq_cube",
      all(r["class_f8"] == CUBE[r["class_f2"]] for r in reported["rows"]), "")

# literal cross-check against the class sizes / member lists stated in the brief
_lead_class_to_reps = {
    "C1": [66912, 67195], "C2": [66921, 68125],
    "C3": [66913, 66920, 67194, 68121],
    "C4": [67176, 68185, 68189, 70178],
    "C11": [70193, 72226], "C15": [69936, 73248],
    "C16": [66880, 67144, 68173, 69968],
    "C17": [66881, 67145, 68169], "C18": [66882, 67920],
    "C19": [66891, 69969, 70179],
    "C20": [66904, 67928, 68105, 68109, 70192, 78091],
    "C25": [70162, 73250],
}
_lead_sizes = {k: len(v) for k, v in _lead_class_to_reps.items()}
check("frobenius.claimed_sizes_and_member_lists_match",
      my_group_reps == _lead_class_to_reps and my_group_sizes == _lead_sizes,
      "12 F8-Frobenius classes with the member lists stated in the brief; "
      "sizes 2x6, 3x2, 4x3, 6x1", supplementary=True)

# independent semantic check of power[3]: g -> g^3 on cycle types and traces
cube_cycle_ok = True
cube_trace_ok = True
cube_checks = []
for cl in present_classes:
    img = CUBE[cl]
    ct = PC[cl]["cycle_type_27"]
    cube_ct = []
    for d in ct:
        g = math.gcd(d, 3)
        cube_ct += [d // g] * g
    cube_ct = sorted(cube_ct, reverse=True)
    target_ct = sorted(PC[img]["cycle_type_27"], reverse=True)
    ok_ct = cube_ct == target_ct
    ok_tr = PC[img]["trace"] == PC[cl]["t_prefix"][2]
    cube_cycle_ok &= ok_ct
    cube_trace_ok &= ok_tr
    cube_checks.append({"class_f2": cl, "class_f8": img, "cycle_ok": ok_ct,
                        "trace_ok": ok_tr})
check("frobenius.power3_cycle_type_is_g_cubed", cube_cycle_ok,
      "3rd power of cycle_type_27(g) equals cycle_type_27(power[3][g]) for all 18 classes")
check("frobenius.power3_trace_eq_t3", cube_trace_ok,
      "trace(power[3][g]) == t_prefix[2](g) for all 18 classes")


# ---------------------------------------------------------------------------
# Tangent-profile partition, collision groups and two-point invariant
# ---------------------------------------------------------------------------
def tangent_sig(r):
    return tuple(tuple(x) for x in r["tangent_profile_f8"])


def twosig(r):
    return tuple(sorted((int(k), v) for k, v in r["two_point_profile_f8"].items()))


tpg = defaultdict(list)
twg = defaultdict(list)
for r in recomputed_rows:
    tpg[tangent_sig(r)].append(r["rep"])
    twg[twosig(r)].append(r["rep"])
my_coll = sorted([sorted(v) for v in tpg.values() if len(v) > 1],
                 key=lambda g: (len(g), g))
my_tw_groups = sorted([sorted(v) for v in twg.values() if len(v) > 1],
                      key=lambda g: (len(g), g))
my_coll_key = {frozenset(g) for g in my_coll}
rep_coll_key = {frozenset(g) for g in reported["f8_tangent_profile"]["collision_groups"]}
claim_coll_key = {frozenset(g) for g in
                  [[66912, 67195], [66913, 67194], [66880, 67144, 69968],
                   [66881, 67145], [66891, 69969]]}

check("tangent.n_distinct_30", len(tpg) == 30 == reported["f8_tangent_profile"]["n_distinct"],
      "36 reps -> %d distinct F8 tangent profiles" % len(tpg))
check("tangent.collision_groups_match_reported", my_coll_key == rep_coll_key,
      json.dumps(my_coll))
check("tangent.collision_groups_match_lead_list", my_coll_key == claim_coll_key,
      "5 collision groups: [66912,67195] [66913,67194] [66880,67144,69968] "
      "[66881,67145] [66891,69969]")
my_size_hist = {str(k): v for k, v in sorted(Counter(len(v) for v in tpg.values()).items())}
check("tangent.sizes_histogram_matches_reported",
      my_size_hist == reported["f8_tangent_profile"]["sizes_histogram"] ==
      {"1": 25, "2": 4, "3": 1},
      "25 singleton profiles + 4 pairs + 1 triple = 30")

same_partition = ({frozenset(v) for v in tpg.values()}
                  == {frozenset(v) for v in twg.values()})
check("two_point.n_distinct_30", len(twg) == 30 == reported["f8_two_point_profile"]["n_distinct"],
      "36 reps -> %d distinct F8 two-point tangent invariants" % len(twg))
check("two_point.same_partition_as_tangent", same_partition,
      "the partition of the 36 reps is identical to the tangent-profile partition")
_rep_tw = reported["f8_two_point_profile"]
check("two_point.no_refinement",
      (len(twg) > len(tpg)) is False
      and _rep_tw["refines_tangent_profile"] is False
      and _rep_tw["same_partition_as_tangent_profile"] is True
      and same_partition,
      "refines_tangent_profile=false, same_partition_as_tangent_profile=true "
      "in reported JSON; recomputed the same")
check("two_point.collision_groups_same_as_tangent", my_tw_groups == my_coll,
      json.dumps(my_tw_groups))

# per-row comparison of collision membership
for grp in my_coll:
    check("tangent.group_%s_shared_profile" % "-".join(map(str, grp)),
          len({tangent_sig(r) for r in recomputed_rows if r["rep"] in grp}) == 1,
          "members #%d all have the same F8 tangent profile" % len(grp))

# --------------------------- histograms ------------------------------------
eck_hist = Counter(r["n_eckardt_f8"] for r in recomputed_rows)
line_hist = Counter(r["n_lines_f8"] for r in recomputed_rows)
rep_eck = {int(k): v for k, v in reported["summary"]["f8_eckardt_histogram"].items()}
rep_line = {int(k): v for k, v in reported["summary"]["f8_lines_histogram"].items()}
check("histograms.f8_eckardt_match_reported", dict(eck_hist) == rep_eck
      == {0: 18, 1: 11, 2: 1, 3: 1, 13: 2, 15: 3},
      json.dumps({str(k): v for k, v in sorted(eck_hist.items())}))
check("histograms.f8_lines_match_reported", dict(line_hist) == rep_line
      == {0: 4, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4, 27: 2},
      json.dumps({str(k): v for k, v in sorted(line_hist.items())}))
orbs27 = sorted(r["rep"] for r in recomputed_rows if r["n_lines_f8"] == 27)
check("histograms.orbits_with_27_f8_lines", orbs27 == reported["summary"]["orbits_with_27_f8_lines"]
      == [66912, 67195], str(orbs27))
eck27 = sorted(r["n_eckardt_f8"] for r in recomputed_rows if r["n_lines_f8"] == 15)
check("histograms.orbits_with_15_f8_lines_eckardt_counts",
      eck27 == [1, 15, 15, 15], str(eck27))
check("histograms.orbits_with_27_lines_have_13_eckardt",
      sorted(r["n_eckardt_f8"] for r in recomputed_rows if r["n_lines_f8"] == 27)
      == reported["summary"]["orbits_with_27_f8_lines_eckardt"] == [13, 13], "")
check("histograms.other_summary_fields_match",
      sum(1 for r in recomputed_rows if r["n_eckardt_f8"] > 0) == reported["summary"]["n_orbits_with_eckardt_f8"]
      and max(r["n_eckardt_f8"] for r in recomputed_rows) == reported["summary"]["max_eckardt_f8"]
      and eck_hist.get(15, 0) == 3 and eck_hist.get(13, 0) == 2,
      "n_orbits_with_eckardt_f8=%d, max_eckardt_f8=%d"
      % (sum(1 for r in recomputed_rows if r["n_eckardt_f8"] > 0),
         max(r["n_eckardt_f8"] for r in recomputed_rows)))
check("histograms.eckardt_15_orbit_identities",
      sorted(r["rep"] for r in recomputed_rows if r["n_eckardt_f8"] == 15)
      == [66880, 67144, 69968]
      and sorted(r["rep"] for r in recomputed_rows if r["n_eckardt_f8"] == 13)
      == [66912, 67195],
      "15 Eckardt: 66880,67144,69968; 13 Eckardt: 66912,67195")


# ---------------------------------------------------------------------------
# F4 comparison
# ---------------------------------------------------------------------------
f4classes = f4["f4_isomorphism_classes"]
cls_of = {}
for ci, c in enumerate(f4classes):
    for m in c["members"]:
        assert m not in cls_of
        cls_of[m] = ci
covered = sorted(cls_of)
check("f4.partition_covers_all_36_once", covered == sorted(rep_class)
      and len(f4classes) == f4["n_f4_isomorphism_classes"] == 25,
      "25 F4 classes: 16 singletons + 9 merged groups")
merged_groups = sorted([sorted(c["members"]) for c in f4classes if c["merged"]],
                       key=lambda g: (len(g), g))
rep_merged = sorted([sorted(g["members"]) for g in f4["merged_groups"]],
                    key=lambda g: (len(g), g))
check("f4.merged_groups_consistent",
      merged_groups == rep_merged and len(merged_groups) == f4["n_merged_groups"] == 9,
      "9 merged groups: one 4-fold + eight 2-fold; 16 singletons")
check("f4.merged_flag_iff_multi_member",
      all(bool(c["merged"]) == (len(c["members"]) > 1) for c in f4classes), "")
# isomorphism edges of the round-4 data generate exactly the merged groups
edges_same_class = all(cls_of[e["from"]] == cls_of[e["to"]]
                       for e in f4["isomorphisms"])
_adj = defaultdict(set)
for e in f4["isomorphisms"]:
    a, b = e["from"], e["to"]
    _adj[a].add(b)
    _adj[b].add(a)
_components = set()
_seen = set()
for v in sorted(rep_class):
    if v in _seen:
        continue
    stack = [v]
    comp = set()
    while stack:
        w = stack.pop()
        if w in comp:
            continue
        comp.add(w)
        _seen.add(w)
        stack.extend(_adj[w] - comp)
    _components.add(frozenset(comp))
_edge_components = sorted([sorted(c) for c in _components if len(c) > 1],
                          key=lambda g: (len(g), g))
check("f4.isomorphism_edges_generate_merged_groups",
      _edge_components == merged_groups and edges_same_class
      and len(f4["isomorphisms"]) == 11,
      "11 isomorphism edges (9 transvections + 2 exhaustive frame searches) "
      "have the 9 merged groups as connected components")

f4_pairs = set()
for c in f4classes:
    m = sorted(c["members"])
    for i in range(len(m)):
        for j in range(i + 1, len(m)):
            f4_pairs.add((m[i], m[j]))
f8_tan_pairs = set()
for grp in my_coll:
    for i in range(len(grp)):
        for j in range(i + 1, len(grp)):
            f8_tan_pairs.add((grp[i], grp[j]))
f8_two_pairs = set()
for grp in my_tw_groups:
    for i in range(len(grp)):
        for j in range(i + 1, len(grp)):
            f8_two_pairs.add((grp[i], grp[j]))

prof = {r["rep"]: tangent_sig(r) for r in recomputed_rows}
twprof = {r["rep"]: twosig(r) for r in recomputed_rows}
per_group = []
for grp in merged_groups:
    ts = {prof[m] for m in grp}
    tws = {twprof[m] for m in grp}
    per_group.append({
        "group": grp,
        "n_members": len(grp),
        "n_distinct_f8_tangent_profiles": len(ts),
        "n_distinct_f8_two_point_profiles": len(tws),
        "pairwise_distinct_f8_profiles": len(ts) == len(grp) == len(tws),
    })
all_split = all(g["pairwise_distinct_f8_profiles"] for g in per_group)
check("f4.all_9_merged_groups_have_pairwise_distinct_f8_profiles", all_split,
      "for each merged group: all members pairwise different F8 tangent AND "
      "two-point profiles (incl. the 4-fold group)")
check("f4.f4_merge_pairs_disjoint_from_f8_tangent_collision_pairs",
      f4_pairs.isdisjoint(f8_tan_pairs),
      "|F4 pairs|=%d, |F8 tangent-profile collision pairs|=%d, |intersection|=%d"
      % (len(f4_pairs), len(f8_tan_pairs), len(f4_pairs & f8_tan_pairs)))
check("f4.f4_merge_pairs_disjoint_from_f8_two_point_collision_pairs",
      f4_pairs.isdisjoint(f8_two_pairs),
      "same with the two-point partition (it equals the tangent partition)")
check("f4.every_f8_collision_pair_is_f4_distinct",
      all(cls_of[a] != cls_of[b] for a, b in f8_tan_pairs),
      "all 7 collision pairs lie in different F4-isomorphism classes")
check("f4.reported_comparison_flags_match",
      reported["f4_isomorphism_comparison"]["n_f4_merged_groups"] == 9
      and reported["f4_isomorphism_comparison"]["all_f4_merged_pairs_have_distinct_f8_profiles"] is True
      and all(x["any_equal_f8_profile"] is False
              for x in reported["f4_isomorphism_comparison"]["per_group"])
      and sorted([sorted(x["group"]) for x in reported["f4_isomorphism_comparison"]["per_group"]],
                 key=lambda g: (len(g), g)) == merged_groups,
      "reported per_group lists all 9 merged groups, any_equal_f8_profile=false")
ex12 = byrep[66912]
ex13 = byrep[66913]
check("f4.example_66912_vs_66913",
      ex12["n_points_f8"] == 121 and ex13["n_points_f8"] == 57
      and ex12["class_f8"] == "C1" and ex13["class_f8"] == "C3"
      and cls_of[66912] == cls_of[66913]
      and prof[66912] != prof[66913],
      "F4-isomorphic (same class) but #X(F8)=121 vs 57, class_f8 C1 vs C3, "
      "F8 tangent profiles differ")
# the unique F4 profile-equal non-isomorphic pair is separated over F8
f4_unmerged_coll = f4["unmerged_profile_collisions"]
check("f4.unmerged_profile_collision_73248_73250_separated_at_f8",
      f4_unmerged_coll == [[73248, 73250]] and prof[73248] != prof[73250]
      and byrep[73248]["n_points_f8"] == 81 and byrep[73250]["n_points_f8"] == 65,
      "F4-profile-equal pair 73248/73250: F8 #points 81 vs 65, different profiles")


# ---------------------------------------------------------------------------
# Named sanity rows from the task statement
# ---------------------------------------------------------------------------
ex_66912 = byrep[66912]
ex_66880 = byrep[66880]
check("examples.66912_profile",
      ex_66912["tangent_profile_f8"] == [[1, 17, 12], [3, 24, 96], [3, 25, 13]]
      and ex_66912["n_eckardt_f8"] == 13 and ex_66912["n_lines_f8"] == 27
      and ex_66912["n_points_f8"] == 121,
      "66912: {(3,24):96,(3,25):13,(1,17):12}; 27 F8-lines, 13 Eckardt")
check("examples.66880_profile",
      ex_66880["tangent_profile_f8"] == [[1, 17, 90], [3, 25, 15]]
      and ex_66880["n_eckardt_f8"] == 15 and ex_66880["n_lines_f8"] == 15
      and ex_66880["n_points_f8"] == 105,
      "66880: {(3,25):15,(1,17):90}; 15 F8-lines, 15 Eckardt")
check("examples.66912_and_67195_are_split_orbit_pair",
      byrep[66912]["tangent_profile_f8"] == byrep[67195]["tangent_profile_f8"]
      and byrep[66912]["two_point_profile_f8"] == byrep[67195]["two_point_profile_f8"]
      and byrep[66912]["class_f8"] == byrep[67195]["class_f8"] == "C1"
      and rep_class[66912] == "C6" and rep_class[67195] == "C11",
      "66912 (F2 class C6) and 67195 (C11): same F8 profile, both class_f8=C1, 27 lines, 13 Eckardt")
check("examples.collision_triple_66880_67144_69968",
      byrep[66880]["tangent_profile_f8"] == byrep[67144]["tangent_profile_f8"]
      == byrep[69968]["tangent_profile_f8"],
      "the 3-member collision group has the (3,25):15,(1,17):90 profile")
check("examples.66880_vs_66881_f4_merge_but_split_at_f8",
      cls_of[66880] == cls_of[66881]
      and prof[66880] != prof[66881]
      and byrep[66880]["n_points_f8"] == 105 and byrep[66881]["n_points_f8"] == 73,
      "F4-merged {66880,66881} (#points 105 vs 73 at F8)")
check("examples.any_rep_values_in_claim_list",
      all(sum(v for _, _, v in byrep[r]["tangent_profile_f8"]) == byrep[r]["n_points_f8"]
          for r in byrep), "")

# ---------------------------------------------------------------------------
# Alternate-field sanity check: rebuild all 36 rows in F8' = F2[b]/(b^3+b^2+1)
# ---------------------------------------------------------------------------
def _build_alt_field(irr):
    mul = [[0] * 8 for _ in range(8)]
    for a in range(8):
        for b in range(8):
            x, y, r = a, b, 0
            while y:
                if y & 1:
                    r ^= x
                y >>= 1
                x <<= 1
                if x & 8:
                    x ^= irr
            mul[a][b] = r
    inv = [0] + [next(b for b in range(1, 8) if mul[a][b] == 1) for a in range(1, 8)]
    pow3 = [[1] * 4 for _ in range(8)]
    for v in range(8):
        for k in range(1, 4):
            pow3[v][k] = mul[pow3[v][k - 1]][v]
    return mul, inv, pow3


_alt_irr = 0b1101  # b^3 + b^2 + 1 (also irreducible over F2)
ALT_MUL, ALT_INV, ALT_POW = _build_alt_field(_alt_irr)
_alt_comm = all(ALT_MUL[a][b] == ALT_MUL[b][a] for a in range(8) for b in range(8))
_alt_assoc = all(ALT_MUL[ALT_MUL[a][b]][c] == ALT_MUL[a][ALT_MUL[b][c]]
                 for a in range(8) for b in range(8) for c in range(8))
_alt_dist = all(ALT_MUL[a][b ^ c] == (ALT_MUL[a][b] ^ ALT_MUL[a][c])
                for a in range(8) for b in range(8) for c in range(8))
_alt_inv_ok = all(ALT_MUL[a][ALT_INV[a]] == 1 for a in range(1, 8))
_alt_sq = [ALT_MUL[a][a] for a in range(8)]
_alt_x8 = all(_alt_sq[_alt_sq[_alt_sq[a]]] == a for a in range(8))
_alt_p = 1
_alt_pows = []
for _k in range(7):
    _alt_p = ALT_MUL[_alt_p][2]
    _alt_pows.append(_alt_p)
_alt_alpha7 = _alt_pows[-1] == 1 and 1 not in _alt_pows[:-1] and len(set(_alt_pows)) == 7


def _alt_lines(mul, inv):
    idx = {p: i for i, p in enumerate(POINTS)}

    def norm(vec):
        for x in vec:
            if x:
                iv = inv[x]
                return tuple(mul[iv][y] for y in vec)
        raise ValueError

    lines = set()
    for i, j in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
        free = ([(0, c) for c in range(i + 1, 4) if c != j]
                + [(1, c) for c in range(j + 1, 4)])
        for vals in product(range(8), repeat=len(free)):
            r0 = [0, 0, 0, 0]
            r1 = [0, 0, 0, 0]
            r0[i] = 1
            r1[j] = 1
            for (r, c), v in zip(free, vals):
                (r0 if r == 0 else r1)[c] = v
            pidx = set()
            for t in range(8):
                vec = tuple(r0[k] ^ mul[t][r1[k]] for k in range(4))
                pidx.add(idx[norm(vec)])
            pidx.add(idx[norm(tuple(r1))])
            lines.add(frozenset(pidx))
    return lines


ALT_LINES = _alt_lines(ALT_MUL, ALT_INV)
ALT_LINE_MASKS = []
for _line in ALT_LINES:
    _m = 0
    for _p in _line:
        _m |= 1 << _p
    ALT_LINE_MASKS.append(_m)


def _alt_rows():
    def mval(e, pt):
        v = 1
        for k in range(4):
            v = ALT_MUL[v][ALT_POW[pt[k]][e[k]]]
        return v

    _mon = [[mval(e, p) for p in POINTS] for e in MONO]
    _deg2 = [[mval(e, p) for p in POINTS] for e in DEG2]
    out = {}
    for o in ISO_ORBITS:
        rep = o["rep"]
        bits = [i for i in range(20) if (rep >> i) & 1]
        vals = [0] * N_POINTS
        for i in bits:
            row = _mon[i]
            for p in range(N_POINTS):
                vals[p] ^= row[p]
        xpts = [i for i, v in enumerate(vals) if v == 0]
        xmask = 0
        for p in xpts:
            xmask |= 1 << p
        loc = {p: k for k, p in enumerate(xpts)}
        xline_masks = []
        for line, lm in zip(ALT_LINES, ALT_LINE_MASKS):
            if (lm & xmask) == lm:
                locm = 0
                for p in line:
                    locm |= 1 << loc[p]
                xline_masks.append(locm)
        nx = len(xpts)
        tang = Counter()
        masks = []
        for p in xpts:
            g = [0, 0, 0, 0]
            for i in bits:
                e = MONO[i]
                for j in range(4):
                    if e[j] & 1:
                        g[j] ^= _deg2[DERIV[i][j]][p]
            mask = 0
            for kk, q in enumerate(xpts):
                qv = POINTS[q]
                s = 0
                for j in range(4):
                    s ^= ALT_MUL[g[j]][qv[j]]
                if s == 0:
                    mask |= 1 << kk
            masks.append(mask)
            a = sum(1 for lm in xline_masks if (lm & mask) == lm)
            tang[(a, mask.bit_count())] += 1
        tw = Counter()
        for i in range(nx):
            mi = masks[i]
            for k in range(nx):
                if k != i:
                    tw[(mi & masks[k]).bit_count()] += 1
        out[rep] = {
            "n_points_f8": nx,
            "n_lines_f8": sum(1 for lm in ALT_LINE_MASKS if (lm & xmask) == lm),
            "n_eckardt_f8": tang.get((3, 25), 0),
            "tangent_profile_f8": [[a, b, n] for (a, b), n in sorted(tang.items())],
            "two_point_profile_f8": {str(k): v for k, v in sorted(tw.items())},
        }
    return out


_alt_rows_by_rep = _alt_rows()
alt_line_set = {frozenset(l) for l in ALT_LINES}
orig_line_set = {frozenset(l) for l in LINES}
# field isomorphism phi: F8' -> F8 (old), b -> r = 3 (3^3+3^2+1 = 0 in old F8)
_phi = []
for _k in range(8):
    _v = _k & 1
    if (_k >> 1) & 1:
        _v ^= 3
    if (_k >> 2) & 1:
        _v ^= MUL[3][3]
    _phi.append(_v)
_phi_mul = all(_phi[ALT_MUL[a][b]] == MUL[_phi[a]][_phi[b]]
               for a in range(8) for b in range(8))
_phi_add = all(_phi[a ^ b] == (_phi[a] ^ _phi[b]) for a in range(8) for b in range(8))
_phi_bij = sorted(_phi) == list(range(8))
_pidx = {p: i for i, p in enumerate(POINTS)}
_mapped_lines = set()
for _line in ALT_LINES:
    _mapped_lines.add(frozenset(
        _pidx[tuple(_phi[x] for x in POINTS[p])] for p in _line))
alt_lines_isomorphic = _mapped_lines == orig_line_set and len(_mapped_lines) == 4745
_alt_fields = ["n_points_f8", "n_lines_f8", "n_eckardt_f8",
               "tangent_profile_f8", "two_point_profile_f8"]
alt_mismatches = []
for r in recomputed_rows:
    aa = _alt_rows_by_rep[r["rep"]]
    for f in _alt_fields:
        if aa[f] != r[f]:
            alt_mismatches.append({"rep": r["rep"], "field": f})
check("alt_model.field_is_F8",
      _alt_comm and _alt_assoc and _alt_dist and _alt_inv_ok and _alt_x8 and _alt_alpha7,
      "F8' = F2[b]/(b^3+b^2+1): field axioms, b order 7, x^8=x", supplementary=True)
check("alt_model.isomorphism_to_primary_field",
      _phi_mul and _phi_add and _phi_bij,
      "phi: F8' -> F8, b -> 3 (3^3+3^2+1=0 in F2[a]/(a^3+a+1)); "
      "phi is a field isomorphism (checked on all pairs)", supplementary=True)
check("alt_model.4745_line_set_is_phi_image_of_primary",
      alt_lines_isomorphic,
      "coordinatewise phi maps the alt 4745 lines bijectively onto the primary line set",
      supplementary=True)
check("alt_model.all_36_rows_match_primary_model", not alt_mismatches,
      "%d mismatches over 36 reps x 5 fields (points, lines, Eckardt, tangent, 2-point)"
      % len(alt_mismatches), supplementary=True)

# ---------------------------------------------------------------------------
# Cross-check the reported JSON's own flags / summary / checks
# ---------------------------------------------------------------------------
reported_checks_all_true = all(reported["checks"].values())
claim_map = {
    "36_recomputed_rows": len(recomputed_rows) == 36 == reported["n_f2_orbits"],
    "pg38_585_points_4745_lines": N_POINTS == 585 and N_LINES == 4745,
    "points_eq_65_plus_8_t3_all_36": points_formula_ok,
    "lines_eq_1_plus_3_cycles_all_36": lines_formula_ok,
    "12_f8_frobenius_classes_sizes_match": my_group_sizes == rep_fc["sizes"],
    "30_distinct_f8_tangent_profiles": len(tpg) == 30,
    "five_f8_profile_collision_groups_match": my_coll_key == rep_coll_key == claim_coll_key,
    "two_point_30_and_same_partition": len(twg) == 30 and same_partition,
    "f8_eckardt_histogram_match": dict(eck_hist) == rep_eck,
    "f8_lines_histogram_match": dict(line_hist) == rep_line,
    "only_66912_67195_have_27_lines_13_eckardt": orbs27 == [66912, 67195]
        and sorted(r["n_eckardt_f8"] for r in recomputed_rows if r["n_lines_f8"] == 27) == [13, 13],
    "all_9_f4_merged_groups_split_at_f8": all_split,
    "f4_merge_pairs_disjoint_from_f8_collision_pairs": f4_pairs.isdisjoint(f8_tan_pairs),
    "reported_checks_all_true": reported_checks_all_true,
}
check("reported_claims.all_true", all(claim_map.values()), json.dumps(claim_map, sort_keys=True))

# reported checks individually recomputed
rep_checks_expected = {
    "all_36_rows": len(recomputed_rows) == 36,
    "f8_points_equal_65_plus_8_t3": points_formula_ok,
    "f8_lines_equal_1_plus_3_cycles": lines_formula_ok,
    "f8_eckardt_equals_(3,25)_count": all(
        r["n_eckardt_f8"] == dict(((a, b), n) for a, b, n in r["tangent_profile_f8"]).get((3, 25), 0)
        for r in recomputed_rows),
    "twelve_f8_frobenius_classes": len(my_groups) == 12,
    "thirty_distinct_f8_tangent_profiles": len(tpg) == 30,
    "five_f8_profile_collision_groups": len(my_coll) == 5,
    "two_point_no_refinement": len(twg) == len(tpg) == 30 and same_partition,
    "all_f4_merged_groups_split_at_f8": all_split,
}
check("reported_checks.each_recomputed_flag",
      all(reported["checks"].get(k) == expected for k, expected in rep_checks_expected.items())
      and set(reported["checks"]) == set(rep_checks_expected),
      "all 9 reported check flags recomputed to the same boolean")

# report conclusions / concerns
CONCERNS = [
    "No discrepancy: every recomputed row field, the 12-class F8-Frobenius partition, "
    "the 30-profile/5-collision partition, the 2-point invariant and the F4 comparison match "
    "output/f8_base_change_geometry.json.",
    "'F4-isomorphism does not pass to F8' is correct: F4 is not a subfield of F8 "
    "(F4 cap F8 = F2, compositum F64) and there is a concrete witness: 66912 and 66913 are "
    "F4-isomorphic but #X(F8)=121 vs 57 and class_f8=C1 vs C3 holds; their F8 profiles differ.",
    "What is rigorously established about the two relations is DISJOINTNESS outside F2-isomorphism: "
    "any F8-isomorphism preserves the F8 tangent profile, the only F8-profile-equal pairs are the "
    "7 pairs inside the 5 collision groups, and none of those pairs is F4-isomorphic. Hence no pair "
    "of distinct F2-isomorphism classes is both F4- and F8-isomorphic.",
    "Do NOT conclude 'incomparable' (in the sense that neither equivalence relation refines the other). "
    "One direction is witnessed by the 9 F4-merged groups (14 pairs, all F8-profile-distinct -> not "
    "F8-isomorphic). The converse direction needs an F8-isomorphic non-F2 pair; the 5 collision groups "
    "are only profile-equal candidates and no F8-isomorphism was constructed (frame search open). "
    "If none of the collision groups is F8-isomorphic, the F8 relation would equal the F2-isomorphism "
    "relation and be strictly finer than the F4 relation (comparable, not incomparable).",
    "Terminology: the '12 F8-Frobenius classes' are conjugacy classes of g^3 in W(E6) (Frobenius types, "
    "fibers of power[3]); they are not F8-isomorphism classes. The number of F8-isomorphism classes among "
    "the 36 base changes is only known to be at least 30 (30 distinct invariant values).",
    "The F4 merged-group partition is taken from output/f4_isomorphism_classes.json (whose exhaustive "
    "search was independently verified in round 4, verify_f4_merge.json); the F2 orbit table, field "
    "spectrum and power map are inputs taken as given here. No F8 isomorphism search was attempted.",
    "The 2-point invariant does not refine the tangent profile (same 30-value partition); this is a "
    "verified non-separation result, not a proof that the 5 collision groups are F8-isomorphic.",
]


# ---------------------------------------------------------------------------
# Assemble output
# ---------------------------------------------------------------------------
n_failed = sum(1 for c in CHECKS if not c["ok"])
n_sup_failed = sum(1 for c in SUPPLEMENTARY_CHECKS if not c["ok"])
summary = {
    "all_checks_passed": n_failed == 0,
    "n_checks": len(CHECKS),
    "n_failed": n_failed,
    "failed_checks": [c["name"] for c in CHECKS if not c["ok"]],
    "all_supplementary_checks_passed": n_sup_failed == 0,
    "n_supplementary_checks": len(SUPPLEMENTARY_CHECKS),
    "n_supplementary_failed": n_sup_failed,
    "supplementary_failed_checks": [c["name"] for c in SUPPLEMENTARY_CHECKS if not c["ok"]],
    "verdict": ("All independently recomputed checks agree with the round-5 F8 claims; "
                "no discrepancy found." if n_failed == 0 and n_sup_failed == 0 else
                "DISCREPANCIES FOUND: see failed_checks / supplementary_failed_checks."),
}

out = {
    "title": "Independent verification of the F2 -> F8 base change (round 5, K2954): "
             "12 F8-Frobenius classes, 30 F8 tangent profiles, F8 geometry, F4 comparison",
    "script": "verify_f8_geometry.py",
    "generated_from": {
        "f2_isomorphism_classes.json": "36 F2-isomorphism orbits (rep, class, aut_order)",
        "field_spectrum.json": "per_class t_prefix[2] and cycle_type_27 (formula checks)",
        "class_power_map.json": "power['3'] (F8 Frobenius = g^3)",
        "f8_base_change_geometry.json": "reported round-5 rows and summary",
        "f4_isomorphism_classes.json": "9 F4-merged groups for the F4 comparison",
    },
    "environment": {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "seconds_geometry": round(t_geom, 2),
        "seconds_total": round(time.time() - T0, 2),
        "note": "own GF(8) arithmetic and RREF line construction; census/fields not imported",
    },
    "summary": summary,
    "conclusion": (
        "AGREEMENT: all 36 recomputed rows (points, lines, tangent profile, Eckardt count, "
        "two-point profile) equal output/f8_base_change_geometry.json; the 12-class "
        "F8-Frobenius partition from power[3], the 30-value tangent partition with its 5 "
        "collision groups, the non-refining 2-point invariant, the two histograms and the "
        "F4 separation comparison are all reproduced.  No discrepancy found.  Caveat: "
        "'F4-iso vs F8-iso' is only shown to be disjoint outside F2-isomorphism; "
        "'incomparable' is not established because F8-isomorphism of collision groups is open."
    ),
    "concerns": CONCERNS,
    "f8_field": f8_field,
    "pg38": pg38,
    "recomputed_rows": recomputed_rows,
    "comparison_with_reported": {
        "source": "output/f8_base_change_geometry.json",
        "fields_compared": FIELDS,
        "n_rows_compared": len(recomputed_rows),
        "n_mismatches": len(mismatches),
        "mismatches": mismatches,
        "all_points_match": all(r["n_points_f8"] == REPORTED_ROWS[r["rep"]]["n_points_f8"]
                                for r in recomputed_rows),
        "all_lines_match": all(r["n_lines_f8"] == REPORTED_ROWS[r["rep"]]["n_lines_f8"]
                               for r in recomputed_rows),
        "all_tangent_profiles_match": all(r["tangent_profile_f8"] == REPORTED_ROWS[r["rep"]]["tangent_profile_f8"]
                                          for r in recomputed_rows),
        "all_eckardt_match": all(r["n_eckardt_f8"] == REPORTED_ROWS[r["rep"]]["n_eckardt_f8"]
                                 for r in recomputed_rows),
        "all_two_point_profiles_match": all(r["two_point_profile_f8"] == REPORTED_ROWS[r["rep"]]["two_point_profile_f8"]
                                            for r in recomputed_rows),
    },
    "frobenius_partition": {
        "source": "class_power_map.json power['3'] applied to the 36 F2-isomorphism classes",
        "present_f2_classes": present_classes,
        "class_f2_to_class_f8": {c: CUBE[c] for c in present_classes},
        "class_to_reps": my_group_reps,
        "sizes": my_group_sizes,
        "n_classes": len(my_group_reps),
        "size_histogram": dict(sorted(Counter(my_group_sizes.values()).items())),
        "copy_of_reported_class_to_reps": rep_fc["class_to_reps"],
        "matches_reported": my_group_reps == rep_fc["class_to_reps"],
        "cube_cycle_and_trace_checks": cube_checks,
    },
    "formula_checks": {
        "point_formula": "65 + 8 * t_prefix[2]  (=(8^2+8*t3+1) with t3 = trace(g^3 on NS))",
        "line_formula": "#1-cycles + 3*#3-cycles of cycle_type_27 (fixed lines of g^3)",
        "all_points_ok": points_formula_ok,
        "all_lines_ok": lines_formula_ok,
        "rows": formula_rows,
    },
    "tangent_profile_analysis": {
        "n_distinct": len(tpg),
        "collision_groups": my_coll,
        "sizes_histogram": my_size_hist,
        "matches_reported": my_coll_key == rep_coll_key,
        "matches_lead_list": my_coll_key == claim_coll_key,
    },
    "two_point_invariant": {
        "definition": "multiset over ordered pairs (P,Q), P != Q, of "
                      "|X(F8) cap T_P X cap T_Q X| via local bit masks",
        "n_distinct": len(twg),
        "collision_groups": my_tw_groups,
        "same_partition_as_tangent": same_partition,
        "refines_tangent_profile": len(twg) > len(tpg),
        "matches_reported_flags": (
            reported["f8_two_point_profile"]["n_distinct"] == len(twg)
            and reported["f8_two_point_profile"]["refines_tangent_profile"] == (len(twg) > len(tpg))
            and reported["f8_two_point_profile"]["same_partition_as_tangent_profile"] == same_partition),
    },
    "histograms": {
        "f8_eckardt_histogram": {str(k): v for k, v in sorted(eck_hist.items())},
        "f8_lines_histogram": {str(k): v for k, v in sorted(line_hist.items())},
        "orbits_with_27_f8_lines": orbs27,
        "orbits_with_27_f8_lines_eckardt": sorted(r["n_eckardt_f8"] for r in recomputed_rows
                                                   if r["n_lines_f8"] == 27),
        "orbits_with_15_f8_lines": sorted(r["rep"] for r in recomputed_rows
                                          if r["n_lines_f8"] == 15),
    },
    "f4_comparison": {
        "n_f4_classes": len(f4classes),
        "n_f4_merged_groups": len(merged_groups),
        "merged_groups": merged_groups,
        "f4_merge_pairs_count": len(f4_pairs),
        "f8_tangent_collision_pairs_count": len(f8_tan_pairs),
        "f8_two_point_collision_pairs_count": len(f8_two_pairs),
        "f4_pairs_and_f8_tangent_collision_pairs_disjoint": f4_pairs.isdisjoint(f8_tan_pairs),
        "f4_pairs_and_f8_two_point_collision_pairs_disjoint": f4_pairs.isdisjoint(f8_two_pairs),
        "intersection_f4_vs_f8_tangent_pairs": sorted(f4_pairs & f8_tan_pairs),
        "per_merged_group": per_group,
        "all_f4_merged_groups_pairwise_distinct_f8_profiles": all_split,
        "every_f8_collision_pair_is_f4_distinct": all(cls_of[a] != cls_of[b]
                                                      for a, b in f8_tan_pairs),
        "example_66912_vs_66913": {
            "f4_isomorphic": cls_of[66912] == cls_of[66913],
            "f4_class_members": sorted(f4classes[cls_of[66912]]["members"]),
            "f2_classes": [rep_class[66912], rep_class[66913]],
            "f8_frobenius_classes": [byrep[66912]["class_f8"], byrep[66913]["class_f8"]],
            "n_points_f8": [byrep[66912]["n_points_f8"], byrep[66913]["n_points_f8"]],
            "n_lines_f8": [byrep[66912]["n_lines_f8"], byrep[66913]["n_lines_f8"]],
            "n_eckardt_f8": [byrep[66912]["n_eckardt_f8"], byrep[66913]["n_eckardt_f8"]],
            "tangent_profiles": [byrep[66912]["tangent_profile_f8"],
                                 byrep[66913]["tangent_profile_f8"]],
        },
        "f4_unmerged_profile_collision_pair": {
            "pair": [73248, 73250],
            "n_points_f8": [byrep[73248]["n_points_f8"], byrep[73250]["n_points_f8"]],
            "n_lines_f8": [byrep[73248]["n_lines_f8"], byrep[73250]["n_lines_f8"]],
            "f8_profiles_differ": prof[73248] != prof[73250],
        },
    },
    "named_examples": {
        "66912": {"class_f2": rep_class[66912], "class_f8": byrep[66912]["class_f8"],
                  "n_points_f8": byrep[66912]["n_points_f8"],
                  "n_lines_f8": byrep[66912]["n_lines_f8"],
                  "n_eckardt_f8": byrep[66912]["n_eckardt_f8"],
                  "tangent_profile_f8": byrep[66912]["tangent_profile_f8"]},
        "66880": {"class_f2": rep_class[66880], "class_f8": byrep[66880]["class_f8"],
                  "n_points_f8": byrep[66880]["n_points_f8"],
                  "n_lines_f8": byrep[66880]["n_lines_f8"],
                  "n_eckardt_f8": byrep[66880]["n_eckardt_f8"],
                  "tangent_profile_f8": byrep[66880]["tangent_profile_f8"]},
        "66913": {"class_f2": rep_class[66913], "class_f8": byrep[66913]["class_f8"],
                  "n_points_f8": byrep[66913]["n_points_f8"],
                  "tangent_profile_f8": byrep[66913]["tangent_profile_f8"]},
    },
    "alternate_field_model": {
        "definition": "F8' = F2[b]/(b^3+b^2+1); same construction, different "
                      "irreducible polynomial (field-isomorphic model)",
        "alpha_order_7": _alt_alpha7,
        "x8_identity": _alt_x8,
        "n_lines": len(ALT_LINES),
        "isomorphism_to_primary_field": _phi_mul and _phi_add and _phi_bij,
        "field_isomorphism_map_phi_F8prime_to_F8": _phi,
        "line_set_is_phi_image_of_primary": alt_lines_isomorphic,
        "all_36_rows_match_primary_model": not alt_mismatches,
        "mismatches": alt_mismatches,
        "fields_checked": _alt_fields,
    },
    "reported_claims_cross_check": claim_map,
    "checks": CHECKS,
    "supplementary_checks": SUPPLEMENTARY_CHECKS,
    "total_seconds": round(time.time() - T0, 2),
}

with open(os.path.join(OUT, "verify_f8_geometry.json"), "w",
          encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("checks:", len(CHECKS), "failed:", n_failed,
      "| supplementary:", len(SUPPLEMENTARY_CHECKS), "failed:", n_sup_failed)
for c in CHECKS + SUPPLEMENTARY_CHECKS:
    if not c["ok"]:
        print("FAILED:", c["name"], "-", c["detail"])
print("F8 Frobenius classes:", len(my_groups), my_group_sizes)
print("tangent distinct:", len(tpg), "collision groups:", my_coll)
print("two-point distinct:", len(twg), "same partition:", same_partition)
print("Eckardt hist:", dict(sorted(eck_hist.items())))
print("line hist:", dict(sorted(line_hist.items())))
print("F4 pairs:", len(f4_pairs), "F8 pairs:", len(f8_tan_pairs),
      "disjoint:", f4_pairs.isdisjoint(f8_tan_pairs))
print("alternate field F8'=F2[b]/(b^3+b^2+1): phi maps lines:",
      alt_lines_isomorphic, "rows match:", not alt_mismatches)
print("total seconds:", round(time.time() - T0, 2))
if n_failed or n_sup_failed:
    sys.exit(1)
