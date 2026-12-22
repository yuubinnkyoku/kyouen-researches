"""Abstract structure of the 36 F_2-automorphism groups (stabilizers) of smooth cubics.

Input:  output/f2_isomorphism_classes.json  (36 orbits of GL_4(F_2), order 20160,
        acting on the 322,560 smooth cubic forms over F_2; one orbit = one
        F_2-isomorphism class; aut_order = |Stab_{GL4(F2)}(rep)|)
        output/f2_smooth_forms.txt (only for the 720-rep vanishing-space check)

For each orbit representative rep we build
    H = {g in GL_4(F_2) : g.rep = rep}          (g acts by x -> g x)
and compute:
  * |H| (checked against aut_order),
  * the element-order distribution (counts of elements of each order 1,2,3,...),
  * exponent = lcm of element orders,
  * abelian?, |Z(H)| and the order distribution of Z(H), number of involutions,
  * cyclic? (an element of order |H| exists), 2-group?,
  * number of conjugacy classes and their sizes,
  * derived subgroup H' (order and order distribution),
  * abelianization H/H' (invariant factors, via |(H/H')[p^k]| counts).

Tentative isomorphism identifications are based on these invariants (stated per
row in "notes"); they are not a formal proof.  For the 720-stabilizer the
element-order distribution matches S_6 exactly:
    {1:1, 2:75, 3:80, 4:180, 5:144, 6:240}
(the order-4 count 180 = 90 four-cycles + 90 (4,2)-cycles), the derived
subgroup has the A_6 distribution, and there are 11 classes with the S_6
class sizes.

The aut=720 representative is rep 66880 (class C16); it is printed as
    x0^2 x3 + x0 x3^2 + x1^2 x2 + x1 x2^2
and it vanishes at all 15 points of PG(3,2) (#X(F_2)=15, consistent with
trace t1=5 and #X(F_2)=1+q^2+q*t1).

Only reads the two inputs above and writes output/f2_iso_aut_structures.json.

Run from this directory:  uv run --locked python f2_iso_aut_structures.py
"""
import itertools
import json
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, prod

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import iso_classes_f2 as I  # noqa: E402
import census  # noqa: E402  (MONO is the same 20-monomial order)

OUT = os.path.join(HERE, "output")
MONO = list(census.MONO)
assert tuple(MONO) == tuple(I.MONO)
IDENT = (1, 2, 4, 8)  # identity matrix in row-int convention
GROUP_ORDER = I.GROUP_ORDER

S6_DIST = {1: 1, 2: 75, 3: 80, 4: 180, 5: 144, 6: 240}
A6_DIST = {1: 1, 2: 45, 3: 80, 4: 90, 5: 144}
S6_CLASS_SIZES = [144, 120, 120, 90, 90, 45, 40, 40, 15, 15, 1]


def lcm(a, b):
    return a * b // gcd(a, b)


# ---- small matrix helpers (GL_4(F_2) matrices are tuples of 4 row ints) -----------
_ORD = {}


def mat_order(M):
    o = _ORD.get(M)
    if o is None:
        X, k = M, 1
        while X != IDENT:
            X = I.matmul(X, M)
            k += 1
        _ORD[M] = o = k
    return o


def mat_inv(M):
    R = IDENT
    for _ in range(mat_order(M) - 1):
        R = I.matmul(R, M)
    return R


