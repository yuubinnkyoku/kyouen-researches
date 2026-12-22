"""Independent verification of the round-8 F16-isomorphism claims (K2957).

This script deliberately does NOT import census.py, fields.py, f16_isom_search.py,
f16_isom_summary.py or f16_base_change_geometry.py.  It builds its own GF(16)
arithmetic in a DIFFERENT model, F2[y]/(y^4 + y^3 + 1), its own PG(3,16), its
own cubic evaluation / tangent / line / local-profile code, and reads only the
JSON data files written by the K2957 experiment.

Bridge to the K2957 element encoding: fields.gf(16) uses base-2 digit vectors
modulo x^4 + x + 1 (its searched modulus).  In our field we take alpha with
alpha^4 + alpha + 1 = 0 and define psi(sum b_i x^i) = sum b_i alpha^i.  The
script verifies psi is a field isomorphism against an independently coded
F2[x]/(x^4+x+1) multiplication.  Matrices / lambdas / point coordinates from
the K2957 JSON files are transported through psi.

Everything checked here is a finite computation, not a proof:
  (1) the two explicit matrices really are F16-isomorphisms: M invertible,
      T(Mp) = lambda S(p) on all 4369 points of PG(3,16), exact polynomial
      coefficient identity, inverse-direction check;
  (2) local two-point profile types for 67176, 67194, 67195 (sizes
      1,8,24,96,96) and 69968, 69969 (sizes 6,135,180 != Eckardt); intrinsic
      invariance and basis/candidate restrictions; pointwise type preservation
      by the isomorphisms;
  (3) every F4-isomorphism certificate of f4_isomorphism_classes.json is
      independently re-verified as an F16-isomorphism (F4 embedded as
      {0,1,6,7}); union-find from 25 F4 classes + 2 new edges gives 23 classes
      = 10 merged groups + 13 singletons, with the unique remaining candidate
      pair [{66880,66881},{66882,66891}] and 22 <= N <= 23;
  (4) the open-pair equal invariants are recomputed: tangent profile,
      two-point histogram, local profiles, type-refined local profiles and the
      27-line / 45-Eckardt configuration (5 Eckardt per line, 135 intersecting
      pairs, 216 skew, 17 tangent planes per line, 45 star tritangents);
  (5) transitivity for [67176,67194,67195] via 67176~67194 (new F16 iso) and
      67194~67195 (F4 iso, re-verified over F16).

Writes only output/verify_f16_iso.json.
"""
import hashlib
import json
import os
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
START = time.time()

# --------------------------------------------------------------------------
# 1. Own GF(16) = F2[y]/(y^4+y^3+1), own field checks.
# --------------------------------------------------------------------------
OWN_MODULUS = "y^4 + y^3 + 1"


def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def reduce_own(x):
    # y^4 = y^3 + 1
    while x.bit_length() > 4:
        k = x.bit_length() - 1
        x ^= (1 << k) | (1 << (k - 1)) | (1 << (k - 4))
    return x


MUL = [[reduce_own(clmul(a, b)) for b in range(16)] for a in range(16)]
ADD = [[a ^ b for b in range(16)] for a in range(16)]
INV = [0] * 16
for _a in range(1, 16):
    _invs = [b for b in range(1, 16) if MUL[_a][b] == 1]
    assert len(_invs) == 1, _a
    INV[_a] = _invs[0]


def powf(a, e):
    r = 1
    while e:
        if e & 1:
            r = MUL[r][a]
        a = MUL[a][a]
        e >>= 1
    return r


# field axioms
_comm = all(MUL[a][b] == MUL[b][a] for a in range(16) for b in range(16))
_assoc = all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
             for a in range(16) for b in range(16) for c in range(16))
_dist = all(MUL[a][ADD[b][c]] == ADD[MUL[a][b]][MUL[a][c]]
            for a in range(16) for b in range(16) for c in range(16))
_inv_ok = all(MUL[a][INV[a]] == 1 for a in range(1, 16))
# reducible quartic would give a zero divisor; inverses + commutativity etc.
_field_ok = _comm and _assoc and _dist and _inv_ok
_y_order = next(k for k in range(1, 16) if powf(2, k) == 1)

# --------------------------------------------------------------------------
# Bridge psi from K2957's encoding (F2[x]/(x^4+x+1), bit i = coeff of x^i)
# to ours.  Re-implement the K2957 multiplication in integer bit arithmetic.
# --------------------------------------------------------------------------
def reduce_k(x):
    # x^4 = x + 1
    while x.bit_length() > 4:
        k = x.bit_length() - 1
        x ^= (1 << k) | (1 << (k - 3)) | (1 << (k - 4))
    return x


def kmul(a, b):
    return reduce_k(clmul(a, b))


_alpha_roots = [a for a in range(16) if (powf(a, 4) ^ a ^ 1) == 0]
ALPHA = _alpha_roots[0]
PSI = [0] * 16
for _n in range(16):
    _v = 0
    for _i in range(4):
        if (_n >> _i) & 1:
            _v ^= powf(ALPHA, _i)
    PSI[_n] = _v
_psi_bij = sorted(PSI) == list(range(16))
_psi_hom = all(PSI[a ^ b] == (PSI[a] ^ PSI[b]) and
               PSI[kmul(a, b)] == MUL[PSI[a]][PSI[b]]
               for a in range(16) for b in range(16))

# --------------------------------------------------------------------------
# 2. Own PG(3,16) and cubic evaluation.
# --------------------------------------------------------------------------
PTS = []
for _b in range(16):
    for _c in range(16):
        for _d in range(16):
            PTS.append((1, _b, _c, _d))
for _c in range(16):
    for _d in range(16):
        PTS.append((0, 1, _c, _d))
for _d in range(16):
    PTS.append((0, 0, 1, _d))
PTS.append((0, 0, 0, 1))
assert len(PTS) == 4369 and len(set(PTS)) == 4369
PTIDX = {p: i for i, p in enumerate(PTS)}
NPTS = len(PTS)

# same canonical monomial ordering as the experiment's census.MONO
MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]
assert len(MONO) == 20


def normp(p):
    for x in p:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in p)
    raise ValueError("zero vector")


P_POW = []
for p in PTS:
    pw = []
    for k in range(4):
        vals = [1, p[k], MUL[p[k]][p[k]]]
        vals.append(MUL[vals[2]][p[k]])
        pw.append(vals)
    P_POW.append(pw)

MONO_VAL = []
for e in MONO:
    arr = []
    for i in range(NPTS):
        v = 1
        for k in range(4):
            v = MUL[v][P_POW[i][k][e[k]]]
        arr.append(v)
    MONO_VAL.append(arr)

# derivative monomials: list per coordinate of (monomial index, eval array or None)
DMONO = []
for j in range(4):
    dj = []
    for mi, e in enumerate(MONO):
        if e[j] & 1:
            e2 = list(e)
            e2[j] -= 1
            arr = []
            for i in range(NPTS):
                v = 1
                for k in range(4):
                    v = MUL[v][P_POW[i][k][e2[k]]]
                arr.append(v)
            dj.append((mi, arr))
        else:
            dj.append((mi, None))
    DMONO.append(dj)


