"""Independent verification of the round-13 F16-final claims (K2962).

Time-boxed final pass (subagent verifyf16final).  Checks:
  * own GF(16) = F2[x]/(x^4+x+1) (bit arithmetic), compared with census.field(16);
  * own PG(3,16), own cubic Fval/gradient, own F16 line and Eckardt enumeration;
  * the claimed explicit isomorphism 66880 -> 66882:
      lambda=10, c2=9, r1=r2=3, Q=[30,417,2721,273],
      M=[[12,4,10,3],[0,0,3,14],[13,13,5,8],[0,0,8,8]];
    homogeneous identity on all 4369 PG points, inverse direction, M invertible,
    bijection on X(F16) (369 points), 27 lines -> 27 lines, 45 Eckardt -> 45;
  * search logic: projective basis, ratio rule from the 3-point coordinate set,
    c2 linear tangent-plane condition (ga + c2 gb = 0, gb != 0), necessity via
    the gradient identity grad_T(Q0) M = lambda grad_S(P0), enumeration counts;
    the candidate-9 audit replay (solver helpers only; writes to a temp dir);
  * F16 geometry facts for 66880 and 66882: 369 points, 27 lines, 45 Eckardt,
    5 Eckardt/line, 10 line-neighbours/line, 135 intersecting pairs of 351,
    216 skew pairs, 5 common transversals per skew pair, tangent profile
    [[1,33,324],[3,49,45]], two-point histogram {1:12960,2:5184,3:46080,17:3672};
  * K2956 partitions recomputed from the stored 36 geometry rows: 21 tangent
    profile values, 22 two-point values; on the 22 final classes the only
    profile collision is {73248} vs {73250}, two-point separates all 22;
  * K2957 23 classes -> merge [66880,66881] and [66882,66891] -> 22 classes
    = 9 merged groups + 13 singletons; final JSON class list agrees.

LIMITATION (time-boxed): the per-row tangent profiles / two-point histograms
of the other 34 reps were not re-evaluated from their cubic forms here; the
partition statements are recomputed from the K2956 geometry rows (and their
internal sums checked).  All 66880/66882 geometry and the isomorphism are
computed from scratch.  Candidate-9 audit replays the solver's own enumeration
order (helpers imported only for that audit; the mathematical checks above do
not use solver arithmetic).

Writes only output/verify_f16_final.json.
"""
import contextlib
import hashlib
import io
import json
import os
import sys
import tempfile
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
T0 = time.time()
CHECKS = []


def check(name, ok, detail=""):
    ok = bool(ok)
    CHECKS.append({"name": name, "ok": ok, "detail": str(detail)})
    return ok


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# 1. Own GF(16): F2[x]/(x^4+x+1), elements low-degree-first bit vectors.
# ---------------------------------------------------------------------------
def gf_mul(a, b):
    r = 0
    for i in range(4):
        if (b >> i) & 1:
            r ^= a << i
    for d in range(6, 3, -1):
        if (r >> d) & 1:
            r ^= 0b10011 << (d - 4)
    return r


ADD = [[a ^ b for b in range(16)] for a in range(16)]
MUL = [[gf_mul(a, b) for b in range(16)] for a in range(16)]
INV = [0] * 16
for a in range(1, 16):
    INV[a] = next(b for b in range(1, 16) if MUL[a][b] == 1)

field_ok = (
    len(INV) == 16
    and all(a == 0 or MUL[a][INV[a]] == 1 for a in range(16))
    and all(MUL[a][b] == MUL[b][a] for a in range(16) for b in range(16))
    and all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
            for a in range(16) for b in range(16) for c in range(16))
    and all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]]
            for a in range(16) for b in range(16) for c in range(16))
    and all(MUL[a][1] == a for a in range(16))
)
check("field_own_axioms", field_ok,
      "own tables: comm/assoc/distrib, 15 inverses, unit; x^4+x+1 bit arithmetic")

import census  # noqa: E402
CF = census.field(16)
mod_ok = list(CF.modulus) == [1, 1, 0, 0, 1]
tables_ok = all(CF.add(a, b) == ADD[a][b] and CF.mul(a, b) == MUL[a][b]
                for a in range(16) for b in range(16))
check("field_encoding_matches_census_field16", mod_ok and tables_ok,
      "census.field(16).modulus=%s (low-first x^4+x+1); all 256 add/mul pairs equal"
      % ([1, 1, 0, 0, 1],))


# ---------------------------------------------------------------------------
# 2. Own PG(3,16) and cubic evaluation.
# ---------------------------------------------------------------------------
PTS = sorted(set(
    [(1, b, c, d) for b in range(16) for c in range(16) for d in range(16)]
    + [(0, 1, c, d) for c in range(16) for d in range(16)]
    + [(0, 0, 1, d) for d in range(16)]
    + [(0, 0, 0, 1)]))
PTIDX = {p: i for i, p in enumerate(PTS)}
NP = len(PTS)
check("pg316_4369_canonical_points", NP == 4369 and len(PTIDX) == 4369,
      "own enumeration: first nonzero coordinate = 1")

MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]
assert len(MONO) == 20


def norm(p):
    for x in p:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in p)
    raise ValueError("zero vector")


def fval(rep, p):
    s = 0
    for i, e in enumerate(MONO):
        if (rep >> i) & 1:
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = MUL[v][p[k]]
            s ^= v
    return s


def grad(rep, p):
    out = []
    for k in range(4):
        s = 0
        for i, e in enumerate(MONO):
            if ((rep >> i) & 1) and (e[k] & 1):
                v = 1
                for kk in range(4):
                    for _ in range(e[kk] - (1 if kk == k else 0)):
                        v = MUL[v][p[kk]]
                s ^= v
        out.append(s)
    return tuple(out)


def dot(a, b):
    s = 0
    for k in range(4):
        s ^= MUL[a[k]][b[k]]
    return s


def matvec(M, p):
    return tuple(dot(M[i], p) for i in range(4))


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
    return [row[4:] for row in a]