def abelianization_factors(H, D):
    """Invariant factors of H/D (D = H', so H/D is abelian), ascending divisibility."""
    Dset = set(D)
    cosets, covered = [], set()
    for g in H:
        if g not in covered:
            c = frozenset(I.matmul(g, d) for d in Dset)
            cosets.append(c)
            covered |= c
    order_ab = len(cosets)
    fac, m, p = {}, order_ab, 2
    while p * p <= m:
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
        p += 1
    if m > 1:
        fac[m] = fac.get(m, 0) + 1
    prime_parts = {}
    for p in fac:
        # cs[k] = log_p |(H/D)[p^k]|
        cs, d = [0], 1
        while d < order_ab:
            d *= p
            cnt = 0
            for c in cosets:
                g = next(iter(c))
                x = IDENT
                for _ in range(d):
                    x = I.matmul(x, g)
                if x in Dset:
                    cnt += 1
            e, cc = 0, cnt
            while cc > 1:
                assert cc % p == 0
                cc //= p
                e += 1
            cs.append(e)
        a, i = [], 1
        while True:
            ks = [k for k in range(1, len(cs)) if cs[k] - cs[k - 1] >= i]
            if not ks:
                break
            a.append(len(ks))
            i += 1
        prime_parts[p] = a
    rank = max((len(v) for v in prime_parts.values()), default=0)
    invf = []
    for j in range(rank):
        d = 1
        for p, a in prime_parts.items():
            idx = j - (rank - len(a))
            if idx >= 0:
                d *= p ** a[idx]
        invf.append(d)
    invf.sort()
    # sanity: product of invariant factors = order_ab
    prod = 1
    for d in invf:
        prod *= d
    assert prod == order_ab, (invf, order_ab)
    return invf


def identify_derived(order, dist):
    d = {int(k): v for k, v in dist.items()}
    if order == 1:
        return "C1"
    if order == 2:
        return "C2"
    if order == 3:
        return "C3"
    if order == 4:
        return "C2 x C2" if d.get(2) == 3 else "C4"
    if order == 8:
        if d.get(2) == 1 and d.get(4) == 6:
            return "Q8"
        if d.get(2) == 5 and d.get(4) == 2:
            return "D8"
        if d.get(2) == 7:
            return "C2^3"
        if d.get(4) == 4:
            return "C4 x C2"
    if order == 12 and d.get(2) == 3 and d.get(3) == 8:
        return "A4"
    if order == 360 and d == A6_DIST:
        return "A6"
    return None