def eval_vec(mask):
    vals = [0] * NPTS
    for mi in range(20):
        if (mask >> mi) & 1:
            arr = MONO_VAL[mi]
            vals = [x ^ y for x, y in zip(vals, arr)]
    return vals


def grad_vec(mask):
    out = []
    for j in range(4):
        arrj = [0] * NPTS
        for mi in range(20):
            if ((mask >> mi) & 1) and DMONO[j][mi][1] is not None:
                arr = DMONO[j][mi][1]
                arrj = [x ^ y for x, y in zip(arrj, arr)]
        out.append(arrj)
    return out


_EVAL_CACHE = {}


def evals_of(rep):
    if rep not in _EVAL_CACHE:
        _EVAL_CACHE[rep] = eval_vec(rep)
    return _EVAL_CACHE[rep]


def transform_poly(mask, M):
    """Coefficient dict of T(M x) over our GF(16)."""
    ys = []
    for i in range(4):
        y = {}
        for j in range(4):
            if M[i][j]:
                e = [0, 0, 0, 0]
                e[j] = 1
                y[tuple(e)] = M[i][j]
        ys.append(y)

    def pmul(p, q):
        r = {}
        for e1, c1 in p.items():
            for e2, c2 in q.items():
                e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
                r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
        return {e: c for e, c in r.items() if c}

    out = {}
    for i, e in enumerate(MONO):
        if (mask >> i) & 1:
            p = {(0, 0, 0, 0): 1}
            for k in range(4):
                for _ in range(e[k]):
                    p = pmul(p, ys[k])
            for ex, c in p.items():
                out[ex] = ADD[out.get(ex, 0)][c]
    return {e: c for e, c in out.items() if c}


def mat_apply(M, p):
    return tuple(MUL[M[i][0]][p[0]] ^ MUL[M[i][1]][p[1]] ^
                 MUL[M[i][2]][p[2]] ^ MUL[M[i][3]][p[3]] for i in range(4))


def mat_rank(M):
    a = [list(row) for row in M]
    rk = 0
    for col in range(4):
        piv = None
        for r in range(rk, 4):
            if a[r][col]:
                piv = r
                break
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        iv = INV[a[rk][col]]
        a[rk] = [MUL[iv][x] for x in a[rk]]
        for r in range(4):
            if r != rk and a[r][col]:
                f = a[r][col]
                a[r] = [ADD[a[r][c]][MUL[f][a[rk][c]]] for c in range(4)]
        rk += 1
    return rk


def mat_det(M):
    a = [list(row) for row in M]
    det = 1
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if a[r][col]:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
        det = MUL[det][a[col][col]]
        iv = INV[a[col][col]]
        a[col] = [MUL[iv][x] for x in a[col]]
        for r in range(col + 1, 4):
            if a[r][col]:
                f = a[r][col]
                a[r] = [ADD[a[r][c]][MUL[f][a[col][c]]] for c in range(4)]
    return det


def mat_inv(M):
    a = [list(row) + [1 if i == j else 0 for j in range(4)] for i, row in enumerate(M)]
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
                a[r] = [ADD[a[r][c]][MUL[f][a[col][c]]] for c in range(8)]
    return [row[4:] for row in a]


# --------------------------------------------------------------------------
# 3. Geometry: X(F16), tangent sections, local two-point profiles, F16 lines.
# --------------------------------------------------------------------------
def geometry(mask):
    fvals = eval_vec(mask)
    xidx = [i for i, v in enumerate(fvals) if v == 0]
    xpts = [PTS[i] for i in xidx]
    n = len(xpts)
    gv = grad_vec(mask)
    grads = [tuple(gv[j][i] for j in range(4)) for i in xidx]
    masks = []
    for g in grads:
        gm = 0
        for jj, q in enumerate(xpts):
            if (MUL[g[0]][q[0]] ^ MUL[g[1]][q[1]] ^ MUL[g[2]][q[2]]
                    ^ MUL[g[3]][q[3]]) == 0:
                gm |= 1 << jj
        masks.append(gm)

    local = []
    for i in range(n):
        mi = masks[i]
        c = Counter((mi & masks[j]).bit_count() for j in range(n) if j != i)
        local.append(tuple(sorted(c.items())))
    types = defaultdict(list)
    for i, key in enumerate(local):
        types[key].append(i)

    h2 = Counter()
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            h2[(mi & masks[j]).bit_count()] += 1

    # F16-lines: P,Q on X and P+Q, P+2Q on X (degree-3 restriction to the
    # line has 4 distinct roots), then the 17 line points are all on X.
    xloc = {gi: i for i, gi in enumerate(xidx)}
    line_sets = set()
    for i in range(n):
        P = xpts[i]
        for j in range(i + 1, n):
            Q = xpts[j]
            ps = normp(tuple(P[k] ^ Q[k] for k in range(4)))
            if fvals[PTIDX[ps]] != 0:
                continue
            q2 = tuple(MUL[2][Q[k]] for k in range(4))
            ps2 = normp(tuple(P[k] ^ q2[k] for k in range(4)))
            if fvals[PTIDX[ps2]] != 0:
                continue
            L = set()
            for t in range(16):
                L.add(normp(tuple(P[k] ^ MUL[t][Q[k]] for k in range(4))))
            L.add(Q)
            assert len(L) == 17 and all(fvals[PTIDX[q]] == 0 for q in L)
            line_sets.add(frozenset(L))
    lines = sorted((frozenset(L) for L in line_sets),
                   key=lambda s: sorted(s))
    line_idx = [frozenset(xloc[PTIDX[q]] for q in L) for L in lines]
    lmasks = []
    for L in line_idx:
        lm = 0
        for i in L:
            lm |= 1 << i
        lmasks.append(lm)
    per_point_in_tan = []
    for i in range(n):
        per_point_in_tan.append(sum(1 for lm in lmasks if (lm & ~masks[i]) == 0))
    tang = Counter()
    for i in range(n):
        tang[(per_point_in_tan[i], masks[i].bit_count())] += 1
    through = Counter()
    for L in line_idx:
        for i in L:
            through[i] += 1
    return {
        "mask": mask, "xidx": xidx, "xpts": xpts, "masks": masks,
        "local": local, "types": types, "h2": h2, "tang": tang,
        "lines": lines, "line_idx": line_idx, "lmasks": lmasks,
        "per_point_in_tan": per_point_in_tan, "through": through,
    }


def local_sig_summary(g):
    """Canonical JSON-serialisable histogram of local two-point profiles."""
    c = Counter(g["local"])
    return c


