"""Zeta functions / Weil polynomials of the 36 F2 cubic surfaces (K3051/K3052).

For a smooth cubic surface X over F_q with Frobenius class C = class(g) in W(E6):

    #X(F_q) = q^2 + 1 + q * t(C),       t(C) = 1 + chi6(C),

where chi6 is the 6-dimensional reflection character.  The zeta function is

    Z_X(T) = 1 / ((1 - T)(1 - q^2 T) * P_X(T)),
    P_X(T) = det(1 - q T g | Pic(X)) = L_C(q T),
    L_C(u) = (1 - u) * det(1 - u g | E6) = (1 - u) * u^6 * chi_C(1/u),

with chi_C(x) = det(x - g | E6) = x^6 + c1 x^5 + ... + c6.  Because g has finite order,
chi_C is a product of cyclotomic polynomials; hence all roots of L_C (and of P_X) are
roots of unity and the zeta function has a cyclotomic (unit-root) form.

This script:
 1. computes chi_C, L_C, the cyclotomic profile, det(g), and the periodic trace word
    t_1..t_order for every one of the 25 W(E6) classes;
 2. checks all 25 L_C are pairwise distinct (zeta determines the Frobenius class);
 3. recovers chi_C for each of the 36 F2 orbits from the six point counts at
    q = 2,4,8,16,32,64 alone (Newton identities) and compares;
 4. verifies N_d = q^2+1+q*t_d against every stored tower row
    (q = 2..2^64, 5 extra fields d=72,90,120,180,360; 69 fields x 36 orbits);
 5. groups the 36 F2 forms by L_C (isospectral / twist families) and prints their
    explicit cubic equations;
 6. checks minimal trace prefix separating classes, order = lcm(cyclotomic indices),
    and that order | d predicts the number of all-27-lines-rational orbits per field;
 7. (optional extension) number of F_q-forms per zeta type for q=2,4,8,16,32,64.

Writes output/zeta_weil_polynomials.json.
"""
import json
import os
from collections import defaultdict
from math import gcd, prod

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

# MONO order in census.py (bit i of rep = coefficient of x^a y^b z^c w^d)
MONO = [(a, b, c, d) for a in range(4) for b in range(4) for c in range(4)
        for d in range(4) if a + b + c + d == 3]
VARS = "xyzw"


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# ---- exact polynomial arithmetic (descending or ascending is fixed by convention) ------
# Here all polynomial coefficient lists are ASCENDING: p[i] = coefficient of u^i.

def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def poly_pow(a, e):
    r = [1]
    for _ in range(e):
        r = poly_mul(r, a)
    return r


def poly_div_exact(a, b):
    """Exact division of ascending coefficient lists; return None if not exact."""
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    b = list(b)
    while len(b) > 1 and b[-1] == 0:
        b.pop()
    db = len(b) - 1
    if len(a) < len(b):
        return None
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        coef = a[i + db]  # b leading coefficient is 1
        q[i] = coef
        if coef:
            for j in range(len(b)):
                a[i + j] -= coef * b[j]
    if any(v != 0 for v in a):
        return None
    return q


def cyclotomic_polys(maxn=30):
    """Phi_n as ascending coefficient lists for n = 1..maxn."""
    phis = {}
    for n in range(1, maxn + 1):
        poly = [-1] + [0] * (n - 1) + [1]  # u^n - 1 (ascending)
        for d in range(1, n):
            if n % d == 0:
                poly = poly_div_exact(poly, phis[d])
        phis[n] = poly
    return phis


PHIS = cyclotomic_polys(30)


def euler_phi(n):
    return sum(1 for i in range(1, n + 1) if gcd(i, n) == 1)


def cyclotomic_factor(coeffs):
    """Factor an ascending integer polynomial all of whose roots are roots of unity."""
    rem = list(coeffs)
    fac = []
    for n in range(1, 31):
        while True:
            q = poly_div_exact(rem, PHIS[n])
            if q is None:
                break
            rem = q
            fac.append(n)
    if rem != [1]:
        return None
    return fac