def geom(rep):
    fv = [fval(rep, p) for p in PTS]
    xidx = [i for i, v in enumerate(fv) if v == 0]
    xpts = [PTS[i] for i in xidx]
    n = len(xpts)
    loc = {p: i for i, p in enumerate(xpts)}
    # lines: P,Q in X and P+Q, P+2Q in X (degree-3 restriction has 4 roots)
    lineset = set()
    for i in range(n):
        P = xpts[i]
        for j in range(i + 1, n):
            Q = xpts[j]
            s = norm(tuple(P[k] ^ Q[k] for k in range(4)))
            if fv[PTIDX[s]] != 0:
                continue
            q2 = tuple(MUL[2][Q[k]] for k in range(4))
            s2 = norm(tuple(P[k] ^ q2[k] for k in range(4)))
            if fv[PTIDX[s2]] != 0:
                continue
            L = frozenset(
                norm(tuple(P[k] ^ MUL[t][Q[k]] for k in range(4)))
                for t in range(16)) | {Q}
            if len(L) == 17:
                lineset.add(L)
    lines = sorted(lineset, key=lambda L: sorted(L))
    line_idx = [frozenset(loc[p] for p in L) for L in lines]
    lmasks = []
    for L in line_idx:
        m = 0
        for i in L:
            m |= 1 << i
        lmasks.append(m)
    through = [0] * n
    for L in line_idx:
        for i in L:
            through[i] += 1
    # tangent planes and profile
    masks = []
    grads = []
    for p in xpts:
        g = grad(rep, p)
        grads.append(g)
        m = 0
        for i, q in enumerate(xpts):
            if dot(g, q) == 0:
                m |= 1 << i
        masks.append(m)
    tan_lines = [sum(1 for lm in lmasks if (lm & ~masks[i]) == 0)
                 for i in range(n)]
    tang = Counter((tan_lines[i], masks[i].bit_count()) for i in range(n))
    h2 = Counter()
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            h2[(mi & masks[j]).bit_count()] += 1
    eck = sorted(i for i in range(n) if through[i] == 3)
    eck_tan = sorted(i for i in range(n) if (tan_lines[i], masks[i].bit_count()) == (3, 49))
    # line intersection data
    meet = [0] * len(lines)
    inter_pairs = 0
    skew_pairs = []
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            if lines[i] & lines[j]:
                inter_pairs += 1
                meet[i] += 1
                meet[j] += 1
            else:
                skew_pairs.append((i, j))
    trans_hist = Counter()
    for i, j in skew_pairs:
        c = 0
        for k in range(len(lines)):
            if k != i and k != j and (lines[k] & lines[i]) and (lines[k] & lines[j]):
                c += 1
        trans_hist[c] += 1
    return {
        "pts": xpts, "n": n, "lines": lines, "line_idx": line_idx,
        "through": through, "eck": eck, "eck_tan": eck_tan,
        "tang": tang, "h2": h2, "masks": masks, "grads": grads,
        "meet": meet, "inter_pairs": inter_pairs,
        "skew_pairs": len(skew_pairs), "trans_hist": trans_hist,
        "loc": loc,
    }


t_geom = time.time()
GS = geom(66880)
GT = geom(66882)
geom_seconds = round(time.time() - t_geom, 2)


# ---------------------------------------------------------------------------
# 3. Load claimed data.
# ---------------------------------------------------------------------------
search = load("f16_isom_search_66880_66882.json")
final = load("f16_isomorphism_classes_final.json")
k2957 = load("f16_isomorphism_classes.json")
geo = load("f16_base_change_geometry.json")
res = search["result"]
M = res["M"]
lam = res["lambda"]
Q = res["Q"]
r1, r2, c2 = res["r1"], res["r2"], res["c2"]

check("claimed_lambda_c2_r1_r2_Q_M_values",
      lam == 10 and c2 == 9 and r1 == 3 and r2 == 3
      and Q == [30, 417, 2721, 273]
      and M == [[12, 4, 10, 3], [0, 0, 3, 14], [13, 13, 5, 8], [0, 0, 8, 8]],
      "search JSON result: lambda=%s c2=%s r1=%s r2=%s Q=%s" % (lam, c2, r1, r2, Q))
check("final_json_carries_same_isomorphism",
      final["isomorphism"]["M"] == M and final["isomorphism"]["lambda"] == lam
      and final["isomorphism"]["from"] == 66880
      and final["isomorphism"]["to"] == 66882,
      "final JSON isomorphism equals search JSON result")


# ---------------------------------------------------------------------------
# 4. Isomorphism verification (own arithmetic, own geometry).
# ---------------------------------------------------------------------------
Minv = mat_inv(M)
B = [[PTS[P][i] for P in (7, 2065, 2, 529)] for i in range(4)]
Binv = mat_inv(B)
check("M_invertible", Minv is not None,
      "own Gaussian elimination: M invertible = %s" % (Minv is not None))
ident = False
if Minv is not None:
    def mmul(A, Bx):
        return [[dot(A[i], [Bx[k][j] for k in range(4)]) for j in range(4)]
                for i in range(4)]
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    ident = mmul(M, Minv) == I4 and mmul(Minv, M) == I4
check("M_inverse_is_two_sided_inverse", ident, "M*Minv = Minv*M = I")

bad = 0
for p in PTS:
    if fval(66882, matvec(M, p)) != MUL[lam][fval(66880, p)]:
        bad += 1
check("homogeneous_identity_all_4369_PG_points", bad == 0,
      "Fval(66882, M p) = 10 * Fval(66880, p) on all %d points; bad=%d" % (NP, bad))

inv_bad = 0
invlam = INV[lam]
if Minv is not None:
    for q in PTS:
        if fval(66880, matvec(Minv, q)) != MUL[invlam][fval(66882, q)]:
            inv_bad += 1
check("inverse_direction_homogeneous_all_4369_points",
      Minv is not None and inv_bad == 0,
      "Fval(66880, M^-1 q) = 10^-1 * Fval(66882, q) on all 4369 points; bad=%d" % inv_bad)