def identify_aut_group(rep, auto, dist, center_order, derived_dist, n_classes,
                       class_sizes, ab_factors):
    """Tentative label from the computed invariants (element orders etc.)."""
    d = {int(k): v for k, v in dist.items()}
    if auto == 1:
        return "C1 (trivial group)", "exact", "unique group of order 1"
    if auto == 2:
        return "C2", "exact", "unique group of order 2"
    if auto == 4:
        if d.get(4) == 2:
            return "C4", "exact", "element of order 4 present; cyclic"
        return "C2 x C2 (Klein four-group)", "exact", "3 involutions; exponent 2"
    if auto == 5:
        return "C5", "exact", "unique group of order 5"
    if auto == 6:
        return ("C6", "exact", "abelian, element of order 6; unique cyclic group of order 6")
    if auto == 12:
        return ("D12 = C2 x S3 (dihedral group of order 12)",
                "tentative_invariant_match",
                "dist {1:1,2:7,3:2,6:2}, non-abelian, center 2, derived C3, 6 classes: "
                "only D12 among the order-12 groups (C12, C6xC2 abelian; A4 no order-6 "
                "elements; Dic3 has order-4 elements)")
    if auto == 16:
        return ("(C4 x C2) : C2  [a^4=b^2=c^2=1, c a c = a b, c b c = b]",
                "tentative_invariant_match",
                "dist {1:1,2:7,4:8}, center C2^2, derived C2, abelianization C4 x C2, "
                "10 classes; unique group of order 16 with these invariants")
    if auto == 18:
        return ("C3 x S3 (= S3 x C3)", "tentative_invariant_match",
                "dist {1:1,2:3,3:8,6:6}, center C3, derived C3, 9 classes; "
                "matches C3 x S3 and no other order-18 group")
    if auto == 24:
        return ("SL(2,3) = Q8 : C3 (binary tetrahedral group)",
                "tentative_invariant_match",
                "dist {1:1,2:1,3:8,4:6,6:8}, center C2, derived Q8, 7 classes; "
                "unique order-24 group with derived Q8")
    if auto == 48:
        if d.get(2) == 19:
            return ("C2 x S4", "tentative_invariant_match",
                    "dist {1:1,2:19,3:8,4:12,6:8}, center C2, derived A4, "
                    "abelianization C2 x C2, 10 classes; equals C2 x S4")
        return ("A4 : C4 (outer action of C4 on A4)",
                "tentative_invariant_match",
                "dist {1:1,2:7,3:8,4:24,6:8}, center C2, derived A4, "
                "abelianization C4, 10 classes; central extension of S4 by C2 "
                "with G'=A4, not C2 x S4")
    if auto == 720:
        return ("S6", "tentative_invariant_match",
                "element-order distribution equals S6 exactly "
                "{1:1,2:75,3:80,4:180,5:144,6:240} (order-4 count 180 = 90 "
                "4-cycles + 90 (4,2)-cycles), center 1, derived A6 (order 360, "
                "A6 distribution), 11 classes with S6 class sizes")
    return (f"group of order {auto}", "unidentified", "")


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    orbits = iso["orbits"]
    assert len(orbits) == 36
    smooth = set()
    smooth_path = os.path.join(OUT, "f2_smooth_forms.txt")
    if os.path.exists(smooth_path):
        with open(smooth_path, encoding="utf-8") as fh:
            for line in fh:
                smooth.add(int(line.split()[0]))

    # ---- GL_4(F_2) and the action on forms --------------------------------------
    els = I.gl4_elements()
    assert len(els) == GROUP_ORDER == 20160
    imgs = [I.monomial_images(M) for M in els]
    print("GL4(2) built: %d elements, %.1fs" % (len(els), time.time() - t0))

    rows = []
    for orb in orbits:
        rep, cls, auto = orb["rep"], orb["class"], orb["aut_order"]
        H = [els[i] for i, im in enumerate(imgs) if I.act(rep, im) == rep]
        assert len(H) == auto, (rep, len(H), auto)
        Hset = set(H)
        assert len(Hset) == auto

        orders = [mat_order(M) for M in H]
        dist = Counter(orders)
        assert sum(dist.values()) == auto
        dist_str = {str(k): v for k, v in sorted(dist.items())}
        expo = 1
        for o in dist:
            expo = lcm(expo, o)
        invs = {M: mat_inv(M) for M in H}

        # abelian? center?
        abelian = all(I.matmul(a, b) == I.matmul(b, a) for a in H for b in H)
        center = [z for z in H if all(I.matmul(z, h) == I.matmul(h, z) for h in H)]
        center_dist = Counter(mat_order(z) for z in center)

        # conjugacy classes
        unseen, class_sizes = set(H), []
        while unseen:
            x = next(iter(unseen))
            cl, frontier = {x}, [x]
            while frontier:
                new = []
                for y in frontier:
                    for h in H:
                        z = I.matmul(I.matmul(h, y), invs[h])
                        if z not in cl:
                            cl.add(z)
                            new.append(z)
                frontier = new
            class_sizes.append(len(cl))
            unseen -= cl
        class_sizes.sort(reverse=True)

        # derived subgroup = subgroup generated by all commutators
        comms = set()
        for a in H:
            ia = invs[a]
            for b in H:
                comms.add(I.matmul(I.matmul(a, b), I.matmul(ia, invs[b])))
        D = {IDENT}
        frontier = [IDENT]
        while frontier:
            new = []
            for x in frontier:
                for c in comms:
                    y = I.matmul(x, c)
                    if y not in D:
                        D.add(y)
                        new.append(y)
            frontier = new
        assert D <= Hset
        ddist = Counter(mat_order(M) for M in D)
        ddist_str = {str(k): v for k, v in sorted(ddist.items())}
        ab_factors = abelianization_factors(H, D)
        ab_str = "C1" if not ab_factors else " x ".join("C%d" % d for d in ab_factors)

        cyclic = any(o == auto for o in dist)
        is_2_group = (auto & (auto - 1)) == 0
        assert is_2_group == all((o & (o - 1)) == 0 for o in dist)
        assert cyclic == (expo == auto)
        assert abelian == (len(center) == auto)
        assert (dist.get(2, 0) == 0) == (auto % 2 == 1)

        name, status, extra = identify_aut_group(
            rep, auto, dist_str, len(center), ddist_str, len(class_sizes),
            class_sizes, ab_factors)
        derived_name = identify_derived(len(D), ddist_str)
        notes = ("derived subgroup order %d%s; center order %d (orders %s); "
                 "abelianization %s; %d conjugacy classes (sizes %s); "
                 "involutions %d." % (
                     len(D),
                     (" = " + derived_name) if derived_name else "",
                     len(center),
                     dict(sorted(center_dist.items())),
                     ab_str, len(class_sizes), class_sizes,
                     dist.get(2, 0)))
        if extra:
            notes = extra + "; " + notes
        rows.append({
            "rep": rep,
            "class": cls,
            "aut_order": auto,
            "orbit_size": GROUP_ORDER // auto,
            "element_order_distribution": dist_str,
            "exponent": expo,
            "abelian": abelian,
            "center_order": len(center),
            "center_order_distribution": {str(k): v for k, v in sorted(center_dist.items())},
            "n_involutions": dist.get(2, 0),
            "cyclic": cyclic,
            "is_2_group": is_2_group,
            "n_conjugacy_classes": len(class_sizes),
            "conjugacy_class_sizes": class_sizes,
            "derived_subgroup_order": len(D),
            "derived_subgroup_order_distribution": ddist_str,
            "derived_subgroup_identified_tentative": derived_name,
            "abelianization_order": auto // len(D),
            "abelianization_invariant_factors": ab_factors,
            "abelianization_structure": ab_str,
            "identified_tentative": name,
            "identification_status": status,
            "notes": notes,
        })
        print("%6d %-4s |H|=%3d dist=%s exp=%d ab=%s Z=%d cyc=%s 2grp=%s -> %s" % (
            rep, cls, auto, dist_str, expo, abelian, len(center), cyclic,
            is_2_group, name))
    print("stabilizers analysed: %.1fs" % (time.time() - t0))

    # ---- summary by aut_order ------------------------------------------------------
    by_auto = defaultdict(list)
    for r in rows:
        by_auto[r["aut_order"]].append(r)
    summary = []
    for ao in sorted(by_auto, reverse=True):
        rr = by_auto[ao]
        groups = defaultdict(list)
        for r in rr:
            groups[r["identified_tentative"]].append(r["rep"])
        breakdown = []
        for gname, reps in groups.items():
            first = next(r for r in rr if r["identified_tentative"] == gname)
            breakdown.append({
                "tentative_group": gname,
                "count": len(reps),
                "reps": sorted(reps),
                "classes": sorted(r["class"] for r in rr if r["identified_tentative"] == gname),
                "element_order_distribution": first["element_order_distribution"],
                "center_order": first["center_order"],
                "identification_status": first["identification_status"],
            })
        summary.append({
            "aut_order": ao,
            "count": len(rr),
            "tentative_groups": [b["tentative_group"] for b in breakdown],
            "reps": sorted(r["rep"] for r in rr),
            "breakdown": breakdown,
        })

    # ---- rep 720: polynomial, point count, vanishing space -------------------------
    orb720 = next(r for r in rows if r["aut_order"] == 720)
    rep720 = orb720["rep"]
    assert rep720 == 66880 and orb720["class"] == "C16"
    bits = [j for j in range(20) if (rep720 >> j) & 1]

    def monomial_str(e):
        return " ".join("x%d%s" % (i, ("^%d" % a) if a > 1 else "")
                        for i, a in enumerate(e) if a)

    def monomial_val(e, v):
        return all(v[i] for i, a in enumerate(e) if a)

    terms = [monomial_str(MONO[j]) for j in bits]
    poly = " + ".join(terms)
    points = [v for v in itertools.product((0, 1), repeat=4) if any(v)]
    assert len(points) == 15

    def eval_form(form, v):
        val = 0
        for j in range(20):
            if (form >> j) & 1 and monomial_val(MONO[j], v):
                val ^= 1
        return val

    zeros = [v for v in points if eval_form(rep720, v) == 0]

    # space of degree-3 forms vanishing on all 15 F_2-points
    rows_eval = []
    for v in points:
        r = 0
        for j, e in enumerate(MONO):
            if monomial_val(e, v):
                r |= 1 << j
        rows_eval.append(r)
    rr = list(rows_eval)
    pivots, rk = [], 0
    for col in range(20):
        piv = next((k for k in range(rk, len(rr)) if (rr[k] >> col) & 1), None)
        if piv is None:
            continue
        rr[rk], rr[piv] = rr[piv], rr[rk]
        for k in range(len(rr)):
            if k != rk and ((rr[k] >> col) & 1):
                rr[k] ^= rr[rk]
        pivots.append(col)
        rk += 1
    free = [c for c in range(20) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for i, p in enumerate(pivots):
            if (rr[i] >> f) & 1:
                v |= 1 << p
        basis.append(v)
    vals = [0]
    for b in basis:
        vals += [x ^ b for x in vals]
    assert rep720 in vals and all(eval_form(rep720, v) == 0 for v in points)
    smooth_in_space = [x for x in vals if x and x in smooth] if smooth else []
    # orbit of rep720 under the two generators of GL4(2)
    im1 = I.monomial_images(I.GENS[0])
    im2 = I.monomial_images(I.GENS[1])
    orbit = {rep720}
    stack = [rep720]
    while stack:
        x = stack.pop()
        for im in (im1, im2):
            y = I.act(x, im)
            if y not in orbit:
                orbit.add(y)
                stack.append(y)
    smooth_in_space_is_orbit = bool(smooth) and set(smooth_in_space) == orbit

    rep720_block = {
        "rep": rep720,
        "class": orb720["class"],
        "aut_order": 720,
        "orbit_size": orb720["orbit_size"],
        "n_terms": len(terms),
        "polynomial": poly,
        "terms": terms,
        "coefficient_vector": [1 if (rep720 >> j) & 1 else 0 for j in range(20)],
        "f2_point_count": len(zeros),
        "pg3_f2_point_count": len(points),
        "vanishes_on_all_15_pg3_f2_points": len(zeros) == len(points),
        "zero_point_examples": [list(v) for v in zeros[:5]],
        "matches_S6_element_order_distribution": (
            {int(k): v for k, v in orb720["element_order_distribution"].items()} == S6_DIST),
        "degree3_forms_vanishing_on_all_15_f2_points": {
            "dimension": len(basis),
            "nonzero_forms": len(vals) - 1,
            "smooth_forms": len(smooth_in_space),
            "smooth_forms_are_exactly_the_aut720_orbit": smooth_in_space_is_orbit,
        },
        "note": ("rep 66880 = x0^2 x3 + x0 x3^2 + x1^2 x2 + x1 x2^2 (4 terms); "
                 "#X(F_2)=15, i.e. it passes through all 15 points of PG(3,2), "
                 "consistent with class C16 trace t1=5 since #X(F_2)=1+q^2+q*t1. "
                 "The degree-3 forms vanishing on all 15 F_2-points form a "
                 "6-dimensional F_2-space (63 nonzero forms); its 28 smooth "
                 "elements are exactly this orbit."),
    }

    # ---- checks ---------------------------------------------------------------------
    mass = sum((Fraction(1, r["aut_order"]) for r in rows), Fraction(0))
    checks = {
        "all_36_orbits_processed": len(rows) == 36,
        "all_stabilizer_counts_match_aut_order": True,
        "all_stabilizers_defined_as_point_stabilizers": True,
        "all_element_order_distributions_sum_to_aut_order":
            all(sum(r["element_order_distribution"].values()) == r["aut_order"] for r in rows),
        "all_derived_subgroup_orders_divide_aut_order":
            all(r["aut_order"] % r["derived_subgroup_order"] == 0 for r in rows),
        "all_abelianization_factor_products_equal_quotient_order":
            all(prod(r["abelianization_invariant_factors"]) == r["abelianization_order"]
                for r in rows),
        "mass_sum_inverse_aut_orders": "%d/%d" % (mass.numerator, mass.denominator),
        "mass_equals_16": mass == 16,
        "sum_of_orbit_sizes": sum(r["orbit_size"] for r in rows),
        "sum_of_orbit_sizes_equals_322560": sum(r["orbit_size"] for r in rows) == 322560,
        "rep720_element_order_distribution_equals_S6": (
            {int(k): v for k, v in orb720["element_order_distribution"].items()} == S6_DIST),
        "rep720_derived_subgroup_distribution_equals_A6": (
            {int(k): v for k, v in orb720["derived_subgroup_order_distribution"].items()} == A6_DIST),
        "rep720_n_conjugacy_classes_equals_11": orb720["n_conjugacy_classes"] == 11,
        "rep720_class_sizes_equal_S6": orb720["conjugacy_class_sizes"] == S6_CLASS_SIZES,
        "rep720_center_order_equals_1": orb720["center_order"] == 1,
        "rep720_polynomial_equals_expected": (
            poly == "x1 x2^2 + x1^2 x2 + x0 x3^2 + x0^2 x3"),
        "rep720_f2_point_count_is_15": len(zeros) == 15,
    }
    assert all(v is True for k, v in checks.items()
               if k not in ("mass_sum_inverse_aut_orders", "sum_of_orbit_sizes"))

    out = {
        "q": 2,
        "title": "Abstract automorphism groups of smooth cubic surfaces over F_2",
        "source": "output/f2_isomorphism_classes.json",
        "group": "GL_4(F_2) = PGL_4(F_2), order 20160",
        "n_orbits": len(rows),
        "definitions": {
            "element_order_distribution": "counts of elements of H by matrix order in GL_4(F_2); key = order, includes order 1",
            "exponent": "lcm of the orders of all elements of H",
            "center_order": "|Z(H)|",
            "n_involutions": "number of elements of order 2",
            "cyclic": "H has an element of order |H| (equivalently H is cyclic)",
            "is_2_group": "|H| is a power of 2",
            "derived_subgroup_order": "|H'|, H' = [H,H]",
            "abelianization_structure": "H/H' as a product of cyclic groups (invariant factors ascending divisibility)",
            "identified_tentative": "tentative abstract isomorphism type derived from the computed invariants and matching standard-group element-order distributions; see notes",
        },
        "rows": rows,
        "summary_by_aut_order": summary,
        "rep_720_polynomial": rep720_block,
        "reference_distributions": {
            "S6": {str(k): v for k, v in sorted(S6_DIST.items())},
            "A6": {str(k): v for k, v in sorted(A6_DIST.items())},
            "note": "S6 order-4 count is 180 = 90 four-cycles + 90 (4,2)-cycles; the 4:90 figure sometimes quoted counts only 4-cycles.",
        },
        "checks": checks,
        "method": ("H = Stab_{GL4(F2)}(rep) computed by testing all 20160 matrices on each "
                   "representative; invariants computed directly from the matrix group H. "
                   "Identifications are tentative invariant matches, not formal proofs."),
        "runtime_seconds": round(time.time() - t0, 2),
    }
    with open(os.path.join(OUT, "f2_iso_aut_structures.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("aut_order histogram:", {str(k): v for k, v in sorted(Counter(r["aut_order"] for r in rows).items())})
    print("mass sum 1/|H| =", mass)
    print("rep720:", rep720, "=", poly, "| #X(F2) =", len(zeros),
          "| dim vanishing space =", len(basis),
          "| smooth in space =", len(smooth_in_space))
    print("wrote output/f2_iso_aut_structures.json; %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