def poly_from_cyclotomic(fac):
    r = [1]
    for n in fac:
        r = poly_mul(r, PHIS[n])
    return r


def poly_str(coeffs, var="u"):
    """Ascending coefficients -> readable polynomial."""
    terms = []
    for i in range(len(coeffs) - 1, -1, -1):
        c = coeffs[i]
        if c == 0:
            continue
        sign = "-" if c < 0 else ("+" if terms else "")
        ac = abs(c)
        if i == 0:
            body = str(ac)
        elif i == 1:
            body = ("" if ac == 1 else str(ac) + "*") + var
        else:
            body = ("" if ac == 1 else str(ac) + "*") + var + "^" + str(i)
        terms.append((sign + body) if terms else (("-" if c < 0 else "") + body))
    return "".join(terms) if terms else "0"


def cyclo_text(fac):
    cnt = defaultdict(int)
    for n in fac:
        cnt[n] += 1
    return "*".join("Phi%d" % n + ("^%d" % m if m > 1 else "")
                    for n, m in sorted(cnt.items()))


def format_polynomial(rep_coeffs):
    """Explicit cubic surface equation from the 20-bit rep_coefficients (F2)."""
    terms = []
    for bit, (a, b, c, d) in zip(rep_coeffs, MONO):
        if not bit:
            continue
        m = []
        for v, e in zip(VARS, (a, b, c, d)):
            if e:
                m.append(v + ("^%d" % e if e > 1 else ""))
        terms.append("*".join(m) if m else "1")
    return " + ".join(terms)


def eval_f2_cubic(rep_coeffs, v):
    """Evaluate the 20-bit cubic form at the nonzero vector v in F_2^4 (bit-packed)."""
    bits = [(v >> i) & 1 for i in range(4)]
    val = 0
    for bit, (a, b, c, d) in zip(rep_coeffs, MONO):
        if bit and all(bits[i] == 1 for i, e in enumerate((a, b, c, d)) if e):
            val ^= 1
    return val


def direct_f2_counts(rep_coeffs):
    """Directly count points and lines of the cubic surface over F_2 (15 points, 35 lines).

    A line has only 3 F2-points, and a nonzero binary cubic can vanish at all three
    of them (x y (x+y)); so a line is tested by restricting the cubic to the line
    (parameter t, polynomial arithmetic over F2[t]) and checking the restriction is
    identically zero, not merely by checking its 3 points.
    """
    pts = [v for v in range(1, 16) if eval_f2_cubic(rep_coeffs, v) == 0]
    n_points = len(pts)

    def pmul(p, q):
        r = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q):
                    if b:
                        r[i + j] ^= 1
        return r

    def vanishes_on_line(u, v):
        total = [0]
        for bit, (a, b, c, d) in zip(rep_coeffs, MONO):
            if not bit:
                continue
            poly = [1]
            for i, e in enumerate((a, b, c, d)):
                if e == 0:
                    continue
                ui, vi = (u >> i) & 1, (v >> i) & 1
                if e == 1:
                    p = [ui, vi]
                elif e == 2:
                    p = [ui, 0, vi]  # (ui + vi t)^2 = ui + vi t^2 in F2[t]
                else:
                    p = pmul([ui, 0, vi], [ui, vi])
                poly = pmul(poly, p)
            if len(total) < len(poly):
                total += [0] * (len(poly) - len(total))
            for k, val in enumerate(poly):
                total[k] ^= val
        return not any(total)

    # 35 lines of PG(3,2): each is {u,v,u^v} for a pair of nonzero vectors
    lines = set()
    for u in range(1, 16):
        for v in range(u + 1, 16):
            tri = tuple(sorted((u, v, u ^ v)))
            if vanishes_on_line(u, v):
                lines.add(tri)
    return n_points, len(lines), sorted(lines)