def sig_hash(counter):
    ser = sorted(([list(profile_item) for profile_item in key], n)
                 for key, n in counter.items())
    blob = json.dumps(ser, separators=(",", ":"), sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()


def type_sizes(g):
    return sorted((len(v) for v in g["types"].values()), reverse=True)


def canonical_type_id(g):
    # map each local profile key to a stable integer id by sorted key repr
    keys = sorted(g["types"], key=repr)
    return {k: i for i, k in enumerate(keys)}, keys


def type_refined_counter(g):
    """Per P: multiset over Q != P of (local-profile key of Q, intersection);
    then multiset over P.  Isomorphism-invariant (uses only local profile and
    tangent intersections, both preserved)."""
    local = g["local"]
    masks = g["masks"]
    n = len(local)
    out = Counter()
    for i in range(n):
        c = Counter()
        mi = masks[i]
        for j in range(n):
            if j != i:
                c[(local[j], (mi & masks[j]).bit_count())] += 1
        out[tuple(sorted(c.items(), key=lambda kv: repr(kv[0])))] += 1
    return out


def hash_nested_counter(counter):
    def conv(x):
        if isinstance(x, tuple):
            return [conv(y) for y in x]
        return x

    ser = [[conv(key), n] for key, n in sorted(counter.items(), key=lambda kv: repr(kv[0]))]
    ser.sort(key=lambda kv: json.dumps(kv[0], separators=(",", ":")))
    blob = json.dumps(ser, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


# --------------------------------------------------------------------------
# 4. Load the JSON data (data only; no solver modules).
# --------------------------------------------------------------------------
def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


geo_rep = load("f16_base_change_geometry.json")
f4 = load("f4_isomorphism_classes.json")
summ = load("f16_isomorphism_classes.json")
f2 = load("f2_isomorphism_classes.json")
iso_jsons = [load("f16_isom_local8_67176_67194.json"),
             load("f16_isom_local6_69968_69969.json")]

rows = {r["rep"]: r for r in geo_rep["rows"]}
reps = sorted(rows)
f2_reps = sorted(o["rep"] for o in f2["orbits"])
assert len(reps) == 36 and reps == f2_reps

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    return bool(ok)


# field/PG checks
check("own_gf16_field_axioms", _field_ok,
      "commutative, associative, distributive, every nonzero invertible; "
      "modulus %s; order of y = %d" % (OWN_MODULUS, _y_order))
check("psi_is_field_isomorphism_to_k2957_encoding", _psi_bij and _psi_hom,
      "K2957 GF(16) assumed as F2[x]/(x^4+x+1) base-2 digits; alpha roots of "
      "x^4+x+1 in own field = %s; psi=%s" % (_alpha_roots, PSI))
check("pg316_4369_points", len(PTS) == 4369 and len(set(PTS)) == 4369,
      "normalised first-nonzero=1 representative per point")

# --------------------------------------------------------------------------
# 5. Recompute all 36 geometry rows independently.
# --------------------------------------------------------------------------
t_geo = time.time()
G = {}
for rep in reps:
    G[rep] = geometry(rep)
geo_seconds = round(time.time() - t_geo, 2)

mismatches = []
for rep in reps:
    r = rows[rep]
    g = G[rep]
    tang = [[a, b, n] for (a, b), n in sorted(g["tang"].items())]
    two = {str(k): v for k, v in sorted(g["h2"].items())}
    inc = {str(k): v for k, v in
           sorted(Counter(g["through"].get(i, 0) for i in range(len(g["xpts"]))).items())}
    if tang != r["tangent_profile_f16"]:
        mismatches.append([rep, "tangent_profile_f16"])
    if two != r["two_point_profile_f16"]:
        mismatches.append([rep, "two_point_profile_f16"])
    if len(g["xpts"]) != r["n_points_f16"]:
        mismatches.append([rep, "n_points_f16"])
    if len(g["lines"]) != r["n_lines_f16"]:
        mismatches.append([rep, "n_lines_f16"])
    if g["tang"].get((3, 49), 0) != r["n_eckardt_f16"]:
        mismatches.append([rep, "n_eckardt_f16"])
    if inc != r["line_incidence_profile_f16"]:
        mismatches.append([rep, "line_incidence_profile_f16"])
check("all_36_geometry_rows_recomputed_equal_to_reported", not mismatches,
      "mismatches=%s; recomputed in %s s" % (mismatches[:10], geo_seconds))

# profile / two-point signatures from our recomputation
def prof_sig(rep):
    return tuple(sorted((a, b, n) for (a, b), n in G[rep]["tang"].items()))


def two_sig(rep):
    return tuple(sorted(G[rep]["h2"].items()))


prof_groups = defaultdict(list)
two_groups = defaultdict(list)
for rep in reps:
    prof_groups[prof_sig(rep)].append(rep)
    two_groups[two_sig(rep)].append(rep)
n_prof = len(prof_groups)
n_two = len(two_groups)
check("f16_tangent_profile_values_21", n_prof == 21, "distinct profile values=%d" % n_prof)
check("f16_two_point_values_22", n_two == 22, "distinct 2-point values=%d" % n_two)
check("reported_invariant_value_counts_match",
      n_prof == summ["n_f16_tangent_profile_values"] and
      n_two == summ["n_f16_two_point_values"],
      "reported profile=%s two-point=%s" %
      (summ["n_f16_tangent_profile_values"], summ["n_f16_two_point_values"]))
check("73248_73250_same_profile_separated_by_two_point",
      prof_sig(73248) == prof_sig(73250) and two_sig(73248) != two_sig(73250),
      "profile equal=%s, two-point equal=%s" %
      (prof_sig(73248) == prof_sig(73250), two_sig(73248) == two_sig(73250)))

# --------------------------------------------------------------------------
# 6. Re-verify the two new F16 isomorphisms.
# --------------------------------------------------------------------------
def verify_iso_pair(d):
    S, T = d["pair"]
    M_int = d["M"]
    lam_int = d["lambda"]
    M = [[PSI[x] for x in row] for row in M_int]
    lam = PSI[lam_int]
    rk = mat_rank(M)
    det = mat_det(M)
    Minv = mat_inv(M)
    # homogeneous check over all 4369 points (with explicit homogeneity scaling
    # because we look up Fval at the normalised point index)
    evS = evals_of(S)
    evT = evals_of(T)
    bad = 0
    for p in PTS:
        y = mat_apply(M, p)
        mu = next(x for x in y if x)
        yn = tuple(MUL[INV[mu]][x] for x in y)
        mu3 = MUL[MUL[mu][mu]][mu]
        lhs = MUL[mu3][evT[PTIDX[yn]]]
        rhs = MUL[lam][evS[PTIDX[p]]]
        if lhs != rhs:
            bad += 1
    # inverse direction, all 4369 points
    inv_bad = 0
    invlam = INV[lam]
    for q in PTS:
        y = mat_apply(Minv, q)
        mu = next(x for x in y if x)
        yn = tuple(MUL[INV[mu]][x] for x in y)
        mu3 = MUL[MUL[mu][mu]][mu]
        lhs = MUL[mu3][evS[PTIDX[yn]]]
        rhs = MUL[invlam][evT[PTIDX[q]]]
        if lhs != rhs:
            inv_bad += 1
    # exact coefficient identity T(Mx) = lambda S(x)
    tr = transform_poly(T, M)
    Sdict = {e: 1 for i, e in enumerate(MONO) if (S >> i) & 1}
    coeff_bad = 0
    for e in set(tr) | set(Sdict):
        if tr.get(e, 0) != MUL[lam][Sdict.get(e, 0)]:
            coeff_bad += 1
    # bijection on X(F16) and pointwise local-profile preservation
    gS, gT = G[S], G[T]
    t_index = {PTIDX[p]: i for i, p in enumerate(gT["xpts"])}
    missing = 0
    local_bad = 0
    image = set()
    for i, p in enumerate(gS["xpts"]):
        y = normp(mat_apply(M, p))
        j = t_index.get(PTIDX[y])
        if j is None:
            missing += 1
            continue
        image.add(j)
        if gS["local"][i] != gT["local"][j]:
            local_bad += 1
    map_ok = (missing == 0 and len(image) == len(gT["xpts"]))
    return {
        "from": S, "to": T, "mode": d["mode"],
        "M_k2957_encoding": M_int, "lambda_k2957_encoding": lam_int,
        "M_own_field": M, "lambda_own_field": lam,
        "rank": rk, "det_own": det, "invertible": rk == 4,
        "homogeneous": {
            "n_points_PG316": len(PTS), "bad": bad,
            "all_equal": bad == 0,
            "identity": "Fval(T, M p) = lambda * Fval(S, p) for all p in PG(3,16) "
                        "(unnormalised homogeneous values)",
        },
        "inverse_homogeneous": {
            "n_points_PG316": len(PTS), "bad": inv_bad,
            "all_equal": inv_bad == 0,
            "identity": "Fval(S, M^-1 q) = lambda^-1 * Fval(T, q)",
        },
        "coefficient_identity": {
            "T_of_Mx_equals_lambda_S": coeff_bad == 0,
            "bad_monomials": coeff_bad,
            "n_nonzero_monomials_T_after_transform": len(tr),
            "lambda_nonzero": lam != 0,
        },
        "bijection_X_F16": {
            "n_source_points": len(gS["xpts"]), "n_target_points": len(gT["xpts"]),
            "image_size": len(image), "missing": missing,
            "bijection": map_ok,
        },
        "local_profiles_preserved_pointwise": {
            "checked_points": len(gS["xpts"]), "mismatches": local_bad,
            "all_equal": local_bad == 0,
        },
    }


iso_results = []
for d in iso_jsons:
    r = verify_iso_pair(d)
    iso_results.append(r)
    check("iso_%d_%d_invertible" % (r["from"], r["to"]), r["invertible"],
          "rank=%d det=%d" % (r["rank"], r["det_own"]))
    check("iso_%d_%d_homogeneous_4369" % (r["from"], r["to"]),
          r["homogeneous"]["all_equal"],
          "bad=%d / %d; lambda=%s" %
          (r["homogeneous"]["bad"], len(PTS), r["lambda_k2957_encoding"]))
    check("iso_%d_%d_coefficient_identity" % (r["from"], r["to"]),
          r["coefficient_identity"]["T_of_Mx_equals_lambda_S"],
          "bad monomials=%d; nonzero T(Mx) monomials=%d" %
          (r["coefficient_identity"]["bad_monomials"],
           r["coefficient_identity"]["n_nonzero_monomials_T_after_transform"]))
    check("iso_%d_%d_inverse_check" % (r["from"], r["to"]),
          r["inverse_homogeneous"]["all_equal"],
          "bad=%d" % r["inverse_homogeneous"]["bad"])
    check("iso_%d_%d_bijection_and_local_preservation" % (r["from"], r["to"]),
          r["bijection_X_F16"]["bijection"] and
          r["local_profiles_preserved_pointwise"]["all_equal"],
          "bijection=%s; local mismatches=%d" %
          (r["bijection_X_F16"]["bijection"],
           r["local_profiles_preserved_pointwise"]["mismatches"]))

# --------------------------------------------------------------------------
# 7. Local two-point profile type structures + basis / candidate restrictions.
# --------------------------------------------------------------------------
def profile_hist(g):
    c = Counter(g["local"])
    return c


local_claims = {}
for rep in [67176, 67194, 67195, 69968, 69969]:
    g = G[rep]
    h = profile_hist(g)
    ts = type_sizes(g)
    eck = sorted(i for i in range(len(g["xpts"]))
                 if g["masks"][i].bit_count() == 49 and
                 g["per_point_in_tan"][i] == 3)
    type6 = None
    for key, idxs in g["types"].items():
        if len(idxs) == 6:
            type6 = sorted(idxs)
    local_claims[rep] = {
        "type_sizes_sorted": ts,
        "type_size_histogram": {str(k): v for k, v in
                                sorted(Counter(ts).items())},
        "n_distinct_local_profiles": len(h),
        "n_points": len(g["xpts"]),
        "local_profile_hash": sig_hash(h),
        "type6_equals_eckardt": (type6 == eck) if type6 is not None else None,
        "n_eckardt_by_49_and_3lines": len(eck),
    }
    if len(ts) <= 8:  # small type structure: store the profiles themselves
        local_claims[rep]["local_types"] = [
            {"size": len(idxs),
             "profile": [[v, n] for v, n in key]}
            for key, idxs in sorted(g["types"].items(), key=lambda kv: (-len(kv[1]), repr(kv[0])))
        ]

check("local_types_67176_sizes_1_8_24_96_96",
      local_claims[67176]["type_sizes_sorted"] == [96, 96, 24, 8, 1],
      "sizes=%s" % local_claims[67176]["type_sizes_sorted"])
check("local_types_67194_sizes_1_8_24_96_96",
      local_claims[67194]["type_sizes_sorted"] == [96, 96, 24, 8, 1],
      "sizes=%s" % local_claims[67194]["type_sizes_sorted"])
check("local_types_67195_sizes_1_8_24_96_96",
      local_claims[67195]["type_sizes_sorted"] == [96, 96, 24, 8, 1],
      "sizes=%s" % local_claims[67195]["type_sizes_sorted"])
check("local_types_69968_sizes_6_135_180",
      local_claims[69968]["type_sizes_sorted"] == [180, 135, 6],
      "sizes=%s; type6==Eckardt: %s" %
      (local_claims[69968]["type_sizes_sorted"],
       local_claims[69968]["type6_equals_eckardt"]))
check("local_types_69969_sizes_6_135_180",
      local_claims[69969]["type_sizes_sorted"] == [180, 135, 6],
      "sizes=%s; type6==Eckardt: %s" %
      (local_claims[69969]["type_sizes_sorted"],
       local_claims[69969]["type6_equals_eckardt"]))
check("type6_is_exactly_the_six_eckardt_points",
      local_claims[69968]["type6_equals_eckardt"] is True and
      local_claims[69969]["type6_equals_eckardt"] is True,
      "69968 and 69969: size-6 local type == F16-Eckardt set ((3,49) in tangent profile)")
check("local_profile_multisets_equal_within_iso_pairs",
      profile_hist(G[67176]) == profile_hist(G[67194]) == profile_hist(G[67195]) and
      profile_hist(G[69968]) == profile_hist(G[69969]),
      "67176/67194/67195 equal=%s; 69968/69969 equal=%s" %
      (profile_hist(G[67176]) == profile_hist(G[67194]) == profile_hist(G[67195]),
       profile_hist(G[69968]) == profile_hist(G[69969])))

# basis restrictions (basis recorded in K2957 encoding)
basis_records = []


def rank_pts(g, idxs):
    """Rank of the coordinate matrix of the points g['xpts'][idxs]."""
    return mat_rank([[g["xpts"][pt][c] for pt in idxs] for c in range(4)])


for d in iso_jsons:
    S, T = d["pair"]
    mode = d["mode"]
    basis_K = [tuple(p) for p in d["basis"]]
    basis_own = [tuple(PSI[x] for x in p) for p in basis_K]
    gS, gT = G[S], G[T]
    sidx = {PTIDX[p]: i for i, p in enumerate(gS["xpts"])}
    b_idx = [sidx.get(PTIDX[p], -1) for p in basis_own]
    on_x = all(i >= 0 for i in b_idx)
    rankS = mat_rank([[basis_own[j][i] for j in range(4)] for i in range(4)])
    keys = [gS["local"][i] for i in b_idx] if on_x else []
    rec = {
        "mode": mode, "from": S, "to": T,
        "basis_k2957_encoding": basis_K,
        "basis_on_X": on_x, "basis_rank": rankS,
        "basis_local_type_sizes": [len(gS["types"][k]) for k in keys] if on_x else [],
    }
    if mode == "local8":
        smallS = [k for k, v in gS["types"].items() if len(v) == 1]
        eightS = [k for k, v in gS["types"].items() if len(v) == 8]
        smallT = [k for k, v in gT["types"].items() if len(v) == 1]
        eightT = [k for k, v in gT["types"].items() if len(v) == 8]
        ok_struct = (len(smallS) == 1 and len(eightS) == 1 and
                     len(smallT) == 1 and len(eightT) == 1)
        uS = gS["types"][smallS[0]][0] if ok_struct else None
        S8 = set(gS["types"][eightS[0]]) if ok_struct else set()
        uT = gT["types"][smallT[0]][0] if ok_struct else None
        S8T = gT["types"][eightT[0]] if ok_struct else []
        # existence of an allowed basis in S and in T
        import itertools
        existsS = False
        if ok_struct and uS is not None:
            for tri in itertools.combinations(sorted(S8), 3):
                idxs = [uS] + list(tri)
                if rank_pts(gS, idxs) == 4:
                    existsS = True
                    break
        existsT = False
        if ok_struct and uT is not None:
            for tri in itertools.combinations(sorted(S8T), 3):
                idxs = [uT] + list(tri)
                if rank_pts(gT, idxs) == 4:
                    existsT = True
                    break
        rec.update({
            "unique_size1_exists_in_both": ok_struct,
            "unique_size8_exists_in_both": ok_struct,
            "basis_first_point_in_size1_type": on_x and (b_idx[0] == uS) if ok_struct else None,
            "basis_other_points_in_size8_type": on_x and ok_struct and all(i in S8 for i in b_idx[1:]),
            "allowed_basis_exists_in_S": existsS,
            "allowed_basis_exists_in_T": existsT,
            "Q_tuple_space_size": 1 * 8 * 7 * 6 if ok_struct else None,
            "T_size1_pool": 1 if ok_struct else None,
            "T_size8_pool": 8 if ok_struct else None,
        })
    else:  # local6
        sixS = [k for k, v in gS["types"].items() if len(v) == 6]
        sixT = [k for k, v in gT["types"].items() if len(v) == 6]
        ok_struct = len(sixS) == 1 and len(sixT) == 1
        S6 = set(gS["types"][sixS[0]]) if ok_struct else set()
        T6 = gT["types"][sixT[0]] if ok_struct else []
        import itertools
        existsS = existsT = False
        if ok_struct:
            existsS = any(rank_pts(gS, quad) == 4
                          for quad in itertools.combinations(sorted(S6), 4))
            existsT = any(rank_pts(gT, quad) == 4
                          for quad in itertools.combinations(sorted(T6), 4))
        eckT = sorted(i for i in range(len(gT["xpts"]))
                      if gT["masks"][i].bit_count() == 49 and
                      gT["per_point_in_tan"][i] == 3)
        rec.update({
            "unique_size6_exists_in_both": ok_struct,
            "basis_all_points_in_size6_type": on_x and ok_struct and all(i in S6 for i in b_idx),
            "size6_type_equals_eckardt_in_S": ok_struct and sorted(S6) == sorted(
                i for i in range(len(gS["xpts"]))
                if gS["masks"][i].bit_count() == 49 and gS["per_point_in_tan"][i] == 3),
            "size6_type_equals_eckardt_in_T": ok_struct and sorted(T6) == eckT,
            "allowed_basis_exists_in_S": existsS,
            "allowed_basis_exists_in_T": existsT,
            "Q_tuple_space_size": 6 * 5 * 4 * 3 if ok_struct else None,
            "T_size6_pool": len(T6) if ok_struct else None,
        })
    basis_records.append(rec)
    check("basis_restriction_%s_%d_%d" % (mode, S, T),
          on_x and rankS == 4 and rec.get("allowed_basis_exists_in_S") and
          rec.get("allowed_basis_exists_in_T") and
          (rec.get("basis_first_point_in_size1_type") if mode == "local8" else
           rec.get("basis_all_points_in_size6_type")) and
          (rec.get("basis_other_points_in_size8_type") if mode == "local8" else True),
          "basis on X=%s rank=%d; type sizes of basis=%s; Q tuple space=%s" %
          (on_x, rankS, rec["basis_local_type_sizes"], rec.get("Q_tuple_space_size")))

# intrinsic invariance argument (text) + empirical support recorded above
invariance_argument = (
    "For an F16-linear isomorphism phi: X_S -> X_T, T_P X_S is mapped onto "
    "T_{phi(P)} X_T and F16-points are mapped bijectively; hence "
    "|X_S(F16) cap T_P cap T_Q| = |X_T(F16) cap T_{phi(P)} cap T_{phi(Q)}|. "
    "Therefore the local two-point profile at P equals that at phi(P), the "
    "point partition into local types is preserved (type size multiset and the "
    "multiset of profiles are isomorphism invariants), and any isomorphism "
    "maps an ordered basis drawn from prescribed local types to an ordered "
    "basis drawn from the same local types.  Thus restricting source bases "
    "and target candidate tuples to those types loses no isomorphism.  "
    "Empirically both new isomorphisms and all 11 F4-isomorphism certificates "
    "(re-verified over F16) preserve the local profile pointwise."
)

# --------------------------------------------------------------------------
# 8. F4-isomorphism certificates: independently verify as F16-isomorphisms.
# --------------------------------------------------------------------------
# F4 = F2[w]/(w^2+w+1), K2957 F4 encoding bits (0,1,w,w+1) -> K2957 GF(16)
# encoding {0,1,6,7} (w -> 6, the root of x^2+x+1 in F2[x]/(x^4+x+1)).
E4 = {0: 0, 1: 1, 2: 6, 3: 7}


def f4_mul(a, b):
    v = clmul(a, b)
    if v & 4:
        v ^= 4 | 2 | 1  # w^2 = w + 1
    return v


_e4_ok = all(PSI[E4[a ^ b]] == (PSI[E4[a]] ^ PSI[E4[b]]) and
             PSI[E4[f4_mul(a, b)]] == MUL[PSI[E4[a]]][PSI[E4[b]]]
             for a in range(4) for b in range(4))
check("f4_embedding_into_own_gf16", _e4_ok,
      "F4 model F2[w]/(w^2+w+1); w -> 6 in K2957 GF(16) encoding (root 6 of x^2+x+1); "
      "E4(k2957 GF16 ints)=%s; psi(E4)=%s" %
      (E4, {a: PSI[E4[a]] for a in range(4)}))

f4_certs = []
for cert in f4["isomorphisms"]:
    S, T = cert["from"], cert["to"]
    M4 = cert["M"]
    lam4 = cert["lambda"]
    M = [[PSI[E4[x]] for x in row] for row in M4]
    lam = PSI[E4[lam4]]
    rk = mat_rank(M)
    evS, evT = evals_of(S), evals_of(T)
    bad = 0
    for p in PTS:
        y = mat_apply(M, p)
        mu = next(x for x in y if x)
        yn = tuple(MUL[INV[mu]][x] for x in y)
        mu3 = MUL[MUL[mu][mu]][mu]
        if MUL[mu3][evT[PTIDX[yn]]] != MUL[lam][evS[PTIDX[p]]]:
            bad += 1
    # local-profile preservation (F16 geometry of both ends)
    gS, gT = G[S], G[T]
    t_index = {PTIDX[p]: i for i, p in enumerate(gT["xpts"])}
    local_bad = 0
    missing = 0
    for i, p in enumerate(gS["xpts"]):
        y = normp(mat_apply(M, p))
        j = t_index.get(PTIDX[y])
        if j is None:
            missing += 1
        elif gS["local"][i] != gT["local"][j]:
            local_bad += 1
    f4_certs.append({
        "from": S, "to": T, "method": cert.get("method"),
        "M_f4_encoding": M4, "lambda_f4_encoding": lam4,
        "rank": rk, "homogeneous_bad": bad, "verified_as_F16_iso": bad == 0 and rk == 4,
        "local_profile_mismatches": local_bad, "missing_images": missing,
    })

check("all_f4_iso_certificates_verified_as_f16_isomorphisms",
      all(c["verified_as_F16_iso"] and c["local_profile_mismatches"] == 0 and
          c["missing_images"] == 0 for c in f4_certs),
      "%d certificates; bad=%s" %
      (len(f4_certs), [c["homogeneous_bad"] for c in f4_certs]))

# check F4 classes/partition count
f4_classes = [sorted(c["members"]) for c in f4["f4_isomorphism_classes"]]
f4_members = sorted(x for c in f4_classes for x in c)
check("f4_classes_25_cover_36", len(f4_classes) == 25 and f4_members == reps,
      "n_f4_classes=%d; members=%d" % (len(f4_classes), len(f4_members)))
for c in f4_certs:
    same = any(c["from"] in cl and c["to"] in cl for cl in f4_classes)
    if not same:
        check("f4_cert_endpoints_same_class_%d_%d" % (c["from"], c["to"]), False, "")
check("f4_cert_endpoints_within_f4_classes",
      all(any(c["from"] in cl and c["to"] in cl for cl in f4_classes) for c in f4_certs),
      "all %d certificates lie inside the declared F4 classes" % len(f4_certs))

# --------------------------------------------------------------------------
# 9. Union-find: F4 classes + two new F16 edges.
# --------------------------------------------------------------------------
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


for cl in f4_classes:
    for x in cl[1:]:
        union(cl[0], x)
new_edges = []
for r in iso_results:
    if r["invertible"] and r["homogeneous"]["all_equal"] and \
            r["coefficient_identity"]["T_of_Mx_equals_lambda_S"]:
        union(r["from"], r["to"])
        new_edges.append([r["from"], r["to"]])

groups = defaultdict(list)
for rep in reps:
    groups[find(rep)].append(rep)
our_classes = sorted((sorted(v) for v in groups.values()), key=lambda g: g[0])
merged = [g for g in our_classes if len(g) > 1]
singletons = [g[0] for g in our_classes if len(g) == 1]

reported_classes = sorted((sorted(c["members"]) for c in summ["f16_isomorphism_classes"]),
                          key=lambda g: g[0])
check("union_find_gives_23_f16_classes", len(our_classes) == 23,
      "classes=%d; merged=%d; singletons=%d" %
      (len(our_classes), len(merged), len(singletons)))
check("union_find_partition_matches_reported_summary",
      our_classes == reported_classes and summ["n_f16_isomorphism_classes_after_resolved_merges"] == 23,
      "match=%s; reported n=%s" % (our_classes == reported_classes,
                                   summ["n_f16_isomorphism_classes_after_resolved_merges"]))
check("ten_merged_groups_thirteen_singletons",
      len(merged) == 10 and len(singletons) == 13 and
      summ["n_merged_groups"] == 10 and summ["n_singletons"] == 13,
      "merged=%d singletons=%d" % (len(merged), len(singletons)))
check("merged_groups_match_reported",
      [[m for m in g] for g in merged] == [sorted(c["members"]) for c in summ["merged_groups"]],
      "merged groups: %s" % [list(g) for g in merged])
check("triple_67176_67194_67195_merged",
      any(g == [67176, 67194, 67195] for g in merged),
      "transitivity: 67176~67194 (new F16 iso) and 67194~67195 (F4 iso, re-verified as F16 iso)")
check("pair_69968_69969_merged",
      any(g == [69968, 69969] for g in merged), "direct F16 iso verified")

# candidate pairs among final classes: same two-point or same profile
def class_of(rep):
    return find(rep)


final_by_min = {min(g): g for g in our_classes}
twogroups_final = defaultdict(set)
profgroups_final = defaultdict(set)
for rep in reps:
    twogroups_final[two_sig(rep)].add(class_of(rep))
    profgroups_final[prof_sig(rep)].add(class_of(rep))

def split_groups(rep_groups):
    out = []
    for sig, members in rep_groups.items():
        roots = {class_of(r) for r in members}
        if len(roots) > 1:
            out.append(sorted(members))
    return sorted(out)


two_split = split_groups({s: v for s, v in two_groups.items()})
prof_split = split_groups({s: v for s, v in prof_groups.items()})
expected_open = [66880, 66881, 66882, 66891]
expected_open_classes = [[66880, 66881], [66882, 66891]]
check("remaining_candidate_pair_is_exactly_the_open_four_set",
      two_split == [expected_open],
      "two-point groups split across final classes: %s" % two_split)
check("profile_split_groups_are_open_pair_and_73248_73250",
      prof_split == sorted([expected_open, [73248, 73250]]),
      "profile split groups=%s" % prof_split)
check("open_pair_classes_still_separate",
      len({class_of(x) for x in expected_open}) == 2 and
      sorted(sorted(g) for g in our_classes
             if any(x in g for x in expected_open)) == expected_open_classes,
      "class roots: 66880/66881 -> %s; 66882/66891 -> %s; open=%s" %
      (class_of(66880), class_of(66882), True))

# bounds logic
bounds = {
    "lower": n_two, "upper": len(our_classes),
    "reason_lower": "each F16-isomorphism class has one F16 two-point invariant "
                    "value; %d distinct values were recomputed" % n_two,
    "reason_upper": "%d F16-isomorphism classes are explicitly witnessed "
                    "(25 F4 classes collapsed by %d new F16 edges)" %
                    (len(our_classes), len(new_edges)),
    "open_pair_decides": "only one 2-point collision remains, on {66880,66881,66882,66891} "
                         "(two final classes); N=22 iff these two classes are F16-isomorphic "
                         "(then the 2-point invariant is complete); N=23 otherwise "
                         "(this pair is the unique 2-point collision).",
}
check("bounds_22_le_N_le_23", bounds["lower"] == 22 and bounds["upper"] == 23 and
      22 <= n_two <= len(our_classes) <= 23,
      "lower=%d upper=%d" % (n_two, len(our_classes)))

# --------------------------------------------------------------------------
# 10. Open-pair invariant spot checks (all four reps).
# --------------------------------------------------------------------------
OPEN = [66880, 66881, 66882, 66891]


def line_config(g):
    n = len(g["xpts"])
    lmasks = g["lmasks"]
    lidx = g["line_idx"]
    eck = [i for i in range(n)
           if g["masks"][i].bit_count() == 49 and g["per_point_in_tan"][i] == 3]
    eckset = set(eck)
    line_eck = [sum(1 for i in L if i in eckset) for L in lidx]
    inter_count = [0] * len(lidx)
    inter_pairs = 0
    triple_points = set()
    for a in range(len(lidx)):
        for b in range(a + 1, len(lidx)):
            inter = lidx[a] & lidx[b]
            if inter:
                assert len(inter) == 1
                inter_pairs += 1
                inter_count[a] += 1
                inter_count[b] += 1
    total_pairs = len(lidx) * (len(lidx) - 1) // 2
    # tangent planes containing a line
    tan_planes_per_line = [
        sum(1 for P in range(n) if (lmasks[li] & ~g["masks"][P]) == 0)
        for li in range(len(lidx))
    ]
    # all tangent planes with >=3 lines: star (all 3 through P) vs triangle
    star = 0
    triangle = 0
    for p in range(n):
        inT = [li for li, lm in enumerate(lmasks) if (lm & ~g["masks"][p]) == 0]
        if len(inT) >= 3:
            if all(p in lidx[li] for li in inT):
                star += 1
            else:
                triangle += 1
    through_hist = Counter(g["through"].values())
    return {
        "n_lines": len(lidx),
        "n_eckardt": len(eck),
        "line_eckardt_histogram": {str(k): v for k, v in Counter(line_eck).items()},
        "line_eckardt_counts_all_5": all(x == 5 for x in line_eck),
        "line_intersection_counts_all_10": all(x == 10 for x in inter_count),
        "intersecting_line_pairs": inter_pairs,
        "skew_line_pairs": total_pairs - inter_pairs,
        "total_line_pairs": total_pairs,
        "tan_planes_per_line": {str(k): v for k, v in
                                sorted(Counter(tan_planes_per_line).items())},
        "tan_planes_per_line_all_17": all(x == 17 for x in tan_planes_per_line),
        "line_incidence_profile": {str(k): v for k, v in sorted(through_hist.items())},
        "eckardt_incidence_profile": {str(k): v for k, v in sorted(
            Counter(g["through"][i] for i in eck).items())},
        "star_tritangent_planes": star,
        "triangle_tritangent_planes": triangle,
        "all_45_Eckardt_are_star": star == 45 and triangle == 0,
    }


open_records = {}
local_hashes = {}
type_ref_hashes = {}
for rep in OPEN:
    g = G[rep]
    lc = line_config(g)
    tr = type_refined_counter(g)
    local_hashes[rep] = sig_hash(profile_hist(g))
    type_ref_hashes[rep] = hash_nested_counter(tr)
    open_records[rep] = {
        "n_points": len(g["xpts"]),
        "tangent_profile": [[a, b, n] for (a, b), n in sorted(g["tang"].items())],
        "two_point_profile": {str(k): v for k, v in sorted(g["h2"].items())},
        "local_type_sizes_histogram": {str(k): v for k, v in
                                       sorted(Counter(type_sizes(g)).items())},
        "n_distinct_local_profiles": len(profile_hist(g)),
        "local_profile_hash": local_hashes[rep],
        "type_refined_local_profile_hash": type_ref_hashes[rep],
        "line_configuration": lc,
    }

open_equal = {
    "tangent_profile_equal": len({tuple(map(tuple, open_records[r]["tangent_profile"]))
                                   for r in OPEN}) == 1,
    "two_point_profile_equal": all(open_records[r]["two_point_profile"] ==
                                   open_records[OPEN[0]]["two_point_profile"] for r in OPEN),
    "local_profiles_equal": len(set(local_hashes.values())) == 1,
    "type_refined_local_profiles_equal": len(set(type_ref_hashes.values())) == 1,
    "line_configuration_equal": all(open_records[r]["line_configuration"] ==
                                    open_records[OPEN[0]]["line_configuration"] for r in OPEN),
}
check("open_pair_all_invariants_equal_across_four_reps", all(open_equal.values()),
      "equal flags=%s" % open_equal)
lc0 = open_records[OPEN[0]]["line_configuration"]
check("open_pair_line_configuration_claims",
      lc0["n_lines"] == 27 and lc0["n_eckardt"] == 45 and
      lc0["line_eckardt_counts_all_5"] and
      lc0["line_intersection_counts_all_10"] and
      lc0["intersecting_line_pairs"] == 135 and
      lc0["skew_line_pairs"] == 216 and
      lc0["tan_planes_per_line_all_17"] and
      lc0["line_incidence_profile"] == {"1": 324, "3": 45} and
      lc0["all_45_Eckardt_are_star"] and
      lc0["eckardt_incidence_profile"] == {"3": 45},
      "27 lines; 45 Eckardt; 5 Eckardt/line; 10 intersections/line; "
      "135 intersecting / 216 skew pairs; 17 tan planes/line; "
      "line incidence {1:324,3:45}; 45 star tritangents, 0 triangles")

# transitivity / consistency checks
check("open_pair_same_reported_profile_and_two_point_values",
      all(open_records[r]["tangent_profile"] == [[1, 33, 324], [3, 49, 45]] and
          open_records[r]["two_point_profile"] == open_records[OPEN[0]]["two_point_profile"]
          for r in OPEN),
      "profile={(1,33):324,(3,49):45}; two-point histogram equal across all four")
check("reported_summary_open_pair_still_open",
      summ["remaining_candidate_pair"]["open"] is True and
      summ["remaining_candidate_pair"]["f4_classes"] == expected_open_classes and
      summ["bounds"]["lower"] == 22 and summ["bounds"]["upper"] == 23,
      "reported open pair=%s bounds=%s" %
      (summ["remaining_candidate_pair"]["f4_classes"], summ["bounds"]))

# --------------------------------------------------------------------------
# 11. Assemble output.
# --------------------------------------------------------------------------
failed = [c for c in checks if not c["ok"]]
out = {
    "title": "Independent verification of K2957 round-8 F16-isomorphism claims",
    "script": "verify_f16_iso.py",
    "generated_by": "subagent verifyf16iso (independent re-implementation)",
    "independence": (
        "Own GF(16)=F2[y]/(y^4+y^3+1), own PG(3,16), own cubic evaluation, "
        "tangent/line/local-profile code; no imports from census/fields/"
        "f16_* modules.  Only JSON data files were read.  K2957 elements are "
        "transported via the verified field isomorphism psi; F4 elements via "
        "the verified embedding F4->{0,1,6,7}."
    ),
    "field": {
        "own_model": "F2[y]/(y^4 + y^3 + 1)",
        "own_modulus": OWN_MODULUS,
        "field_axioms_ok": _field_ok,
        "y_order": _y_order,
        "k2957_encoding": "F2[x]/(x^4+x+1), base-2 digit vector (fields.gf(16))",
        "alpha_roots_of_x4_x_1_in_own_field": _alpha_roots,
        "psi_k2957_to_own": PSI,
        "psi_is_field_isomorphism": _psi_bij and _psi_hom,
        "f4_embedding_into_k2957_gf16": E4,
        "f4_embedding_ok": _e4_ok,
    },
    "pg316": {"n_points": NPTS, "normalisation": "first nonzero coordinate = 1"},
    "isomorphisms": iso_results,
    "local_profile_types": {
        "definition": "for P in X(F16): multiset over Q != P of "
                      "|X(F16) cap T_P X cap T_Q X|; types = equal local profiles",
        "invariance_argument": invariance_argument,
        "per_rep": local_claims,
        "empirical_pointwise_preservation": {
            "iso_67176_67194": iso_results[0]["local_profiles_preserved_pointwise"],
            "iso_69968_69969": iso_results[1]["local_profiles_preserved_pointwise"],
            "all_f4_certificates_local_profile_mismatches":
                [c["local_profile_mismatches"] for c in f4_certs],
        },
    },
    "basis_and_search_restrictions": basis_records,
    "recomputed_rows": {
        "n_rows": len(reps),
        "geometry_seconds": geo_seconds,
        "all_match_reported_f16_base_change_geometry": not mismatches,
        "mismatches": mismatches,
        "n_tangent_profile_values": n_prof,
        "n_two_point_values": n_two,
        "profile_collision_groups_36": sorted(v for v in prof_groups.values() if len(v) > 1),
        "two_point_collision_groups_36": sorted(v for v in two_groups.values() if len(v) > 1),
    },
    "f4_certificate_checks": {
        "n_f4_classes": len(f4_classes),
        "n_certificates": len(f4_certs),
        "certificates": f4_certs,
        "all_verified_as_f16_isomorphisms":
            all(c["verified_as_F16_iso"] for c in f4_certs),
    },
    "union_find": {
        "n_f2_orbits": 36,
        "n_f4_classes": len(f4_classes),
        "new_f16_edges_used": new_edges,
        "n_f16_classes": len(our_classes),
        "n_merged_groups": len(merged),
        "n_singletons": len(singletons),
        "merged_groups": [{"members": g,
                            "classes_f2": [rows[x]["class_f2"] for x in g],
                            "aut_f2": [rows[x]["aut_f2"] for x in g]}
                           for g in merged],
        "singletons": singletons,
        "classes": our_classes,
        "partition_matches_reported_summary": our_classes == reported_classes,
        "transitivity_67176_67194_67195":
            "67176~67194 by verified F16 iso; 67194~67195 by verified F4 iso "
            "(F4 embeds in F16 and certificate checked over all 4369 F16 points); "
            "hence the triple is one F16 class",
    },
    "remaining_candidate": {
        "open_rep_set": expected_open,
        "open_f4_classes": expected_open_classes,
        "two_point_split_groups": two_split,
        "profile_split_groups": prof_split,
        "is_only_remaining_two_point_candidate": two_split == [expected_open],
    },
    "open_pair_invariants": {
        "reps": OPEN,
        "equal_flags": open_equal,
        "per_rep": open_records,
        "three_point_tangent_histogram": {
            "computed": False,
            "note": "optional invariant not recomputed in this time-boxed verification; "
                    "profile/2-point/local/type-refined/line data recomputed and equal",
        },
    },
    "bounds": {
        **bounds,
        "claim": "22 <= N <= 23",
        "N_eq_22_iff_open_pair_isomorphic": True,
        "N_eq_23_iff_open_pair_nonisomorphic": True,
    },
    "checks": checks,
    "summary": {
        "n_checks": len(checks),
        "n_failed": len(failed),
        "failed": [c["name"] for c in failed],
        "all_checks_passed": not failed,
        "verdict": ("AGREEMENT: all claims independently reproduced; no discrepancy found"
                    if not failed else
                    "DISCREPANCIES FOUND: " + "; ".join(c["name"] for c in failed)),
    },
    "discrepancies": [],
    "elapsed_seconds": round(time.time() - START, 2),
}

with open(os.path.join(OUT, "verify_f16_iso.json"), "w", encoding="utf-8",
          newline="\n") as fh:
    json.dump(out, fh, indent=1, sort_keys=True, ensure_ascii=False)
    fh.write("\n")

print("checks: %d passed, %d failed (elapsed %.1fs)" %
      (len(checks) - len(failed), len(failed), out["elapsed_seconds"]))
for c in failed:
    print("FAILED:", c["name"], "|", c["detail"])
print("isos:", [(r["from"], r["to"], r["homogeneous"]["bad"],
                  r["coefficient_identity"]["T_of_Mx_equals_lambda_S"])
                 for r in iso_results])
print("local type sizes:", {r: local_claims[r]["type_sizes_sorted"]
                            for r in [67176, 67194, 67195, 69968, 69969]})
print("F16 classes:", len(our_classes), "merged:", [g for g in merged],
      "singletons:", len(singletons))
print("profile values:", n_prof, "two-point values:", n_two,
      "open split:", two_split, "profile split:", prof_split)
print("open line config:", {k: lc0[k] for k in
      ["n_lines", "n_eckardt", "intersecting_line_pairs", "skew_line_pairs",
       "line_incidence_profile", "star_tritangent_planes",
       "triangle_tritangent_planes"]})
print("verdict:", out["summary"]["verdict"])
