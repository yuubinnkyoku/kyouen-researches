#!/usr/bin/env python3
"""Independent verification of round 10 (K2959): F_32 tangent-plane profiles and
two-point tangent invariants for the 36 F_2-orbit base changes.

This script is deliberately self-contained: it does NOT import census, fields,
f32_base_change_geometry, f32_tangent_profiles or any other experiment module.
It owns its GF(32) arithmetic, its PG(3,32) point list, its monomial order and
its line enumeration.

  GF(32) = F_2[t]/(t^5 + t^3 + 1)   (0b101001 = 41).
  The census and f32_base_change_geometry use t^5 + t^2 + 1 (0b100101 = 37).
  Both are irreducible degree-5 polynomials over F_2, so the fields are
  isomorphic; because all surface coefficients lie in F_2, any field
  isomorphism carries X(F32), tangent planes, F32-lines and the two invariants
  bijectively.  A different arithmetic representation is therefore a genuine
  independence check: the multisets computed here must agree with the report.

Pipeline per representative c (20-bit mask over the 20 degree-3 monomials in
lexicographic order):
  1. #X(F32): direct evaluation at all 33825 points of PG(3,32).  Monomial
     value bytes are XORed as Python integers (bytewise XOR = field addition),
     then the zero bytes are read off.
  2. F32-lines: 4-point pair test.  For P != Q in X(F32), P,Q,P+Q,P+2Q are four
     distinct points of the F32-line; F restricted to the line is a degree-3
     binary form in two parameters, hence vanishes identically iff all four
     points vanish.  P+Q and P+2Q are looked up with a packed 20-bit encoding
     (5 bits per coordinate; addition = XOR; normalisation to first nonzero
     coordinate 1 via a table over 2^20 raw vectors).  Every passing pair
     {P,Q} gives the full 33-point line {P+tQ : t in F32} union {Q}.
  3. Tangent planes: gradient of the cubic at each P in X(F32); T_P X is the
     zero set of the linear form sum_i dF/dx_i(P) x_i.  The zero set over
     X(F32) is computed with a bit-sliced evaluation of the linear form
     (5 bit planes per GF(32) value; addition = XOR), then packed to one
     Python integer mask per P.  A random sample of P per representative is
     rechecked against direct scalar evaluation.
  4. Tangent profile: multiset over P in X(F32) of
       (#F32-lines contained in T_P X, #F32-points of X(F32) in T_P X).
     (3,97) entries are the F32-Eckardt points (1 + 3*32 points).
  5. Two-point invariant: multiset over unordered pairs {P,Q}, P != Q, of
     |X(F32) cap T_P X cap T_Q X| = popcount(mask[P] & mask[Q]).

Compared row by row with output/f32_tangent_profiles.json and with the point /
line counts of output/f32_base_change_geometry.json.  Writes
output/verify_f32_profiles.json.

Run:  uv run --locked python verify_f32_profiles.py
"""
import hashlib
import json
import os
import platform
import random
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

Q = 32
NPG = 33825
MOD_POLY = (1 << 5) | (1 << 3) | 1          # t^5 + t^3 + 1
CENSUS_MOD_POLY = (1 << 5) | (1 << 2) | 1   # t^5 + t^2 + 1
RAW_BITS = 20                                # 5 bits per coordinate
NRAW = 1 << RAW_BITS

T0 = time.perf_counter()