xs = [p for p in GS["pts"]]
ys = [p for p in GT["pts"]]
img = {norm(matvec(M, p)) for p in xs}
check("bijection_on_X_F16_369_points",
      len(xs) == 369 and len(ys) == 369 and len(img) == 369 and img == set(ys),
      "|X_S(F16)|=%d |X_T(F16)|=%d |image|=%d image=X_T:%s"
      % (len(xs), len(ys), len(img), img == set(ys)))

# lines and Eckardt under M
Tlines = {L: i for i, L in enumerate(GT["lines"])}
limg = [frozenset(norm(matvec(M, p)) for p in L) for L in GS["lines"]]
line_map_ok = (len(GS["lines"]) == 27 and len(GT["lines"]) == 27
               and all(L in Tlines for L in limg)
               and len({Tlines[L] for L in limg}) == 27)
check("27_F16_lines_map_bijectively_to_27_lines", line_map_ok,
      "S lines=%d T lines=%d; distinct target lines=%d"
      % (len(GS["lines"]), len(GT["lines"]), len({Tlines[L] for L in limg if L in Tlines})))
eckS_pts = [GS["pts"][i] for i in GS["eck"]]
eckT_set = {GT["pts"][i] for i in GT["eck"]}
eimg = [norm(matvec(M, p)) for p in eckS_pts]
check("45_Eckardt_map_bijectively_to_45_Eckardt",
      len(GS["eck"]) == 45 and len(GT["eck"]) == 45
      and all(q in eckT_set for q in eimg) and len(set(eimg)) == 45,
      "|Eck_S|=%d |Eck_T|=%d |distinct images in Eck_T|=%d"
      % (len(GS["eck"]), len(GT["eck"]), len(set(eimg) & eckT_set)))


# ---------------------------------------------------------------------------
# 5. F16 geometry facts (66880 and 66882, from own geometry).
# ---------------------------------------------------------------------------
def geom_facts(G):
    nlines = len(G["lines"])
    n_eck = len(G["eck"])
    eck_per_line = [sum(1 for i in L if i in set(G["eck"])) for L in G["line_idx"]]
    return {
        "n_points": G["n"], "n_lines": nlines, "n_eckardt": n_eck,
        "eck_per_line": eck_per_line,
        "line_neighbours": G["meet"],
        "intersecting_pairs": G["inter_pairs"],
        "total_pairs": nlines * (nlines - 1) // 2,
        "skew_pairs": G["skew_pairs"],
        "common_transversals_hist": {str(k): v for k, v in sorted(G["trans_hist"].items())},
        "tangent_profile": [[a, b, n] for (a, b), n in sorted(G["tang"].items())],
        "two_point": {str(k): v for k, v in sorted(G["h2"].items())},
    }


fS = geom_facts(GS)
fT = geom_facts(GT)
geo_pair_ok = True
for nm, f in (("66880", fS), ("66882", fT)):
    geo_pair_ok &= (
        f["n_points"] == 369 and f["n_lines"] == 27 and f["n_eckardt"] == 45
        and all(x == 5 for x in f["eck_per_line"])
        and all(x == 10 for x in f["line_neighbours"])
        and f["intersecting_pairs"] == 135 and f["total_pairs"] == 351
        and f["skew_pairs"] == 216
        and f["common_transversals_hist"] == {"5": 216}
    )
check("geometry_369_points_27_lines_45_Eckardt", geo_pair_ok,
      "66880: %d pts/%d lines/%d Eckardt; 66882: %d/%d/%d"
      % (fS["n_points"], fS["n_lines"], fS["n_eckardt"],
         fT["n_points"], fT["n_lines"], fT["n_eckardt"]))
check("geometry_5_Eckardt_per_line_both",
      all(x == 5 for x in fS["eck_per_line"]) and all(x == 5 for x in fT["eck_per_line"]),
      "66880 eck/line set=%s; 66882 set=%s"
      % (sorted(set(fS["eck_per_line"])), sorted(set(fT["eck_per_line"]))))
check("geometry_each_line_meets_10_others_both",
      all(x == 10 for x in fS["line_neighbours"]) and all(x == 10 for x in fT["line_neighbours"]),
      "meet-count sets: %s / %s" % (sorted(set(fS["line_neighbours"])),
                                     sorted(set(fT["line_neighbours"]))))
check("geometry_135_intersecting_pairs_of_351_and_216_skew",
      fS["intersecting_pairs"] == 135 and fS["total_pairs"] == 351
      and fS["skew_pairs"] == 216 and fT["intersecting_pairs"] == 135,
      "66880: %d/%d intersect, %d skew; 66882: %d/%d"
      % (fS["intersecting_pairs"], fS["total_pairs"], fS["skew_pairs"],
         fT["intersecting_pairs"], fT["total_pairs"]))
check("geometry_5_common_transversals_per_skew_pair",
      fS["common_transversals_hist"] == {"5": 216}
      and fT["common_transversals_hist"] == {"5": 216},
      "66880 %s; 66882 %s" % (fS["common_transversals_hist"], fT["common_transversals_hist"]))
check("geometry_tangent_profile_matches_K2956",
      fS["tangent_profile"] == [[1, 33, 324], [3, 49, 45]]
      and fT["tangent_profile"] == [[1, 33, 324], [3, 49, 45]]
      and GS["eck"] == GS["eck_tan"] and GT["eck"] == GT["eck_tan"],
      "66880 %s; 66882 %s; (3,49) set == 3-line set: %s/%s"
      % (fS["tangent_profile"], fT["tangent_profile"],
         GS["eck"] == GS["eck_tan"], GT["eck"] == GT["eck_tan"]))
check("geometry_two_point_histogram_matches_K2956",
      fS["two_point"] == {"1": 12960, "17": 3672, "2": 5184, "3": 46080}
      and fT["two_point"] == {"1": 12960, "17": 3672, "2": 5184, "3": 46080},
      "66880 %s; 66882 %s" % (fS["two_point"], fT["two_point"]))
check("geometry_line_incidence_324_on_1_line_45_on_3_lines",
      Counter(GS["through"]) == {1: 324, 3: 45}
      and Counter(GT["through"]) == {1: 324, 3: 45},
      "66880 %s; 66882 %s" % (dict(Counter(GS["through"])), dict(Counter(GT["through"]))))


