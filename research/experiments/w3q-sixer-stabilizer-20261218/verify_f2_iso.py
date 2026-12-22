#!/usr/bin/env python3
"""Independent verification of the F_2 isomorphism-class census (K2950).

This script deliberately does NOT import iso_classes_f2.py and does NOT run
f2_iso_scan.cpp.  It re-reads the published data files and independently:

  1. builds a DIFFERENT generating set of GL_4(F_2) (all 12 elementary
     transvections plus a 4-cycle permutation matrix), verifies by BFS that it
     generates all 20160 matrices, and recomputes the orbits of the 322560
     smooth cubic forms by substitution x -> M x into the 20 monomials of
     census.MONO order;
  2. verifies the orbit multiset against output/f2_isomorphism_classes.json,
     verifies every orbit has constant Frobenius class (as labelled in
     f2_smooth_forms.txt), and verifies each computed orbit equals the full
     GL_4(F_2)-orbit of its representative;
  3. verifies the per-class mass formula from the recomputed orbits against
     |C| P_C(2) / 51840 (|C|, P_C(2) from output/field_spectrum.json) and the
     total mass = 16;
  4. enumerates ALL 20160 elements of GL_4(F_2), computes the fixed subspace
     of each on the 20-dimensional space of cubic forms, and verifies
       sum_g #(smooth forms fixed by g) = 36 * 20160 = 725760
     directly; also counts |Stab(rep)| directly for every orbit;
  5. spot-checks the smooth set: ~25 forms are tested for smoothness by exact
     ideal-membership tests (exact_smooth.py, engines buchberger/grevlex/linear)
     and by an independent projective point scan over F_2,F_4,F_8,F_16; all 36
     orbit representatives and 500 random smooth forms are additionally tested
     by exact_smooth;
  6. finds candidate forms that match a t-vector class key but are NOT in the
     smooth list and exhibits singular points for them (over F_2, and two
     constructions over F_8); checks the 18 F_2 witnesses of
     output/minimal_field_witnesses.json are in the smooth set with matching
     labels; checks the count 322560 = |GL_4(F_2)| * 2^4;
  7. checks the per_class invariants and the checks/form_enumeration blocks of
     output/f2_isomorphism_classes.json for internal consistency.

Run from this directory:
    uv run --locked python verify_f2_iso.py

Only output/verify_f2_iso.json is written.
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import exact_smooth  # noqa: E402  (independent exact smoothness oracle)

GROUP_ORDER = 20160  # |GL_4(F_2)| = |PGL_4(F_2)|
MASS_DENOMINATOR = 51840  # |W(E6)|
N_FORMS = 322560

CHECKS = []


def check(name, ok):
    """Record a named boolean verification check."""
    ok = bool(ok)
    CHECKS.append({"name": name, "ok": ok})
    if not ok:
        print("CHECK FAILED:", name)
    return ok


def fraction_str(x):
    return "%d/%d" % (x.numerator, x.denominator)


def parse_fraction(s):
    n, d = s.split("/")
    return Fraction(int(n), int(d))


def bits_of(c, n=20):
    return [(c >> i) & 1 for i in range(n)]


# ---------------------------------------------------------------------------
# GL_4(F_2): matrices as 4-tuples of rows (row i = bit mask of coefficients)
# ---------------------------------------------------------------------------


def rank4(rows):
    r = list(rows)
    rk = 0
    for col in range(4):
        piv = None
        for i in range(rk, 4):
            if (r[i] >> col) & 1:
                piv = i
                break
        if piv is None:
            continue
        r[rk], r[piv] = r[piv], r[rk]
        for i in range(4):
            if i != rk and ((r[i] >> col) & 1):
                r[i] ^= r[rk]
        rk += 1
    return rk


def mat_mul(A, B):
    """Matrix product (rows are bit masks): (A B)_i = XOR_{j: A_ij} B_j."""
    out = []
    for a in A:
        x = 0
        aa = a
        while aa:
            lb = aa & -aa
            x ^= B[lb.bit_length() - 1]
            aa ^= lb
        out.append(x)
    return tuple(out)


IDENTITY = (1, 2, 4, 8)


def transvection(i, j):
    """Elementary transvection x_i -> x_i + x_j (row i has an extra bit j)."""
    rows = [1 << k for k in range(4)]
    rows[i] ^= 1 << j
    return tuple(rows)


TRANSVECTIONS = [transvection(i, j) for i in range(4) for j in range(4) if i != j]
PERMUTATION = (2, 4, 8, 1)  # y_0=x_1, y_1=x_2, y_2=x_3, y_3=x_0 (4-cycle)
GENERATORS = TRANSVECTIONS + [PERMUTATION]  # 13 matrices, not the script's pair


def generated_group(gens):
    """BFS closure of the identity under right multiplication by gens."""
    seen = {IDENTITY}
    frontier = [IDENTITY]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = mat_mul(g, x)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    return seen


# ---------------------------------------------------------------------------
# Cubic forms: 20 monomials in census.MONO order
#   census.MONO = [(a,b,c,d) for a in range(4) for b in range(4)
#                  for c in range(4) for d in range(4) if a+b+c+d == 3]
# ---------------------------------------------------------------------------

MONO = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 3]
MONO_INDEX = {e: i for i, e in enumerate(MONO)}

# All monomials of degree <= 3 (35), used for intermediate products.
ALL_EXPS = sorted(
    [(a, b, c, d) for a in range(4) for b in range(4)
     for c in range(4) for d in range(4) if a + b + c + d <= 3],
    key=lambda e: (sum(e), e))
ALL_INDEX = {e: i for i, e in enumerate(ALL_EXPS)}
NALL = len(ALL_EXPS)

# Product table for monomials whose total degree is <= 3.
PROD = [[-1] * NALL for _ in range(NALL)]
for _i, _e1 in enumerate(ALL_EXPS):
    for _j, _e2 in enumerate(ALL_EXPS):
        if sum(_e1) + sum(_e2) <= 3:
            PROD[_i][_j] = ALL_INDEX[tuple(_e1[t] + _e2[t] for t in range(4))]

# Degree-3 bits of ALL_EXPS mapped back to the 20-bit census.MONO encoding.
TO_MONO = [-1] * NALL
for _i, _e in enumerate(ALL_EXPS):
    if sum(_e) == 3:
        TO_MONO[_i] = MONO_INDEX[_e]

ONE = 1 << ALL_INDEX[(0, 0, 0, 0)]
UNITS = [ALL_INDEX[tuple(1 if t == j else 0 for t in range(4))]
         for j in range(4)]


def poly_mul(a, b):
    """Multiply two F_2 polynomials of degree <= 3 encoded as 35-bit masks."""
    r = 0
    aa = a
    while aa:
        lb = aa & -aa
        i = lb.bit_length() - 1
        aa ^= lb
        row = PROD[i]
        bb = b
        while bb:
            lb2 = bb & -bb
            j = lb2.bit_length() - 1
            bb ^= lb2
            k = row[j]
            if k >= 0:
                r ^= 1 << k
    return r


def monomial_images(M):
    """20-bit images of the 20 cubic monomials under x -> M x.

    Returns tuple imgs with imgs[j] = mask of F(M x) for the j-th MONO monomial.
    """
    y = []
    for i in range(4):
        row = M[i]
        m = 0
        for j in range(4):
            if (row >> j) & 1:
                m |= 1 << UNITS[j]
        y.append(m)
    # Build images for every monomial of degree <= 3, in increasing degree.
    img = [0] * NALL
    img[ALL_INDEX[(0, 0, 0, 0)]] = ONE
    for e in ALL_EXPS:
        if sum(e) == 0:
            continue
        i = next(t for t in range(4) if e[t])
        prev = list(e)
        prev[i] -= 1
        img[ALL_INDEX[e]] = poly_mul(img[ALL_INDEX[tuple(prev)]], y[i])
    out = []
    for e in MONO:
        p = img[ALL_INDEX[e]]
        m = 0
        while p:
            lb = p & -p
            k = lb.bit_length() - 1
            p ^= lb
            mm = TO_MONO[k]
            if mm >= 0:
                m |= 1 << mm
        out.append(m)
    return tuple(out)


def act_on_form(c, imgs):
    """Image of a 20-bit form under substitution with monomial images imgs."""
    r = 0
    while c:
        lb = c & -c
        r ^= imgs[lb.bit_length() - 1]
        c ^= lb
    return r


def make_action_table(imgs):
    """Split 20-bit form in two 10-bit halves for fast repeated action."""
    lo = [0] * 1024
    hi = [0] * 1024
    for v in range(1, 1024):
        lb = v & -v
        b = lb.bit_length() - 1
        lo[v] = lo[v ^ lb] ^ imgs[b]
        hi[v] = hi[v ^ lb] ^ imgs[b + 10]
    return lo, hi


def act_table(c, table):
    lo, hi = table
    return lo[c & 1023] ^ hi[c >> 10]


def kernel_basis_fixed(imgs):
    """Basis of {c : c is fixed by the action with monomial images imgs}.

    Columns are c_j = imgs[j] ^ 2^j; the fixed space is their kernel over F_2.
    Gaussian elimination on columns while tracking coefficient combinations.
    """
    cols = [imgs[j] ^ (1 << j) for j in range(20)]
    pivots = {}
    ker = []
    for j, v0 in enumerate(cols):
        v = v0
        comb = 1 << j
        while v:
            p = v.bit_length() - 1
            if p in pivots:
                bv, bc = pivots[p]
                v ^= bv
                comb ^= bc
            else:
                pivots[p] = (v, comb)
                break
        if v == 0:
            # comb has highest bit j: prior combos only use columns < j, so
            # these kernel vectors are automatically linearly independent.
            assert comb.bit_length() - 1 == j
            ker.append(comb)
    # Internal verification: every basis vector is in the kernel, and the
    # vectors have distinct leading bits (at the column where they appeared).
    for c in ker:
        z = 0
        cc = c
        while cc:
            lb = cc & -cc
            z ^= cols[lb.bit_length() - 1]
            cc ^= lb
        assert z == 0
    assert len(ker) == 20 - len(pivots)
    return ker


# ---------------------------------------------------------------------------
# Independent F_{2^k} arithmetic (k=1..4) for point counting / singular points
# ---------------------------------------------------------------------------

IRREDUCIBLE = {
    1: None,        # F_2
    2: 0b111,       # x^2 + x + 1
    3: 0b1011,      # x^3 + x + 1
    4: 0b10011,     # x^4 + x + 1
}
QUAD = [(a, b, c, d) for a in range(4) for b in range(4)
        for c in range(4) for d in range(4) if a + b + c + d == 2]
QUAD_INDEX = {e: i for i, e in enumerate(QUAD)}

# Derivative terms of a cubic monomial: for each variable, which MONO bits map
# to which quadratic monomial (coefficients in char 2 are 1 or 0).
DERIV_TERMS = []
for _i in range(4):
    _terms = []
    for _j, _e in enumerate(MONO):
        if _e[_i] % 2 == 1:
            _qe = list(_e)
            _qe[_i] -= 1
            _terms.append((_j, QUAD_INDEX[tuple(_qe)]))
    DERIV_TERMS.append(_terms)


def _gf_mul(a, b, k):
    poly = IRREDUCIBLE[k]
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & (1 << k):
            a ^= poly
    return r


def _gf_make_mul(k):
    q = 1 << k
    mul = [[0] * q for _ in range(q)]
    for a in range(q):
        for b in range(q):
            mul[a][b] = _gf_mul(a, b, k) if k > 1 else (a & b)
    return mul


def _projective_points(k):
    """All points of PG(3, F_{2^k}), first nonzero coordinate normalised to 1."""
    q = 1 << k
    pts = []
    for c in range(q):
        for d in range(q):
            for e in range(q):
                pts.append((1, c, d, e))
    for e in range(q):
        for f in range(q):
            pts.append((0, 1, e, f))
    for f in range(q):
        pts.append((0, 0, 1, f))
    pts.append((0, 0, 0, 1))
    return pts


def _build_level(k):
    q = 1 << k
    mul = _gf_make_mul(k)
    pts = _projective_points(k)
    # powers a^0..a^3
    pows = [[1] * 4 for _ in range(q)]
    for a in range(q):
        for e in range(1, 4):
            pows[a][e] = mul[pows[a][e - 1]][a]
    cubic_vals = []
    quad_vals = []
    for pt in pts:
        crow = []
        for e in MONO:
            v = 1
            for i in range(4):
                if e[i]:
                    v = mul[v][pows[pt[i]][e[i]]]
            crow.append(v)
        cubic_vals.append(crow)
        qrow = []
        for e in QUAD:
            v = 1
            for i in range(4):
                if e[i]:
                    v = mul[v][pows[pt[i]][e[i]]]
            qrow.append(v)
        quad_vals.append(qrow)
    return {"k": k, "q": q, "mul": mul, "points": pts,
            "cubic": cubic_vals, "quad": quad_vals}


LEVELS = {k: _build_level(k) for k in (1, 2, 3, 4)}


def eval_cubic(c, k, pi):
    row = LEVELS[k]["cubic"][pi]
    z = 0
    cc = c
    while cc:
        lb = cc & -cc
        cc ^= lb
        z ^= row[lb.bit_length() - 1]
    return z


def derivative_masks(c):
    out = []
    for terms in DERIV_TERMS:
        m = 0
        for j, q in terms:
            if (c >> j) & 1:
                m |= 1 << q
        out.append(m)
    return out


def eval_quad(mask, k, pi):
    row = LEVELS[k]["quad"][pi]
    z = 0
    cc = mask
    while cc:
        lb = cc & -cc
        cc ^= lb
        z ^= row[lb.bit_length() - 1]
    return z


def count_projective_zeros(c, k):
    n = 0
    for pi in range(len(LEVELS[k]["points"])):
        if eval_cubic(c, k, pi) == 0:
            n += 1
    return n


def t_vector(c):
    """(t_1,t_2,t_3,t_4) with t_k = (#zeros over F_{2^k} - 1 - 2^{2k}) / 2^k."""
    out = []
    for k in (1, 2, 3, 4):
        q = 1 << k
        nk = count_projective_zeros(c, k)
        assert (nk - 1 - q * q) % q == 0
        out.append((nk - 1 - q * q) // q)
    return tuple(out)


def find_singular_witness(c, max_level=4):
    """First projective point over F_{2^k}, k<=max_level, where all partials vanish."""
    dm = derivative_masks(c)
    for k in (1, 2, 3, 4):
        if k > max_level:
            break
        for pi, pt in enumerate(LEVELS[k]["points"]):
            if all(eval_quad(dm[i], k, pi) == 0 for i in range(4)):
                fv = eval_cubic(c, k, pi)
                if fv != 0:
                    # In char 2, sum x_i d_i F = 3 F = F, so this cannot happen.
                    continue
                return {
                    "field_degree": k,
                    "field_order": 1 << k,
                    "point": list(pt),
                    "point_index": pi,
                    "form_value": 0,
                    "partial_values": [0, 0, 0, 0],
                }
    return None


def singular_point_counts(c):
    dm = derivative_masks(c)
    out = {}
    for k in (1, 2, 3, 4):
        cnt = 0
        for pi in range(len(LEVELS[k]["points"])):
            if all(eval_quad(dm[i], k, pi) == 0 for i in range(4)):
                cnt += 1
        out[k] = cnt
    return out


def f2_nullspace_rows(rows, nvar=20):
    """Basis of {v in F_2^nvar : parity(v & row)=0 for every row}."""
    orig = list(rows)
    rows = list(rows)
    pivots = []
    r = 0
    for col in range(nvar):
        piv = None
        for i in range(r, len(rows)):
            if (rows[i] >> col) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> col) & 1):
                rows[i] ^= rows[r]
        pivots.append(col)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(nvar) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for i, p in enumerate(pivots):
            if (rows[i] >> f) & 1:
                v |= 1 << p
        basis.append(v)
    for v in basis:
        for row in orig:
            assert bin(v & row).count("1") % 2 == 0
    return basis