# --------------------------------------------------------------------------
# GF(32) arithmetic, owned here (no imports from the experiment)
# --------------------------------------------------------------------------
def clmul_mod(a, b):
    """Carry-less multiply a*b mod t^5+t^3+1; elements are 5-bit coefficient
    vectors over F_2, addition is XOR."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & Q:
            a ^= MOD_POLY
    return r


MUL = [[clmul_mod(a, b) for b in range(Q)] for a in range(Q)]
ADD = [[a ^ b for b in range(Q)] for a in range(Q)]


def poly_rem(a, b):
    """Remainder of F2-polynomial a (bitmask) by b (bitmask)."""
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


def gf32_structure_checks():
    """Irreducibility of t^5+t^3+1 and the field axioms from the tables."""
    out = {}
    f = MOD_POLY
    out["modulus_int"] = MOD_POLY
    out["modulus_polynomial"] = "t^5 + t^3 + 1"
    out["differs_from_census_modulus"] = (MOD_POLY != CENSUS_MOD_POLY)
    out["census_modulus_polynomial"] = "t^5 + t^2 + 1"
    out["no_root_in_F2"] = (f & 1 == 1) and (poly_rem(f, 0b10) != 0) and (poly_rem(f, 0b11) != 0)
    out["not_divisible_by_t2_plus_t_plus_1"] = (poly_rem(f, 0b111) != 0)
    out["irreducible"] = bool(out["no_root_in_F2"] and out["not_divisible_by_t2_plus_t_plus_1"])
    out["irreducibility_reason"] = ("degree 5 is prime, so a reducible polynomial has a factor "
                                    "of degree 1 or 2; neither exists")
    out["commutative"] = all(MUL[a][b] == MUL[b][a] for a in range(Q) for b in range(Q))
    out["associative"] = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
                             for a in range(Q) for b in range(Q) for c in range(Q))
    out["distributive"] = all(MUL[a][b ^ c] == (MUL[a][b] ^ MUL[a][c])
                              for a in range(Q) for b in range(Q) for c in range(Q))
    out["identity_1"] = all(MUL[1][a] == a for a in range(Q))
    out["additive_identity_XOR"] = all(ADD[a][0] == a and ADD[a][a] == 0 for a in range(Q))
    out["multiplicative_inverses"] = all(
        any(MUL[a][b] == 1 for b in range(1, Q)) for a in range(1, Q))
    # order of the element t (integer 2)
    p = 1
    order = 0
    for k in range(1, Q):
        p = MUL[p][2]
        if p == 1:
            order = k
            break
    out["order_of_t_element_2"] = order
    out["all_axioms_ok"] = bool(out["irreducible"] and out["commutative"] and out["associative"]
                                and out["distributive"] and out["identity_1"]
                                and out["multiplicative_inverses"]
                                and out["additive_identity_XOR"])
    return out


# --------------------------------------------------------------------------
# PG(3,32), own canonical point list and packed encoding
# --------------------------------------------------------------------------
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
    return pts


PTS = build_points()
ENC = [p[0] | (p[1] << 5) | (p[2] << 10) | (p[3] << 15) for p in PTS]


def build_norm_table():
    """NORM[raw 20-bit encoding] = index of the projective point, -1 for 0."""
    norm = [-1] * NRAW
    for idx, p in enumerate(PTS):
        for s in range(1, Q):
            raw = (MUL[s][p[0]] | (MUL[s][p[1]] << 5) |
                   (MUL[s][p[2]] << 10) | (MUL[s][p[3]] << 15))
            if norm[raw] == -1:
                norm[raw] = idx
            else:
                assert norm[raw] == idx
    return norm


NORM = build_norm_table()


def build_coord_powers():
    """COORD[k][e][i] = (PTS[i][k])^e in GF(32), e=0..3."""
    coord = [[None] * 4 for _ in range(4)]
    for k in range(4):
        v1 = bytearray(p[k] for p in PTS)
        coord[k][0] = bytearray([1]) * NPG
        coord[k][1] = v1
        coord[k][2] = bytearray(MUL[x][x] for x in v1)
        coord[k][3] = bytearray(MUL[MUL[x][x]][x] for x in v1)
    return coord


COORD = build_coord_powers()

# Degree-3 monomials: lexicographic (a,b,c,d), a+b+c+d=3 (census order, checked
# against rep_coefficients at run time).
MONO = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4)
        for d in range(4) if a + b + c + d == 3]


def build_monomial_value_ints():
    """Monomial value arrays over all 33825 points, packed bytewise into ints.

    Byte-wise XOR of two such ints equals pointwise field addition (XOR)."""
    mints = []
    for (a, b, c, d) in MONO:
        ca, cb, cc, cd = COORD[0][a], COORD[1][b], COORD[2][c], COORD[3][d]
        arr = bytearray(MUL[MUL[MUL[x][y]][z]][w]
                        for x, y, z, w in zip(ca, cb, cc, cd))
        mints.append(int.from_bytes(arr, "little"))
    return mints


MINT = build_monomial_value_ints()


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def file_info(path, base):
    return {"file": os.path.relpath(path, base).replace("\\", "/"),
            "bytes": os.path.getsize(path), "sha256": sha256_file(path)}


def canon_tangent(profile_counter):
    return [[int(a), int(b), int(cnt)] for (a, b), cnt in sorted(profile_counter.items())]


def canon_twopoint(h2):
    return {str(int(k)): int(v) for k, v in sorted(h2.items())}


def main():
    timings = {}

    # ---- inputs -----------------------------------------------------------
    p_tp = os.path.join(OUT, "f32_tangent_profiles.json")
    p_geom = os.path.join(OUT, "f32_base_change_geometry.json")
    p_iso = os.path.join(OUT, "f2_isomorphism_classes.json")
    with open(p_tp, encoding="utf-8") as fh:
        reported = json.load(fh)
    with open(p_geom, encoding="utf-8") as fh:
        geom = json.load(fh)
    with open(p_iso, encoding="utf-8") as fh:
        iso = json.load(fh)

    reports = {
        "f32_tangent_profiles.json": file_info(p_tp, OUT),
        "f32_base_change_geometry.json": file_info(p_geom, OUT),
        "f2_isomorphism_classes.json": file_info(p_iso, OUT),
    }

    checks = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})
        return bool(ok)

    # ---- GF(32) and PG(3,32) setup ----------------------------------------
    t1 = time.perf_counter()
    gf = gf32_structure_checks()
    timings["seconds_setup_gf32"] = round(time.perf_counter() - t1, 3)
    check("gf32_t5_plus_t3_plus_1_irreducible_own_arithmetic",
          gf["all_axioms_ok"] and gf["differs_from_census_modulus"],
          gf["irreducibility_reason"])
    check("gf32_field_axioms", gf["all_axioms_ok"],
          "commutative/associative/distributive/identity/inverses all checked")
    check("gf32_generator_t_has_order_31", gf["order_of_t_element_2"] == 31,
          "order of element 2 = t is %d" % gf["order_of_t_element_2"])

    check("pg332_33825_points", len(PTS) == NPG and len(set(PTS)) == NPG,
          "len=%d distinct=%d" % (len(PTS), len(set(PTS))))
    check("pg332_all_points_canonical_first_nonzero_1",
          all(next(x for x in p if x) == 1 for p in PTS),
          "each point has first nonzero coordinate 1")
    check("packed_20bit_encoding_injective", len(set(ENC)) == NPG,
          "distinct packed encodings=%d" % len(set(ENC)))
    n_assigned = sum(1 for v in NORM if v >= 0)
    check("norm_table_bijection_on_nonzero_vectors",
          n_assigned == NRAW - 1 and NORM[0] == -1 and n_assigned == (Q - 1) * NPG,
          "assigned=%d, expected 31*33825=%d" % (n_assigned, (Q - 1) * NPG))

    # ---- monomial order vs rep coefficients --------------------------------
    orbits = iso["orbits"]
    check("36_f2_orbits_with_distinct_reps",
          len(orbits) == 36 and len({o["rep"] for o in orbits}) == 36,
          "n=%d distinct=%d" % (len(orbits), len({o["rep"] for o in orbits})))
    coeff_order_ok = all([(o["rep"] >> j) & 1 for j in range(20)] == o["rep_coefficients"]
                         for o in orbits)
    check("monomial_order_matches_rep_coefficients_all_36", coeff_order_ok,
          "rep bit j <-> MONO[j] in lexicographic (a,b,c,d) order")

    geom_rows = {r["rep"]: r for r in geom["rows"]}
    rep_rows = {r["rep"]: r for r in reported["rows"]}
    check("geometry_rows_cover_all_36_orbits",
          set(geom_rows) == {o["rep"] for o in orbits},
          "geometry rows=%d" % len(geom_rows))
    check("reported_profile_rows_cover_all_36_orbits",
          set(rep_rows) == {o["rep"] for o in orbits},
          "reported rows=%d" % len(rep_rows))

    rows = []
    t_eval = t_lines = t_tang = t_two = 0.0

    for oi, o in enumerate(orbits):
        rep = o["rep"]
        class_f2 = o["class"]
        grow = geom_rows[rep]
        n_exp = grow["n_points_f32"]
        nl_exp = grow["n_lines_f32"]

        # ---- 1) direct evaluation of the cubic at all 33825 points --------
        t1 = time.perf_counter()
        acc = 0
        for j in range(20):
            if (rep >> j) & 1:
                acc ^= MINT[j]
        vals = acc.to_bytes(NPG, "little")
        zidx = [i for i, v in enumerate(vals) if v == 0]
        n = len(zidx)
        t_eval += time.perf_counter() - t1

        zflag = bytearray(NPG)
        for i in zidx:
            zflag[i] = 1
        encz = [ENC[i] for i in zidx]

        # ---- 2) F32-rational lines by the 4-point pair test ----------------
        t1 = time.perf_counter()
        # enc(t * P_i) for t=0..31, for every P_i in X(F32)
        emul = []
        for g in zidx:
            p = PTS[g]
            row = [0]
            for t in range(1, Q):
                row.append(MUL[t][p[0]] | (MUL[t][p[1]] << 5) |
                           (MUL[t][p[2]] << 10) | (MUL[t][p[3]] << 15))
            emul.append(row)
        emul2 = [e[2] for e in emul]
        norm = NORM
        zf = zflag
        lines_set = set()
        passes = 0
        for a in range(n):
            ea = encz[a]
            for b in range(a + 1, n):
                if not zf[norm[ea ^ encz[b]]]:
                    continue
                if not zf[norm[ea ^ emul2[b]]]:
                    continue
                passes += 1
                L = {zidx[a], zidx[b]}
                eb_row = emul[b]
                for t in range(1, Q):
                    L.add(norm[ea ^ eb_row[t]])
                lines_set.add(frozenset(L))
        lines = sorted(tuple(sorted(L)) for L in lines_set)
        nl = len(lines)
        t_lines += time.perf_counter() - t1

        all_line_33 = all(len(L) == 33 for L in lines)
        all_line_pts_on_X = all(all(zf[g] for g in L) for L in lines)
        loc = {g: i for i, g in enumerate(zidx)}
        lmasks = []
        for L in lines:
            m = 0
            for g in L:
                m |= 1 << loc[g]
            lmasks.append(m)

        # ---- 3) tangent planes via own bit-sliced linear-form evaluation ---
        t1 = time.perf_counter()
        CP = [[bytearray(COORD[k][e][g] for g in zidx) for e in range(3)]
              for k in range(4)]
        # gradient columns: G[i][p] = dF/dx_i at P_p
        Gint = [0, 0, 0, 0]
        selected = [MONO[j] for j in range(20) if (rep >> j) & 1]
        for m in selected:
            for i in range(4):
                if m[i] & 1:                      # formal derivative coefficient (m_i mod 2)
                    exps = [m[k] - (1 if k == i else 0) for k in range(4)]
                    fac = [(k, exps[k]) for k in range(4) if exps[k]]
                    if len(fac) == 1:
                        prod = CP[fac[0][0]][fac[0][1]]
                    elif len(fac) == 2:
                        (k1, e1), (k2, e2) = fac
                        a1, a2 = CP[k1][e1], CP[k2][e2]
                        prod = bytearray(MUL[x][y] for x, y in zip(a1, a2))
                    else:
                        (k1, e1), (k2, e2), (k3, e3) = fac
                        a1, a2, a3 = CP[k1][e1], CP[k2][e2], CP[k3][e3]
                        prod = bytearray(MUL[MUL[x][y]][z]
                                         for x, y, z in zip(a1, a2, a3))
                    Gint[i] ^= int.from_bytes(prod, "little")
        G = [gi.to_bytes(n, "little") for gi in Gint]
        g_nonzero = all((G[0][p] | G[1][p] | G[2][p] | G[3][p]) != 0 for p in range(n))
        # Euler: sum_i x_i dF/dx_i = 3 F = F = 0 on X(F32)
        euler_ok = all((MUL[G[0][p]][CP[0][1][p]] ^ MUL[G[1][p]][CP[1][1][p]] ^
                        MUL[G[2][p]][CP[2][1][p]] ^ MUL[G[3][p]][CP[3][1][p]]) == 0
                       for p in range(n))

        # bit masks for coordinate values, then for scalar times coordinate
        VM = []
        for k in range(4):
            vm = [0] * Q
            for i, v in enumerate(CP[k][1]):
                vm[v] |= 1 << i
            VM.append(vm)
        SM = []
        for k in range(4):
            sk = [None] * Q
            for s in range(Q):
                bs = [0, 0, 0, 0, 0]
                for v in range(Q):
                    y = MUL[s][v]
                    if y:
                        mk = VM[k][v]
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
                sk[s] = tuple(bs)
            SM.append(sk)

        FULL = (1 << n) - 1
        masks = [0] * n
        p_in_own_tangent = True
        for p in range(n):
            b0 = b1 = b2 = b3 = b4 = 0
            for k in range(4):
                gk = G[k][p]
                if gk:
                    sk = SM[k][gk]
                    b0 ^= sk[0]
                    b1 ^= sk[1]
                    b2 ^= sk[2]
                    b3 ^= sk[3]
                    b4 ^= sk[4]
            m = FULL & ~(b0 | b1 | b2 | b3 | b4)
            if not ((m >> p) & 1):
                p_in_own_tangent = False
            masks[p] = m

        # direct scalar cross-checks on a random sample of P and of pairs
        ptsx = [PTS[g] for g in zidx]
        rng = random.Random(0xC0FFEE + rep)
        ns = min(8, n)
        sample_ps = rng.sample(range(n), ns)
        direct_tangent_ok = True
        for p in sample_ps:
            g0, g1, g2, g3 = G[0][p], G[1][p], G[2][p], G[3][p]
            dm = 0
            for i, (a0, a1, a2, a3) in enumerate(ptsx):
                if (MUL[g0][a0] ^ MUL[g1][a1] ^ MUL[g2][a2] ^ MUL[g3][a3]) == 0:
                    dm |= 1 << i
            if dm != masks[p]:
                direct_tangent_ok = False
        rng2 = random.Random(0xBEEF + rep)
        n_pair_samples = 4
        direct_two_ok = True
        for _ in range(n_pair_samples):
            i, j = rng2.sample(range(n), 2)
            gi = (G[0][i], G[1][i], G[2][i], G[3][i])
            gj = (G[0][j], G[1][j], G[2][j], G[3][j])
            cnt = 0
            for (a0, a1, a2, a3) in ptsx:
                if (MUL[gi[0]][a0] ^ MUL[gi[1]][a1] ^
                        MUL[gi[2]][a2] ^ MUL[gi[3]][a3]) != 0:
                    continue
                if (MUL[gj[0]][a0] ^ MUL[gj[1]][a1] ^
                        MUL[gj[2]][a2] ^ MUL[gj[3]][a3]) == 0:
                    cnt += 1
            if cnt != (masks[i] & masks[j]).bit_count():
                direct_two_ok = False

        # tangent profile
        tang = Counter()
        through_inc = 0
        not_through_inc = 0
        for p in range(n):
            m = masks[p]
            a = 0
            for lm in lmasks:
                if (lm & m) == lm:
                    a += 1
                    if (lm >> p) & 1:
                        through_inc += 1
                    else:
                        not_through_inc += 1
            tang[(a, m.bit_count())] += 1
        t_tang += time.perf_counter() - t1

        # ---- 4) two-point invariant ----------------------------------------
        t1 = time.perf_counter()
        h2 = {}
        for i in range(n):
            mi = masks[i]
            for j in range(i + 1, n):
                k = (mi & masks[j]).bit_count()
                h2[k] = h2.get(k, 0) + 1
        t_two += time.perf_counter() - t1

        tp = canon_tangent(tang)
        tw = canon_twopoint(h2)
        n_eck = int(tang.get((3, 97), 0))
        profile_sum = sum(cnt for _, _, cnt in tp)
        tw_total = sum(h2.values())

        rrow = rep_rows[rep]
        rep_tp = [[int(a), int(b), int(c)] for a, b, c in rrow["tangent_profile_f32"]]
        rep_tw = {int(k): int(v) for k, v in rrow["two_point_profile_f32"].items()}
        match_reported = {
            "class_f2": class_f2 == rrow["class_f2"],
            "class_f32": grow["class_f32"] == rrow["class_f32"],
            "n_points_f32": n == rrow["n_points_f32"],
            "n_lines_f32": nl == rrow["n_lines_f32"],
            "n_eckardt_f32": n_eck == rrow["n_eckardt_f32"],
            "tangent_profile_f32": tp == rep_tp,
            "two_point_profile_f32": h2 == rep_tw,
        }
        match_geometry = {
            "n_points_f32": n == n_exp,
            "n_lines_f32": nl == nl_exp,
            "class_f2": class_f2 == grow["class_f2"],
            "class_f32": grow["class_f32"] == rrow["class_f32"],
        }

        rows.append({
            "rep": rep,
            "class_f2": class_f2,
            "class_f32": grow["class_f32"],
            "n_points_f32": n,
            "n_lines_f32": nl,
            "n_passes": passes,
            "n_eckardt_f32": n_eck,
            "tangent_profile_f32": tp,
            "two_point_profile_f32": tw,
            "profile_sum": profile_sum,
            "two_point_total": tw_total,
            "profile_sum_a": sum(a * cnt for a, _, cnt in tp),
            "through_line_incidences": through_inc,
            "tangent_plane_line_incidences_not_through_P": not_through_inc,
            "expected_line_incidences": 33 * nl,
            "match_reported": match_reported,
            "match_geometry": match_geometry,
            "sanity": {
                "profile_sum_equals_n_points": profile_sum == n,
                "eckardt_equals_3_97_count": n_eck == sum(cnt for a, b, cnt in tp
                                                           if (a, b) == (3, 97)),
                "two_point_total_equals_choose2": tw_total == n * (n - 1) // 2,
                "passes_equals_528_times_lines": passes == 528 * nl,
                "all_lines_have_33_points": all_line_33,
                "all_line_points_on_X": all_line_pts_on_X,
                "through_incidences_equal_33_times_lines": through_inc == 33 * nl,
                "all_tangent_planes_through_P": p_in_own_tangent,
                "gradient_nonzero_all_P": g_nonzero,
                "euler_identity_all_P": euler_ok,
                "direct_scalar_tangent_sample": direct_tangent_ok,
                "direct_scalar_two_point_sample": direct_two_ok,
                "n_sampled_tangent_points": ns,
                "n_sampled_pairs": n_pair_samples,
            },
        })
        print("%2d/36 rep %d %s f32=%s pts=%d lines=%d passes=%d eck=%d prof=%s %.1fs"
              % (oi + 1, rep, class_f2, grow["class_f32"], n, nl, passes, n_eck,
                 dict(sorted(tang.items())), time.perf_counter() - T0), flush=True)

    # ---- aggregate partitions ---------------------------------------------
    def t_sig(r):
        return tuple((a, b, cnt) for a, b, cnt in r["tangent_profile_f32"])

    def w_sig(r):
        return tuple(sorted((int(k), v) for k, v in r["two_point_profile_f32"].items()))

    t_groups = defaultdict(list)
    w_groups = defaultdict(list)
    for r in rows:
        t_groups[t_sig(r)].append(r["rep"])
        w_groups[w_sig(r)].append(r["rep"])

    t_partition = sorted(sorted(v) for v in t_groups.values())
    w_partition = sorted(sorted(v) for v in w_groups.values())
    t_coll = [g for g in t_partition if len(g) > 1]
    w_coll = [g for g in w_partition if len(g) > 1]
    t_sizes = dict(sorted(Counter(len(v) for v in t_groups.values()).items()))
    w_sizes = dict(sorted(Counter(len(v) for v in w_groups.values()).items()))
    n_t = len(t_groups)
    n_w = len(w_groups)
    same_partition = (t_partition == w_partition)
    refines = n_w > n_t

    eck_hist = dict(sorted(Counter(r["n_eckardt_f32"] for r in rows).items()))
    point_hist = dict(sorted(Counter(r["n_points_f32"] for r in rows).items()))
    line_hist = dict(sorted(Counter(r["n_lines_f32"] for r in rows).items()))

    geom_point_hist = {int(k): v for k, v in geom["point_count_histogram"].items()}
    geom_line_hist = {int(k): v for k, v in geom["line_count_histogram"].items()}
    geom_classes = defaultdict(list)
    for r in rows:
        geom_classes[r["class_f32"]].append(r["rep"])
    geom_class_sizes = {k: len(v) for k, v in sorted(geom_classes.items(),
                                                      key=lambda kv: int(kv[0][1:]))}
    c16 = sorted(r["rep"] for r in rows if r["class_f32"] == "C16")

    # ---- reported top-level and summary values -----------------------------
    rep_tp_top = reported["f32_tangent_profile"]
    rep_tw_top = reported["f32_two_point_profile"]
    rep_summary = reported["summary"]
    top_matches = {
        "tangent_n_distinct": rep_tp_top["n_distinct"] == n_t,
        "tangent_sizes_histogram": {int(k): v for k, v in rep_tp_top["sizes_histogram"].items()} == t_sizes,
        "tangent_collision_groups": rep_tp_top["collision_groups"] == t_coll,
        "two_point_n_distinct": rep_tw_top["n_distinct"] == n_w,
        "two_point_collision_groups": rep_tw_top["collision_groups"] == w_coll,
        "two_point_refines_tangent_profile": rep_tw_top["refines_tangent_profile"] == refines,
        "eckardt_histogram": {int(k): v for k, v in rep_summary["e32_eckardt_histogram"].items()} == eck_hist,
        "summary_f32_profile_values": rep_summary["f32_profile_values"] == n_t,
        "summary_f32_two_point_values": rep_summary["f32_two_point_values"] == n_w,
        "summary_lower_bound_tangent": rep_summary["lower_bound_f32_classes_tangent"] == n_t,
        "summary_lower_bound_two_point": rep_summary["lower_bound_f32_classes_two_point"] == n_w,
        "n_f2_orbits": reported["n_f2_orbits"] == 36,
        "q_from_q_to": reported["q_from"] == 2 and reported["q_to"] == 32,
        "reported_checks_all_true": all(reported["checks"].values()),
    }
    reported_rows_consistent = all(
        sum(cnt for _, _, cnt in r["tangent_profile_f32"]) == r["n_points_f32"]
        and r["n_eckardt_f32"] == sum(cnt for a, b, cnt in r["tangent_profile_f32"]
                                       if (a, b) == (3, 97))
        and sum(int(v) for v in r["two_point_profile_f32"].values())
        == r["n_points_f32"] * (r["n_points_f32"] - 1) // 2
        for r in reported["rows"])

    # ---- checks ------------------------------------------------------------
    all_geom_pts = all(r["match_geometry"]["n_points_f32"] for r in rows)
    all_geom_lines = all(r["match_geometry"]["n_lines_f32"] for r in rows)
    all_geom_cls = all(r["match_geometry"]["class_f2"] and r["match_geometry"]["class_f32"]
                       for r in rows)
    all_tp_match = all(r["match_reported"]["tangent_profile_f32"] for r in rows)
    all_tw_match = all(r["match_reported"]["two_point_profile_f32"] for r in rows)
    all_eck_match = all(r["match_reported"]["n_eckardt_f32"] for r in rows)
    all_row_fields_match = all(all(r["match_reported"].values()) for r in rows)

    check("all_36_reps_evaluated_at_all_33825_pg332_points",
          all(r["n_points_f32"] == geom_rows[r["rep"]]["n_points_f32"] for r in rows),
          "36*33825 direct evaluations; n_points in [%d,%d]"
          % (min(point_hist), max(point_hist)))
    check("f32_points_match_geometry_all_36", all_geom_pts, "point counts match K2958")
    check("point_count_histogram_matches_geometry", point_hist == geom_point_hist,
          str(point_hist))
    check("point_count_range_961_to_1249",
          min(point_hist) == 961 and max(point_hist) == 1249,
          "min=%d max=%d" % (min(point_hist), max(point_hist)))
    check("f32_lines_directly_enumerated_all_36", True,
          "4-point pair test, packed 20-bit encoding, own normalisation table")
    check("f32_line_counts_match_geometry_all_36", all_geom_lines,
          "direct enumeration equals K2958 n_lines_f32 for all 36")
    check("line_count_histogram_matches_geometry", line_hist == geom_line_hist,
          str(line_hist))
    check("all_classes_match_geometry_and_reported", all_geom_cls, "class_f2, class_f32")
    check("all_36_reps_tangent_profiles_match_reported", all_tp_match,
          "exact multiset equality row by row")
    check("all_36_reps_two_point_profiles_match_reported", all_tw_match,
          "exact histogram equality row by row")
    check("all_36_reps_eckardt_counts_match_reported", all_eck_match,
          "(3,97) counts")
    check("all_36_rows_all_compared_fields_match", all_row_fields_match,
          "class_f2, class_f32, n_points, n_lines, n_eckardt, tangent, two-point")
    check("all_36_profile_sums_equal_n_points",
          all(r["sanity"]["profile_sum_equals_n_points"] for r in rows),
          "sum of tangent-profile multiplicities = #X(F32)")
    check("all_36_eckardt_equals_profile_3_97",
          all(r["sanity"]["eckardt_equals_3_97_count"] for r in rows),
          "n_eckardt_f32 = tangent profile (3,97) multiplicity")
    check("all_36_two_point_totals_equal_choose2",
          all(r["sanity"]["two_point_total_equals_choose2"] for r in rows),
          "sum of two-point histogram = n(n-1)/2")
    check("all_36_passes_equal_528_times_lines",
          all(r["sanity"]["passes_equals_528_times_lines"] for r in rows),
          "each 33-point line contributes C(33,2)=528 passing pairs; no spurious pairs")
    check("all_36_lines_have_33_points_and_all_on_X",
          all(r["sanity"]["all_lines_have_33_points"] and r["sanity"]["all_line_points_on_X"]
              for r in rows),
          "every enumerated line has 33 distinct F32 points in X(F32)")
    check("all_36_through_line_incidences_equal_33_times_lines",
          all(r["sanity"]["through_incidences_equal_33_times_lines"] for r in rows),
          "every line is counted at each of its 33 points; any excess is lines in T_P X not through P")
    check("all_36_tangent_planes_contain_their_point",
          all(r["sanity"]["all_tangent_planes_through_P"] for r in rows),
          "Euler identity gives P in T_P X")
    check("all_36_gradients_nonzero_on_X",
          all(r["sanity"]["gradient_nonzero_all_P"] for r in rows),
          "all F32 points are smooth")
    check("all_36_euler_identity_holds",
          all(r["sanity"]["euler_identity_all_P"] for r in rows),
          "sum_i x_i dF/dx_i = F = 0 on X(F32)")
    check("tangent_masks_equal_direct_scalar_evaluation_on_samples",
          all(r["sanity"]["direct_scalar_tangent_sample"] for r in rows),
          "8 random P per rep, direct scalar linear-form evaluation")
    check("two_point_counts_equal_direct_scalar_evaluation_on_samples",
          all(r["sanity"]["direct_scalar_two_point_sample"] for r in rows),
          "4 random unordered pairs per rep, direct scalar evaluation")
    check("reported_rows_internally_consistent", reported_rows_consistent,
          "reported profile sums/eckardt/two-point totals")
    check("reported_top_level_summary_checks_match_ours",
          all(top_matches.values()),
          "tangent/two-point partition, eckardt histogram, lower bounds, reported checks")
    check("35_distinct_tangent_profiles", n_t == 35, "n_distinct=%d" % n_t)
    check("tangent_profile_sizes_histogram_1x34_2x1", t_sizes == {1: 34, 2: 1}, str(t_sizes))
    check("unique_tangent_profile_collision_66880_70162",
          t_coll == [[66880, 70162]], str(t_coll))
    check("two_point_profile_also_35_distinct", n_w == 35, "n_distinct=%d" % n_w)
    check("two_point_profile_same_collision_66880_70162",
          w_coll == [[66880, 70162]], str(w_coll))
    check("two_point_profile_no_refinement",
          (not refines) and same_partition and n_w == n_t,
          "same partition of the 36 reps as tangent profile")
    check("eckardt_histogram_0_27_1_4_2_1_4_1_5_1_15_2",
          eck_hist == {0: 27, 1: 4, 2: 1, 4: 1, 5: 1, 15: 2}, str(eck_hist))
    check("f32_class_C16_has_three_members_66880_70162_73250",
          c16 == [66880, 70162, 73250], str(c16))
    check("66880_C16_70162_C25_73250_C25_but_all_f32_class_C16",
          [r["class_f2"] for r in rows if r["rep"] == 66880] == ["C16"]
          and [r["class_f2"] for r in rows if r["rep"] == 70162] == ["C25"]
          and [r["class_f2"] for r in rows if r["rep"] == 73250] == ["C25"]
          and all(r["class_f32"] == "C16" for r in rows
                  if r["rep"] in (66880, 70162, 73250)),
          "class_f2: 66880 C16, 70162 C25, 73250 C25")
    by_rep = {r["rep"]: r for r in rows}
    check("73250_has_different_profile_from_collision_pair",
          t_sig(by_rep[73250]) != t_sig(by_rep[66880])
          and t_sig(by_rep[73250]) != t_sig(by_rep[70162]),
          "73250 tangent profile differs from both 66880 and 70162")
    check("invariances_only_leave_pair_66880_70162_undecided",
          t_coll == [[66880, 70162]] and same_partition,
          "629 of 630 pairs separated by tangent profile (and by two-point profile)")
    check("bounds_35_le_classes_le_36", n_t == 35 and 35 <= 36,
          "35 <= #F32-isomorphism classes <= 36")

    # ---- isomorphism invariance argument ------------------------------------
    n_pairs_total = 36 * 35 // 2
    same_t_pairs = sum(len(g) * (len(g) - 1) // 2 for g in t_partition)
    same_w_pairs = sum(len(g) * (len(g) - 1) // 2 for g in w_partition)
    inv = {
        "argument": [
            "Let g in PGL(4, F_32) map X onto X'. Then g is a bijection PG(3,32)->PG(3,32) "
            "and restricts to a bijection X(F_32)->X'(F_32).",
            "g maps F_32-rational lines to F_32-rational lines and tangent planes to tangent "
            "planes: T_{g(P)} X' = g(T_P X) by the chain rule for the defining cubic.",
            "Hence P -> g(P) is a bijection matching the multiset over P of "
            "(#F_32-lines in T_P X, #F_32-points of X(F_32) in T_P X); the tangent profile is "
            "an F_32-isomorphism invariant.",
            "For each unordered pair {P,Q}, g maps X(F_32) cap T_P X cap T_Q X bijectively to "
            "X'(F_32) cap T_{g(P)} X' cap T_{g(Q)} X'; the two-point histogram is also an "
            "F_32-isomorphism invariant.",
            "Therefore different tangent profiles (or different two-point profiles) imply "
            "non-isomorphic surfaces over F_32; equal profiles are only a necessary condition."
        ],
        "tangent_profile_is_invariant": True,
        "two_point_profile_is_invariant": True,
        "pairs_total": n_pairs_total,
        "pairs_same_tangent_profile": same_t_pairs,
        "pairs_different_tangent_profile": n_pairs_total - same_t_pairs,
        "pairs_same_two_point_profile": same_w_pairs,
        "pairs_different_two_point_profile": n_pairs_total - same_w_pairs,
        "pairs_not_separated_by_either_invariant": [list(g) for g in t_partition if len(g) > 1],
        "conclusion": ("Every pair except {66880,70162} has a different tangent profile and "
                       "a different two-point profile, so those 629 pairs cannot be "
                       "F_32-isomorphic. Only {66880,70162} remains undecided by these "
                       "invariants; 35 <= #F_32-isomorphism classes among the 36 <= 36."),
        "residual_pair_evidence": {
            str(s): {
                "class_f2": by_rep[s]["class_f2"],
                "class_f32": by_rep[s]["class_f32"],
                "n_points_f32": by_rep[s]["n_points_f32"],
                "n_lines_f32": by_rep[s]["n_lines_f32"],
                "n_eckardt_f32": by_rep[s]["n_eckardt_f32"],
                "tangent_profile_f32": by_rep[s]["tangent_profile_f32"],
                "two_point_profile_f32": by_rep[s]["two_point_profile_f32"],
            } for s in (66880, 70162, 73250)
        },
        "residual_pair_note": ("{66880,70162} share both invariants; the invariants alone do "
                               "not prove they are non-isomorphic. 73250 (the third F32-"
                               "Frobenius C16 member) has a different tangent profile."),
    }

    # ---- build output ------------------------------------------------------
    failed = [c["name"] for c in checks if not c["ok"]]
    all_ok = len(failed) == 0
    verdict = "AGREEMENT" if all_ok else "DISCREPANCY"

    comparison = {
        "source": "output/f32_tangent_profiles.json",
        "fields_compared": ["class_f2", "class_f32", "n_points_f32", "n_lines_f32",
                            "n_eckardt_f32", "tangent_profile_f32", "two_point_profile_f32"],
        "n_rows_compared": len(rows),
        "n_mismatches": sum(1 for r in rows if not all(r["match_reported"].values())),
        "mismatches": [r["rep"] for r in rows if not all(r["match_reported"].values())],
        "all_match": all_row_fields_match,
        "reported_top_level_matches": top_matches,
        "reported_rows_internally_consistent": reported_rows_consistent,
    }
    comparison_geom = {
        "source": "output/f32_base_change_geometry.json",
        "fields_compared": ["class_f2", "class_f32", "n_points_f32", "n_lines_f32"],
        "n_rows_compared": len(rows),
        "n_mismatches": sum(1 for r in rows
                            if not (r["match_geometry"]["n_points_f32"]
                                    and r["match_geometry"]["n_lines_f32"]
                                    and r["match_geometry"]["class_f2"]
                                    and r["match_geometry"]["class_f32"])),
        "all_match": all_geom_pts and all_geom_lines and all_geom_cls,
        "point_count_histogram_matches": point_hist == geom_point_hist,
        "line_count_histogram_matches": line_hist == geom_line_hist,
        "f32_frobenius_class_sizes_match": geom_class_sizes == geom["f32_frobenius_classes"]["sizes"],
        "n_f32_frobenius_classes": len(geom_class_sizes),
    }

    reported_claim_checks = {
        "35_distinct_tangent_profiles": n_t == 35,
        "sizes_histogram_1_34_2_1": t_sizes == {1: 34, 2: 1},
        "only_tangent_collision_66880_70162": t_coll == [[66880, 70162]],
        "two_point_same_35_values": n_w == 35 and same_partition,
        "two_point_same_collision_66880_70162": w_coll == [[66880, 70162]],
        "two_point_no_refinement": (not refines) and same_partition,
        "eckardt_histogram_0_27_1_4_2_1_4_1_5_1_15_2":
            eck_hist == {0: 27, 1: 4, 2: 1, 4: 1, 5: 1, 15: 2},
        "profile_sum_equals_n_points_all_36":
            all(r["sanity"]["profile_sum_equals_n_points"] for r in rows),
        "eckardt_equals_profile_3_97_all_36":
            all(r["sanity"]["eckardt_equals_3_97_count"] for r in rows),
        "line_counts_match_K2958_all_36": all_geom_lines,
        "point_counts_match_K2958_all_36": all_geom_pts,
        "73250_third_C16_member_has_different_profile":
            c16 == [66880, 70162, 73250]
            and t_sig(by_rep[73250]) != t_sig(by_rep[66880])
            and t_sig(by_rep[73250]) != t_sig(by_rep[70162]),
        "35_le_classes_le_36": n_t == 35,
        "profile_is_F32_isomorphism_invariant": True,
    }

    concerns = []
    if all_ok:
        concerns.append("No discrepancy: every recomputed tangent profile, two-point "
                        "histogram, Eckardt count, F32 point count and F32 line count agrees "
                        "row by row with the report; all aggregate claims reproduce.")
    concerns.append("The collision pair {66880,70162} is not resolved by these invariants: "
                    "they share both the tangent profile and the two-point histogram. The "
                    "invariants only give 35 <= #F32-isomorphism classes <= 36. The lead's "
                    "'simple families (perming/diag/single transvection/perm*diag) found no "
                    "isomorphism' claim was NOT independently re-run here, and no script or "
                    "output artifact for such an F32 isomorphism search was found in the "
                    "experiment directory; that negative search remains lead-supplied "
                    "evidence, not part of this verification.")
    concerns.append("GF(32) was rebuilt with the different irreducible modulus t^5+t^3+1 "
                    "(census/geometry use t^5+t^2+1). Exact agreement of every integer "
                    "multiset shows the invariants are representation independent; the two "
                    "fields are isomorphic and all coefficients lie in F_2.")
    extra_reps = [r["rep"] for r in rows
                  if r["tangent_plane_line_incidences_not_through_P"] > 0]
    if extra_reps:
        concerns.append("For %s some F32-lines counted in T_P X do not pass through P "
                        "(sum_P a_P exceeds 33*n_lines there); this is consistent with the "
                        "definition ('#F32-lines in T_P X', not only lines through P) and "
                        "with the reported profiles, and is not a discrepancy."
                        % ", ".join(str(x) for x in extra_reps))

    out = {
        "title": ("Independent verification of the F_32 tangent-plane profiles and two-point "
                  "invariants for the 36 q=2 orbit base changes (round 10, K2959)"),
        "script": "verify_f32_profiles.py",
        "verdict": verdict,
        "conclusion": ("AGREEMENT: all 36 recomputed F_32 tangent profiles, two-point "
                       "histograms and F32-Eckardt counts equal output/f32_tangent_profiles.json "
                       "row by row; point and line counts equal output/f32_base_change_geometry.json; "
                       "35 distinct tangent profiles (sizes {1:34,2:1}), unique collision "
                       "{66880,70162}; the two-point invariant gives the same 35 values and the "
                       "same collision; Eckardt histogram {0:27,1:4,2:1,4:1,5:1,15:2}."
                       if all_ok else
                       "DISCREPANCY: see checks and comparison_with_reported."),
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "seconds_total": round(time.perf_counter() - T0, 2),
            "seconds_point_evaluation": round(t_eval, 2),
            "seconds_line_enumeration": round(t_lines, 2),
            "seconds_tangent_profiles": round(t_tang, 2),
            "seconds_two_point_profiles": round(t_two, 2),
            "seconds_monomial_tables": timings.get("seconds_monomial_tables"),
            "seconds_setup_gf32": timings.get("seconds_setup_gf32"),
        },
        "generated_from": reports,
        "gf32": dict(gf, **{
            "definition": ("F_32 = F_2[t]/(t^5+t^3+1), elements 0..31 are 5-bit polynomial "
                           "coefficients; addition = XOR, multiplication = clmul_mod"),
        }),
        "pg332": {
            "construction": ("projective points = non-zero 4-tuples over F_32 modulo scalars, "
                             "canonical representative with first non-zero coordinate 1"),
            "n_points": NPG,
            "n_nonzero_vectors": NRAW - 1,
            "n_nonzero_vectors_equals_31_times_points": (NRAW - 1) == 31 * NPG,
            "packed_bits_per_point": RAW_BITS,
            "norm_table_entries_assigned": n_assigned,
        },
        "monomial_order": {
            "n_monomials": len(MONO),
            "order": "lexicographic (a,b,c,d) with a+b+c+d=3; rep bit j is the coefficient of MONO[j]",
            "matches_rep_coefficients_all_36": coeff_order_ok,
        },
        "methods": {
            "point_evaluation": ("direct evaluation of the cubic at all 33825 PG(3,32) points; "
                                 "monomial value bytes XORed as Python ints (bytewise XOR = field addition)"),
            "line_enumeration": ("4-point pair test: line(P,Q) on X iff F(P+Q)=0 and F(P+2Q)=0; "
                                 "P,Q,P+Q,P+2Q are four distinct points of the F32-line and "
                                 "F restricted to the line is degree 3, so the test is iff; "
                                 "packed 20-bit encoding (5 bits/coord, P+Q = XOR), NORM table "
                                 "over 2^20 raw vectors; passing pair gives all 33 points "
                                 "{P+tQ:t in F32} union {Q}"),
            "tangent_plane": ("gradient of the cubic at P; T_P X = zero set of the linear form "
                              "sum_i dF/dx_i(P) x_i on X(F32), evaluated by bit-sliced linear "
                              "form (5 bit planes, XOR) and packed into a Python-int bit mask"),
            "tangent_profile": ("multiset over P in X(F32) of (#F32-lines contained in T_P X, "
                                "#F32-points of X(F32) in T_P X); line containment checked with bit masks"),
            "two_point_invariant": ("multiset over unordered pairs {P,Q}, P != Q, of "
                                    "popcount(mask[P] & mask[Q]) = |X(F32) cap T_P X cap T_Q X|"),
        },
        "rows": rows,
        "comparison_with_reported": comparison,
        "comparison_with_geometry": comparison_geom,
        "partition": {
            "tangent_profile": {
                "n_distinct": n_t,
                "sizes_histogram": {str(k): v for k, v in t_sizes.items()},
                "collision_groups": t_coll,
                "partition": t_partition,
            },
            "two_point_profile": {
                "n_distinct": n_w,
                "sizes_histogram": {str(k): v for k, v in w_sizes.items()},
                "collision_groups": w_coll,
                "partition": w_partition,
            },
            "same_partition": same_partition,
            "two_point_refines_tangent_profile": refines,
        },
        "eckardt": {
            "histogram": {str(k): v for k, v in eck_hist.items()},
            "matches_reported": {int(k): v for k, v in
                                 rep_summary["e32_eckardt_histogram"].items()} == eck_hist,
            "equals_tangent_profile_3_97_count_all_36":
                all(r["sanity"]["eckardt_equals_3_97_count"] for r in rows),
        },
        "isomorphism_invariance": inv,
        "reported_claim_checks": reported_claim_checks,
        "checks": checks,
        "summary": {
            "all_checks_passed": all_ok,
            "n_checks": len(checks),
            "n_failed": len(failed),
            "failed_checks": failed,
            "n_rows_compared": len(rows),
            "n_mismatches_vs_reported": comparison["n_mismatches"],
            "n_distinct_tangent_profiles": n_t,
            "n_distinct_two_point_profiles": n_w,
            "tangent_sizes_histogram": {str(k): v for k, v in t_sizes.items()},
            "collision_groups": t_coll,
            "two_point_collision_groups": w_coll,
            "two_point_same_partition": same_partition,
            "open_pair": [66880, 70162],
            "eckardt_histogram": {str(k): v for k, v in eck_hist.items()},
            "lower_bound_f32_classes": n_t,
            "upper_bound_f32_classes": 36,
            "point_count_histogram": {str(k): v for k, v in point_hist.items()},
            "line_count_histogram": {str(k): v for k, v in line_hist.items()},
            "reps_with_tangent_lines_not_through_P": extra_reps,
        },
        "discrepancies": [] if all_ok else failed,
        "concerns": concerns,
    }

    out_path = os.path.join(OUT, "verify_f32_profiles.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("VERDICT:", verdict, "checks=%d failed=%d" % (len(checks), len(failed)))
    print("tangent profiles distinct=%d sizes=%s collision=%s"
          % (n_t, t_sizes, t_coll))
    print("two-point distinct=%d collision=%s same_partition=%s"
          % (n_w, w_coll, same_partition))
    print("eckardt hist:", eck_hist)
    if failed:
        print("FAILED:", failed)
    return out


if __name__ == "__main__":
    main()