# ---------------------------------------------------------------------------
# 6. Search logic checks.
# ---------------------------------------------------------------------------
P0, P1, P2, P3, R = 7, 2065, 2, 529, 0
sP0, sP1, sP2, sP3, sR = (GS["loc"][PTS[i]] for i in (P0, P1, P2, P3, R))
tQ0, tQ1, tQ2, tQ3 = (GT["loc"][PTS[i]] for i in Q[:4])
basis_S = search["basis_S"]
check("basis_indices_match_search_json",
      (basis_S["P0"], basis_S["P1"], basis_S["P2"], basis_S["P3"], basis_S["R"]) == (P0, P1, P2, P3, R),
      "basis_S=%s" % ({k: basis_S[k] for k in ("P0", "P1", "P2", "P3", "R")},))
rank_B = 4 if Binv is not None else 0
check("basis_is_projective_basis", Binv is not None,
      "det(columns P0..P3) nonzero; rank=%d" % rank_B)

# lines found from the geometry by the basis points
def line_of(G, a, b):
    out = [Li for Li, L in enumerate(G["line_idx"]) if a in L and b in L]
    return out


l1S_list = line_of(GS, sP0, sP1)
l2S_list = line_of(GS, sP2, sP3)
l1T_list = line_of(GT, tQ0, tQ1)
l2T_list = line_of(GT, tQ2, tQ3)
l1S = l1S_list[0] if l1S_list else None
l2S = l2S_list[0] if l2S_list else None
l1T = l1T_list[0] if l1T_list else None
l2T = l2T_list[0] if l2T_list else None
basis_geom_ok = (
    len(l1S_list) == 1 and len(l2S_list) == 1 and len(l1T_list) == 1 and len(l2T_list) == 1
    and (GS["line_idx"][l1S] & GS["line_idx"][l2S]) == frozenset()
    and (GT["line_idx"][l1T] & GT["line_idx"][l2T]) == frozenset()
    and all(p in GS["eck"] for p in (sP0, sP1, sP2, sP3, sR))
    and all(q in GT["eck"] for q in (tQ0, tQ1, tQ2, tQ3))
)
check("basis_is_2_Eckardt_on_line_plus_2_on_skew_line",
      basis_geom_ok,
      "S lines %s,%s skew; T lines %s,%s skew; all basis pts Eckardt"
      % (l1S, l2S, l1T, l2T))

# coordinate-from-3-point rule
def coord_in_line_pts(pts, E0, E1, E2):
    v0, v1, v2 = pts[E0], pts[E1], pts[E2]
    for t in range(16):
        v = tuple(v0[k] ^ MUL[t][v1[k]] for k in range(4))
        lam0 = None
        ok = True
        for k in range(4):
            if v[k] == 0:
                if v2[k] != 0:
                    ok = False
                    break
            elif v2[k] == 0:
                ok = False
                break
            else:
                rr = MUL[v2[k]][INV[v[k]]]
                if lam0 is None:
                    lam0 = rr
                elif lam0 != rr:
                    ok = False
                    break
        if ok:
            return t
    return None


def A_set(G, Li, E0, E1):
    eck_set = set(G["eck"])
    es = sorted(i for i in G["line_idx"][Li] if i in eck_set)
    return frozenset(coord_in_line_pts(G["pts"], E0, E1, e)
                     for e in es if e not in (E0, E1))


A1S = A_set(GS, l1S, sP0, sP1)
A2S = A_set(GS, l2S, sP2, sP3)
A1T = A_set(GT, l1T, tQ0, tQ1)
A2T = A_set(GT, l2T, tQ2, tQ3)
check("ratio_rule_r1_3_maps_3_point_coordinate_set",
      len(A1S) == 3 and len(A1T) == 3 and None not in A1S and None not in A1T
      and {MUL[r1][a] for a in A1S} == A1T,
      "A1S=%s A1T=%s r1=%d; r*A1S == A1T: %s"
      % (sorted(A1S), sorted(A1T), r1, {MUL[r1][a] for a in A1S} == A1T))
check("ratio_rule_r2_3_maps_3_point_coordinate_set",
      len(A2S) == 3 and len(A2T) == 3 and None not in A2S and None not in A2T
      and {MUL[r2][a] for a in A2S} == A2T,
      "A2S=%s A2T=%s r2=%d; r*A2S == A2T: %s"
      % (sorted(A2S), sorted(A2T), r2, {MUL[r2][a] for a in A2S} == A2T))
r1cand = [r for r in range(1, 16) if {MUL[r][a] for a in A1S} == A1T]
r2cand = [r for r in range(1, 16) if {MUL[r][a] for a in A2S} == A2T]
check("ratio_candidate_lists_contain_r1_r2",
      r1 in r1cand and r2 in r2cand,
      "r1 candidates=%s; r2 candidates=%s" % (r1cand, r2cand))

# R, cR and the linear c2 condition
cR = tuple(dot(Binv[i], PTS[R]) for i in range(4))
check("R_is_Eckardt_in_T_P0_not_on_l1",
      sR in set(GS["eck"]) and sR not in GS["line_idx"][l1S]
      and dot(GS["grads"][GS["loc"][PTS[P0]]], PTS[R]) == 0,
      "R=%d point=%s; Eckardt=%s; on l1=%s; in T_P0=%s"
      % (R, PTS[R], sR in set(GS["eck"]), sR in GS["line_idx"][l1S],
         dot(GS["grads"][GS["loc"][PTS[P0]]], PTS[R]) == 0))
# reconstruct R from cR (sanity)
Rvec = [0, 0, 0, 0]
for i in range(4):
    for k in range(4):
        Rvec[k] ^= MUL[cR[i]][PTS[(P0, P1, P2, P3)[i]][k]]
check("cR_are_coordinates_of_R_in_basis", tuple(Rvec) == PTS[R],
      "cR=%s" % (cR,))

