"""Isomorphism classes of smooth cubic surfaces over F_2 (K2950).

Input:  output/f2_smooth_forms.txt  (from f2_iso_scan.cpp: 322,560 smooth forms
         as 20-bit integers in census.MONO order, with their Frobenius-class label)
        output/f2_class_keys.txt     (the 25 class keys (t1,t2,t3,t4) and labels)
        output/field_spectrum.json   (P_C(2), |C| etc.)

PGL_4(F_2) = GL_4(F_2) (order 20160) acts on the 20-dimensional space of cubic
forms by substitution x -> M x; the orbits are exactly the F_2-isomorphism
classes of cubic surfaces (every F_2-projective transformation is a 4x4
invertible matrix over F_2).  Groups of order 20160 and action:
  * a matrix is a tuple of 4 row-ints (row i: bit j = M_ij);
  * a monomial x^e maps to the 20-bit mask of the polynomial prod_i (M x)_i^{e_i};
  * a form c (20-bit) maps to XOR over set bits j of c of img[j].

The script:
  1. loads the smooth forms; checks they are closed under the two generators
     g1 = (4,5,14,6), g2 = (14,13,5,7) and that <g1,g2> = GL_4(F_2) (20160);
  2. computes the orbits by BFS with the two generators;
  3. per orbit: size, |Aut| = 20160/size, Frobenius class (constant on an orbit);
  4. verifies the mass formula per class  sum_{orbits in C} 1/|Aut| = |C|P_C(2)/51840
     and globally sum = 16 (= 2^4, the q=2 sum rule);
  5. independent checks: direct stabilizer count |Aut(rep)| = #{g in G : g rep = rep}
     and a Burnside count  #orbits = (1/|G|) sum_g #(smooth forms fixed by g),
     by enumerating the fixed subspace of every g;
  6. writes output/f2_isomorphism_classes.json.

Run:  uv run --locked python iso_classes_f2.py
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

OUT = os.path.join(HERE, "output")

MONO = [(0, 0, 0, 3), (0, 0, 1, 2), (0, 0, 2, 1), (0, 0, 3, 0),
        (0, 1, 0, 2), (0, 1, 1, 1), (0, 1, 2, 0), (0, 2, 0, 1),
        (0, 2, 1, 0), (0, 3, 0, 0), (1, 0, 0, 2), (1, 0, 1, 1),
        (1, 0, 2, 0), (1, 1, 0, 1), (1, 1, 1, 0), (1, 2, 0, 0),
        (2, 0, 0, 1), (2, 0, 1, 0), (2, 1, 0, 0), (3, 0, 0, 0)]
IDX = {e: i for i, e in enumerate(MONO)}
GROUP_ORDER = 20160
GENS = ((4, 5, 14, 6), (14, 13, 5, 7))


def pmul(p, q):
    """Multiply two small polynomials over F_2: dict exponent-tuple -> 1."""
    r = {}
    for e1 in p:
        for e2 in q:
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = r.get(e, 0) ^ 1
    return {e: 1 for e, v in r.items() if v}


def monomial_images(M):
    """Images of the 20 monomials under x -> M x, as 20-bit masks."""
    ys = []
    for i in range(4):
        row = M[i]
        y = {}
        for j in range(4):
            if (row >> j) & 1:
                e = [0, 0, 0, 0]
                e[j] = 1
                y[tuple(e)] = 1
        ys.append(y)
    imgs = []
    for e in MONO:
        p = {(0, 0, 0, 0): 1}
        for i in range(4):
            for _ in range(e[i]):
                p = pmul(p, ys[i])
        m = 0
        for ex in p:
            m |= 1 << IDX[ex]
        imgs.append(m)
    return tuple(imgs)


def act(c, imgs):
    """Apply the form action: c is a 20-bit form, imgs the monomial images."""
    r = 0
    while c:
        b = (c & -c).bit_length() - 1
        r ^= imgs[b]
        c &= c - 1
    return r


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


def gl4_elements():
    els = [rows for rows in product(range(16), repeat=4) if rank4(rows) == 4]
    assert len(els) == GROUP_ORDER
    return els


def matmul(A, B):
    out = []
    for a in A:
        x = 0
        aa = a
        while aa:
            b = (aa & -aa).bit_length() - 1
            x ^= B[b]
            aa &= aa - 1
        out.append(x)
    return tuple(out)


def group_closure(gens):
    ident = (1, 2, 4, 8)
    seen = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = matmul(g, x)
                if y not in seen:
                    seen.add(y)
                    new.append(y)
        frontier = new
    return seen


def nullspace_basis(cols):
    """Basis of {c : XOR_{j: bit j of c} cols[j] == 0} (cols: 20 20-bit ints)."""
    # rows of the 20x20 matrix A-I: row i has bit j = bit i of cols[j]
    rows = []
    for i in range(20):
        row = 0
        for j in range(20):
            if (cols[j] >> i) & 1:
                row |= 1 << j
        rows.append(row)
    # RREF
    pivots = []
    r = 0
    for col in range(20):
        piv = None
        for i in range(r, 20):
            if (rows[i] >> col) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(20):
            if i != r and ((rows[i] >> col) & 1):
                rows[i] ^= rows[r]
        pivots.append(col)
        r += 1
    free = [c for c in range(20) if c not in pivots]
    basis = []
    for f in free:
        v = 1 << f
        for i, p in enumerate(pivots):
            if (rows[i] >> f) & 1:
                v |= 1 << p
        basis.append(v)
    # verify nullspace and dimension
    for v in basis:
        x = 0
        for j in range(20):
            if (v >> j) & 1:
                x ^= cols[j]
        assert x == 0
    assert len(basis) == 20 - len(pivots)
    return basis


def main():
    t0 = time.time()
    with open(os.path.join(OUT, "f2_smooth_forms.txt"), encoding="utf-8") as fh:
        form_label = {}
        for line in fh:
            a, b = line.split()
            form_label[int(a)] = b
    assert len(form_label) == 322560
    smooth_set = set(form_label)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "f2_class_keys.txt"), encoding="utf-8") as fh:
        keys = {}
        for line in fh:
            p = line.split()
            keys[tuple(int(x) for x in p[:4])] = p[4]
    with open(os.path.join(OUT, "f2_iso_scan_stats.txt"), encoding="utf-8") as fh:
        scan = {}
        for line in fh:
            p = line.split()
            if len(p) == 2:
                scan[p[0]] = int(p[1])
    assert scan["smooth"] == len(form_label)

    img1 = monomial_images(GENS[0])
    img2 = monomial_images(GENS[1])
    # closure of the action on the smooth set
    for c in list(smooth_set)[:500]:
        assert act(c, img1) in smooth_set and act(c, img2) in smooth_set
    # <g1,g2> = GL_4(F_2)
    cl = group_closure(GENS)
    assert len(cl) == GROUP_ORDER
    print("generators generate GL4(2):", len(cl), "time %.1fs" % (time.time() - t0))

    # ---- orbits by BFS
    unv = set(smooth_set)
    orbits = []
    while unv:
        rep = min(unv)
        comp = {rep}
        stack = [rep]
        while stack:
            x = stack.pop()
            y = act(x, img1)
            if y not in comp:
                comp.add(y)
                stack.append(y)
            y = act(x, img2)
            if y not in comp:
                comp.add(y)
                stack.append(y)
        orbits.append(comp)
        unv -= comp
    print("orbits", len(orbits), "time %.1fs" % (time.time() - t0))
    assert sum(len(o) for o in orbits) == len(smooth_set)

    orbit_rows = []
    for o in orbits:
        labs = {form_label[x] for x in o}
        assert len(labs) == 1, labs
        lab = next(iter(labs))
        size = len(o)
        assert GROUP_ORDER % size == 0
        orbit_rows.append({
            "rep": min(o),
            "rep_coefficients": [int((min(o) >> i) & 1) for i in range(20)],
            "size": size,
            "aut_order": GROUP_ORDER // size,
            "class": lab,
        })
    orbit_rows.sort(key=lambda r: (r["class"], r["aut_order"], r["rep"]))

    # ---- per-class summary + mass formula
    byclass = defaultdict(list)
    for r in orbit_rows:
        byclass[r["class"]].append(r)
    per_class = []
    mass_total = Fraction(0)
    for lab in sorted(pc, key=lambda s: int(s[1:])):
        os_ = byclass.get(lab, [])
        auts = sorted(r["aut_order"] for r in os_)
        mass = sum((Fraction(1, a) for a in auts), Fraction(0))
        exp = Fraction(pc[lab]["size"] * pc[lab]["P_at_2"], 51840)
        forms = sum(r["size"] for r in os_)
        forms_pred = Fraction(7, 18) * pc[lab]["size"] * pc[lab]["P_at_2"]
        mass_total += mass
        per_class.append({
            "class": lab,
            "order": pc[lab]["order"],
            "trace": pc[lab]["trace"],
            "size": pc[lab]["size"],
            "P_at_2": pc[lab]["P_at_2"],
            "rational_lines": sum(1 for x in pc[lab]["cycle_type_27"] if x == 1),
            "n_iso": len(os_),
            "aut_orders": auts,
            "aut_order_counts": {str(k): v for k, v in sorted(Counter(auts).items())},
            "mass": "%d/%d" % (mass.numerator, mass.denominator),
            "mass_expected": "%d/%d" % (exp.numerator, exp.denominator),
            "mass_ok": mass == exp,
            "forms": forms,
            "forms_predicted": int(forms_pred),
            "forms_ok": forms == int(forms_pred),
        })
    assert mass_total == 16, mass_total
    assert all(r["mass_ok"] and r["forms_ok"] for r in per_class)

    # ---- independent check A: direct stabilizer count for every orbit rep
    # (needs monomial images of all 20160 matrices)
    t1 = time.time()
    els = gl4_elements()
    reps = [r for r in orbit_rows]
    stab = {r["rep"]: 0 for r in reps}
    rep_list = list(stab)
    # fixed-subspace dims for the Burnside check, and stabilizer counts
    dims = Counter()
    fixed_smooth_total = 0
    for gi, M in enumerate(els):
        imgs = monomial_images(M)
        for rep in rep_list:
            if act(rep, imgs) == rep:
                stab[rep] += 1
        cols = [imgs[j] ^ (1 << j) for j in range(20)]
        basis = nullspace_basis(cols)
        d = len(basis)
        dims[d] += 1
        if d == 20:
            fixed_smooth_total += len(smooth_set)
        elif d > 0:
            # enumerate the fixed subspace (size 2^d) and count smooth forms
            vals = [0]
            for b in basis:
                vals += [v ^ b for v in vals]
            fixed_smooth_total += sum(1 for v in vals if v in smooth_set)
        else:
            fixed_smooth_total += 1 if 0 in smooth_set else 0
    stab_ok = all(stab[r["rep"]] == r["aut_order"] for r in reps)
    burnside_orbits = Fraction(fixed_smooth_total, GROUP_ORDER)
    print("stabilizers ok:", stab_ok, "Burnside orbits:", burnside_orbits,
          "time %.1fs" % (time.time() - t1))
    assert stab_ok
    assert burnside_orbits == len(orbits)

    aut_hist = Counter(r["aut_order"] for r in orbit_rows)
    sum_2d = sum((1 << k) * v for k, v in dims.items())
    total_orbits_all_forms = Fraction(sum_2d, GROUP_ORDER)
    assert total_orbits_all_forms.denominator == 1
    total_orbits_all_forms = int(total_orbits_all_forms)
    form_enumeration = {
        "total_forms": scan["total_forms"],
        "candidates_t_key_match": scan["candidates"],
        "smooth": scan["smooth"],
        "singular_total": scan["singular_total"],
        "singular_at": {"F2": scan["singular_at_F2"], "F4": scan["singular_at_F4"],
                        "F8": scan["singular_at_F8"], "F16": scan["singular_at_F16"]},
        "candidate_counts": {lab: scan["cand_" + lab] for lab in pc},
        "smooth_counts": {lab: scan["smooth_" + lab] for lab in pc},
        "smooth_count_formula": "(7/18)|C|P_C(2) = |GL4(F2)|/51840 * |C| P_C(2)",
        "smooth_counts_equal_exact_prediction": all(
            scan["smooth_" + lab] == int(Fraction(7, 18) * pc[lab]["size"] * pc[lab]["P_at_2"])
            for lab in pc),
        "smooth_total_formula": "|GL4(F2)| * 2^4 = 20160 * 16 = 322560",
        "note": "the (t1..t4) key match is NOT a smoothness test: 193335 candidates are singular; "
                "all of them are singular over F2 (192375) or F8 (960), none over F4 or F16",
    }
    out = {
        "q": 2,
        "n_iso_classes": len(orbits),
        "n_forms": len(smooth_set),
        "group": "GL_4(F_2) = PGL_4(F_2)",
        "group_order": GROUP_ORDER,
        "generators": [list(g) for g in GENS],
        "aut_order_histogram": {str(k): v for k, v in sorted(aut_hist.items())},
        "orbit_size_histogram": {
            str(k): v for k, v in sorted(Counter(r["size"] for r in orbit_rows).items())},
        "mass_total": str(mass_total),
        "mass_expected": "16",
        "mass_formula": "sum_{orbits in C} 1/|Aut| = |C| P_C(2) / 51840; sum over all = 2^4 = 16",
        "per_class": per_class,
        "orbits": orbit_rows,
        "form_enumeration": form_enumeration,
        "checks": {
            "all_orbits_have_constant_class": True,
            "all_masses_equal_exact_prediction": all(r["mass_ok"] for r in per_class),
            "all_form_counts_equal_exact_prediction": all(r["forms_ok"] for r in per_class),
            "stabilizer_counts_match_20160_over_orbit_size": stab_ok,
            "burnside_number_of_orbits": "%d/%d" % (
                burnside_orbits.numerator, burnside_orbits.denominator),
            "burnside_equals_bfs_orbits": burnside_orbits == len(orbits),
            "fixed_smooth_total": fixed_smooth_total,
            "fixed_space_dim_histogram": {str(k): v for k, v in sorted(dims.items())},
            "sum_of_2_to_dim": sum_2d,
            "total_orbits_all_forms_burnside": total_orbits_all_forms,
            "singular_form_orbits": total_orbits_all_forms - len(orbits),
        },
        "source": {
            "smooth_forms": "output/f2_smooth_forms.txt (f2_iso_scan.cpp)",
            "class_keys": "output/f2_class_keys.txt",
            "field_spectrum": "output/field_spectrum.json",
        },
    }
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("n_iso_classes", len(orbits), "aut hist", dict(sorted(aut_hist.items())))
    print("mass total", mass_total, "burnside orbits", burnside_orbits)
    print("time %.1fs" % (time.time() - t0))
    for r in per_class:
        print("%-4s n_iso=%d aut=%s mass=%s forms=%d" % (
            r["class"], r["n_iso"], r["aut_orders"], r["mass"], r["forms"]))
    return out


if __name__ == "__main__":
    main()
