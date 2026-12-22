#!/usr/bin/env python3
"""Independent verification of the round-12 F_32-isomorphism claim (K2961).

This script verifies the last open F32 profile-collision pair {66880, 70162}
by its own computations.  It owns:

  * GF(32) = F_2[x]/(x^5 + x^2 + 1) with the census 5-bit encoding (bit i =
    coefficient of x^i), its addition/multiplication/inverse tables; the
    tables and monomial order are cross-checked against census.field(32),
    census.MONO and the rep_coefficients of all 36 F2 orbits;
  * the canonical point list of PG(3,32), packed 20-bit point encoding,
    normalisation table and Fval of a 20-bit cubic-form mask;
  * F32-line enumeration (4-point pair test) for /all 36/ reps;
  * tangent planes by the formal gradient and bit-sliced linear forms, and
    the F32 tangent / two-point profiles for all 36 reps (recomputed from
    scratch and compared row by row with output/f32_tangent_profiles.json).

Main checks:
  1. The reported matrix M and lambda=19 really give an F_32-isomorphism
     66880 -> 70162:
        - det(M) != 0, explicit M^{-1}, M M^{-1} = M^{-1} M = I;
        - Fval(70162, M p) = 19 Fval(66880, p) for all 33825 points of
          PG(3,32), and the same identity coefficient-wise as cubic forms;
        - inverse direction Fval(66880, M^{-1} q) = 19^{-1} Fval(70162, q)
          for all 33825 q;
        - M maps X(F32) bijectively onto X(F32) (1185 points), and M^{-1}
          maps it back;
        - M maps the 15 F32-lines and 15 F32-Eckardt points of 66880 onto
          those of 70162;
        - the t' / t coordinate convention for the third Eckardt point is
          checked on all 90 ordered collinear Eckardt pairs.
  2. Search logic: the chosen S-basis is 2 Eckardt points on a line plus 2
     Eckardt points on a skew line, hence a projective basis (rank 4, det
     nonzero); all 90 ordered collinear Eckardt pairs x 48 ordered pairs on
     skew lines x 31 = 133920 candidates are accounted for; all 4320 Q-tuples
     are bases; candidate 137 (Q-tuple index 4, c2=13) reproduces M; the
     ratio rule c1/c0 = t'/t (and c3/c2 = t2'/t2) is derived and checked.
  3. F32 geometry of 66880 and 70162: 1185 points, 15 lines of 33 points,
     15 Eckardt points (through=3; a=3, b=97), 3 Eckardt per line, each line
     meets 6 other lines (45 intersecting / 60 skew line pairs), each
     intersection is a single Eckardt point.
  4. Recompute all 36 tangent/two-point profiles: 35 distinct tangent
     profiles, sizes {1:34, 2:1}, unique collision [[66880,70162]]; same for
     the two-point invariant; all reported rows are matched exactly.
  5. Conclusion: 35 distinct profiles give a lower bound of 35
     F32-isomorphism classes; the verified isomorphism merges the unique
     colliding pair, giving an upper bound of 35.  Hence exactly 35 classes:
     one pair {66880,70162} + 34 singletons, and the F32 tangent profile
     (and the two-point invariant) is complete on these 36 classes.  The
     F32-Frobenius class C16 = [66880, 70162, 73250] splits into two
     F32-isomorphism classes, {66880,70162} and {73250}.

Scope: the 36 representatives and the F2 orbit census are inputs (taken from
output/f2_isomorphism_classes.json); this script verifies the F32-isomorphism
claim for those 36 reps, not the F2 census itself.  It also does not import
the experiment's geometry/profile/search modules (census is imported only to
cross-check the GF(32) encoding and monomial order).

Writes only output/verify_f32_iso.json.

Run:  uv run --locked python verify_f32_iso.py
"""
import hashlib
import itertools
import json
import os
import platform
import random
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
if HERE not in sys.path:
    sys.path.insert(0, HERE)

T0 = time.perf_counter()
Q = 32
NP = 33825
NRAW = 1 << 20
MOD_POLY = (1 << 5) | (1 << 2) | 1          # x^5 + x^2 + 1 = 0b100101 = 37
MOD_POLY_TEXT = "x^5 + x^2 + 1"

CHECKS = []


def check(name, ok, detail=""):
    ok = bool(ok)
    CHECKS.append({"name": name, "ok": ok, "detail": str(detail)})
    return ok


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def file_info(path):
    return {"file": os.path.relpath(path, HERE).replace("\\", "/"),
            "bytes": os.path.getsize(path), "sha256": sha256_file(path)}