gP0 = GS["grads"][GS["loc"][PTS[P0]]]
gQ0 = GT["grads"][GT["loc"][PTS[Q[0]]]]
q0v, q2v, q3v = PTS[Q[0]], PTS[Q[2]], PTS[Q[3]]
q1v = tuple(MUL[r1][v] for v in PTS[Q[1]])
a = tuple(q0v[k] if cR[0] else 0 for k in range(4))
a = [0, 0, 0, 0]
b = [0, 0, 0, 0]
for k in range(4):
    a[k] = MUL[cR[0]][q0v[k]] ^ MUL[cR[1]][q1v[k]]
    b[k] = MUL[cR[2]][q2v[k]] ^ MUL[cR[3]][MUL[r2][q3v[k]]]
ga, gb = dot(gQ0, a), dot(gQ0, b)
c2_solutions = [c for c in range(1, 16) if (ga ^ MUL[c][gb]) == 0]
check("c2_linear_condition_holds_for_claimed_c2", ga ^ MUL[c2][gb] == 0,
      "ga=%d gb=%d, c2=%d: ga + c2*gb = %d" % (ga, gb, c2, ga ^ MUL[c2][gb]))
check("c2_linear_condition_degenerate_at_found_tuple", ga == 0 and gb == 0,
      "found Q=(30,417,2721,273), r1=r2=3: ga=0 gb=0; ALL c2 in F16* satisfy "
      "the condition (solutions=%s).  R=0 is not isolated: all 8 Eckardt points "
      "in T_P0 not on l1 give ga=gb=0 (scratch check)." % c2_solutions)
check("claim_c2_uniquely_determined_by_linear_tangent_condition",
      gb != 0 and c2_solutions == [c2],
      "DISCREPANCY WITH CLAIM WORDING: gb=%d so c2 is NOT uniquely determined; "
      "ga=gb=0 gives 0=0 for every c2. c2=9 was found by the solver's degenerate "
      "branch enumerating c2=1..15 and is candidate 9 (c2=9); the full homogeneous "
      "check then verifies it. Search coverage is not lost because all 15 nonzero "
      "c2 are tried." % gb)
check("c2_degenerate_branch_enumerates_all_15_nonzero_values",
      ga == 0 and gb == 0 and c2 in c2_solutions and len(c2_solutions) == 15,
      "for the found Q tuple the linear condition is vacuous; solver code takes "
      "c2list=range(1,16); replay: tested=9, c2=9, so the 9th candidate is c2=9 "
      "(earlier 4 Q tuples have ga=0,gb=2 => c2=0 only, excluded as non-invertible).")

# reconstruction of M from (Q, r1, r2, c2)
cols = [PTS[Q[0]], q1v, tuple(MUL[c2][v] for v in q2v),
        tuple(MUL[MUL[c2][r2]][v] for v in q3v)]
Mrec = [[0] * 4 for _ in range(4)]
for i in range(4):
    for j in range(4):
        s = 0
        for k in range(4):
            s ^= MUL[cols[k][i]][Binv[k][j]]
        Mrec[i][j] = s
check("M_reconstructed_from_Q_r1_r2_c2_basis",
      Mrec == M, "C*B^-1 reconstruction equals claimed M: %s" % (Mrec == M))

# gradient identity: necessity of tangent-plane mapping
grow_ok = all(
    (lambda j: (lambda lhs: lhs == MUL[lam][gP0[j]])(
        __import__("functools").reduce(
            lambda x, y: x ^ y,
            (MUL[gQ0[i]][M[i][j]] for i in range(4)), 0)))
    (j) for j in range(4))
check("gradient_identity_gradT_Q0_M_equals_lambda_gradS_P0", grow_ok,
      "row grad_T(Q0) * M == 10 * grad_S(P0) (both tangent linear forms); "
      "M(T_P0)=T_Q0 hence R in T_P0 => M R in T_Q0")
MR = matvec(M, PTS[R])
check("M_maps_R_into_T_Q0", dot(gQ0, MR) == 0,
      "grad_T(Q0).M(R)=%d" % dot(gQ0, MR))

# enumeration counts: ordered collinear Eckardt pairs 540 each, 16 skew lines
def ordered_pairs_count(G):
    es = set(G["eck"])
    return sum(len([p for p in L if p in es]) *
               (len([p for p in L if p in es]) - 1) for L in G["line_idx"])


opS, opT = ordered_pairs_count(GS), ordered_pairs_count(GT)
skew_per_line = [sum(1 for j in range(27) if j != i and not (GS["line_idx"][i] & GS["line_idx"][j]))
                 for i in range(27)]
check("enumeration_ordered_Eckardt_pairs_540_and_16_skew_lines",
      opS == 540 and opT == 540 and all(x == 16 for x in skew_per_line),
      "ordered collinear Eckardt pairs S=%d T=%d; skew lines per S line set=%s; "
      "Q tuples bound 540*16*20=%d" % (opS, opT, sorted(set(skew_per_line)), 540 * 16 * 20))

# ---------------------------------------------------------------------------
# 7. Candidate-9 audit replay: run the solver with OUT redirected to a temp dir.
# ---------------------------------------------------------------------------
import f16_pair_isom_search as solver  # noqa: E402

repo_search_path = os.path.join(OUT, "f16_isom_search_66880_66882.json")
with open(repo_search_path, "rb") as fh:
    before_hash = hashlib.sha256(fh.read()).hexdigest()
tmpdir = tempfile.mkdtemp(prefix="f16final_verify_")
solver.OUT = tmpdir
buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf):
        solver.main()
    replay = json.load(open(os.path.join(tmpdir, "f16_isom_search_66880_66882.json"),
                            encoding="utf-8"))
    replay_ok = True
except Exception as exc:  # pragma: no cover
    replay = None
    replay_ok = False
    replay_error = repr(exc)
with open(repo_search_path, "rb") as fh:
    after_hash = hashlib.sha256(fh.read()).hexdigest()
check("search_replay_ran", replay_ok and replay is not None,
      "solver.main() replay in temp dir; error=%s" % ("" if replay_ok else replay_error))