def rows_for_singular_point(k, pt):
    """F_2-linear equations in the 20 coefficients expressing F(pt)=dF(pt)=0."""
    lvl = LEVELS[k]
    pi = lvl["points"].index(tuple(pt))
    rows = []
    vals = lvl["cubic"][pi]
    for b in range(k):
        r = 0
        for j in range(20):
            if (vals[j] >> b) & 1:
                r |= 1 << j
        rows.append(r)
    qrow = lvl["quad"][pi]
    for i in range(4):
        vv = [0] * 20
        for j, q in DERIV_TERMS[i]:
            vv[j] = qrow[q]
        for b in range(k):
            r = 0
            for j in range(20):
                if (vv[j] >> b) & 1:
                    r |= 1 << j
            rows.append(r)
    return rows


def enumerate_span(basis):
    vals = [0]
    for b in basis:
        vals += [v ^ b for v in vals]
    return vals


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    t0 = time.time()

    # ---- load inputs -------------------------------------------------------
    with open(os.path.join(OUT, "f2_smooth_forms.txt"), encoding="utf-8") as fh:
        form_label = {}
        for line in fh:
            parts = line.split()
            c = int(parts[0])
            lab = parts[1]
            assert c not in form_label, "duplicate form in f2_smooth_forms.txt"
            form_label[c] = lab
    smooth_set = set(form_label)
    sorted_forms = sorted(smooth_set)

    with open(os.path.join(OUT, "f2_iso_scan_stats.txt"), encoding="utf-8") as fh:
        scan = {}
        for line in fh:
            p = line.split()
            if len(p) == 2:
                scan[p[0]] = int(p[1])

    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        spectrum = json.load(fh)
    fs_pc = {r["short_label"]: r for r in spectrum["per_class"]}
    class_order = sorted(fs_pc, key=lambda s: int(s[1:]))

    with open(os.path.join(OUT, "f2_class_keys.txt"), encoding="utf-8") as fh:
        key_to_label = {}
        for line in fh:
            p = line.split()
            key_to_label[tuple(int(x) for x in p[:4])] = p[4]
    label_to_key = {lab: key for key, lab in key_to_label.items()}

    with open(os.path.join(OUT, "f2_isomorphism_classes.json"),
              encoding="utf-8") as fh:
        iso = json.load(fh)

    with open(os.path.join(OUT, "minimal_field_witnesses.json"),
              encoding="utf-8") as fh:
        witnesses = json.load(fh)

    # ---- input sanity ------------------------------------------------------
    check("input.mono_count_20", len(MONO) == 20)
    check("input.mono_first_is_w3", MONO[0] == (0, 0, 0, 3))
    check("input.mono_last_is_x3", MONO[-1] == (3, 0, 0, 0))
    check("input.smooth_file_rows_322560", len(form_label) == N_FORMS)
    check("input.smooth_forms_all_nonzero_20bit",
          all(0 < c < (1 << 20) for c in smooth_set))
    check("input.smooth_labels_subset_of_25",
          set(form_label.values()) <= set(class_order))
    check("input.class_keys_25", len(key_to_label) == 25 and len(label_to_key) == 25)
    check("input.field_spectrum_25_classes",
          len(fs_pc) == 25 and len(class_order) == 25)
    check("input.field_spectrum_sizes_sum_51840",
          sum(int(fs_pc[l]["size"]) for l in class_order) == MASS_DENOMINATOR)
    check("input.class_keys_match_field_spectrum_t_prefix",
          all(tuple(fs_pc[l]["t_prefix"]) == label_to_key[l] for l in class_order))
    check("input.scan_smooth_equals_file_rows",
          scan.get("smooth") == len(smooth_set))
    check("input.scan_total_forms_is_2pow20_minus_1",
          scan.get("total_forms") == (1 << 20) - 1)

    # ---- group -------------------------------------------------------------
    all_mats = [rows for rows in itertools.product(range(16), repeat=4)
                if rank4(rows) == 4]
    gl4_set = set(all_mats)

    check("group.bruteforce_gl4_order_20160", len(gl4_set) == GROUP_ORDER)
    check("group.generators_count_13_distinct",
          len(GENERATORS) == 13 and len(set(GENERATORS)) == 13)
    check("group.generators_all_invertible",
          all(rank4(g) == 4 for g in GENERATORS))
    check("group.transvections_12_distinct",
          len(set(TRANSVECTIONS)) == 12)

    closure_all = generated_group(GENERATORS)
    check("group.my_generators_generate_20160",
          len(closure_all) == GROUP_ORDER)
    check("group.my_generated_set_equals_all_gl4",
          closure_all == gl4_set)

    closure_trans = generated_group(TRANSVECTIONS)
    check("group.transvections_alone_generate_20160",
          len(closure_trans) == GROUP_ORDER)

    reported_gens = [tuple(g) for g in iso.get("generators", [])]
    check("group.reported_generators_shape",
          len(reported_gens) == 2 and all(len(g) == 4 for g in reported_gens))
    check("group.reported_generators_invertible",
          all(rank4(g) == 4 for g in reported_gens))
    check("group.reported_generators_generate_20160",
          len(generated_group(reported_gens)) == GROUP_ORDER)

    print("group checks done: |GL4|=%d, my gens closure=%d (%.1fs)" % (
        len(gl4_set), len(closure_all), time.time() - t0))

    # ---- orbits via my generating set --------------------------------------
    gen_imgs = [monomial_images(g) for g in GENERATORS]
    gen_tables = [make_action_table(im) for im in gen_imgs]

    unseen = set(smooth_set)
    orbit_components = []
    orbit_labels_constant = True
    closure_violations = 0
    outside_examples = []

    while unseen:
        rep = min(unseen)
        comp = {rep}
        unseen.remove(rep)
        stack = [rep]
        while stack:
            x = stack.pop()
            for tab in gen_tables:
                y = act_table(x, tab)
                if y not in smooth_set:
                    closure_violations += 1
                    if len(outside_examples) < 20:
                        outside_examples.append(y)
                    continue
                if y in unseen:
                    unseen.remove(y)
                    comp.add(y)
                    stack.append(y)
        labs = {form_label[x] for x in comp}
        if len(labs) != 1:
            orbit_labels_constant = False
        orbit_components.append(comp)

    n_orbits = len(orbit_components)
    n_visited = sum(len(o) for o in orbit_components)

    check("orbits.generators_preserve_smooth_set", closure_violations == 0)
    check("orbits.bfs_covers_all_322560_smooth_forms",
          n_visited == N_FORMS and not unseen)
    check("orbits.number_of_orbits_is_36", n_orbits == 36)
    check("orbits.every_orbit_has_constant_frobenius_class",
          orbit_labels_constant)

    my_orbits = []
    form_to_oid = {}
    for oid, comp in enumerate(orbit_components):
        rep = min(comp)
        size = len(comp)
        if GROUP_ORDER % size != 0:
            check("orbits.size_divides_group_order_%d" % oid, False)
        lab = next(iter({form_label[x] for x in comp}))
        o = {
            "rep": rep,
            "size": size,
            "aut_order": GROUP_ORDER // size,
            "class": lab,
        }
        my_orbits.append(o)
        for x in comp:
            form_to_oid[x] = oid

    my_orbits_by_rep = {o["rep"]: o for o in my_orbits}
    my_orbit_by_oid = my_orbits

    # ---- compare orbit multiset with reported JSON -------------------------
    json_orbits = iso["orbits"]
    my_multiset = sorted((o["class"], o["size"], o["aut_order"])
                         for o in my_orbits)
    json_multiset = sorted((r["class"], r["size"], r["aut_order"])
                           for r in json_orbits)
    multiset_equal = my_multiset == json_multiset

    check("compare.orbit_multiset_class_size_aut_equals_json", multiset_equal)

    orbit_row_mismatches = []
    json_oids = []
    rep_equals_my_min = 0
    for r in json_orbits:
        rep = int(r["rep"])
        oid = form_to_oid.get(rep)
        row_ok = True
        if oid is None:
            row_ok = False
        else:
            o = my_orbits[oid]
            json_oids.append(oid)
            if (r.get("class") != o["class"] or int(r.get("size", -1)) != o["size"]
                    or int(r.get("aut_order", -1)) != o["aut_order"]):
                row_ok = False
            if r.get("rep_coefficients") != bits_of(rep):
                row_ok = False
            if rep == o["rep"]:
                rep_equals_my_min += 1
        if not row_ok:
            orbit_row_mismatches.append(r.get("rep"))
    check("compare.json_orbit_rows_match_my_orbits_by_rep",
          not orbit_row_mismatches and len(json_orbits) == n_orbits)
    check("compare.json_orbit_reps_are_my_minimum_reps",
          rep_equals_my_min == n_orbits)
    check("compare.json_orbit_covers_each_my_orbit_once",
          len(set(json_oids)) == n_orbits and len(json_oids) == n_orbits)
    check("compare.reported_n_iso_classes_36",
          iso.get("n_iso_classes") == n_orbits == 36)
    check("compare.reported_n_forms_322560",
          iso.get("n_forms") == len(smooth_set) == N_FORMS)
    check("compare.reported_group_order_20160",
          iso.get("group_order") == GROUP_ORDER)
    check("compare.reported_orbit_size_histogram",
          iso.get("orbit_size_histogram") ==
          {str(k): v for k, v in sorted(Counter(o["size"] for o in my_orbits).items())})
    check("compare.reported_aut_order_histogram",
          iso.get("aut_order_histogram") ==
          {str(k): v for k, v in
           sorted(Counter(o["aut_order"] for o in my_orbits).items())})

    print("orbit BFS done: %d orbits (%.1fs)" % (n_orbits, time.time() - t0))

    # ---- mass formula from my orbits --------------------------------------
    my_by_class = defaultdict(list)
    for o in my_orbits:
        my_by_class[o["class"]].append(o)

    mass_total = Fraction(0)
    my_per_class = {}
    for lab in class_order:
        fr = fs_pc[lab]
        size = int(fr["size"])
        p2 = int(fr["P_at_2"])
        os_ = my_by_class.get(lab, [])
        auts = sorted(o["aut_order"] for o in os_)
        mass = sum((Fraction(1, a) for a in auts), Fraction(0))
        exp_mass = Fraction(size * p2, MASS_DENOMINATOR)
        forms = sum(o["size"] for o in os_)
        exp_forms_frac = Fraction(7, 18) * size * p2
        assert exp_forms_frac.denominator == 1, (lab, exp_forms_frac)
        exp_forms = int(exp_forms_frac)
        mass_total += mass
        my_per_class[lab] = {
            "class": lab,
            "size": size,
            "P_at_2": p2,
            "order": int(fr["order"]),
            "trace": int(fr["trace"]),
            "rational_lines": sum(1 for x in fr["cycle_type_27"] if x == 1),
            "n_iso": len(os_),
            "aut_orders": auts,
            "aut_order_counts": {str(k): v for k, v in
                                 sorted(Counter(auts).items())},
            "mass": mass,
            "mass_expected": exp_mass,
            "forms": forms,
            "forms_predicted": exp_forms,
            "mass_ok": mass == exp_mass,
            "forms_ok": forms == exp_forms,
        }

    class_mass_ok = all(r["mass_ok"] for r in my_per_class.values())
    class_forms_ok = all(r["forms_ok"] for r in my_per_class.values())
    mass_total_ok = mass_total == 16
    sum_size_p2 = sum(int(fs_pc[l]["size"]) * int(fs_pc[l]["P_at_2"])
                      for l in class_order)
    expected_mass_total = Fraction(sum_size_p2, MASS_DENOMINATOR)

    check("mass.every_class_mass_equals_size_times_P2_over_51840", class_mass_ok)
    check("mass.every_class_forms_equal_7_over_18_size_P2", class_forms_ok)
    check("mass.total_mass_equals_16", mass_total_ok)
    check("mass.sum_size_times_P2_is_829440", sum_size_p2 == 829440)
    check("mass.expected_total_mass_from_spectrum_is_16",
          expected_mass_total == 16)
    check("mass.total_forms_equals_sum_class_forms",
          sum(r["forms"] for r in my_per_class.values()) == N_FORMS)

    # per-class JSON comparison
    json_pc_rows = iso["per_class"]
    json_pc = {r["class"]: r for r in json_pc_rows}
    pc_mismatches = []
    if set(json_pc) != set(class_order):
        pc_mismatches.append({"class_set": "differs"})
    for lab in class_order:
        j = json_pc.get(lab)
        if j is None:
            continue
        m = my_per_class[lab]
        for field in ("order", "trace", "size", "P_at_2", "rational_lines",
                      "n_iso", "aut_orders", "aut_order_counts", "mass",
                      "mass_expected", "mass_ok", "forms", "forms_predicted",
                      "forms_ok"):
            if field in ("mass", "mass_expected"):
                mine = fraction_str(m[field])
            else:
                mine = m[field]
            if j.get(field) != mine:
                pc_mismatches.append({"class": lab, "field": field,
                                      "mine": mine, "json": j.get(field)})
    check("compare.per_class_rows_all_match_recomputed", not pc_mismatches)
    check("compare.reported_mass_total_16", iso.get("mass_total") == "16")
    check("compare.reported_mass_expected_16", iso.get("mass_expected") == "16")

    print("mass done: total=%s (%.1fs)" % (mass_total, time.time() - t0))

    # ---- Burnside over ALL 20160 group elements ---------------------------
    all_imgs = [monomial_images(M) for M in all_mats]

    dims = Counter()
    fixed_smooth_total = 0
    my_reps = [o["rep"] for o in my_orbits]
    stab = {r: 0 for r in my_reps}
    basis_checks_ok = True

    for imgs in all_imgs:
        basis = kernel_basis_fixed(imgs)
        d = len(basis)
        dims[d] += 1
        for b in basis:
            if act_on_form(b, imgs) != b:
                basis_checks_ok = False
        vals = enumerate_span(basis)
        fixed_smooth_total += sum(1 for v in vals if v in smooth_set)
        for r in my_reps:
            if act_on_form(r, imgs) == r:
                stab[r] += 1

    burnside_frac = Fraction(fixed_smooth_total, GROUP_ORDER)
    sum_2d = sum((1 << d) * n for d, n in dims.items())
    total_orbits_all_forms = Fraction(sum_2d, GROUP_ORDER)
    singular_orbits = (int(total_orbits_all_forms) - n_orbits
                       if total_orbits_all_forms.denominator == 1 else None)

    check("burnside.fixed_subspace_basis_vectors_are_fixed", basis_checks_ok)
    check("burnside.dim_histogram_counts_all_20160_elements",
          sum(dims.values()) == GROUP_ORDER)
    check("burnside.only_identity_fixes_all_20_dimensions", dims[20] == 1)
    check("burnside.fixed_smooth_total_equals_725760",
          fixed_smooth_total == 36 * GROUP_ORDER == 725760)
    check("burnside.burnside_sum_over_group_equals_36_orbits",
          burnside_frac == 36 == n_orbits)
    check("burnside.fixed_smooth_total_equals_sum_orbit_size_times_aut",
          fixed_smooth_total == sum(o["size"] * o["aut_order"]
                                    for o in my_orbits))
    check("burnside.sum_2_to_dim_equals_2862720", sum_2d == 2862720)
    check("burnside.total_orbits_all_forms_equals_142",
          total_orbits_all_forms == 142)
    check("burnside.singular_form_orbits_equals_106", singular_orbits == 106)

    stab_matches = all(stab[o["rep"]] == o["aut_order"]
                       and stab[o["rep"]] * o["size"] == GROUP_ORDER
                       for o in my_orbits)
    check("burnside.direct_stabilizer_counts_match_20160_over_orbit_size",
          stab_matches)

    print("burnside done: fixed_total=%d, dims=%s (%.1fs)" % (
        fixed_smooth_total, dict(sorted(dims.items())), time.time() - t0))

    # ---- verify each BFS orbit is a full GL4 orbit -------------------------
    full_orbit_ok = True
    full_orbit_mismatches = []
    for oid, o in enumerate(my_orbits):
        rep = o["rep"]
        images = {act_on_form(rep, imgs) for imgs in all_imgs}
        if images != orbit_components[oid]:
            full_orbit_ok = False
            full_orbit_mismatches.append(rep)
    check("orbits.each_bfs_orbit_equals_full_gl4_orbit_of_rep", full_orbit_ok)

    # ---- spot checks: smooth forms -----------------------------------------
    by_class_forms = defaultdict(list)
    for c, lab in form_label.items():
        by_class_forms[lab].append(c)

    sample = []
    sample_selection = {}
    for lab in class_order:
        if by_class_forms.get(lab):
            c = min(by_class_forms[lab])
            if c not in sample_selection:
                sample.append(c)
                sample_selection[c] = "one_per_class_min:%s" % lab
    for tag, c in (("first_sorted", sorted_forms[0]), ("last_sorted", sorted_forms[-1])):
        if c not in sample_selection:
            sample.append(c)
            sample_selection[c] = tag
    rng = random.Random(20261222)
    while len(sample) < 25:
        c = rng.choice(sorted_forms)
        if c not in sample_selection:
            sample.append(c)
            sample_selection[c] = "random:seed=20261222"

    smooth_rows = []
    for c in sample:
        lab = form_label[c]
        form = {MONO[j]: 1 for j in range(20) if (c >> j) & 1}
        res = {
            "form": c,
            "label": lab,
            "selection": sample_selection[c],
            "exact_smooth_buchberger":
                exact_smooth.is_smooth(form, 2, engine="buchberger"),
            "exact_smooth_grevlex":
                exact_smooth.is_smooth(form, 2, engine="grevlex"),
            "exact_smooth_linear":
                exact_smooth.is_smooth(form, 2, engine="linear"),
            "chart_verdicts_buchberger":
                exact_smooth.chart_verdicts(form, 2, engine="buchberger"),
            "chart_verdicts_linear":
                exact_smooth.chart_verdicts(form, 2, engine="linear"),
            "point_scan_singular_counts": singular_point_counts(c),
            "t_vector": list(t_vector(c)),
        }
        res["t_vector_matches_label_key"] = (
            tuple(res["t_vector"]) == label_to_key[lab])
        res["all_ok"] = (
            res["exact_smooth_buchberger"] and res["exact_smooth_grevlex"]
            and res["exact_smooth_linear"]
            and all(res["chart_verdicts_buchberger"])
            and all(res["chart_verdicts_linear"])
            and all(v == 0 for v in res["point_scan_singular_counts"].values())
            and res["t_vector_matches_label_key"])
        smooth_rows.append(res)

    smooth_sample_ok = all(r["all_ok"] for r in smooth_rows)
    check("spot.smooth_sample_n_25", len(smooth_rows) == 25)
    check("spot.smooth_sample_all_exact_smooth_and_no_F16_singular", smooth_sample_ok)
    check("spot.smooth_sample_all_t_vectors_match_class_key",
          all(r["t_vector_matches_label_key"] for r in smooth_rows))

    # exact smoothness of all 36 orbit reps
    rep_exact_ok = True
    for o in my_orbits:
        c = o["rep"]
        form = {MONO[j]: 1 for j in range(20) if (c >> j) & 1}
        if not (exact_smooth.is_smooth(form, 2, engine="buchberger")
                and exact_smooth.is_smooth(form, 2, engine="linear")):
            rep_exact_ok = False
    check("spot.all_36_orbit_reps_exact_smooth", rep_exact_ok)

    # larger random exact-smoothness sweep
    sweep_rng = random.Random(20261223)
    sweep_sample = sweep_rng.sample(sorted_forms, 500)
    sweep_bad = []
    for c in sweep_sample:
        form = {MONO[j]: 1 for j in range(20) if (c >> j) & 1}
        if not (exact_smooth.is_smooth(form, 2, engine="buchberger")
                and exact_smooth.is_smooth(form, 2, engine="linear")):
            sweep_bad.append(c)
    check("spot.random_500_smooth_forms_exact_smooth", not sweep_bad)

    print("smooth spot checks done (%.1fs)" % (time.time() - t0))

    # ---- spot checks: non-smooth candidate forms ---------------------------
    cand_rng = random.Random(20261222)
    random_candidates = []
    trials = 0
    while len(random_candidates) < 12 and trials < 200000:
        trials += 1
        c = cand_rng.randrange(1, 1 << 20)
        tv = t_vector(c)
        if tv in key_to_label and c not in smooth_set:
            random_candidates.append((c, tv, key_to_label[tv]))

    cand_rows = []
    for c, tv, lab in random_candidates:
        w = find_singular_witness(c)
        d = derivative_masks(c)
        ok_w = (w is not None and w["field_degree"] <= 2
                and eval_cubic(c, w["field_degree"], w["point_index"]) == 0
                and all(eval_quad(d[i], w["field_degree"], w["point_index"]) == 0
                        for i in range(4)))
        form = {MONO[j]: 1 for j in range(20) if (c >> j) & 1}
        row = {
            "form": c,
            "coefficients": bits_of(c),
            "t_vector": list(tv),
            "class_key": list(tv),
            "label": lab,
            "in_smooth_list": c in smooth_set,
            "witness": w,
            "witness_verified": bool(ok_w),
            "exact_smooth_buchberger": exact_smooth.is_smooth(
                form, 2, engine="buchberger"),
            "how_found": "random search (seed 20261222), t-vector matches class key",
        }
        cand_rows.append(row)

    check("spot.random_candidate_search_found_12", len(random_candidates) == 12)
    check("spot.all_random_candidates_key_match_and_not_smooth",
          all((not r["in_smooth_list"]) and tuple(r["t_vector"]) in key_to_label
              for r in cand_rows))
    check("spot.all_random_candidates_singular_witness_verified",
          all(r["witness_verified"] for r in cand_rows))
    check("spot.all_random_candidates_exact_smooth_false",
          all(r["exact_smooth_buchberger"] is False for r in cand_rows))

    # Construct forms with a singular point over F_8 (not just F_2): solve the
    # F_2-linear conditions F(P)=dF(P)=0 for a chosen F_8 point P, then filter
    # for key-matching non-smooth forms whose first singular level is 3.
    f8_rows = []
    f8_construction = []
    for pt in [(1, 2, 3, 4), (1, 3, 5, 2)]:
        rows_eq = rows_for_singular_point(3, pt)
        basis_eq = f2_nullspace_rows(rows_eq)
        sols = enumerate_span(basis_eq)
        picked = None
        for c in sols:
            if c == 0:
                continue
            tv = t_vector(c)
            if tv not in key_to_label or c in smooth_set:
                continue
            w = find_singular_witness(c)
            if w is None or w["field_degree"] != 3:
                continue
            d = derivative_masks(c)
            ok_w = (eval_cubic(c, 3, w["point_index"]) == 0
                    and all(eval_quad(d[i], 3, w["point_index"]) == 0
                            for i in range(4)))
            form = {MONO[j]: 1 for j in range(20) if (c >> j) & 1}
            picked = {
                "form": c,
                "coefficients": bits_of(c),
                "t_vector": list(tv),
                "class_key": list(tv),
                "label": key_to_label[tv],
                "in_smooth_list": False,
                "witness": w,
                "witness_verified": bool(ok_w),
                "exact_smooth_buchberger": exact_smooth.is_smooth(
                    form, 2, engine="buchberger"),
                "how_found": "F_2-linear system F(P)=dF(P)=0 at an F_8 point",
                "construction_point_F8": list(pt),
                "construction_nullspace_dim": len(basis_eq),
                "construction_solutions": len(sols),
            }
            break
        if picked is not None:
            f8_rows.append(picked)
            f8_construction.append({"point_F8": list(pt),
                                    "nullspace_dim": len(basis_eq),
                                    "solutions": len(sols),
                                    "picked": picked["form"]})

    check("spot.F8_constructed_candidates_found_2", len(f8_rows) == 2)
    check("spot.F8_candidates_key_match_not_smooth_and_first_singular_at_F8",
          all((not r["in_smooth_list"]) and r["witness"] is not None
              and r["witness"]["field_degree"] == 3
              and r["witness_verified"] and r["exact_smooth_buchberger"] is False
              for r in f8_rows))

    # ---- F_2 witnesses from minimal_field_witnesses.json -------------------
    f2_witness_rows = [r for r in witnesses["rows"] if r.get("field") == 2]
    f2_witness_checks = []
    for r in f2_witness_rows:
        coeffs = [int(x) for x in r["coefficients"]]
        form_int = sum(bit << j for j, bit in enumerate(coeffs))
        in_smooth = form_int in smooth_set
        lab_file = form_label.get(form_int)
        tv = t_vector(form_int) if in_smooth else None
        key = label_to_key.get(r["label"])
        ok = bool(
            key is not None
            and len(coeffs) == 20
            and all(x in (0, 1) for x in coeffs)
            and in_smooth
            and lab_file == r["label"]
            and tv is not None and tuple(tv) == key
            and list(r.get("t_values", [])) == list(key))
        f2_witness_checks.append({
            "label": r["label"],
            "form": form_int,
            "coefficients": coeffs,
            "in_smooth_list": in_smooth,
            "smooth_file_label": lab_file,
            "t_vector": list(tv) if tv is not None else None,
            "class_key": list(key) if key is not None else None,
            "ok": bool(ok),
        })

    check("spot.F2_witness_rows_count_18", len(f2_witness_rows) == 18)
    check("spot.all_18_F2_witnesses_in_smooth_with_matching_label",
          len(f2_witness_checks) == 18 and all(x["ok"] for x in f2_witness_checks))
    check("spot.F2_witness_labels_match_classes_by_min_q_2",
          sorted(x["label"] for x in f2_witness_checks) ==
          sorted(spectrum["summary"]["classes_by_min_q_short"]["2"]))

    # ---- count identities ---------------------------------------------------
    count_identity_ok = (
        GROUP_ORDER * (2 ** 4) == N_FORMS == 20160 * 16
        and Fraction(7, 18) * sum_size_p2 == N_FORMS
        and sum_size_p2 == MASS_DENOMINATOR * 16)
    check("count.322560_equals_GL4_order_times_16", count_identity_ok)

    # ---- internal consistency of reported JSON blocks ----------------------
    jchk = iso["checks"]
    jfe = iso["form_enumeration"]
    expected_hist = {str(k): v for k, v in sorted(dims.items())}
    dim_hist_matches = jchk.get("fixed_space_dim_histogram") == expected_hist
    check("json.checks.fixed_space_dim_histogram_matches_mine", dim_hist_matches)
    check("json.checks.fixed_smooth_total_725760",
          jchk.get("fixed_smooth_total") == fixed_smooth_total == 725760)
    check("json.checks.fixed_smooth_total_equals_36_times_20160",
          jchk.get("fixed_smooth_total") == 36 * GROUP_ORDER)
    check("json.checks.sum_of_2_to_dim_2862720",
          jchk.get("sum_of_2_to_dim") == sum_2d == 2862720)
    check("json.checks.total_orbits_all_forms_142",
          jchk.get("total_orbits_all_forms_burnside") == 142)
    check("json.checks.singular_form_orbits_106",
          jchk.get("singular_form_orbits") == 106)
    check("json.checks.burnside_number_of_orbits_36_over_1",
          jchk.get("burnside_number_of_orbits") == "36/1")
    check("json.checks.burnside_equals_bfs_orbits",
          jchk.get("burnside_equals_bfs_orbits") is True
          and burnside_frac == n_orbits)
    check("json.checks.all_orbits_have_constant_class",
          jchk.get("all_orbits_have_constant_class") is True
          and orbit_labels_constant)
    check("json.checks.all_masses_equal_exact_prediction",
          jchk.get("all_masses_equal_exact_prediction") is True
          and class_mass_ok)
    check("json.checks.all_form_counts_equal_exact_prediction",
          jchk.get("all_form_counts_equal_exact_prediction") is True
          and class_forms_ok)
    check("json.checks.stabilizer_counts_match_20160_over_orbit_size",
          jchk.get("stabilizer_counts_match_20160_over_orbit_size") is True
          and stab_matches)

    # scan stats and form_enumeration
    label_counts = Counter(form_label.values())
    cand_counts = {lab: scan.get("cand_" + lab) for lab in class_order}
    smooth_counts = {lab: scan.get("smooth_" + lab) for lab in class_order}
    expected_smooth_counts = {lab: my_per_class[lab]["forms_predicted"]
                              for lab in class_order}

    check("json.form_enum.total_forms_1048575",
          jfe.get("total_forms") == scan.get("total_forms") == (1 << 20) - 1)
    check("json.form_enum.candidates_515895",
          jfe.get("candidates_t_key_match") == scan.get("candidates") == 515895)
    check("json.form_enum.smooth_322560",
          jfe.get("smooth") == scan.get("smooth") == N_FORMS)
    check("json.form_enum.singular_total_193335",
          jfe.get("singular_total") == scan.get("singular_total") == 193335)
    singular_at = jfe.get("singular_at", {})
    check("json.form_enum.singular_at_matches_scan",
          singular_at == {"F2": scan.get("singular_at_F2"),
                          "F4": scan.get("singular_at_F4"),
                          "F8": scan.get("singular_at_F8"),
                          "F16": scan.get("singular_at_F16")})
    check("json.form_enum.singular_at_F2_192375_F4_0_F8_960_F16_0",
          singular_at == {"F2": 192375, "F4": 0, "F8": 960, "F16": 0})
    check("json.form_enum.singular_at_sums_to_singular_total",
          sum(singular_at.values()) == 193335 ==
          scan["candidates"] - scan["smooth"])
    check("json.form_enum.candidate_counts_match_scan",
          jfe.get("candidate_counts") == cand_counts
          and all(v is not None for v in cand_counts.values()))
    check("json.form_enum.smooth_counts_match_scan_and_file",
          jfe.get("smooth_counts") == smooth_counts
          and smooth_counts == {lab: label_counts.get(lab, 0)
                                for lab in class_order})
    check("json.form_enum.smooth_counts_sum_322560",
          sum(v for v in smooth_counts.values() if v is not None) == N_FORMS)
    check("json.form_enum.candidate_counts_sum_515895",
          sum(v for v in cand_counts.values() if v is not None) == 515895)
    check("json.form_enum.candidate_counts_ge_smooth_counts_and_diffs_sum",
          all(cand_counts[lab] >= smooth_counts[lab]
              for lab in class_order)
          and sum(cand_counts[lab] - smooth_counts[lab]
                  for lab in class_order) == 193335)
    check("json.form_enum.smooth_counts_equal_7_over_18_size_P2",
          smooth_counts == expected_smooth_counts
          and jfe.get("smooth_counts_equal_exact_prediction") is True)
    check("json.form_enum.smooth_counts_equal_my_orbit_forms",
          all(smooth_counts[lab] == my_per_class[lab]["forms"]
              for lab in class_order))
    check("json.form_enum.smooth_total_formula_string_present",
          "20160" in str(jfe.get("smooth_total_formula", ""))
          and "322560" in str(jfe.get("smooth_total_formula", "")))
    check("json.form_enum.smooth_count_formula_string_present",
          "7/18" in str(jfe.get("smooth_count_formula", "")))

    # JSON form_enumeration candidate/smooth blocks must themselves add up the
    # same way as the raw scan stats.
    check("json.form_enum.candidate_counts_total_matches_candidates",
          sum(jfe.get("candidate_counts", {}).values()) ==
          jfe.get("candidates_t_key_match") == 515895)
    check("json.form_enum.smooth_counts_total_matches_smooth",
          sum(jfe.get("smooth_counts", {}).values()) == jfe.get("smooth") == 322560)
    check("json.form_enum.singular_total_equals_candidates_minus_smooth",
          jfe.get("candidates_t_key_match") - jfe.get("smooth") ==
          jfe.get("singular_total") == 193335)

    # scan stats internal consistency
    check("scan.smooth_equals_smooth_count_sum",
          scan.get("smooth") == sum(smooth_counts.values()))
    check("scan.candidates_equals_candidate_count_sum",
          scan.get("candidates") == sum(cand_counts.values()))
    check("scan.singular_total_equals_candidates_minus_smooth",
          scan.get("singular_total") ==
          scan.get("candidates") - scan.get("smooth") == 193335)
    check("scan.singular_at_sum_equals_singular_total",
          scan.get("singular_at_F2") + scan.get("singular_at_F4") +
          scan.get("singular_at_F8") + scan.get("singular_at_F16") ==
          scan.get("singular_total"))
    check("scan.label_counts_equal_smooth_file_counts",
          smooth_counts == {lab: label_counts.get(lab, 0)
                            for lab in class_order})
    check("input.smooth_labels_distinct_count_18",
          len(label_counts) == 18)

    # ---- save report -------------------------------------------------------
    elapsed = time.time() - t0
    failed = [c["name"] for c in CHECKS if not c["ok"]]
    all_passed = not failed

    report = {
        "title": "Independent verification of the F_2 isomorphism-class census",
        "q": 2,
        "script": "verify_f2_iso.py",
        "inputs": {
            "smooth_forms": "output/f2_smooth_forms.txt",
            "scan_stats": "output/f2_iso_scan_stats.txt",
            "class_keys": "output/f2_class_keys.txt",
            "field_spectrum": "output/field_spectrum.json",
            "isomorphism_classes": "output/f2_isomorphism_classes.json",
            "minimal_field_witnesses": "output/minimal_field_witnesses.json",
        },
        "summary": {
            "all_checks_passed": all_passed,
            "n_checks": len(CHECKS),
            "n_failed": len(failed),
            "failed_checks": failed,
            "runtime_seconds": round(elapsed, 2),
        },
        "group": {
            "order": GROUP_ORDER,
            "description": "GL_4(F_2) = PGL_4(F_2); rows are bit masks, x -> M x",
            "generators": [list(g) for g in GENERATORS],
            "generator_description": (
                "12 elementary transvections E_ij (i != j) plus the 4-cycle "
                "permutation (2,4,8,1); deliberately different from the "
                "reported random pair"),
            "n_generators": len(GENERATORS),
            "transvections_only_order": len(closure_trans),
            "my_closure_order": len(closure_all),
            "bruteforce_gl4_order": len(gl4_set),
            "my_closure_equals_bruteforce_gl4": closure_all == gl4_set,
            "reported_generators": [list(g) for g in reported_gens],
            "reported_generators_closure_order":
                len(generated_group(reported_gens)),
        },
        "orbits": {
            "n_forms": len(smooth_set),
            "n_orbits": n_orbits,
            "n_visited": n_visited,
            "closure_violations": closure_violations,
            "all_orbits_constant_class": orbit_labels_constant,
            "multiset_equal_json": multiset_equal,
            "json_rep_equals_my_min_count": rep_equals_my_min,
            "my_orbit_size_histogram": {
                str(k): v for k, v in sorted(Counter(o["size"] for o in my_orbits).items())},
            "my_aut_order_histogram": {
                str(k): v for k, v in
                sorted(Counter(o["aut_order"] for o in my_orbits).items())},
            "each_bfs_orbit_equals_full_gl4_orbit": full_orbit_ok,
            "full_orbit_mismatches": full_orbit_mismatches,
            "orbit_rows": my_orbits,
        },
        "mass": {
            "formula": "sum_{orbits in C} 1/|Aut| = |C| P_C(2) / 51840",
            "total_mass": fraction_str(mass_total),
            "total_mass_expected": "16",
            "mass_total_ok": mass_total_ok,
            "sum_size_times_P_at_2": sum_size_p2,
            "sum_size_times_P_at_2_over_51840": fraction_str(expected_mass_total),
            "all_classes_mass_ok": class_mass_ok,
            "all_classes_forms_ok": class_forms_ok,
            "per_class": [
                {
                    "class": lab,
                    "size": r["size"],
                    "P_at_2": r["P_at_2"],
                    "n_iso": r["n_iso"],
                    "aut_orders": r["aut_orders"],
                    "mass": fraction_str(r["mass"]),
                    "mass_expected": fraction_str(r["mass_expected"]),
                    "mass_ok": r["mass_ok"],
                    "forms": r["forms"],
                    "forms_predicted": r["forms_predicted"],
                    "forms_ok": r["forms_ok"],
                }
                for lab, r in ((l, my_per_class[l]) for l in class_order)
            ],
            "per_class_json_mismatches": pc_mismatches,
        },
        "burnside": {
            "group_order": GROUP_ORDER,
            "fixed_smooth_total": fixed_smooth_total,
            "expected_36_times_20160": 36 * GROUP_ORDER,
            "fixed_smooth_total_ok": fixed_smooth_total == 36 * GROUP_ORDER == 725760,
            "burnside_orbits": fraction_str(burnside_frac),
            "burnside_equals_bfs_orbits": burnside_frac == n_orbits,
            "fixed_space_dim_histogram": expected_hist,
            "sum_of_2_to_dim": sum_2d,
            "total_orbits_all_forms_burnside": (
                int(total_orbits_all_forms)
                if total_orbits_all_forms.denominator == 1 else
                fraction_str(total_orbits_all_forms)),
            "singular_form_orbits": singular_orbits,
            "direct_stabilizers_match_orbit_sizes": stab_matches,
            "direct_stabilizer_counts": {str(r): stab[r] for r in my_reps},
            "all_fixed_basis_vectors_fixed": basis_checks_ok,
        },
        "spot_checks": {
            "smooth_sample": {
                "n": len(smooth_rows),
                "selection": "one minimum form per F2-present class + first/last + random",
                "all_ok": smooth_sample_ok,
                "rows": smooth_rows,
            },
            "smooth_orbit_reps_exact_smooth": {
                "n": n_orbits,
                "all_ok": rep_exact_ok,
                "engines": ["buchberger", "linear"],
            },
            "smooth_random_exact_sweep": {
                "n": len(sweep_sample),
                "seed": 20261223,
                "all_ok": not sweep_bad,
                "failures": sweep_bad,
                "engines": ["buchberger", "linear"],
            },
            "nonsmooth_random_candidates": {
                "n": len(cand_rows),
                "search_trials": trials,
                "seed": 20261222,
                "all_ok": (len(cand_rows) == 12 and
                           all(r["witness_verified"] and not r["in_smooth_list"]
                               and r["exact_smooth_buchberger"] is False
                               for r in cand_rows)),
                "rows": cand_rows,
            },
            "nonsmooth_F8_constructed_candidates": {
                "n": len(f8_rows),
                "all_ok": (len(f8_rows) == 2 and
                           all(r["witness_verified"] and not r["in_smooth_list"]
                               and r["witness"]["field_degree"] == 3
                               and r["exact_smooth_buchberger"] is False
                               for r in f8_rows)),
                "construction": f8_construction,
                "rows": f8_rows,
            },
            "F2_witnesses": {
                "n": len(f2_witness_checks),
                "all_ok": (len(f2_witness_checks) == 18 and
                           all(x["ok"] for x in f2_witness_checks)),
                "rows": f2_witness_checks,
            },
            "count_identities": {
                "GL4_order": GROUP_ORDER,
                "2_to_4": 16,
                "GL4_times_16": GROUP_ORDER * 16,
                "smooth_count": N_FORMS,
                "sum_size_times_P2": sum_size_p2,
                "sum_size_times_P2_over_51840": 16,
                "seven_eighteenths_sum_size_P2": int(Fraction(7, 18) * sum_size_p2),
                "ok": bool(count_identity_ok),
            },
        },
        "reported_file_checks": {
            "orbits_block": {
                "n_rows": len(json_orbits),
                "row_mismatches": orbit_row_mismatches,
                "reported_generators_closure_order":
                    len(generated_group(reported_gens)),
            },
            "per_class_block": {
                "n_rows": len(json_pc_rows),
                "mismatches": pc_mismatches,
            },
            "checks_block": jchk,
            "form_enumeration_block": jfe,
            "scan_stats": scan,
            "internal_consistency_all_ok": all_passed,
        },
        "concerns": [
            ("The scan's smooth set is a set of forms that pass a singular-point "
             "test only over F_2,F_4,F_8,F_16.  This verification confirms exact "
             "smoothness (Buchberger / linear ideal-membership over the algebraic "
             "closure) for 25 detailed samples, all 36 orbit reps, and 500 random "
             "smooth forms, but does not run the exact oracle on all 322,560 forms. "
             "Any accepted form singular only over an extension of degree >= 5 "
             "would be missed; the exact match of all per-class counts with "
             "(7/18)|C|P_C(2) and the total with |GL4(F2)|*2^4 leaves no room for "
             "such forms assuming the field_spectrum formula."),
            ("The t-vector -> Frobenius class key table (f2_class_keys.txt) and "
             "P_C(2), |C| from field_spectrum.json are taken as given inputs; the "
             "t-vectors of all sampled forms were independently recomputed and "
             "matched their labels."),
            ("Candidate counts per class (515,895 key-matching forms) and the "
             "split 192,375 F_2-singular / 960 F_8-singular were only checked "
             "internally against f2_iso_scan_stats.txt, not re-enumerated for all "
             "2^20-1 forms; sampled candidates were independently shown singular "
             "(witnesses over F_2 and F_8)."),
        ],
        "checks": CHECKS,
    }

    out_path = os.path.join(OUT, "verify_f2_iso.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=False)
        fh.write("\n")

    print("wrote", out_path)
    print("checks: %d total, %d failed, all_passed=%s, time=%.1fs" % (
        len(CHECKS), len(failed), all_passed, elapsed))
    if failed:
        print("FAILED:", failed)
    return report


if __name__ == "__main__":
    main()