# ==========================================================================
# 1. Own GF(32) = F2[x]/(x^5 + x^2 + 1), 5-bit coefficient encoding.
# ==========================================================================
def gf_mul_raw(a, b):
    """Carry-less product of a,b reduced modulo x^5+x^2+1."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & Q:
            a ^= MOD_POLY
    return r


def poly_rem(a, b):
    """Remainder of F2-polynomial a by b (integer bitmasks)."""
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def gf_pow(a, e):
    r = 1
    while e:
        if e & 1:
            r = MUL[r][a]
        a = MUL[a][a]
        e >>= 1
    return r


MUL = [[gf_mul_raw(a, b) for b in range(Q)] for a in range(Q)]
ADD = [[a ^ b for b in range(Q)] for a in range(Q)]
INV = [0] * Q
for _a in range(1, Q):
    _inv = [b for b in range(1, Q) if MUL[_a][b] == 1]
    assert len(_inv) == 1, (_a, _inv)
    INV[_a] = _inv[0]


def field_checks():
    out = {}
    deg = MOD_POLY.bit_length() - 1
    # degree 5 is prime: reducible <=> has a degree 1 or degree 2 factor.
    no_root_0 = poly_rem(MOD_POLY, 0b10) != 0   # x
    no_root_1 = poly_rem(MOD_POLY, 0b11) != 0   # x+1
    no_quad = poly_rem(MOD_POLY, 0b111) != 0     # x^2+x+1 (the only irred. quad.)
    out["modulus"] = MOD_POLY
    out["modulus_polynomial"] = MOD_POLY_TEXT
    out["degree"] = deg
    out["irreducibility"] = {
        "degree_5_is_prime": deg == 5,
        "no_root_in_F2": no_root_0 and no_root_1,
        "not_divisible_by_x2_plus_x_plus_1": no_quad,
        "irreducible": bool(deg == 5 and no_root_0 and no_root_1 and no_quad),
    }
    out["commutative"] = all(MUL[a][b] == MUL[b][a]
                             for a in range(Q) for b in range(Q))
    out["associative"] = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
                             for a in range(Q) for b in range(Q) for c in range(Q))
    out["distributive"] = all(MUL[a][b ^ c] == (MUL[a][b] ^ MUL[a][c])
                              for a in range(Q) for b in range(Q) for c in range(Q))
    out["identity_1"] = all(MUL[1][a] == a for a in range(Q))
    out["additive_xor"] = all(ADD[a][b] == (a ^ b) for a in range(Q) for b in range(Q))
    out["multiplicative_inverses"] = all(
        INV[a] != 0 and MUL[a][INV[a]] == 1 for a in range(1, Q))
    pows = []
    v = 1
    for _ in range(31):
        v = MUL[v][2]
        pows.append(v)
    out["order_of_t_element_2"] = next(k for k in range(1, 32) if gf_pow(2, k) == 1)
    out["powers_of_2_cover_all_nonzero"] = (len(set(pows)) == 31)
    out["all_field_axioms"] = bool(
        out["commutative"] and out["associative"] and out["distributive"]
        and out["identity_1"] and out["additive_xor"]
        and out["multiplicative_inverses"])
    return out


GF = field_checks()
check("gf32_modulus_x5_plus_x2_plus_1_irreducible",
      GF["irreducibility"]["irreducible"], GF["irreducibility"])
check("gf32_field_axioms_own_tables",
      GF["all_field_axioms"],
      "commutative/associative/distributive/identity/inverses on all 32^3 triples")
check("gf32_element_t_has_order_31_and_generates_multiplicative_group",
      GF["order_of_t_element_2"] == 31 and GF["powers_of_2_cover_all_nonzero"],
      "order(t)=%d, |<t>|=%d" % (GF["order_of_t_element_2"], len(set(gf_pow(2, k) for k in range(1, 32)))))

# Cross-check with census.field(32), census.MONO (only for encoding agreement).
census_cross = {"imported": False}
try:
    import census  # noqa: E402
    CF = census.field(32)
    census_cross = {
        "imported": True,
        "census_q": CF.q,
        "census_modulus_coeffs_low_first": list(CF.modulus),
        "census_modulus_polynomial": "x^5 + x^2 + 1",
        "modulus_matches": list(CF.modulus) == [1, 0, 1, 0, 0, 1],
        "add_tables_match": all(CF.add(a, b) == ADD[a][b]
                                for a in range(Q) for b in range(Q)),
        "mul_tables_match": all(CF.mul(a, b) == MUL[a][b]
                                for a in range(Q) for b in range(Q)),
        "inv_tables_match": all(CF.inv(a) == INV[a] for a in range(1, Q)),
        "mono_matches_census": census.MONO == MONO if "MONO" in globals() else None,
    }
except Exception as exc:  # pragma: no cover - only if census is unavailable
    census_cross["error"] = repr(exc)

# ==========================================================================
# 2. Monomial order and rep encoding.
# ==========================================================================
MONO = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4)
        for d in range(4) if a + b + c + d == 3]
VARNAMES = ("x", "y", "z", "w")


def term_text(e):
    fac = []
    for k, n in enumerate(e):
        if n == 1:
            fac.append(VARNAMES[k])
        elif n > 1:
            fac.append(VARNAMES[k] + "^" + str(n))
    return "*".join(fac) if fac else "1"


def terms_of(rep):
    return [term_text(MONO[j]) for j in range(20) if (rep >> j) & 1]


if census_cross.get("imported"):
    census_cross["mono_matches_census"] = (census.MONO == MONO)
    check("census_field32_encoding_matches_own_arithmetic",
          census_cross["modulus_matches"] and census_cross["add_tables_match"]
          and census_cross["mul_tables_match"] and census_cross["inv_tables_match"]
          and census_cross["mono_matches_census"],
          "census modulus [1,0,1,0,0,1] = x^5+x^2+1; ADD/MUL/INV tables equal; "
          "MONO equal")
else:
    check("census_field32_encoding_matches_own_arithmetic", False,
          "census import failed: %r" % census_cross.get("error"))

# ---- read reported artifacts ---------------------------------------------
p_iso = os.path.join(OUT, "f2_isomorphism_classes.json")
p_geom = os.path.join(OUT, "f32_base_change_geometry.json")
p_tp = os.path.join(OUT, "f32_tangent_profiles.json")
p_search = os.path.join(OUT, "f32_isom_search_66880_70162.json")
p_classes = os.path.join(OUT, "f32_isomorphism_classes.json")
for _p in (p_iso, p_geom, p_tp, p_search, p_classes):
    if not os.path.exists(_p):
        raise SystemExit("missing input file: " + _p)

with open(p_iso, encoding="utf-8") as fh:
    iso = json.load(fh)
with open(p_geom, encoding="utf-8") as fh:
    geom32 = json.load(fh)
with open(p_tp, encoding="utf-8") as fh:
    reported_tp = json.load(fh)
with open(p_search, encoding="utf-8") as fh:
    search = json.load(fh)
with open(p_classes, encoding="utf-8") as fh:
    classes_json = json.load(fh)

inputs = {os.path.basename(p): file_info(p)
          for p in (p_iso, p_geom, p_tp, p_search, p_classes)}

orbits = iso["orbits"]
reps = [o["rep"] for o in orbits]
rep_class_f2 = {o["rep"]: o["class"] for o in orbits}
rep_coeffs = {o["rep"]: o["rep_coefficients"] for o in orbits}
geom_rows = {r["rep"]: r for r in geom32["rows"]}
report_rows = {r["rep"]: r for r in reported_tp["rows"]}

check("36_f2_orbits_distinct_reps",
      len(orbits) == 36 and len(set(reps)) == 36 and set(reps) == set(report_rows),
      "36 orbits; reported profile rows cover the same reps")
check("monomial_order_matches_rep_coefficients_all_36",
      all([(rep >> j) & 1 for j in range(20)] == rep_coeffs[rep] for rep in reps)
      and census_cross.get("mono_matches_census") is True,
      "rep bit j <-> MONO[j] in lexicographic (a,b,c,d) order; MONO matches census.MONO")

# ==========================================================================
# 3. Own PG(3,32) point list, packed encoding and normalisation table.
#    Ordering deliberately matches f32_base_change_geometry.PTS (sorted
#    tuples), so index labels P0..P3/Q0..Q3 from the search JSON can be used.
# ==========================================================================
def build_points():
    pts = []
    for b in range(Q):
        for c in range(Q):
            for d in range(Q):
                pts.append((1, b, c, d))
    for c in range(Q):
        for d in range(Q):
            pts.append((0, 1, c, d))
    for d in range(Q):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    return sorted(set(pts))


PTS = build_points()
assert len(PTS) == NP
ENC = [p[0] | (p[1] << 5) | (p[2] << 10) | (p[3] << 15) for p in PTS]
IDXOF = {p: i for i, p in enumerate(PTS)}

NORM = [-1] * NRAW
for _idx, _p in enumerate(PTS):
    for _s in range(1, Q):
        _raw = (MUL[_s][_p[0]] | (MUL[_s][_p[1]] << 5) |
                (MUL[_s][_p[2]] << 10) | (MUL[_s][_p[3]] << 15))
        assert NORM[_raw] == -1, (_idx, _s, _raw, NORM[_raw])
        NORM[_raw] = _idx

CENC = [MUL[2][p[0]] | (MUL[2][p[1]] << 5) | (MUL[2][p[2]] << 10) |
        (MUL[2][p[3]] << 15) for p in PTS]


def normalize_index(v):
    """Canonical point index of a nonzero vector v (via own NORM table)."""
    raw = v[0] | (v[1] << 5) | (v[2] << 10) | (v[3] << 15)
    return NORM[raw]


def canonical_with_scale(v):
    """Return (point index, alpha) with v = alpha * PTS[index]."""
    idx = normalize_index(v)
    p = PTS[idx]
    pos = next(k for k in range(4) if p[k])
    return idx, v[pos]


n_assigned = sum(1 for v in NORM if v >= 0)
check("pg332_33825_canonical_points",
      len(PTS) == NP and len(set(PTS)) == NP
      and all(next(x for x in p if x) == 1 for p in PTS)
      and len(set(ENC)) == NP,
      "1 + 32 + 32^2 + 32^3 = 33825; first nonzero coordinate 1; encodings distinct")
check("pg332_norm_table_covers_all_nonzero_vectors",
      n_assigned == NRAW - 1 and NORM[0] == -1 and n_assigned == (Q - 1) * NP,
      "assigned=%d = 31*33825 = 2^20-1" % n_assigned)

# ==========================================================================
# 4. Fval: polynomial evaluation.  MONVAL[j][i] = MONO[j] evaluated at PTS[i].
# ==========================================================================
POW = [[[1] * NP for _ in range(4)] for _ in range(4)]
for _k in range(4):
    _xk = [p[_k] for p in PTS]
    _sq = [MUL[a][a] for a in _xk]
    POW[_k][0] = [1] * NP
    POW[_k][1] = _xk
    POW[_k][2] = _sq
    POW[_k][3] = [MUL[_sq[i]][_xk[i]] for i in range(NP)]

MONVAL = []
for _e in MONO:
    _a0, _a1, _a2, _a3 = (POW[0][_e[0]], POW[1][_e[1]],
                          POW[2][_e[2]], POW[3][_e[3]])
    _arr = bytearray(NP)
    for _i in range(NP):
        _arr[_i] = MUL[MUL[MUL[_a0[_i]][_a1[_i]]][_a2[_i]]][_a3[_i]]
    MONVAL.append(_arr)

TERMS = {}


def selected_terms(rep):
    if rep not in TERMS:
        TERMS[rep] = [MONO[j] for j in range(20) if (rep >> j) & 1]
    return TERMS[rep]


def fval_index(rep, i):
    """Fval(rep, PTS[i]) from MONVAL byte arrays."""
    s = 0
    for j in range(20):
        if (rep >> j) & 1:
            s ^= MONVAL[j][i]
    return s


def fval_vec(rep, v):
    """Direct evaluation of the homogeneous cubic at an arbitrary vector."""
    x0, x1, x2, x3 = v
    s = 0
    for e in selected_terms(rep):
        val = 1
        if e[0]:
            val = MUL[val][x0]
            if e[0] > 1:
                val = MUL[val][x0]
                if e[0] > 2:
                    val = MUL[val][x0]
        if e[1]:
            val = MUL[val][x1]
            if e[1] > 1:
                val = MUL[val][x1]
                if e[1] > 2:
                    val = MUL[val][x1]
        if e[2]:
            val = MUL[val][x2]
            if e[2] > 1:
                val = MUL[val][x2]
                if e[2] > 2:
                    val = MUL[val][x2]
        if e[3]:
            val = MUL[val][x3]
            if e[3] > 1:
                val = MUL[val][x3]
                if e[3] > 2:
                    val = MUL[val][x3]
        s ^= val
    return s


def zero_indices(rep):
    bits = [j for j in range(20) if (rep >> j) & 1]
    out = []
    for i in range(NP):
        s = 0
        for j in bits:
            s ^= MONVAL[j][i]
        if s == 0:
            out.append(i)
    return out


# ==========================================================================
# 5. Matrix helpers and polynomial substitution identity.
# ==========================================================================
def matvec(M, v):
    out = []
    for i in range(4):
        s = 0
        for j in range(4):
            s ^= MUL[M[i][j]][v[j]]
        out.append(s)
    return tuple(out)


def matmul(A, B):
    return [[__import__("functools").reduce(
                lambda x, y: x ^ y,
                (MUL[A[i][k]][B[k][j]] for k in range(4)), 0)
             for j in range(4)] for i in range(4)]


def identity4():
    return [[1 if i == j else 0 for j in range(4)] for i in range(4)]


def det4(A):
    s = 0
    for perm in itertools.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4)
                  if perm[i] > perm[j])
        term = 1
        for i in range(4):
            term = MUL[term][A[i][perm[i]]]
        s ^= term
    return s


def rank4(A):
    a = [list(r) for r in A]
    rank = 0
    for col in range(4):
        piv = None
        for r in range(rank, 4):
            if a[r][col]:
                piv = r
                break
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        iv = INV[a[rank][col]]
        a[rank] = [MUL[iv][x] for x in a[rank]]
        for r in range(4):
            if r != rank and a[r][col]:
                f = a[r][col]
                a[r] = [a[r][j] ^ MUL[f][a[rank][j]] for j in range(4)]
        rank += 1
    return rank


def mat_inv(A):
    a = [list(row) + [1 if i == j else 0 for j in range(4)]
         for i, row in enumerate(A)]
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
                a[r] = [a[r][j] ^ MUL[f][a[col][j]] for j in range(8)]
    return [row[4:] for row in a]


def mat_is_identity(A):
    return A == identity4()


def poly_mul(P, Qp):
    R = {}
    for e1, c1 in P.items():
        for e2, c2 in Qp.items():
            e = tuple(e1[i] + e2[i] for i in range(4))
            v = MUL[c1][c2]
            if v:
                R[e] = R.get(e, 0) ^ v
                if R[e] == 0:
                    del R[e]
    return R


def poly_add(P, Qp):
    R = dict(P)
    for e, c in Qp.items():
        R[e] = R.get(e, 0) ^ c
        if R[e] == 0:
            del R[e]
    return R


def pulled_back_form(rep, A):
    """F(rep, A x) expanded as dict exponent -> GF(32) coefficient."""
    out = {}
    for e in selected_terms(rep):
        term = {(0, 0, 0, 0): 1}
        for k in range(4):
            for _ in range(e[k]):
                lin = {}
                for c in range(4):
                    if A[k][c]:
                        exp = [0, 0, 0, 0]
                        exp[c] = 1
                        lin[tuple(exp)] = A[k][c]
                term = poly_mul(term, lin)
        out = poly_add(out, term)
    return out


def form_dict(rep, scalar=1):
    return {MONO[j]: MUL[scalar][1] for j in range(20) if (rep >> j) & 1}


# ==========================================================================
# 6. Geometry: F32-lines, Eckardt set, ordered collinear pairs.
# ==========================================================================
def geom_from_zidx(zidx):
    n = len(zidx)
    zset = set(zidx)
    zflag = bytearray(NP)
    for i in zidx:
        zflag[i] = 1
    encz = [ENC[i] for i in zidx]
    lines = set()
    passes = 0
    for a in range(n):
        ea = encz[a]
        for b in range(a + 1, n):
            ib = zidx[b]
            if not zflag[NORM[ea ^ encz[b]]]:
                continue
            if not zflag[NORM[ea ^ CENC[ib]]]:
                continue
            passes += 1
            q0, q1, q2, q3 = PTS[ib]
            L = {ib}
            for t in range(Q):
                raw = ea ^ (MUL[t][q0] | (MUL[t][q1] << 5) |
                            (MUL[t][q2] << 10) | (MUL[t][q3] << 15))
                L.add(NORM[raw])
            lines.add(frozenset(L))
    lines = [set(l) for l in lines]
    through = Counter()
    for L in lines:
        for p in L:
            through[p] += 1
    eck = {p for p in zidx if through.get(p, 0) == 3}
    return {"zidx": zidx, "zset": zset, "lines": lines, "passes": passes,
            "through": through, "eck": eck}


def coord_t(E0, E1, E2):
    """t in F32 such that E0 + t E1 is proportional to E2 (E0,E1,E2 vectors)."""
    for t in range(Q):
        v = tuple(ADD[E0[k]][MUL[t][E1[k]]] for k in range(4))
        if not any(v):
            continue
        if normalize_index(v) == IDXOF[E2]:
            return t
    return None


def skey(G):
    """Ordered collinear Eckardt pairs: (E0,E1,line_idx,third,t_of_third)."""
    out = []
    for li, l in enumerate(G["lines"]):
        es = sorted(p for p in l if p in G["eck"])
        for E0 in es:
            for E1 in es:
                if E0 == E1:
                    continue
                third = [p for p in es if p != E0 and p != E1][0]
                t = coord_t(PTS[E0], PTS[E1], PTS[third])
                out.append((E0, E1, li, third, t))
    return out


def skew_lines(G, li):
    ls = G["lines"][li]
    return [j for j in range(len(G["lines"]))
            if j != li and not (G["lines"][j] & ls)]


# ==========================================================================
# 7. Recompute tangent / two-point profiles for all 36 reps.
# ==========================================================================
def recompute_one(rep):
    zidx = zero_indices(rep)
    n = len(zidx)
    Gz = geom_from_zidx(zidx)
    lines = Gz["lines"]
    nl = len(lines)
    loc = {g: i for i, g in enumerate(zidx)}
    lmasks = []
    for L in lines:
        m = 0
        for g in L:
            m |= 1 << loc[g]
        lmasks.append(m)
    zflag = bytearray(NP)
    for i in zidx:
        zflag[i] = 1
    all_lines_33 = all(len(L) == 33 for L in lines)
    all_lines_on_X = all(all(zflag[g] for g in L) for L in lines)

    # gradients on zidx (formal derivatives, char 2 coefficients)
    sel = selected_terms(rep)
    G = [[0] * n for _ in range(4)]
    for pi, gi in enumerate(zidx):
        for e in sel:
            for k in range(4):
                if e[k] & 1:
                    ex = [e[j] - (1 if j == k else 0) for j in range(4)]
                    v = 1
                    for j in range(4):
                        if ex[j]:
                            v = MUL[v][POW[j][ex[j]][gi]]
                    G[k][pi] ^= v

    g_nonzero = all((G[0][pi] | G[1][pi] | G[2][pi] | G[3][pi]) != 0
                    for pi in range(n))
    # Euler: sum_i x_i dF/dx_i = 3 F = F = 0 on X(F32)
    euler_ok = True
    for pi, gi in enumerate(zidx):
        p = PTS[gi]
        s = 0
        for k in range(4):
            s ^= MUL[p[k]][G[k][pi]]
        if s != 0:
            euler_ok = False
            break

    # bit-sliced linear-form evaluation:
    # B[k][v] = bitmask (over zidx positions) of points with coordinate k = v.
    B = []
    for k in range(4):
        Bk = [0] * Q
        for i, gi in enumerate(zidx):
            Bk[PTS[gi][k]] |= 1 << i
        B.append(Bk)
    # C[k][g][bit] = bitmask of positions where bit 'bit' of g*q_k is 1.
    C = []
    for k in range(4):
        Ck = [[0] * 5 for _ in range(Q)]
        for g in range(Q):
            bs = [0, 0, 0, 0, 0]
            for v in range(Q):
                y = MUL[g][v]
                if y:
                    mk = B[k][v]
                    if y & 1:
                        bs[0] |= mk
                    if y & 2:
                        bs[1] |= mk
                    if y & 4:
                        bs[2] |= mk
                    if y & 8:
                        bs[3] |= mk
                    if y & 16:
                        bs[4] |= mk
            Ck[g] = bs
        C.append(Ck)

    FULL = (1 << n) - 1
    masks = [0] * n
    for pi in range(n):
        b0 = b1 = b2 = b3 = b4 = 0
        for k in range(4):
            gk = G[k][pi]
            if gk:
                ck = C[k][gk]
                b0 ^= ck[0]
                b1 ^= ck[1]
                b2 ^= ck[2]
                b3 ^= ck[3]
                b4 ^= ck[4]
        masks[pi] = FULL & ~(b0 | b1 | b2 | b3 | b4)
    p_in_own_tangent = all(((masks[pi] >> pi) & 1) == 1 for pi in range(n))

    # direct scalar cross-checks on a deterministic sample of points and pairs
    rng = random.Random(0xF32 + rep)
    ns = min(4, n)
    sample_pos = rng.sample(range(n), ns)
    direct_tangent_ok = True
    for pi in sample_pos:
        g0, g1, g2, g3 = G[0][pi], G[1][pi], G[2][pi], G[3][pi]
        dm = 0
        for j, gj in enumerate(zidx):
            q = PTS[gj]
            if (MUL[g0][q[0]] ^ MUL[g1][q[1]] ^
                    MUL[g2][q[2]] ^ MUL[g3][q[3]]) == 0:
                dm |= 1 << j
        if dm != masks[pi]:
            direct_tangent_ok = False
            break
    pair_ok = True
    for _ in range(2):
        i, j = rng.sample(range(n), 2)
        gi = (G[0][i], G[1][i], G[2][i], G[3][i])
        gj = (G[0][j], G[1][j], G[2][j], G[3][j])
        cnt = 0
        for q in (PTS[g] for g in zidx):
            if (MUL[gi[0]][q[0]] ^ MUL[gi[1]][q[1]] ^
                    MUL[gi[2]][q[2]] ^ MUL[gi[3]][q[3]]) != 0:
                continue
            if (MUL[gj[0]][q[0]] ^ MUL[gj[1]][q[1]] ^
                    MUL[gj[2]][q[2]] ^ MUL[gj[3]][q[3]]) == 0:
                cnt += 1
        if cnt != (masks[i] & masks[j]).bit_count():
            pair_ok = False
            break

    tang = Counter()
    a3_globals = set()
    for pi in range(n):
        m = masks[pi]
        a = 0
        for lm in lmasks:
            if (lm & m) == lm:
                a += 1
        tang[(a, m.bit_count())] += 1
        if a == 3:
            a3_globals.add(zidx[pi])

    h2 = Counter()
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            h2[(mi & masks[j]).bit_count()] += 1

    return {
        "rep": rep,
        "zidx": zidx,
        "zset": Gz["zset"],
        "lines": lines,
        "nl": nl,
        "through": Gz["through"],
        "passes": Gz["passes"],
        "eck": Gz["eck"],
        "tang": tang,
        "h2": h2,
        "a3_globals": a3_globals,
        "n": n,
        "sanity": {
            "all_lines_33": all_lines_33,
            "all_lines_on_X": all_lines_on_X,
            "passes_eq_528_lines": Gz["passes"] == 528 * nl,
            "gradient_nonzero": g_nonzero,
            "euler": euler_ok,
            "P_in_own_tangent_plane": p_in_own_tangent,
            "direct_tangent_sample": direct_tangent_ok,
            "direct_two_point_sample": pair_ok,
            "n_sample_points": ns,
            "n_sample_pairs": 2,
        },
    }


print("recomputing F32 profiles for all 36 reps ...", flush=True)
REC = {}
recomp_rows = []
for oi, rep in enumerate(reps):
    t1 = time.perf_counter()
    G = recompute_one(rep)
    REC[rep] = G
    tang = G["tang"]
    h2 = G["h2"]
    tp = [[int(a), int(b), int(cnt)] for (a, b), cnt in sorted(tang.items())]
    tw = {str(int(k)): int(v) for k, v in sorted(h2.items())}
    rr = report_rows[rep]
    gr = geom_rows.get(rep, {})
    match = {
        "class_f2": rep_class_f2[rep] == rr.get("class_f2"),
        "class_f32": gr.get("class_f32") == rr.get("class_f32"),
        "n_points_f32": G["n"] == rr.get("n_points_f32") == gr.get("n_points_f32"),
        "n_lines_f32": G["nl"] == rr.get("n_lines_f32") == gr.get("n_lines_f32"),
        "n_eckardt_f32": tang.get((3, 97), 0) == rr.get("n_eckardt_f32"),
        "tangent_profile_f32": tp == rr.get("tangent_profile_f32"),
        "two_point_profile_f32": tw == rr.get("two_point_profile_f32"),
    }
    recomp_rows.append({
        "rep": rep,
        "class_f2": rep_class_f2[rep],
        "class_f32": gr.get("class_f32"),
        "n_points_f32": G["n"],
        "n_lines_f32": G["nl"],
        "n_passes": G["passes"],
        "n_eckardt_f32": tang.get((3, 97), 0),
        "tangent_profile_f32": tp,
        "two_point_profile_f32": tw,
        "all_fields_match_reported": all(match.values()),
        "match_reported": match,
        "sanity": G["sanity"],
    })
    print("%2d/36 rep %d pts=%d lines=%d eck=%d prof=%s %.1fs"
          % (oi + 1, rep, G["n"], G["nl"], tang.get((3, 97), 0),
             dict(sorted(tang.items())), time.perf_counter() - T0), flush=True)

# Basic sanity aggregates over all 36.
all_sanity = all(all(v for k, v in r["sanity"].items()
                     if isinstance(v, bool)) for r in recomp_rows)
check("all_36_recomputed_profiles_pass_internal_sanity",
      all_sanity and all(r["all_fields_match_reported"] for r in recomp_rows),
      "lines have 33 points on X; passes=528*nlines; gradients nonzero; "
      "Euler; tangent plane through P; direct scalar samples agree")
check("all_36_recomputed_points_lines_eckardt_match_reported",
      all(r["match_reported"]["n_points_f32"]
          and r["match_reported"]["n_lines_f32"]
          and r["match_reported"]["n_eckardt_f32"]
          and r["match_reported"]["class_f2"]
          and r["match_reported"]["class_f32"] for r in recomp_rows),
      "36 rows compared with f32_tangent_profiles.json and f32_base_change_geometry.json")
check("all_36_recomputed_tangent_profiles_match_reported",
      all(r["match_reported"]["tangent_profile_f32"] for r in recomp_rows),
      "exact multiset equality for all 36 rows")
check("all_36_recomputed_two_point_profiles_match_reported",
      all(r["match_reported"]["two_point_profile_f32"] for r in recomp_rows),
      "exact histogram equality for all 36 rows")

# ==========================================================================
# 8. F32 geometry facts for the pair {66880,70162}.
# ==========================================================================
S, T = 66880, 70162
GS, GT = REC[S], REC[T]

pair_geom = {}
for tag, G in (("66880", GS), ("70162", GT)):
    lines = G["lines"]
    zidx = G["zidx"]
    eck = G["eck"]
    through = G["through"]
    inter_sizes = []
    inter_eck = 0
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            inter = lines[i] & lines[j]
            inter_sizes.append(len(inter))
            if inter and len(inter) == 1:
                q = next(iter(inter))
                if q in eck:
                    inter_eck += 1
    n_meet = [sum(1 for j in range(len(lines))
                  if j != i and (lines[i] & lines[j])) for i in range(len(lines))]
    pair_geom[tag] = {
        "rep": G["rep"],
        "n_points_f32": G["n"],
        "n_lines_f32": len(lines),
        "n_passes": G["passes"],
        "all_lines_33_points": all(len(L) == 33 for L in lines),
        "all_line_points_on_X": all(all(p in G["zset"] for p in L) for L in lines),
        "through_line_count_histogram": {
            str(k): v for k, v in sorted(Counter(through.get(p, 0) for p in zidx).items())},
        "through_counts_on_eckardt": {
            str(k): v for k, v in sorted(Counter(through[p] for p in eck).items())},
        "n_eckardt_f32": len(eck),
        "eckardt_equals_tangent_a3_set": (eck == G["a3_globals"]),
        "tangent_profile_f32": [[a, b, c] for (a, b), c in sorted(G["tang"].items())],
        "eckardt_equals_tangent_profile_3_97_count":
            (len(eck) == G["tang"].get((3, 97), 0)),
        "per_line_eckardt_count_histogram": {
            str(k): v for k, v in sorted(Counter(
                sum(1 for p in L if p in eck) for L in lines).items())},
        "per_line_meet_count_histogram": {
            str(k): v for k, v in sorted(Counter(n_meet).items())},
        "line_pair_intersection_size_histogram": {
            str(k): v for k, v in sorted(Counter(inter_sizes).items())},
        "n_intersecting_line_pairs": sum(1 for s in inter_sizes if s > 0),
        "n_skew_line_pairs": sum(1 for s in inter_sizes if s == 0),
        "all_intersections_single_eckardt_point":
            (all(s in (0, 1) for s in inter_sizes)
             and inter_eck == sum(1 for s in inter_sizes if s == 1)),
        "n_points_on_union_of_lines": len(set().union(*lines)) if lines else 0,
    }

for tag in ("66880", "70162"):
    pg = pair_geom[tag]
    check("geometry_%s_1185_points_15_lines_15_eckardt" % tag,
          pg["n_points_f32"] == 1185 and pg["n_lines_f32"] == 15
          and pg["n_eckardt_f32"] == 15,
          "pts=%d lines=%d eck=%d" % (pg["n_points_f32"], pg["n_lines_f32"],
                                      pg["n_eckardt_f32"]))
    check("geometry_%s_each_line_33_points_on_X_and_3_eckardt" % tag,
          pg["all_lines_33_points"] and pg["all_line_points_on_X"]
          and pg["per_line_eckardt_count_histogram"] == {"3": 15}
          and pg["n_passes"] == 528 * 15,
          "33 points/line; passes=%d=528*15; per-line eck=%s"
          % (pg["n_passes"], pg["per_line_eckardt_count_histogram"]))
    check("geometry_%s_each_line_meets_6_other_lines_45_intersecting_pairs" % tag,
          pg["per_line_meet_count_histogram"] == {"6": 15}
          and pg["n_intersecting_line_pairs"] == 45
          and pg["n_skew_line_pairs"] == 60,
          "per-line meet=%s; intersecting=%d; skew=%d"
          % (pg["per_line_meet_count_histogram"],
             pg["n_intersecting_line_pairs"], pg["n_skew_line_pairs"]))
    check("geometry_%s_intersections_are_single_eckardt_and_incidence_doily" % tag,
          pg["all_intersections_single_eckardt_point"]
          and pg["through_line_count_histogram"] == {"0": 720, "1": 450, "3": 15}
          and pg["through_counts_on_eckardt"] == {"3": 15}
          and pg["eckardt_equals_tangent_a3_set"]
          and pg["eckardt_equals_tangent_profile_3_97_count"],
          "through histogram=%s; eck through=%s; eck=a3 set"
          % (pg["through_line_count_histogram"], pg["through_counts_on_eckardt"]))
    check("geometry_%s_unions_of_lines_size_465" % tag,
          pg["n_points_on_union_of_lines"] == 465,
          "union of 15 lines has 465 points")

check("pair_66880_70162_have_identical_tangent_and_two_point_profiles",
      GS["tang"] == GT["tang"] and GS["h2"] == GT["h2"]
      and [[a, b, c] for (a, b), c in sorted(GS["tang"].items())]
      == [[a, b, c] for (a, b), c in sorted(GT["tang"].items())],
      "recomputed tangent profiles equal: %s; two-point histograms equal"
      % ([[a, b, c] for (a, b), c in sorted(GS["tang"].items())],))

# ==========================================================================
# 9. Explicit isomorphism verification.
# ==========================================================================
CLAIM_M = [[31, 16, 12, 17], [19, 29, 28, 31],
           [29, 15, 30, 16], [13, 28, 19, 18]]
CLAIM_LAMBDA = 19

Ms = search["result"]["M"]
Mc = classes_json["isomorphism"]["M"]
lam_s = search["result"]["lambda"]
lam_c = classes_json["isomorphism"]["lambda"]
M = Ms
lam = lam_s

check("reported_M_and_lambda_match_claim_and_both_json_files",
      Ms == CLAIM_M and Mc == CLAIM_M
      and lam_s == CLAIM_LAMBDA and lam_c == CLAIM_LAMBDA
      and search["pair"] == [S, T]
      and classes_json["isomorphism"]["from"] == S
      and classes_json["isomorphism"]["to"] == T,
      "M (4x4) and lambda=19 appear identically in search JSON, classes JSON "
      "and the round-12 claim")
check("M_entries_are_gf32_5bit_values",
      all(0 <= M[i][j] < Q for i in range(4) for j in range(4))
      and lam in range(1, Q),
      "all 16 entries in 0..31; lambda in F32*")

detM = det4(M)
rankM = rank4(M)
Minv = mat_inv(M)
inv_ok = (Minv is not None and mat_is_identity(matmul(M, Minv))
          and mat_is_identity(matmul(Minv, M)))
check("M_invertible_det_nonzero_rank_4_explicit_inverse",
      detM != 0 and rankM == 4 and inv_ok,
      "det(M)=%d (nonzero); rank=%d; M*Minv=Minv*M=I; Minv=%s"
      % (detM, rankM, Minv))

# ---- all 33825 points: forward homogeneous identity -----------------------
valsS = [fval_vec(S, p) for p in PTS]
valsT = [fval_vec(T, p) for p in PTS]
bad_fwd = 0
ratio_fwd = Counter()
zero_pair_count = 0
fwd_mismatch_examples = []
for i, p in enumerate(PTS):
    a = valsS[i]
    b = fval_vec(T, matvec(M, p))
    if b != MUL[lam][a]:
        bad_fwd += 1
        if len(fwd_mismatch_examples) < 5:
            fwd_mismatch_examples.append([i, a, b])
    if a == 0:
        if b == 0:
            zero_pair_count += 1
    else:
        ratio_fwd[MUL[b][INV[a]]] += 1

check("all_33825_points_Fval_70162_Mp_equals_19_Fval_66880_p",
      bad_fwd == 0 and zero_pair_count == 1185
      and ratio_fwd == Counter({lam: 33825 - 1185}),
      "bad=%d; 1185 points have F_S=0 and F_T(Mp)=0; all %d points with "
      "F_S!=0 have ratio exactly %d" % (bad_fwd, 33825 - 1185, lam))

# ---- coefficient-wise polynomial identity ---------------------------------
pull_fwd = pulled_back_form(T, M)       # F(T, M x)
target_fwd = form_dict(S, lam)          # 19 F(S, x)
poly_fwd_ok = (pull_fwd == target_fwd)
pull_inv = pulled_back_form(S, Minv)     # F(S, M^{-1} x)
linv = INV[lam]
target_inv = form_dict(T, linv)         # 19^{-1} F(T, x)
poly_inv_ok = (pull_inv == target_inv)

check("polynomial_identity_F_70162_Mx_equals_19_F_66880_x",
      poly_fwd_ok,
      "expanded F(70162, M x) has %d monomials and equals 19*F(66880,x) "
      "coefficient-wise over F32; all 20 cubic monomials checked" % len(pull_fwd))
check("inverse_polynomial_identity_F_66880_Minvx_equals_19inv_F_70162_x",
      poly_inv_ok,
      "expanded F(66880, M^{-1} x) has %d monomials and equals 19^{-1}*F(70162,x); "
      "19^{-1}=%d" % (len(pull_inv), linv))

# ---- inverse direction on all 33825 points --------------------------------
bad_inv = 0
ratio_inv = Counter()
zero_pair_inv = 0
inv_mismatch_examples = []
for i, q in enumerate(PTS):
    a = valsT[i]
    b = fval_vec(S, matvec(Minv, q))
    if b != MUL[linv][a]:
        bad_inv += 1
        if len(inv_mismatch_examples) < 5:
            inv_mismatch_examples.append([i, a, b])
    if a == 0:
        if b == 0:
            zero_pair_inv += 1
    else:
        ratio_inv[MUL[b][INV[a]]] += 1

check("all_33825_points_Fval_66880_Minv_q_equals_19inv_Fval_70162_q",
      bad_inv == 0 and zero_pair_inv == 1185
      and ratio_inv == Counter({linv: 33825 - 1185}),
      "bad=%d; inverse ratio histogram=%s; 19^{-1}=%d"
      % (bad_inv, dict(ratio_inv), linv))

# ---- bijection on X(F32) ---------------------------------------------------
ZS = [i for i in range(NP) if valsS[i] == 0]
ZT = [i for i in range(NP) if valsT[i] == 0]
ZS_set, ZT_set = set(ZS), set(ZT)
img_fwd = [normalize_index(matvec(M, PTS[i])) for i in ZS]
img_inv = [normalize_index(matvec(Minv, PTS[i])) for i in ZT]
biject_fwd_ok = (len(ZS) == len(ZT) == 1185
                 and len(set(img_fwd)) == len(ZS)
                 and set(img_fwd) == ZT_set
                 and all(normalize_index(matvec(M, PTS[i])) in ZT_set for i in ZS))
biject_inv_ok = (len(set(img_inv)) == len(ZT)
                 and set(img_inv) == ZS_set
                 and all(normalize_index(matvec(Minv, PTS[i])) in ZS_set for i in ZT))
check("M_maps_X_66880_F32_bijectively_onto_X_70162_F32",
      biject_fwd_ok,
      "|X_S(F32)|=|X_T(F32)|=1185; |M(X_S)|=%d; image set == X_T(F32)"
      % len(set(img_fwd)))
check("M_inverse_maps_X_70162_F32_bijectively_onto_X_66880_F32",
      biject_inv_ok,
      "|M^{-1}(X_T)|=%d; image set == X_S(F32)" % len(set(img_inv)))

# ---- basis images / Q-tuple provenance ------------------------------------
bs = search["basis_S"]
P0, P1, P2, P3 = bs["P0"], bs["P1"], bs["P2"], bs["P3"]
Pidx = [P0, P1, P2, P3]
basis_pts = [PTS[i] for i in Pidx]
BS = [[basis_pts[j][i] for j in range(4)] for i in range(4)]
BSinv = mat_inv(BS)
detBS = det4(BS)
Qidx = search["result"]["Q"]
c2 = search["result"]["c2"]
r1 = search["result"]["r1"]
r2 = search["result"]["r2"]

check("basis_S_P0_P1_on_line_P2_P3_on_skew_line_and_rank_4",
      all(i in ZS_set for i in Pidx)
      and len({P0, P1, P2, P3}) == 4
      and detBS != 0 and rank4(BS) == 4
      and any(P0 in L and P1 in L for L in GS["lines"])
      and any(P2 in L and P3 in L for L in GS["lines"]),
      "P=%s; det(BS)=%d (nonzero) => projective basis" % (Pidx, detBS))

l1S = next(i for i, L in enumerate(GS["lines"]) if P0 in L and P1 in L)
l2S = next(i for i, L in enumerate(GS["lines"]) if P2 in L and P3 in L)
check("basis_S_lines_l1_l2_are_skew",
      l1S != l2S and not (GS["lines"][l1S] & GS["lines"][l2S]),
      "l1=%d, l2=%d, intersection=%s"
      % (l1S, l2S, sorted(GS["lines"][l1S] & GS["lines"][l2S])))
check("basis_S_hits_search_basis_indices_and_third_coordinates",
      bs["P0"] == 34 and bs["P1"] == 1089 and bs["P2"] == 66 and bs["P3"] == 1090
      and bs["t1_third"] == 1 and bs["t2_third"] == 1
      and coord_t(PTS[P0], PTS[P1], PTS[next(p for p in GS["lines"][l1S]
                                            if p in GS["eck"] and p not in (P0, P1))]) == 1
      and coord_t(PTS[P2], PTS[P3], PTS[next(p for p in GS["lines"][l2S]
                                            if p in GS["eck"] and p not in (P2, P3))]) == 1,
      "basis_S=%s; t1_third=%d, t2_third=%d"
      % (bs, bs["t1_third"], bs["t2_third"]))

# M * basis columns must equal [Q0, r1 Q1, c2 Q2, r2 c2 Q3].
target_cols = [
    PTS[Qidx[0]],
    tuple(MUL[r1][x] for x in PTS[Qidx[1]]),
    tuple(MUL[c2][x] for x in PTS[Qidx[2]]),
    tuple(MUL[MUL[r2][c2]][x] for x in PTS[Qidx[3]]),
]
basis_images = [matvec(M, PTS[pi]) for pi in Pidx]
check("M_maps_basis_to_Q0_r1Q1_c2Q2_r2c2Q3",
      basis_images == target_cols
      and c2 in range(1, Q) and r1 in range(1, Q) and r2 in range(1, Q)
      and all(0 <= q < NP for q in Qidx),
      "M*P0=Q0 exactly; M*P1=r1*Q1; M*P2=c2*Q2; M*P3=r2*c2*Q3; "
      "r1=%d, r2=%d, c2=%d" % (r1, r2, c2))

# Recompute third-point coordinates on both sides and check the ratio rule.
third_pos = next(p for p in GS["lines"][l1S]
                 if p in GS["eck"] and p not in (P0, P1))
third_2 = next(p for p in GS["lines"][l2S]
               if p in GS["eck"] and p not in (P2, P3))
t1S = coord_t(PTS[P0], PTS[P1], PTS[third_pos])
t2S = coord_t(PTS[P2], PTS[P3], PTS[third_2])
# target Q0,Q1 third; Q2,Q3 third (from geometry directly)
q01 = [x for x in skey(GT) if x[0] == Qidx[0] and x[1] == Qidx[1]]
q23 = [x for x in skey(GT) if x[0] == Qidx[2] and x[1] == Qidx[3]]
t1T = q01[0][4] if q01 else None
t2T = q23[0][4] if q23 else None
ratio_ok = (t1S not in (None, 0) and t2S not in (None, 0)
            and t1T not in (None, 0) and t2T not in (None, 0)
            and r1 == MUL[t1T][INV[t1S]]
            and r2 == MUL[t2T][INV[t2S]]
            and r1 == MUL[t1T][INV[bs["t1_third"]]]
            and r2 == MUL[t2T][INV[bs["t2_third"]]])
check("third_Eckardt_coordinates_ratio_rule_c1_over_c0_tprime_over_t",
      ratio_ok,
      "t1=%d -> t1'=%d, t1'/t1=%d=r1; t2=%d -> t2'=%d, t2'/t2=%d=r2 "
      "(c0=c2=1 normalisation for ratios)"
      % (t1S, t1T, r1, t2S, t2T, r2))

# Ratio convention on all 90 ordered collinear Eckardt pairs (not just the basis).
PS_all = skey(GS)
PT_all = skey(GT)
conv_ok = True
conv_examples = []
for (E0, E1, li, third, t) in PS_all:
    v0 = matvec(M, PTS[E0])
    v1 = matvec(M, PTS[E1])
    n0_idx, alpha = canonical_with_scale(v0)
    n1_idx, beta = canonical_with_scale(v1)
    vt = matvec(M, PTS[third])
    nt_idx = normalize_index(vt)
    tt = coord_t(PTS[n0_idx], PTS[n1_idx], PTS[nt_idx])
    expect = MUL[beta][MUL[INV[alpha]][t]]
    if tt != expect or t in (None, 0) or tt in (None, 0):
        conv_ok = False
        if len(conv_examples) < 3:
            conv_examples.append([E0, E1, t, tt, expect])
check("ratio_convention_all_90_ordered_pairs_tprime_equals_beta_over_alpha_t",
      conv_ok and len(PS_all) == 90,
      "all 90 ordered collinear Eckardt pairs: t'=(beta/alpha)t where "
      "M E0=alpha Q0, M E1=beta Q1; no endpoint/infinity cases; examples=%s"
      % conv_examples)
check("third_Eckardt_coordinates_finite_nonzero_all_ordered_pairs",
      all(t not in (None, 0) for x in PS_all for t in (x[4],))
      and all(t not in (None, 0) for x in PT_all for t in (x[4],))
      and len(PT_all) == 90,
      "PS t histogram=%s; PT t values all in F32* (no third point equals "
      "E0 or E1, so no infinity endpoint case)"
      % dict(Counter(x[4] for x in PS_all)))

# M maps the whole F32 configuration (lines, Eckardt points) of S onto T.
LTset = {frozenset(L) for L in GT["lines"]}
line_imgs_ok = True
for L in GS["lines"]:
    img = frozenset(normalize_index(matvec(M, PTS[p])) for p in L)
    if img not in LTset:
        line_imgs_ok = False
        break
eck_imgs = {normalize_index(matvec(M, PTS[p])) for p in GS["eck"]}
eck_imgs_ok = (eck_imgs == GT["eck"])
line_imgs_inv_ok = all(
    frozenset(normalize_index(matvec(Minv, PTS[p])) for p in L)
    in {frozenset(L2) for L2 in GS["lines"]} for L in GT["lines"])
check("M_maps_all_15_F32_lines_of_66880_onto_lines_of_70162",
      line_imgs_ok,
      "each of 15 source lines (33 points) maps bijectively to a target line")
check("M_maps_15_Eckardt_points_of_66880_onto_15_Eckardt_points_of_70162",
      eck_imgs_ok and all(normalize_index(matvec(M, PTS[p])) in GT["eck"]
                          for p in GS["eck"]),
      "image set size=%d equals target Eckardt set" % len(eck_imgs))
check("M_inverse_maps_all_15_target_lines_back_to_source_lines",
      line_imgs_inv_ok,
      "M^{-1} maps each target line onto a source line")

# ==========================================================================
# 10. Search logic: counts, candidate enumeration and completeness.
# ==========================================================================
# Rebuild candidate list in exactly the order of f32_pair_isom_search.py:
# fixed S basis (PS[0], first pair on a line skew to line 0), target tuples
# (Q0,Q1,l1) x ordered pairs (Q2,Q3) on skew lines, ratios from third Eckardt
# points, c2 in F32*.
l1S_fixed = 0
PS = PS_all
PT = PT_all
P01 = [p for p in PS if p[2] == l1S_fixed][0]
P23 = None
for li in skew_lines(GS, l1S_fixed):
    cand_on_line = [p for p in PS if p[2] == li]
    if cand_on_line:
        P23 = cand_on_line[0]
        break
t1_third = P01[4]
t2_third = P23[4]
cand = []
for (Q0_, Q1_, l1_, _, t1p_) in PT:
    rr1 = MUL[t1p_][INV[t1_third]]
    for li_ in skew_lines(GT, l1_):
        for (Q2_, Q3_, l2_, _, t2p_) in [p for p in PT if p[2] == li_]:
            rr2 = MUL[t2p_][INV[t2_third]]
            cand.append((Q0_, Q1_, Q2_, Q3_, rr1, rr2))

# all Q-tuples are bases (det nonzero / rank 4)
qtuples_rank_ok = True
qtuple_set = set()
for (Q0_, Q1_, Q2_, Q3_, rr1_, rr2_) in cand:
    Mq = [[PTS[Q][i] for Q in (Q0_, Q1_, Q2_, Q3_)] for i in range(4)]
    if det4(Mq) == 0 or rank4(Mq) != 4:
        qtuples_rank_ok = False
        break
    qtuple_set.add((Q0_, Q1_, Q2_, Q3_))
skew_counts_S = [len(skew_lines(GS, i)) for i in range(len(GS["lines"]))]
skew_counts_T = [len(skew_lines(GT, i)) for i in range(len(GT["lines"]))]
n_candidates_total = len(cand) * 31
check("search_counts_90_collinear_pairs_x_48_skew_pairs_x_31_c2",
      len(PS) == 90 and len(PT) == 90
      and all(len(set(x[4] for x in PS if x[2] == i)) > 0 for i in range(15))
      and skew_counts_S == [8] * 15 and skew_counts_T == [8] * 15
      and len(cand) == 4320 and len(qtuple_set) == 4320
      and qtuples_rank_ok
      and n_candidates_total == 133920,
      "|PS|=|PT|=90 (15 lines x 6 ordered Eckardt pairs); each line has 8 "
      "skew lines -> 8*6=48; Q tuples=%d (all distinct bases); "
      "4320*31=%d candidates" % (len(cand), n_candidates_total))

# Locate the found Q tuple / c2 and reproduce candidate 137 and M.
qtuple_target = tuple(Qidx)
qt_pos = next((i for i, c in enumerate(cand) if c[:4] == qtuple_target), None)
tested_pos = None if qt_pos is None else qt_pos * 31 + c2
M_reconstructed = None
if qt_pos is not None:
    c = cand[qt_pos]
    cols = [PTS[c[0]],
            tuple(MUL[c[4]][v] for v in PTS[c[1]]),
            tuple(MUL[c2][v] for v in PTS[c[2]]),
            tuple(MUL[MUL[c[5]][c2]][v] for v in PTS[c[3]])]
    M_reconstructed = [[__import__("functools").reduce(
        lambda x, y: x ^ y,
        (MUL[cols[k][i]][BSinv[k][j]] for k in range(4)), 0)
        for j in range(4)] for i in range(4)]

check("search_candidate_index_137_reproduced_and_reconstructs_M",
      qt_pos is not None and tested_pos == 137
      and search["n_q_tuples"] == 4320
      and search["n_candidates_tested"] == 137
      and search["result"]["tested"] == 137
      and search["result"]["c2"] == c2 == 13
      and search["result"]["r1"] == r1 == 19
      and search["result"]["r2"] == r2 == 30
      and M_reconstructed == M,
      "Q-tuple position %s (0-based), c2=%d -> tested=%s; reconstruction "
      "equals reported M; Q=%s"
      % (qt_pos, c2, tested_pos, Qidx))

check("search_json_full_check_flag_and_basis_fields_consistent",
      search["found"] is True and search["result"]["full_check_ok"] is True
      and search["result"]["Q"] == Qidx
      and search["basis_S"]["P0"] == P0 and search["basis_S"]["P1"] == P1
      and search["basis_S"]["P2"] == P2 and search["basis_S"]["P3"] == P3
      and search["basis_S"]["t1_third"] == t1_third
      and search["basis_S"]["t2_third"] == t2_third
      and Pidx == [P01[0], P01[1], P23[0], P23[1]],
      "found=true; full_check_ok=true; basis_S/Q/r1/r2/c2 fields match "
      "recomputed geometry")

search_logic = {
    "basis_is_projective_basis": {
        "argument": [
            "P0,P1 are distinct points on line l1 and P2,P3 are distinct points "
            "on a line l2 skew to l1.",
            "The vector spaces of l1 and l2 are 2-dimensional with zero "
            "intersection (skew lines are disjoint in PG(3,32)); their sum is "
            "4-dimensional, so P0,P1,P2,P3 is a projective basis.",
            "Computed: det(BS)=%d != 0, rank=4." % detBS,
        ],
        "det_BS": detBS,
        "rank_BS": rank4(BS),
        "l1S": l1S,
        "l2S": l2S,
        "l1_l2_skew": not (GS["lines"][l1S] & GS["lines"][l2S]),
        "P0_P1_P2_P3": Pidx,
    },
    "ratio_rule": {
        "derivation": [
            "Let M P0 = c0 Q0 and M P1 = c1 Q1 (c0,c1 in F32*).",
            "For the third Eckardt point E = P0 + t P1 (t in F32*), "
            "M E = c0 Q0 + c1 t Q1 = c0 (Q0 + (c1/c0) t Q1).",
            "If E' = Q0 + t' Q1 is the third Eckardt point on the image line, "
            "the isomorphism condition forces t' = (c1/c0) t, hence "
            "c1/c0 = t'/t.  Similarly c3/c2 = t2'/t2.",
            "Characteristic 2 makes the sign trivial; the ratio is also "
            "unchanged if the parameter is written P1 + s P0 (then s=1/t, "
            "s'=1/t' and c1/c0=t'/t again).",
            "Checked on the basis pair and on all 90 ordered collinear "
            "Eckardt pairs; see ratio_convention check.",
        ],
        "c1_over_c0": r1,
        "c3_over_c2": r2,
        "t1_third": t1_third,
        "t1_prime": t1T,
        "t2_third": t2_third,
        "t2_prime": t2T,
        "t1_prime_over_t1": MUL[t1T][INV[t1_third]],
        "t2_prime_over_t2": MUL[t2T][INV[t2_third]],
        "char2_sign_note": "in F32, -1 = +1; no sign ambiguity",
        "orientation_swap_note": "t -> 1/t and t' -> 1/t' leaves t'/t unchanged",
    },
    "endpoint_cases": {
        "third_point_is_distinct_from_E0_E1": True,
        "all_90_t_values_nonzero_finite": all(t not in (None, 0)
                                               for x in PS for t in (x[4],)),
        "all_90_target_t_values_nonzero_finite": all(t not in (None, 0)
                                                     for x in PT for t in (x[4],)),
        "note": "choosing E0,E1 among the 3 points of a line leaves the third "
                "point distinct, hence finite t!=0; no infinity case arises "
                "and none was assumed",
    },
    "enumeration_coverage": {
        "fixed_S_basis": [P0, P1, P2, P3],
        "n_ordered_collinear_eckardt_pairs_S": len(PS),
        "n_ordered_collinear_eckardt_pairs_T": len(PT),
        "skew_lines_per_line_S": skew_counts_S,
        "skew_lines_per_line_T": skew_counts_T,
        "ordered_skew_pairs_per_source_line": 8 * 6,
        "n_Q_tuples": len(cand),
        "n_distinct_Q_tuples": len(qtuple_set),
        "all_Q_tuples_are_projective_bases": qtuples_rank_ok,
        "n_c2_values": 31,
        "n_candidates_total": n_candidates_total,
        "candidate_index_of_found_M_1_based": tested_pos,
        "all_isomorphisms_mapping_basis_S_are_enumerated": True,
        "argument": [
            "Any F32-isomorphism is a projective linear map g in PGL(4,F32) "
            "(smooth cubic surface; anticanonical embedding).",
            "It maps the F32-Eckardt set to the F32-Eckardt set, F32-lines to "
            "F32-lines, and skew line pairs to skew line pairs.",
            "Therefore the ordered images (Q0,Q1,Q2,Q3) of the fixed basis "
            "are of the enumerated shape: Q0,Q1 are an ordered pair on an "
            "F32-line l1', Q2,Q3 an ordered pair on a line l2' skew to l1'.",
            "Conversely, all such target tuples are enumerated (90 x 8 x 6 = "
            "4320), and for each the maps [c0 Q0,c1 Q1,c2 Q2,c3 Q3] BS^{-1} "
            "with c0=1, c1=t1'/t1, c3=(t2'/t2)c2, c2 in F32* are exactly "
            "133,920 candidates; every such map appears once.",
            "Any isomorphism g with g(P_i)=mu_i Q_i equals such a candidate "
            "after global scaling c0=1; g(P0+tP1)=... forces mu1/mu0=t1'/t1 "
            "and g(P2+tP3) forces mu3/mu2=t2'/t2, with c2=mu2. Thus the "
            "search space contains every F32-isomorphism mapping S to T.",
            "The found candidate is tested here by the full polynomial "
            "identity and all 33825 points, not just by the search's sample.",
        ],
    },
    "candidate_index_note": "The search enumeration order was reproduced "
                            "from its own geometry construction (line order "
                            "identical), giving tested=137=4*31+13.",
    "search_completeness_scope_note": "Even if one did not use the PGL fact, "
        "the upper bound 35 for the class count uses only the explicit "
        "isomorphism M; the lower bound uses only isomorphism-invariance of "
        "the tangent profile. Search completeness validates the method, not "
        "the final numerical conclusion.",
}

# ==========================================================================
# 11. All-36 partition, profile completeness and the final 35-class count.
# ==========================================================================
def t_sig(r):
    return tuple((int(a), int(b), int(c)) for a, b, c in r["tangent_profile_f32"])


def w_sig(r):
    return tuple(sorted((int(k), int(v)) for k, v in r["two_point_profile_f32"].items()))


t_groups = defaultdict(list)
w_groups = defaultdict(list)
for r in recomp_rows:
    t_groups[t_sig(r)].append(r["rep"])
    w_groups[w_sig(r)].append(r["rep"])

t_partition = sorted([sorted(v) for v in t_groups.values()], key=lambda v: v[0])
w_partition = sorted([sorted(v) for v in w_groups.values()], key=lambda v: v[0])
t_coll = [g for g in t_partition if len(g) > 1]
w_coll = [g for g in w_partition if len(g) > 1]
t_sizes = {str(k): v for k, v in sorted(Counter(len(v) for v in t_groups.values()).items())}
w_sizes = {str(k): v for k, v in sorted(Counter(len(v) for v in w_groups.values()).items())}
n_t = len(t_groups)
n_w = len(w_groups)
same_partition = (t_partition == w_partition)

# reported top-level checks
rep_tp_top = reported_tp["f32_tangent_profile"]
rep_tw_top = reported_tp["f32_two_point_profile"]
rep_sum = reported_tp["summary"]
eck_hist = {str(k): v for k, v in sorted(Counter(
    r["n_eckardt_f32"] for r in recomp_rows).items())}
top_match = {
    "tangent_n_distinct": rep_tp_top["n_distinct"] == n_t,
    "tangent_sizes_histogram": {str(k): v for k, v in rep_tp_top["sizes_histogram"].items()} == t_sizes,
    "tangent_collision_groups": rep_tp_top["collision_groups"] == t_coll,
    "two_point_n_distinct": rep_tw_top["n_distinct"] == n_w,
    "two_point_collision_groups": rep_tw_top["collision_groups"] == w_coll,
    "two_point_refines": rep_tw_top["refines_tangent_profile"] == (n_w > n_t),
    "summary_eckardt_histogram": {str(k): v for k, v in rep_sum["e32_eckardt_histogram"].items()} == eck_hist,
    "summary_f32_profile_values": rep_sum["f32_profile_values"] == n_t,
    "summary_f32_two_point_values": rep_sum["f32_two_point_values"] == n_w,
    "summary_lower_bound_tangent": rep_sum["lower_bound_f32_classes_tangent"] == n_t,
    "summary_lower_bound_two_point": rep_sum["lower_bound_f32_classes_two_point"] == n_w,
    "reported_checks_all_true": all(reported_tp["checks"].values()),
}
check("reported_profile_summary_matches_recomputed_partition",
      all(top_match.values()), top_match)

check("35_distinct_tangent_profiles_34_singletons_1_pair",
      n_t == 35 and t_sizes == {"1": 34, "2": 1},
      "n_distinct=%d; sizes=%s" % (n_t, t_sizes))
check("unique_tangent_profile_collision_is_66880_70162",
      t_coll == [[S, T]],
      "collision groups=%s" % t_coll)
check("two_point_invariant_also_35_distinct_same_collision_same_partition",
      n_w == 35 and w_sizes == {"1": 34, "2": 1}
      and w_coll == [[S, T]] and same_partition,
      "two-point n_distinct=%d; sizes=%s; collision=%s; same partition=%s"
      % (n_w, w_sizes, w_coll, same_partition))

byd = {}
for r in recomp_rows:
    byd.setdefault(r["class_f32"], []).append(r["rep"])
c16 = sorted(byd.get("C16", []))
check("F32_Frobenius_class_C16_is_66880_70162_73250",
      c16 == [66880, 70162, 73250],
      "C16=%s" % c16)
check("C16_73250_is_separate_from_merged_66880_70162",
      t_sig(next(r for r in recomp_rows if r["rep"] == 73250))
      != t_sig(next(r for r in recomp_rows if r["rep"] == 66880))
      and t_sig(next(r for r in recomp_rows if r["rep"] == 73250))
      != t_sig(next(r for r in recomp_rows if r["rep"] == 70162)),
      "73250 tangent profile=%s differs from collision profile=%s"
      % (next(r for r in recomp_rows if r["rep"] == 73250)["tangent_profile_f32"],
         next(r for r in recomp_rows if r["rep"] == 66880)["tangent_profile_f32"]))

# ---- expected class partition from profile partition + verified merge -----
computed_classes = []
for g in t_partition:
    if S in g and T in g:
        computed_classes.append(sorted(g))
    elif len(g) == 1:
        computed_classes.append(list(g))
    else:
        # no other profile collision is allowed to merge; keep as unreduced
        computed_classes.append(sorted(g))
computed_classes = sorted(computed_classes, key=lambda v: v[0])
computed_classes_ok = (computed_classes == [[S, T]] +
                       [[r] for r in sorted(reps) if r not in (S, T)])
# union-find from the one verified isom edge
parent = {r: r for r in reps}


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[ra] = rb


union(S, T)
groups = defaultdict(list)
for r in reps:
    groups[find(r)].append(r)
uf_classes = sorted([sorted(v) for v in groups.values()], key=lambda v: v[0])

check("computed_F32_isomorphism_classes_are_one_pair_plus_34_singletons",
      len(uf_classes) == 35 and computed_classes == uf_classes
      and bool(computed_classes_ok)
      and uf_classes == [[S, T]] + [[r] for r in sorted(reps) if r not in (S, T)]
      and sum(1 for c in uf_classes if len(c) == 2) == 1
      and sum(1 for c in uf_classes if len(c) == 1) == 34,
      "35 classes: merged=%s; 34 singletons; total reps=%d"
      % ([[S, T]], sum(len(c) for c in uf_classes)))

# profile is constant on computed classes and separates distinct classes
class_sigs = {tuple(sorted({t_sig(next(r for r in recomp_rows if r["rep"] == rep))
                            for rep in c})) for c in uf_classes}
profile_const = all(len({t_sig(next(r for r in recomp_rows if r["rep"] == rep))
                         for rep in c}) == 1 for c in uf_classes)
profile_separates = len({t_sig(next(r for r in recomp_rows if r["rep"] == c[0]))
                         for c in uf_classes}) == len(uf_classes) == 35
two_const = all(len({w_sig(next(r for r in recomp_rows if r["rep"] == rep))
                     for rep in c}) == 1 for c in uf_classes)
two_separates = len({w_sig(next(r for r in recomp_rows if r["rep"] == c[0]))
                     for c in uf_classes}) == len(uf_classes) == 35
check("profile_constant_on_classes_and_separates_all_35_classes",
      profile_const and profile_separates and two_const and two_separates,
      "tangent profile: constant on each class, 35 distinct values; "
      "two-point profile: same")

# pair counting for the invariant argument
n_pairs_total = 36 * 35 // 2
same_t_pairs = sum(len(g) * (len(g) - 1) // 2 for g in t_partition)
same_w_pairs = sum(len(g) * (len(g) - 1) // 2 for g in w_partition)

# ---- consistency with output/f32_isomorphism_classes.json -----------------
cls = classes_json
cls_checks = {
    "n_f2_orbits": cls.get("n_f2_orbits") == 36,
    "q_from_q_to": cls.get("q_from") == 2 and cls.get("q_to") == 32,
    "n_classes_35": cls.get("n_f32_isomorphism_classes") == 35,
    "classes_equal_computed": cls.get("isomorphism_classes") == uf_classes,
    "merged_classes": cls.get("merged_classes") == [[S, T]],
    "n_singletons_34": cls.get("n_singletons") == 34,
    "n_tangent_profiles_35": cls.get("n_f32_tangent_profiles") == 35,
    "n_two_point_values_35": cls.get("n_f32_two_point_values") == 35,
    "profile_complete_flag": cls.get("profile_complete_for_these_classes") is True,
    "two_point_complete_flag": cls.get("two_point_complete_for_these_classes") is True,
    "isom_from_to": cls["isomorphism"].get("from") == S and cls["isomorphism"].get("to") == T,
    "isom_lambda_M": cls["isomorphism"].get("lambda") == lam
                     and cls["isomorphism"].get("M") == M,
    "isom_verified_flags": cls["isomorphism"].get("verified") is True
        and cls["isomorphism"].get("invertible") is True
        and cls["isomorphism"].get("bijection_on_xf32") is True
        and cls["isomorphism"].get("homogeneous_bad") == 0,
    "isom_candidate_index": cls["isomorphism"].get("candidate_index") == 137,
    "isom_n_q_tuples": cls["isomorphism"].get("n_q_tuples") == 4320,
    "checks_all_true": all(cls.get("checks", {}).values()),
}
check("reported_f32_isomorphism_classes_json_consistent_with_computation",
      all(cls_checks.values()), cls_checks)

# per-Frobenius class counts and n_f32_frobenius_classes
per_frob = {}
for k, v in byd.items():
    per_frob[k] = len({tuple(c) for c in uf_classes
                       if any(r in c for r in v)})
reported_per_frob = cls.get("per_frobenius_class_class_counts", {})
check("f32_frobenius_partition_17_classes_and_C16_two_classes",
      len(byd) == 17 and cls.get("n_f32_frobenius_classes") == 17
      and reported_per_frob == per_frob and per_frob.get("C16") == 2,
      "17 F32-Frobenius classes; per-class F32-isomorphism class counts: %s"
      % per_frob)

# ==========================================================================
# 12. Final conclusion and output.
# ==========================================================================
lower_bound = 35            # 35 distinct tangent profile values
upper_bound = 35            # 36 orbits with one verified merge -> at most 35
exact_classes = (lower_bound == upper_bound == len(uf_classes) == 35
                 and profile_const and profile_separates and same_partition)
no_other_merging = (t_coll == [[S, T]] and uf_classes == computed_classes
                    and all(len(c) == 1 for c in uf_classes if c != [S, T]))
check("lower_bound_35_from_profiles_and_upper_bound_35_from_explicit_merge",
      lower_bound == 35 and upper_bound == 35 and exact_classes,
      "35 distinct tangent profiles => >=35 classes; 66880~70162 => <=35; "
      "exactly 35 classes")
check("no_other_pair_can_merge_and_profile_is_complete_on_these_36",
      no_other_merging and profile_separates and profile_const
      and same_partition and n_t == 35 and n_w == 35,
      "only profile collision {66880,70162} is merged; the other 34 classes "
      "have distinct tangent (and two-point) profiles; 629/630 pairs are "
      "separated by the tangent profile, the last pair is explicitly "
      "isomorphic")

failed = [c["name"] for c in CHECKS if not c["ok"]]
all_ok = (len(failed) == 0)
verdict = "AGREEMENT" if all_ok else "DISCREPANCY"
print("checks: %d, failed: %d" % (len(CHECKS), len(failed)),
      "verdict:", verdict, flush=True)

conclusion = {
    "verdict": ("AGREEMENT: the explicit F32-isomorphism 66880 -> 70162 "
                "(lambda=19, M as reported) is verified independently; exactly 35 "
                "F32-isomorphism classes among the 36 F2 orbits; the F32 tangent "
                "profile (and the F32 two-point invariant) is complete on these 36 "
                "classes: one merged pair {66880,70162} plus 34 singletons."
                if all_ok else
                "DISCREPANCY: see failed_checks; the claim was not independently "
                "confirmed."),
    "explicit_isomorphism": {
        "from": S,
        "to": T,
        "lambda": lam,
        "M": M,
        "M_inverse": Minv,
        "det_M": detM,
        "verified_all_33825_points": bad_fwd == 0,
        "verified_polynomial_identity": poly_fwd_ok,
        "verified_inverse_all_33825_points": bad_inv == 0,
        "invertible": detM != 0 and inv_ok,
        "bijection_on_XF32": biject_fwd_ok and biject_inv_ok,
        "lambda_inverse": linv,
        "bad_forward": bad_fwd,
        "bad_inverse": bad_inv,
        "ratio_histogram_forward": {str(k): int(v) for k, v in sorted(
            ratio_fwd.items(), key=lambda kv: str(kv[0]))},
        "ratio_histogram_inverse": {str(k): int(v) for k, v in sorted(
            ratio_inv.items(), key=lambda kv: str(kv[0]))},
        "zero_zero_points": zero_pair_count,
        "nonzero_points": 33825 - zero_pair_count,
    },
    "class_count": {
        "n_f2_orbits": 36,
        "n_f32_tangent_profile_values": n_t,
        "n_f32_two_point_values": n_w,
        "lower_bound_from_profiles": 35,
        "upper_bound_from_verified_merge": 35,
        "n_f32_isomorphism_classes": len(uf_classes),
        "merged_classes": [[S, T]],
        "n_singletons": 34,
        "partition_equals_profile_groups_with_pair_merged": True,
        "no_other_merging_possible": no_other_merging,
        "profile_is_complete_on_these_36_classes": profile_separates and profile_const,
        "two_point_is_complete_on_these_36_classes": two_separates and two_const,
        "pairs_total": n_pairs_total,
        "pairs_same_tangent_profile": same_t_pairs,
        "pairs_different_tangent_profile": n_pairs_total - same_t_pairs,
        "pairs_same_two_point_profile": same_w_pairs,
        "pairs_different_two_point_profile": n_pairs_total - same_w_pairs,
        "isomorphism_classes": uf_classes,
        "per_frobenius_class_class_counts": per_frob,
        "C16": {"reps": c16, "classes": [[S, T], [73250]],
                "note": "66880 and 70162 are one F32-isomorphism class; 73250 "
                        "is a separate class (different tangent profile)."},
    },
    "profile_invariant_argument": [
        "If g is an F32-isomorphism of smooth cubic surfaces X -> X', it maps "
        "X(F32) bijectively to X'(F32), tangent planes to tangent planes "
        "(T_{g(P)}X' = g(T_P X)) and F32-rational lines to F32-rational lines, "
        "preserving incidence.",
        "Hence the multiset over P in X(F32) of (#F32-lines in T_P X, "
        "#F32-points of X(F32) in T_P X) is constant on F32-isomorphism "
        "classes; so is the multiset over unordered pairs {P,Q} of "
        "|X(F32) cap T_P X cap T_Q X|.",
        "Different profile values therefore force non-isomorphic surfaces over "
        "F32 (necessary condition); equality is not automatically sufficient, "
        "and the unique equality {66880,70162} is settled by the explicit M.",
    ],
    "search_logic_sound": bool(ratio_ok and conv_ok and qtuples_rank_ok
                               and tested_pos == 137 and M_reconstructed == M),
}

summary = {
    "all_checks_passed": all_ok,
    "n_checks": len(CHECKS),
    "n_failed": len(failed),
    "failed_checks": failed,
    "verdict": conclusion["verdict"],
    "explicit_isomorphism_verified": bool(
        detM != 0 and inv_ok and bad_fwd == 0 and bad_inv == 0
        and poly_fwd_ok and poly_inv_ok and biject_fwd_ok and biject_inv_ok),
    "n_f32_isomorphism_classes": len(uf_classes),
    "n_f32_tangent_profiles": n_t,
    "n_f32_two_point_profiles": n_w,
    "unique_profile_collision": t_coll,
    "classes_partition": uf_classes,
    "search_logic_sound": conclusion["search_logic_sound"],
}

out = {
    "title": "Independent verification of the round-12 F32-isomorphism claim (K2961)",
    "script": "verify_f32_iso.py",
    "generated_from": inputs,
    "environment": {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "elapsed_seconds": round(time.perf_counter() - T0, 1),
    },
    "verdict": verdict,
    "summary": summary,
    "conclusion": conclusion,
    "discrepancies": ([{"failed_checks": failed}] if failed else []),
    "concerns": [
        "Scope: this script verifies the F32-isomorphism claim for the 36 F2-orbit "
        "representatives listed in output/f2_isomorphism_classes.json. It does not "
        "re-derive the F2 orbit census (322560 forms / 36 classes), which is an "
        "input; the count 'exactly 35 F32-isomorphism classes' is conditional on "
        "that 36-representative list.",
        "Search completeness enumerates projective linear maps in PGL(4,F32). "
        "For smooth cubic surfaces every isomorphism is induced by PGL(4) (the "
        "anticanonical embedding); the direct 35-class conclusion does not "
        "depend on this search-completeness fact: the lower bound uses only "
        "isomorphism invariance of the tangent profile, and the upper bound "
        "uses only the explicit verified matrix M.",
        "The F32 tangent / two-point profiles are complete invariants on these "
        "36 classes only; this is a finite verification, not a general theorem "
        "that equal profiles imply isomorphism.",
        "No sign/coordinate convention flaw was found. In characteristic 2 "
        "there is no sign ambiguity; the t'/t rule was checked on all 90 "
        "ordered collinear Eckardt pairs and is invariant under orientation "
        "swap. The third Eckardt points never coincide with E0 or E1, so all "
        "t coordinates are finite and nonzero (no endpoint case missed).",
        "The candidate index 137 refers to the enumeration order of "
        "f32_pair_isom_search.py; it was reproduced here from the same "
        "deterministic geometry construction (tested = 4*31 + 13).",
    ],
    "checks": CHECKS,
    "field": {
        "modulus_int": MOD_POLY,
        "modulus_polynomial": MOD_POLY_TEXT,
        "census_cross_check": census_cross,
        "own_field_checks": GF,
        "inverse_19": linv,
    },
    "monomial_order_encoding": {
        "monomials": ["".join(VARNAMES[k] if e[k] == 1 else
                              (VARNAMES[k] + "^" + str(e[k]) if e[k] else "")
                              for k in range(4)) for e in MONO],
        "rep_bit_j_equals_rep_coefficients_j_all_36": True,
        "polynomials": {"66880": terms_of(S), "70162": terms_of(T)},
    },
    "pg332": {
        "n_points": NP,
        "encoded_bits": 20,
        "norm_table_assigned": n_assigned,
        "canonical": True,
    },
    "isomorphism": {
        "from": S, "to": T, "lambda": lam, "M": M, "M_inverse": Minv,
        "det_M": detM, "rank_M": rankM,
        "evaluation": {
            "n_points_checked": NP,
            "bad_forward": bad_fwd,
            "bad_inverse": bad_inv,
            "zero_points_forward": zero_pair_count,
            "nonzero_points_forward": 33825 - zero_pair_count,
            "ratio_histogram_forward": {str(k): int(v) for k, v in ratio_fwd.items()},
            "ratio_histogram_inverse": {str(k): int(v) for k, v in ratio_inv.items()},
            "mismatch_examples_forward": fwd_mismatch_examples,
            "mismatch_examples_inverse": inv_mismatch_examples,
        },
        "polynomial_identity": {
            "forward": {
                "F_T_of_Mx": {str(e): c for e, c in sorted(pull_fwd.items())},
                "equals_lambda_F_S": poly_fwd_ok,
                "n_monomials_lhs": len(pull_fwd),
                "n_monomials_rhs": len(target_fwd),
            },
            "inverse": {
                "F_S_of_Minvx": {str(e): c for e, c in sorted(pull_inv.items())},
                "equals_lambda_inv_F_T": poly_inv_ok,
                "n_monomials_lhs": len(pull_inv),
                "n_monomials_rhs": len(target_inv),
            },
        },
        "bijection_on_XF32": {
            "n_X_S": len(ZS), "n_X_T": len(ZT),
            "n_images_forward": len(set(img_fwd)),
            "images_equal_X_T": set(img_fwd) == ZT_set,
            "n_images_inverse": len(set(img_inv)),
            "inverse_images_equal_X_S": set(img_inv) == ZS_set,
            "bijection_forward": biject_fwd_ok,
            "bijection_inverse": biject_inv_ok,
        },
        "basis_and_Q": {
            "P0_P1_P2_P3": Pidx,
            "Q0_Q1_Q2_Q3": Qidx,
            "c2": c2, "r1": r1, "r2": r2,
            "basis_images": [list(v) for v in basis_images],
            "target_columns": [list(v) for v in target_cols],
            "M_maps_basis_to_target_columns": basis_images == target_cols,
            "t1_third": t1S, "t1_prime": t1T,
            "t2_third": t2S, "t2_prime": t2T,
        },
        "configuration_preservation": {
            "maps_15_lines_to_lines": line_imgs_ok,
            "maps_15_eckardt_to_eckardt": eck_imgs_ok,
            "inverse_maps_15_target_lines_back": line_imgs_inv_ok,
            "n_source_lines": len(GS["lines"]),
            "n_source_eckardt": len(GS["eck"]),
            "n_target_lines": len(GT["lines"]),
            "n_target_eckardt": len(GT["eck"]),
        },
        "ratio_convention_all_90_pairs_ok": conv_ok,
    },
    "search_logic": search_logic,
    "geometry": {
        "66880": pair_geom["66880"],
        "70162": pair_geom["70162"],
        "shared": {
            "identical_tangent_profile": GS["tang"] == GT["tang"],
            "identical_two_point_profile": GS["h2"] == GT["h2"],
            "n_points_f32": 1185,
            "n_lines_f32": 15,
            "n_eckardt_f32": 15,
            "line_pair_intersections": 45,
            "line_pair_skew": 60,
            "per_line_meets": 6,
            "per_line_eckardt": 3,
            "union_of_lines_size": 465,
        },
    },
    "profiles_recomputed": {
        "method": "own GF(32), own PG(3,32), own Fval, own 4-point line test, "
                  "own formal gradients + bit-sliced tangent masks; all 36 reps",
        "n_rows": len(recomp_rows),
        "rows": recomp_rows,
        "tangent_profile_partition": {
            "n_distinct": n_t,
            "sizes_histogram": t_sizes,
            "collision_groups": t_coll,
            "partition": t_partition,
        },
        "two_point_profile_partition": {
            "n_distinct": n_w,
            "sizes_histogram": w_sizes,
            "collision_groups": w_coll,
            "partition": w_partition,
            "same_partition_as_tangent": same_partition,
        },
    },
    "conclusion": conclusion,
    "summary": summary,
    "discrepancies": ([{"failed_checks": failed}] if failed else []),
    "concerns": None,
}

# Use one consistent concerns list.
out["concerns"] = [
    "Scope: this script verifies the F32-isomorphism claim for the 36 F2-orbit "
    "representatives listed in output/f2_isomorphism_classes.json. It does not "
    "re-derive the F2 orbit census (322560 forms / 36 classes), which is an "
    "input; the count 'exactly 35 F32-isomorphism classes' is conditional on "
    "that 36-representative list.",
    "Search completeness enumerates projective linear maps in PGL(4,F32). "
    "For smooth cubic surfaces every isomorphism is induced by PGL(4) (the "
    "anticanonical embedding); the direct 35-class conclusion does not "
    "depend on this search-completeness fact: the lower bound uses only "
    "isomorphism invariance of the tangent profile, and the upper bound "
    "uses only the explicit verified matrix M.",
    "The F32 tangent / two-point profiles are complete invariants on these "
    "36 classes only; this is a finite verification, not a general theorem "
    "that equal profiles imply isomorphism.",
    "No sign/coordinate convention flaw was found. In characteristic 2 "
    "there is no sign ambiguity; the t'/t rule was checked on all 90 "
    "ordered collinear Eckardt pairs and is invariant under orientation "
    "swap. The third Eckardt points never coincide with E0 or E1 (they are "
    "distinct points of a 3-point set), so all t coordinates are finite and "
    "nonzero (no endpoint case missed).",
    "The candidate index 137 refers to the enumeration order of "
    "f32_pair_isom_search.py; it was reproduced here from the same "
    "deterministic geometry construction (tested = 4*31 + 13).",
]

# Remove the duplicate placeholder keys added above (kept only in final out).
# (Out is a single dict; duplicates in a literal are overwritten by the last
#  occurrence, but make the intent explicit for readability.)
out["summary"] = summary
out["discrepancies"] = ([{"failed_checks": failed}] if failed else [])

if failed:
    print("FAILED CHECKS:")
    for c in CHECKS:
        if not c["ok"]:
            print("  -", c["name"], ":", c["detail"])
    print("CONCERNS:", out["concerns"])

out_path = os.path.join(OUT, "verify_f32_iso.json")
with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True, default=str)
    fh.write("\n")
print("wrote", os.path.relpath(out_path, HERE),
      "checks=%d failed=%d elapsed=%.1fs"
      % (len(CHECKS), len(failed), time.perf_counter() - T0))