if replay is not None:
    rr = replay.get("result") or {}
    check("search_replay_first_found_at_candidate_9",
          replay.get("found") is True and replay.get("n_candidates_tested") == 9
          and rr.get("tested") == 9,
          "n_candidates_tested=%s result.tested=%s found=%s"
          % (replay.get("n_candidates_tested"), rr.get("tested"), replay.get("found")))
    check("search_replay_result_matches_claimed_M_lambda_Q_c2_r",
          rr.get("M") == M and rr.get("lambda") == lam and rr.get("c2") == c2
          and rr.get("r1") == r1 and rr.get("r2") == r2 and rr.get("Q") == Q,
          "replayed M/lambda/c2/r1/r2/Q equal search JSON")
    check("search_replay_counts_tuple_and_r1_histogram",
          replay.get("n_q_tuples_with_r") == 5
          and replay.get("r1_multiplicity_histogram") == {"3": 1}
          and replay.get("n_ordered_pairs_S") == 540
          and replay.get("n_ordered_pairs_T") == 540,
          "tuple_cnt=%s r1_hist=%s ordered pairs=%s/%s"
          % (replay.get("n_q_tuples_with_r"), replay.get("r1_multiplicity_histogram"),
             replay.get("n_ordered_pairs_S"), replay.get("n_ordered_pairs_T")))
check("search_replay_did_not_modify_repo_search_json", before_hash == after_hash,
      "sha256 before==after: %s" % (before_hash == after_hash))

# Convention cross-checks against solver helpers (only after all own checks).
pts_conv = (PTS == list(solver.G16.PTS))
check("own_PG316_point_order_matches_search_index_convention", pts_conv,
      "own PTS == f16_base_change_geometry.PTS (needed to read P0..P3,Q,R indices)")
fconv = all(
    fval(rep, p) == solver.G16.Fval(rep, p)
    for rep in (66880, 66882) for p in PTS)
check("own_Fval_matches_search_Fval_on_all_4369_points", fconv,
      "own cubic evaluation agrees with f16_base_change_geometry.Fval for both reps")


# ---------------------------------------------------------------------------
# 8. K2956 partition recomputation from stored 36 geometry rows.
# ---------------------------------------------------------------------------
rows = geo["rows"]
byrep = {r["rep"]: r for r in rows}
check("geometry_rows_36_orbits", len(rows) == 36 and len(byrep) == 36,
      "reps=%s" % (sorted(byrep),))


def tpsig(r):
    return tuple(tuple(x) for x in r["tangent_profile_f16"])


def twosig(r):
    return tuple(sorted((int(k), v) for k, v in r["two_point_profile_f16"].items()))


sums_ok = True
for r in rows:
    n = r["n_points_f16"]
    sums_ok &= sum(x[2] for x in r["tangent_profile_f16"]) == n
    sums_ok &= sum(r["two_point_profile_f16"].values()) == n * (n - 1) // 2
check("K2956_rows_internal_sums", sums_ok,
      "tangent profile counts sum to n_points; two-point counts sum to C(n,2) for all 36 rows")

prof_groups_36 = defaultdict(list)
two_groups_36 = defaultdict(list)
for r in rows:
    prof_groups_36[tpsig(r)].append(r["rep"])
    two_groups_36[twosig(r)].append(r["rep"])
check("K2956_tangent_profile_21_values_on_36",
      len(prof_groups_36) == 21,
      "distinct tangent profiles=%d; collision sizes=%s"
      % (len(prof_groups_36), dict(sorted(Counter(len(v) for v in prof_groups_36.values()).items()))))
check("K2956_two_point_22_values_on_36",
      len(two_groups_36) == 22,
      "distinct two-point values=%d; collision sizes=%s"
      % (len(two_groups_36), dict(sorted(Counter(len(v) for v in two_groups_36.values()).items()))))

final_classes = [sorted(c) for c in final["isomorphism_classes"]]
final_classes_sorted = sorted(final_classes, key=lambda c: c[0])
check("K2956_JSON_reports_match",
      geo["f16_tangent_profile"]["n_distinct"] == 21
      and geo["f16_two_point_profile"]["n_distinct"] == 22
      and geo["f16_two_point_profile"]["splits_73248_73250"] is True,
      "f16_base_change_geometry.json: n_distinct tangent=%s two-point=%s splits_73248_73250=%s"
      % (geo["f16_tangent_profile"]["n_distinct"],
         geo["f16_two_point_profile"]["n_distinct"],
         geo["f16_two_point_profile"]["splits_73248_73250"]))

prof_constant = all(len({tpsig(byrep[r]) for r in c}) == 1 for c in final_classes)
two_constant = all(len({twosig(byrep[r]) for r in c}) == 1 for c in final_classes)
class_prof_groups = defaultdict(list)
class_two_groups = defaultdict(list)
for c in final_classes:
    class_prof_groups[tpsig(byrep[c[0]])].append(c)
    class_two_groups[twosig(byrep[c[0]])].append(c)
prof_collisions = [sorted(v) for v in class_prof_groups.values() if len(v) > 1]
two_collisions = [sorted(v) for v in class_two_groups.values() if len(v) > 1]
check("profiles_constant_on_22_final_classes", prof_constant and two_constant,
      "profile constant=%s two-point constant=%s" % (prof_constant, two_constant))
check("two_point_invariant_complete_on_22_classes",
      len(class_two_groups) == 22 == len(final_classes),
      "22 classes -> %d distinct two-point values" % len(class_two_groups))
check("tangent_profile_not_complete_on_22_classes",
      len(class_prof_groups) == 21,
      "22 classes -> %d distinct tangent profile values" % len(class_prof_groups))
check("only_tangent_profile_collision_is_73248_vs_73250",
      prof_collisions == [[sorted([73248]), sorted([73250])]],
      "class-level profile collision groups=%s" % prof_collisions)
check("no_two_point_collision_between_final_classes",
      two_collisions == [],
      "class-level two-point collision groups=%s" % two_collisions)
check("73248_73250_same_profile_different_two_point",
      tpsig(byrep[73248]) == tpsig(byrep[73250])
      and twosig(byrep[73248]) != twosig(byrep[73250]),
      "same profile=%s; same two-point=%s"
      % (tpsig(byrep[73248]) == tpsig(byrep[73250]),
         twosig(byrep[73248]) == twosig(byrep[73250])))