def build_power_maps(labels, power):
    """M[e][C] = class of g^e for the divisors e of element orders that occur."""
    ident = {c: c for c in labels}

    def comp(a, b):
        return {c: a[b[c]] for c in labels}

    M = {1: ident, 2: power["2"], 3: power["3"], 4: power["4"], 5: power["5"],
         6: power["6"]}
    M[8] = comp(M[4], M[4])
    M[9] = comp(M[3], M[6])
    M[10] = comp(M[2], M[5])
    M[12] = {c: "C1" for c in labels}  # g^12 = 1 for the order-12 classes
    return M


def main():
    fs = load("field_spectrum.json")
    pc = {r["short_label"]: r for r in fs["per_class"]}
    ct = load("w_e6_character_table.json")
    labels = ct["labels"]
    cv = ct["character_values"]
    degs = ct["degrees"]
    pm = load("class_power_map.json")
    power = pm["power"]
    iso = load("f2_isomorphism_classes.json")
    orbits = iso["orbits"]
    reps = sorted(o["rep"] for o in orbits)
    c2 = {o["rep"]: o["class"] for o in orbits}
    rep_coeffs = {o["rep"]: o["rep_coefficients"] for o in orbits}

    # identify the reflection character: degree 6 and row == trace - 1 on every class
    refl_rows = []
    for i, dg in enumerate(degs):
        if dg == 6 and all(cv[i][j] == pc[labels[j]]["trace"] - 1
                           for j in range(len(labels))):
            refl_rows.append(i)
    assert len(refl_rows) == 1, refl_rows
    refl = refl_rows[0]

    # identify chi20 = pi - t (K3025): degree 20, equals #fixed lines - trace on every class
    chi20_rows = []
    for i, dg in enumerate(degs):
        if dg == 20 and all(cv[i][j] == pc[labels[j]]["cycle_type_27"].count(1)
                            - pc[labels[j]]["trace"] for j in range(len(labels))):
            chi20_rows.append(i)
    assert len(chi20_rows) == 1, chi20_rows
    chi20 = chi20_rows[0]

    def class_of_power(c, d):
        n = pc[c]["order"]
        return power_by_div[gcd(d, n)][c]

    power_by_div = build_power_maps(labels, power)
    # all possible gcd(d, order) values for the orders occurring must be built
    for c in labels:
        for d in range(1, 361):
            e = gcd(d, pc[c]["order"])
            assert e in power_by_div, (c, d, e)

    # ---------- 1. per-class chi, L, cyclotomic profile, trace word -------------------
    class_results = {}
    L_by_class = {}
    for c in labels:
        p = [cv[refl][labels.index(power[str(k)][c])] for k in range(1, 7)]
        chi = [1]
        for k in range(1, 7):
            s = sum(chi[k - i] * p[i - 1] for i in range(1, k + 1))
            assert (-s) % k == 0, (c, k, s)
            chi.append(-s // k)
        chi_desc = chi
        chi_asc = chi_desc[::-1]
        fac = cyclotomic_factor(chi_asc)
        assert fac is not None, (c, chi_desc)
        assert poly_from_cyclotomic(fac) == chi_asc
        assert sum(euler_phi(n) for n in fac) == 6
        det = chi_desc[6]
        L = poly_mul([1, -1], [1] + chi_desc[1:])  # (1-u) * u^6 chi(1/u), asc
        assert len(L) == 8 and L[0] == 1
        recip = all(L[i] == -det * L[7 - i] for i in range(8))
        assert recip, (c, L, det)
        m1 = fac.count(1)
        assert L == [((-1) ** m1) * v
                     for v in poly_mul([1, -1], poly_from_cyclotomic(fac))]
        lcm_cyc = 1
        for n in fac:
            lcm_cyc = lcm_cyc * n // gcd(lcm_cyc, n)
        order = pc[c]["order"]
        assert lcm_cyc == order, (c, lcm_cyc, order)
        # trace word over one full period: t_d = 1 + chi6(g^d)
        word = [1 + cv[refl][labels.index(class_of_power(c, d))] for d in range(1, order + 1)]
        min_period = None
        for p_ in range(1, order + 1):
            if order % p_ == 0 and all(word[i] == word[i % p_] for i in range(order)):
                min_period = p_
                break
        assert word[0] == pc[c]["trace"]
        class_results[c] = {
            "order": order,
            "size": pc[c]["size"],
            "trace": pc[c]["trace"],
            "chi_coeffs": chi_asc,
            "chi_coeffs_desc": chi_desc,
            "chi_poly": poly_str(chi_asc, "x"),
            "det_g": det,
            "L_coeffs": L,
            "L_poly": poly_str(L, "u"),
            "cyclotomic": [[n, fac.count(n)] for n in sorted(set(fac))],
            "cyclotomic_text": cyclo_text(fac),
            "cyclotomic_lcm": lcm_cyc,
            "self_reciprocal": recip,
            "trace_word": word,
            "minimal_trace_period": min_period,
        }
        L_by_class[c] = tuple(L)

    # distinct L polynomials
    L_groups = defaultdict(list)
    for c in labels:
        L_groups[L_by_class[c]].append(c)
    n_distinct_L = len(L_groups)
    distinct_L_groups = [sorted(v) for v in L_groups.values()]
    all_cyc_indices = sorted({n for c in labels
                              for n, m in class_results[c]["cyclotomic"]})
    all_cyc_lcm = 1
    for n in all_cyc_indices:
        all_cyc_lcm = all_cyc_lcm * n // gcd(all_cyc_lcm, n)

    # ---------- 2. minimal trace prefix separating classes ----------------------------
    def prefix_table(classes):
        out = []
        for k in range(1, 7):
            sig = defaultdict(list)
            for c in classes:
                sig[tuple(class_results[c]["trace_word"][:k])].append(c)
            out.append({
                "k": k,
                "n_distinct": len(sig),
                "n_classes": len(classes),
                "separates": len(sig) == len(classes),
                "collisions": sorted([sorted(v) for v in sig.values() if len(v) > 1]),
            })
        return out

    f2_classes = sorted(set(c2.values()))
    prefix_25 = prefix_table(labels)
    prefix_18 = prefix_table(f2_classes)
    first_25 = next(r for r in prefix_25 if r["separates"])
    first_18 = next(r for r in prefix_18 if r["separates"])
    colliding_at_first_25 = next(r for r in prefix_25 if r["k"] == first_25["k"] - 1)["collisions"]

    # ---------- 3. collect all field rows (q=2, 63 geometry files, 5 missing types) ----
    fields = []  # (d, q, source_name, rows:list of dict(rep, class, n_points, n_lines, t))
    # q=2: directly evaluate every orbit representative at the 15 points / 35 lines of PG(3,2)
    q2_direct_mism = []
    q2_direct = {}
    rows2 = []
    for o in orbits:
        c = o["class"]
        npts, nlines, _ = direct_f2_counts(o["rep_coefficients"])
        q2_direct[o["rep"]] = {"n_points": npts, "n_lines": nlines}
        if npts != 5 + 2 * pc[c]["trace"] or nlines != pc[c]["cycle_type_27"].count(1):
            q2_direct_mism.append([o["rep"], c, npts, nlines])
        rows2.append({"rep": o["rep"], "class": c, "n_points": npts,
                      "n_lines": nlines, "t": (npts - 5) // 2})
    fields.append((1, 2, "f2_isomorphism_classes.json", rows2))

    for fn in sorted(os.listdir(OUT)):
        if not (fn.startswith("f") and fn.endswith("_base_change_geometry.json")):
            continue
        q = int(fn[1:-len("_base_change_geometry.json")])
        dd = load(fn)
        rows = dd["rows"]
        d = q.bit_length() - 1
        if d > 64:
            continue
        assert len(rows) == 36, (fn, len(rows))
        r0 = rows[0]
        class_keys = [k for k in r0
                      if (k.startswith("class_f") and k != "class_f2")
                      or k.startswith("square_class_f")]
        assert len(class_keys) == 1, (fn, class_keys)
        ck = class_keys[0]
        pkeys = [k for k in r0 if k.startswith("n_points")]
        lkeys = [k for k in r0 if k.startswith("n_lines")]
        assert len(pkeys) == 1 and len(lkeys) == 1, (fn, pkeys, lkeys)
        pk, lk = pkeys[0], lkeys[0]
        rrows = []
        for r in rows:
            if r.get("class_f2") is not None:
                assert r["class_f2"] == c2[r["rep"]], (fn, r["rep"])
            rrows.append({"rep": r["rep"], "class": r[ck], "n_points": r[pk],
                          "n_lines": r[lk]})
        fields.append((d, q, fn, rrows))

    gm = load("gcd_missing_types.json")
    for f in gm["fields"]:
        d = f["degree"]
        q = f["q"]
        assert q == 1 << d
        rows = [{"rep": r["rep"], "class": r["class_target"],
                 "n_points": r["n_points"], "n_lines": r["n_lines"], "t": r["t"]}
                for r in f["rows"]]
        assert len(rows) == 36
        fields.append((d, q, "gcd_missing_types.json", rows))

    # ---------- 4. verify class of g^d, point counts, line counts ---------------------
    class_mism = []
    point_mism = []
    line_mism = []
    checked_rows = 0
    per_field = []
    for d, q, src, rows in fields:
        fcm = 0
        fpm = 0
        flm = 0
        for r in rows:
            checked_rows += 1
            c0 = c2[r["rep"]]
            cpred = class_of_power(c0, d)
            if r["class"] != cpred:
                class_mism.append([d, r["rep"], r["class"], cpred])
                fcm += 1
            tpred = 1 + cv[refl][labels.index(cpred)]
            # t derived from the raw point count
            if (r["n_points"] - 1 - q * q) % q != 0:
                point_mism.append([d, r["rep"], "nondivisible", r["n_points"]])
                fpm += 1
                continue
            traw = (r["n_points"] - 1 - q * q) // q
            if traw != tpred or r["n_points"] != q * q + 1 + q * tpred:
                point_mism.append([d, r["rep"], traw, tpred])
                fpm += 1
            # 27-line permutation character pi = 1 + chi6 + chi20 (K3025):
            # fixed lines of g^d = pi(class(g^d))
            linepred = (1 + cv[refl][labels.index(cpred)]
                        + cv[chi20][labels.index(cpred)])
            if r["n_lines"] != linepred:
                line_mism.append([d, r["rep"], r["n_lines"], linepred])
                flm += 1
        per_field.append({"d": d, "q": q, "source": src, "rows": len(rows),
                          "evidence": "direct" if d <= 8 else "formula_only",
                          "class_mismatches": fcm, "point_mismatches": fpm,
                          "line_mismatches": flm})

    direct_fields = [f for f in per_field if f["evidence"] == "direct"]
    formula_fields = [f for f in per_field if f["evidence"] == "formula_only"]
    direct_mism = sum(f["class_mismatches"] + f["point_mismatches"]
                      + f["line_mismatches"] for f in direct_fields)
    formula_mism = sum(f["class_mismatches"] + f["point_mismatches"]
                       + f["line_mismatches"] for f in formula_fields)

    # ---------- 5. reconstruct chi from point counts alone (Newton) -------------------
    # for all fields derive t from n_points directly
    t_lookup = {}
    for d, q, src, rows in fields:
        for r in rows:
            t_lookup[(d, r["rep"])] = (r["n_points"] - 1 - q * q) // q

    recon_mism = []
    recon_rows = []
    for rep in reps:
        c0 = c2[rep]
        tt = [t_lookup[(d, rep)] for d in range(1, 7)]
        # Newton with p_k = t_k - 1
        p = [x - 1 for x in tt]
        chi = [1]
        for k in range(1, 7):
            s = sum(chi[k - i] * p[i - 1] for i in range(1, k + 1))
            if (-s) % k != 0:
                chi = None
                break
            chi.append(-s // k)
        expected = class_results[c0]["chi_coeffs"]
        chi_asc = chi[::-1] if chi is not None else None
        if chi_asc != expected:
            recon_mism.append([rep, c0, tt, chi_asc, expected])
        recon_rows.append({"rep": rep, "class": c0, "t1_to_t6": tt,
                           "chi_from_points": chi_asc,
                           "chi_from_character": expected,
                           "match": chi_asc == expected})

    # ---------- 6. isospectral groups on the 36 F2 forms ------------------------------
    iso_groups = defaultdict(list)
    for rep in reps:
        iso_groups[c2[rep]].append(rep)
    # groups keyed by class (L is a class function; distinct L <-> class)
    group_list = []
    for c, rr in sorted(iso_groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        group_list.append({
            "class": c,
            "n_forms": len(rr),
            "reps": sorted(rr),
            "L_coeffs": class_results[c]["L_coeffs"],
            "cyclotomic_text": class_results[c]["cyclotomic_text"],
            "order": class_results[c]["order"],
            "polynomials": {str(rep): format_polynomial(rep_coeffs[rep])
                            for rep in sorted(rr)},
        })
    hist = defaultdict(int)
    for g in group_list:
        hist[str(g["n_forms"])] += 1
    # compare with twist_counts.json (forms per Frobenius class at q=2)
    twist = load("twist_counts.json")
    twist_dist = None
    for key in ("distribution", "distributions"):
        if key in twist:
            twist_dist = twist[key]
            break
    twist_q2 = None
    if isinstance(twist_dist, dict):
        twist_q2 = twist_dist.get("2")
    elif isinstance(twist_dist, list):
        for e in twist_dist:
            if e.get("q") == 2:
                twist_q2 = e
    twist_hist = ({str(k): int(v) for k, v in twist_q2.items()}
                  if isinstance(twist_q2, dict) else None)

    # ---------- 7. n27 / order prediction --------------------------------------------
    tower = load("tower_summary.json")
    n27_mism = []
    n27_rows = []
    for row in tower["rows"]:
        d = row["degree"]
        q = row["q"]
        # count reps with order(g) | d
        pred = sum(1 for rep in reps if d % class_results[c2[rep]]["order"] == 0)
        got = row["n_27_line_orbits"]
        if pred != got:
            n27_mism.append([d, got, pred])
        n27_rows.append({"d": d, "n27_stored": got, "n27_predicted": pred})
    for f in gm["fields"]:
        d = f["degree"]
        pred = sum(1 for rep in reps if d % class_results[c2[rep]]["order"] == 0)
        got = f["n_27_line_orbits"]
        if pred != got:
            n27_mism.append([d, got, pred])
        n27_rows.append({"d": d, "n27_stored": got, "n27_predicted": pred})

    # ---------- 8. (optional) mass / form counts per zeta type ------------------------
    mass_ext = None
    try:
        tw = load("twist_counts.json")
        def pgl4(q):
            return (q ** 4 - 1) * (q ** 4 - q) * (q ** 4 - q ** 2) * (q ** 4 - q ** 3) // (q - 1)

        def P_C(c, q):
            a, b, cc, d_ = pc[c]["abcd"]
            return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d_

        mass_ext = {"rows": [], "checks": {}}
        for q in (2, 3, 4, 5, 7, 8, 16, 32, 64):
            forms = {}
            all_int = True
            for c in labels:
                num = pgl4(q) * pc[c]["size"] * P_C(c, q)
                if num % 51840 != 0:
                    all_int = False
                forms[c] = num // 51840
            total = sum(forms.values())
            mass_ext["rows"].append({
                "q": q,
                "total_forms": total,
                "total_expected_pgl4_q4": pgl4(q) * q ** 4,
                "integers_all": all_int,
                "forms_by_class": {c: forms[c] for c in labels if forms[c] != 0},
            })
        # q=2: compare against stored forms in f2 per_class and isospectral groups
        q2ok = True
        f2forms = {e["class"]: e.get("forms") for e in iso["per_class"]}
        for c in labels:
            if mass_ext["rows"][0]["forms_by_class"].get(c, 0) != f2forms.get(c, 0):
                q2ok = False
        mass_ext["checks"]["q2_forms_match_f2_per_class"] = q2ok
        mass_ext["checks"]["all_integer_q2_to_q64"] = all(r["integers_all"] for r in mass_ext["rows"])
        mass_ext["checks"]["total_equals_pgl4_times_q4"] = all(
            r["total_forms"] == r["total_expected_pgl4_q4"] for r in mass_ext["rows"])
    except Exception as exc:  # optional extension: keep main computation robust
        mass_ext = {"error": repr(exc)}

    # ---------- checks and output ----------------------------------------------------
    checks = {
        "25_distinct_L_polynomials": n_distinct_L == 25,
        "all_chi_cyclotomic_real_dimension": True,
        "all_L_self_reciprocal": all(class_results[c]["self_reciprocal"] for c in labels),
        "all_cyclotomic_lcm_equals_order": all(
            class_results[c]["cyclotomic_lcm"] == pc[c]["order"] for c in labels),
        "all_cyclotomic_indices_divide_360": all(360 % n == 0 for n in all_cyc_indices),
        "lcm_of_all_cyclotomic_indices_is_360": all_cyc_lcm == 360,
        "all_tower_classes_match_power_map": class_mism == [],
        "all_tower_point_counts_match_zeta": point_mism == [],
        "all_tower_line_counts_match_pi": line_mism == [],
        "q2_direct_point_and_line_counts_match": q2_direct_mism == [],
        "all_36_reps_chi_recovered_from_point_counts": recon_mism == [],
        "all_25_classes_separated_by_t1_to_t4": first_25["k"] <= 4,
        "all_18_f2_classes_separated_by_t1_to_t3": first_18["k"] <= 3,
        "t1_to_t3_does_not_separate_25": first_25["k"] == 4
                                           and colliding_at_first_25 == [["C20", "C5"]],
        "n27_order_prediction_matches_tower": n27_mism == [],
        "isospectral_group_sizes_match_twist_counts": dict(hist) == twist_hist,
        "fields_69_rows_2484": len(fields) == 69 and checked_rows == 69 * 36,
        "mass_extension_ok": bool(mass_ext) and not mass_ext.get("error")
                             and all(mass_ext["checks"].values()),
    }

    out = {
        "title": "Zeta functions and unit-root Weil polynomials of the 36 F2 cubic surfaces",
        "formulas": {
            "point_count": "#X(F_q) = q^2 + 1 + q*t(C), t(C)=1+chi6(C)",
            "L": "L_C(u) = (1-u)*u^6*chi_C(1/u) = det(1-u g | Pic)",
            "zeta": "Z_X(T) = 1 / ((1-T)(1-q^2 T) L_C(q T))",
            "functional_equation": "L_C(u) = -det(g) * u^7 * L_C(1/u); "
                                   "P(T)=L_C(qT), leading coeff -q^7 det(g)",
        },
        "reflection_row_index": refl,
        "reflection_chi6": cv[refl],
        "class_results": class_results,
        "n_distinct_L": n_distinct_L,
        "distinct_L_groups": distinct_L_groups,
        "cyclotomic_indices_used": all_cyc_indices,
        "cyclotomic_lcm_all": all_cyc_lcm,
        "minimal_prefix": {
            "first_separating_k_25_classes": first_25["k"],
            "first_separating_k_18_f2_classes": first_18["k"],
            "collisions_at_k3_on_25": colliding_at_first_25,
            "prefix_25": prefix_25,
            "prefix_18": prefix_18,
        },
        "tower_verification": {
            "n_fields": len(fields),
            "n_rows": checked_rows,
            "n_direct_fields": len(direct_fields),
            "n_direct_rows": sum(f["rows"] for f in direct_fields),
            "n_formula_only_fields": len(formula_fields),
            "n_formula_only_rows": sum(f["rows"] for f in formula_fields),
            "direct_mismatches": direct_mism,
            "formula_only_mismatches": formula_mism,
            "evidence_note": (
                "direct: q=2..256 (d<=8), point counts from actual enumeration "
                "(q=2 checked here directly at 15 points / 35 lines; q=4..256 from "
                "the tower census scripts); formula_only: q>=512 (d=9..64) and the "
                "5 missing gcd types use N=q^2+1+q*t from the class trace, so their "
                "mismatch count 0 is a consistency check, not independent evidence."),
            "class_mismatches": class_mism,
            "point_mismatches": point_mism,
            "line_mismatches": line_mism,
            "per_field": per_field,
        },
        "point_count_reconstruction": {
            "n_reps": len(reps),
            "mismatches": recon_mism,
            "input_fields": "q=2,4,8,16,32,64 (d=1..6, all direct enumerations)",
            "rows": recon_rows,
        },
        "isospectral": {
            "n_groups": len(group_list),
            "multiplicity_histogram": dict(sorted(hist.items(), key=lambda kv: int(kv[0]))),
            "groups": group_list,
            "twist_counts_q2": twist_q2,
            "q2_forms_by_zeta_class": (
                mass_ext["rows"][0]["forms_by_class"]
                if mass_ext and "rows" in mass_ext else None),
        },
        "n27_check": {
            "n_fields": len(n27_rows),
            "mismatches": n27_mism,
        },
        "mass_extension": mass_ext,
        "checks": checks,
    }
    with open(os.path.join(OUT, "zeta_weil_polynomials.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # -------- human-readable log ------------------------------------------------------
    print("reflection row", refl, "deg", degs[refl])
    print("class  ord det  L(u)                         cyclotomic")
    for c in labels:
        r = class_results[c]
        print("%-4s %3d %3d  %-28s  %s" % (c, r["order"], r["det_g"],
                                           r["L_poly"], r["cyclotomic_text"]))
    print("distinct L:", n_distinct_L, "groups:", distinct_L_groups)
    print("cyclotomic indices:", all_cyc_indices, "lcm:", all_cyc_lcm)
    print("minimal k (25 classes):", first_25["k"], "collisions at k=3:",
          colliding_at_first_25)
    print("minimal k (18 F2 classes):", first_18["k"])
    print("tower: fields %d rows %d | class mism %d point mism %d line mism %d" % (
        len(fields), checked_rows, len(class_mism), len(point_mism), len(line_mism)))
    print("  direct %d fields / %d rows mism %d; formula_only %d fields / %d rows mism %d" % (
        len(direct_fields), sum(f["rows"] for f in direct_fields), direct_mism,
        len(formula_fields), sum(f["rows"] for f in formula_fields), formula_mism))
    print("  q=2 direct point/line mismatches:", len(q2_direct_mism))
    print("point-count Newton reconstruction mismatches:", len(recon_mism))
    print("isospectral groups:", len(group_list), "hist:", dict(hist))
    print("n27 prediction mismatches:", n27_mism)
    if mass_ext and not mass_ext.get("error"):
        print("mass ext:", mass_ext["checks"])
        for row in mass_ext["rows"]:
            print("  q=%d total_forms=%d expected=%d all_int=%s" % (
                row["q"], row["total_forms"], row["total_expected_pgl4_q4"],
                row["integers_all"]))
    else:
        print("mass ext:", mass_ext)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