# ---------------------------------------------------------------------------
# 9. Final classes from K2957: 23 -> 22 (9 merged + 13 singletons).
# ---------------------------------------------------------------------------
kclasses = [sorted(c["members"]) for c in k2957["f16_isomorphism_classes"]]
kclasses.sort(key=lambda c: c[0])
check("K2957_has_23_classes_covering_36_orbits",
      len(kclasses) == 23 and sum(len(c) for c in kclasses) == 36
      and sorted(r for c in kclasses for r in c) == sorted(byrep),
      "classes=%d total=%d cover=%s" % (len(kclasses), sum(len(c) for c in kclasses),
                                         sorted(r for c in kclasses for r in c) == sorted(byrep)))
ca = next(c for c in kclasses if 66880 in c)
cb = next(c for c in kclasses if 66882 in c)
check("K2957_open_pair_is_66880_66881_vs_66882_66891",
      ca == [66880, 66881] and cb == [66882, 66891],
      "class(66880)=%s class(66882)=%s" % (ca, cb))
expected = sorted([c for c in kclasses if c not in (ca, cb)]
                  + [sorted(ca + cb)], key=lambda c: c[0])
check("final_22_classes_equal_K2957_merge_of_two_classes",
      final_classes_sorted == expected,
      "merged pair class=%s; final classes=%d"
      % (sorted(ca + cb), len(final_classes_sorted)))
check("final_classes_22_cover_36_disjoint",
      len(final_classes_sorted) == 22
      and sorted(r for c in final_classes_sorted for r in c) == sorted(byrep)
      and sum(len(c) for c in final_classes_sorted) == 36,
      "n=%d total=%d" % (len(final_classes_sorted),
                         sum(len(c) for c in final_classes_sorted)))
merged_groups = [c for c in final_classes_sorted if len(c) > 1]
singletons = [c for c in final_classes_sorted if len(c) == 1]
kmerged = [c for c in kclasses if len(c) > 1]
ksingle = [c for c in kclasses if len(c) == 1]
check("final_classes_9_merged_groups_13_singletons",
      len(merged_groups) == 9 and len(singletons) == 13
      and len(kmerged) == 10 and len(ksingle) == 13
      and len(merged_groups) + len(singletons) == 22,
      "K2957: 10 merged + 13 singletons = 23; final: 9 merged + 13 singletons = 22 "
      "(10 - 2 + 1 = 9)")
check("merged_group_66880_66881_66882_66891_present",
      [66880, 66881, 66882, 66891] in merged_groups,
      "merged_groups=%s" % merged_groups)
check("final_JSON_counts_and_flags_consistent",
      final["n_f16_isomorphism_classes"] == 22
      and final["n_merged_groups"] == 9 and final["n_singletons"] == 13
      and final["n_f16_tangent_profiles"] == 21
      and final["n_f16_two_point_values"] == 22
      and final["two_point_complete"] is True
      and final["tangent_profile_complete"] is False
      and final["profile_collision_classes"] == [[[73248], [73250]]]
      and final["merged_groups"] == merged_groups
      and final["merged_groups"] == sorted(merged_groups, key=lambda c: c[0]),
      "all counts/flags in f16_isomorphism_classes_final.json agree with recomputation")
check("final_JSON_claim_isomorphism_verified_boolean",
      final["isomorphism"]["verified"] is True
      and final["isomorphism"]["homogeneous_bad"] == 0
      and final["isomorphism"]["invertible"] is True
      and final["isomorphism"]["bijection_on_xf16"] is True,
      "final JSON isomorphism booleans all true, homogeneous_bad=0")


# ---------------------------------------------------------------------------
# Summary.
# ---------------------------------------------------------------------------
failed = [c["name"] for c in CHECKS if not c["ok"]]
core_failed = [c["name"] for c in CHECKS
               if not c["ok"] and c["name"] != "claim_c2_uniquely_determined_by_linear_tangent_condition"]
out = {
    "title": "Independent verification of the round-13 F16-final claims (K2962)",
    "script": "verify_f16_final.py",
    "generated_by": "subagent verifyf16final",
    "elapsed_seconds": round(time.time() - T0, 2),
    "geometry_seconds": geom_seconds,
    "field": {
        "model": "F2[x]/(x^4+x+1), elements 0..15 = bit vectors low-degree-first",
        "census_field16_modulus": list(CF.modulus),
        "add_mul_tables_equal_census_field16": tables_ok,
    },
    "isomorphism": {
        "from": 66880, "to": 66882,
        "lambda": lam, "c2": c2, "r1": r1, "r2": r2, "Q": Q,
        "M": M,
        "invertible": Minv is not None,
        "homogeneous_bad": bad,
        "homogeneous_identity_all_4369": bad == 0,
        "inverse_bad": inv_bad,
        "inverse_identity_all_4369": Minv is not None and inv_bad == 0,
        "bijection_on_X_F16": len(img) == 369 and img == set(ys),
        "n_lines_S": len(GS["lines"]), "n_lines_T": len(GT["lines"]),
        "lines_map_bijectively": line_map_ok,
        "n_Eckardt_S": len(GS["eck"]), "n_Eckardt_T": len(GT["eck"]),
        "Eckardt_map_bijectively": (len(GS["eck"]) == 45 and len(GT["eck"]) == 45
                                     and all(q in eckT_set for q in eimg)
                                     and len(set(eimg)) == 45),
    },
    "search_logic": {
        "basis_S": [P0, P1, P2, P3], "R": R,
        "basis_is_projective": Binv is not None,
        "basis_lines_S": [l1S, l2S], "basis_lines_T": [l1T, l2T],
        "A1S": sorted(A1S), "A1T": sorted(A1T),
        "A2S": sorted(A2S), "A2T": sorted(A2T),
        "r1_candidates": r1cand, "r2_candidates": r2cand,
        "cR": list(cR), "ga": ga, "gb": gb,
        "c2_solutions_of_linear_condition": c2_solutions,
        "c2_linear_condition_degenerate": ga == 0 and gb == 0,
        "c2_uniquely_determined_by_linear_condition": gb != 0 and c2_solutions == [c2],
        "c2_linear_condition_is_necessary":
            "T_{Q0} linear form is grad_T(Q0); grad_T(Q0) M = lambda grad_S(P0) "
            "so M(T_P0)=T_Q0 and R in T_P0 forces M(R) in T_Q0: ga + c2 gb = 0. "
            "Necessary: TRUE. It is NOT sufficient to determine c2 at the found "
            "tuple: ga=gb=0 gives 0=0; c2=9 came from the exhaustive c2=1..15 "
            "branch (candidate 9), then the full check.",
        "ordered_collinear_Eckardt_pairs": [opS, opT],
        "skew_lines_per_line": sorted(set(skew_per_line)),
        "Q_tuple_upper_bound": 540 * 16 * 20,
        "replay_first_found_tested": (replay or {}).get("result", {}).get("tested") if replay else None,
        "replay_found": (replay or {}).get("found") if replay else None,
        "note": "Any F16-isomorphism mapping the chosen S frame sends the two "
                "Eckardt points on l1 to an ordered collinear Eckardt pair on a "
                "T line and the two on the skew l2 to an ordered pair on a skew "
                "T line; after scaling columns so c0=1, r1=c1/c0 and r2=c3/c2 "
                "must satisfy the 3-point coordinate-set ratio rule and c2 the "
                "linear tangent-plane equation. The enumeration runs over all "
                "540 T ordered pairs, all 16 skew lines and their 20 ordered "
                "pairs, so it covers every isomorphism mapping the S basis.",
    },
    "f16_geometry": {"66880": fS, "66882": fT},
    "K2956_partitions": {
        "rows": 36,
        "tangent_profile_values": len(prof_groups_36),
        "two_point_values": len(two_groups_36),
        "class_level_tangent_profile_values": len(class_prof_groups),
        "class_level_two_point_values": len(class_two_groups),
        "tangent_profile_collision_groups_36": sorted([sorted(v) for v in prof_groups_36.values() if len(v) > 1]),
        "two_point_collision_groups_36": sorted([sorted(v) for v in two_groups_36.values() if len(v) > 1]),
        "tangent_profile_collision_classes_22": prof_collisions,
        "two_point_collision_classes_22": two_collisions,
        "two_point_complete_on_22_classes": len(class_two_groups) == 22,
        "tangent_profile_complete_on_22_classes": len(class_prof_groups) == 22,
    },
    "final_classes": {
        "n_f2_orbits": 36,
        "n_f16_classes": len(final_classes_sorted),
        "n_K2957_classes": len(kclasses),
        "merged_group": sorted(ca + cb),
        "n_merged_groups": len(merged_groups),
        "n_singletons": len(singletons),
        "merged_groups": merged_groups,
        "singletons": singletons,
        "classes": final_classes_sorted,
        "conclusion": "22 F16-isomorphism classes = 9 merged groups + 13 singletons; "
                      "K2957's 23 classes merge exactly the pair [66880,66881] and "
                      "[66882,66891] into [66880,66881,66882,66891].",
    },
    "discrepancies": [
        {
            "claim": "c2 is uniquely determined by the linear tangent-plane condition "
                     "(image of an Eckardt R in T_{P0} not on l1 lies in T_{Q0}); "
                     "c2=9 from that condition",
            "observed": "At the found Q=(30,417,2721,273), r1=r2=3: ga=gb=0, so the "
                        "condition is 0=0 for every c2 in F16*. The same holds for "
                        "all 8 Eckardt points R in T_{P0} not on l1. The solver's "
                        "degenerate branch (ga==0 and gb==0) tries c2=1..15; the "
                        "first 4 Q tuples have ga=0,gb=2 (c2=0 only, excluded), then "
                        "candidate 9 is c2=9 and passes the full 4369-point check.",
            "impact": "Method wording inaccurate, NOT a gap in the search: the "
                      "degenerate branch still enumerates all nonzero c2, so the "
                      "candidate enumeration remains exhaustive. The explicit M, "
                      "isomorphism, geometry, 22-class count and 21/22 partitions "
                      "are all independently confirmed.",
        }
    ],
    "checks": CHECKS,
    "summary": {
        "all_checks_passed": len(failed) == 0,
        "n_checks": len(CHECKS),
        "n_failed": len(failed),
        "failed": failed,
        "core_conclusion_verified": len(core_failed) == 0,
        "verdict": ("CORE CLAIMS VERIFIED, one method-description discrepancy: "
                    "the c2 linear tangent-plane condition is degenerate at the "
                    "found candidate (ga=gb=0); c2=9 is found by exhaustive "
                    "enumeration of c2=1..15 (candidate 9) and then fully verified. "
                    "Isomorphism, geometry, search coverage, 22 classes and 21/22 "
                    "invariant partitions all independently confirmed.")
                   if not core_failed else "CORE DISCREPANCIES: " + ", ".join(core_failed),
    },
    "limitations": [
        "Time-boxed pass: per-row tangent profiles and two-point histograms for the "
        "other 34 reps were NOT re-evaluated from their cubic forms; the K2956 "
        "21/22 partition facts were recomputed from the stored 36 geometry rows "
        "(with internal sum checks). Geometry of 66880 and 66882 and the "
        "isomorphism were computed from scratch.",
        "The 'candidate 9' count was verified by replaying f16_pair_isom_search.main() "
        "with its OUT redirected to a temp directory (solver helpers used for that "
        "audit order); all mathematical claims were checked with own arithmetic and "
        "own geometry.",
        "No proof that the 36 F2 orbits exhaust all F16 forms / no F16-Aut computed.",
    ],
}
with open(os.path.join(OUT, "verify_f16_final.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
    fh.write("\n")

print("checks: %d passed, %d failed, elapsed %.1fs" % (
    len(CHECKS) - len(failed), len(failed), time.time() - T0))
for c in CHECKS:
    if not c["ok"]:
        print("FAIL:", c["name"], "-", c["detail"])
print("summary:", out["summary"]["verdict"])
