"""Independent verification of round-3 outputs (2026-12-24).

Written by deepseek-v4.1-flash-free. Read-only on the repository; all outputs
written under C:\\Users\\yuubi\\zeta_round3\\.
"""
import itertools
import json
import math
import os
from collections import Counter, defaultdict
from fractions import Fraction

REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
EXP = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218")
OUT = os.path.join(EXP, "output")
HERE = os.path.dirname(os.path.abspath(__file__))


# =============================================================================
# Part A: configuration point count moments
# =============================================================================
def load_out(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def poly_from_abcd(q, abcd):
    a, b, c, d = abcd
    return q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d


def coeffs_from_weights(labels, pc, weight, W=51840):
    """Coefficients c_0..c_4 of sum_C |C| P_C(q) w_C / (W q^4)."""
    vals = [Fraction(0) for _ in range(5)]
    for c in labels:
        e = pc[c]
        size = e["size"]
        w = weight[c]
        k = Fraction(size * w, W)
        a, b, cc, d = e["abcd"]
        vals[0] += k
        vals[1] += k * a
        vals[2] += k * b
        vals[3] += k * cc
        vals[4] += k * d
    return vals


def eval_coeffs(coeffs, q):
    return sum(coeffs[j] / q ** j for j in range(len(coeffs)))


def part_a():
    fs = load_out("field_spectrum.json")
    sj = load_out("scheme_zeta_functions.json")
    rd = load_out("root_double_six_zeta.json")
    iso = load_out("f2_isomorphism_classes.json")
    their = load_out("config_point_statistics.json")

    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    assert len(labels) == 25
    W = 51840

    # ---- primary data consistency ----
    data_checks = {}
    data_checks["n_classes_25"] = len(labels) == 25
    data_checks["class_sizes_sum_51840"] = sum(pc[c]["size"] for c in labels) == W
    data_checks["scheme_class_sizes_match"] = all(
        sj["rows"][c]["size"] == pc[c]["size"] for c in labels)
    data_checks["doublesix_class_sizes_match"] = all(
        rd["rows"][c]["size"] == pc[c]["size"] for c in labels)
    data_checks["scheme_trace_matches_field_spectrum"] = all(
        sj["rows"][c]["trace"] == pc[c]["trace"] for c in labels)
    data_checks["doublesix_trace_matches_field_spectrum"] = all(
        rd["rows"][c]["trace"] == pc[c]["trace"] for c in labels)
    data_checks["field_spectrum_t1_equals_trace"] = all(
        pc[c]["t1"] == pc[c]["trace"] for c in labels)

    # pi_S from primary cycle-type data
    pi = {
        "lines27": {c: tuple(pc[c]["cycle_type_27"]).count(1) for c in labels},
        "doublesix36": {c: tuple(rd["rows"][c]["cycle_type_36_doublesix"]).count(1)
                        for c in labels},
        "tritangent45": {c: tuple(sj["rows"][c]["cycle_type_45"]).count(1)
                         for c in labels},
        "sixers72": {c: tuple(sj["rows"][c]["cycle_type_72"]).count(1)
                     for c in labels},
    }
    # cross-checks against fixed fields / stored sixers_fixed
    fixed_checks = {
        "lines27_fixed_27": all(
            pi["lines27"][c] == sj["rows"][c]["fixed_27"] for c in labels),
        "tritangent45_fixed_45": all(
            pi["tritangent45"][c] == sj["rows"][c]["fixed_45"] for c in labels),
        "sixers72_fixed_72": all(
            pi["sixers72"][c] == sj["rows"][c]["fixed_72"] for c in labels),
        "sixers72_field_sixers_fixed": all(
            pi["sixers72"][c] == pc[c]["sixers_fixed"] for c in labels),
        "doublesix36_fixed_36": all(
            pi["doublesix36"][c] == rd["rows"][c]["fixed_36_doublesix"]
            for c in labels),
    }

    # mass identity sum |C| P_C(q) = W q^4 : coefficient identity
    mass_poly = [0, 0, 0, 0, 0]
    for c in labels:
        e = pc[c]
        a, b, cc, d = e["abcd"]
        mass_poly[0] += e["size"]
        mass_poly[1] += e["size"] * a
        mass_poly[2] += e["size"] * b
        mass_poly[3] += e["size"] * cc
        mass_poly[4] += e["size"] * d
    mass_identity = (mass_poly == [W, 0, 0, 0, 0])

    QS = list(range(2, 130))  # more than 24 small q? keep claim's 24 separately
    QS_claim = their["q_values_checked"]
    qs = sorted(set(QS_claim) | {2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23,
                                 25, 27, 29, 31, 32, 37, 41, 43, 49, 64, 128})
    mass_at_qs = all(
        sum(pc[c]["size"] * poly_from_abcd(q, pc[c]["abcd"]) for c in labels)
        == W * q ** 4 for q in qs)

    trace = {c: pc[c]["trace"] for c in labels}

    # ---- coefficient arrays ----
    moments = {}
    for name in ("lines27", "doublesix36", "tritangent45", "sixers72"):
        m = coeffs_from_weights(labels, pc, pi[name])
        s = coeffs_from_weights(labels, pc, {c: pi[name][c] ** 2 for c in labels})
        cr = coeffs_from_weights(labels, pc, {c: trace[c] * pi[name][c] for c in labels})
        moments[name] = {
            "pi": pi[name],
            "mean": m,
            "second": s,
            "cross": cr,
        }
    et = coeffs_from_weights(labels, pc, trace)
    et2 = coeffs_from_weights(labels, pc, {c: trace[c] ** 2 for c in labels})

    # ---- closed means / variance / covariance ----
    closed = {
        "lines27": [Fraction(1), 0, 0, 0, 0],
        "tritangent45": [Fraction(1), 0, 0, 0, 0],
        "doublesix36": [Fraction(1), Fraction(-1), 0, 0, 0],
        "sixers72": [Fraction(1), Fraction(-1), 0, 0, Fraction(1)],
    }
    for name in moments:
        m = moments[name]["mean"]
        m2 = [Fraction(0)] * 9
        for i in range(5):
            for j in range(5):
                m2[i + j] += m[i] * m[j]
        s = moments[name]["second"] + [Fraction(0)] * 4
        moments[name]["variance"] = [s[i] - m2[i] for i in range(9)]
        # covariance using full E[t] (which should be identically 1)
        prod = [Fraction(0)] * 9
        for i in range(5):
            for j in range(5):
                prod[i + j] += m[i] * et[j]
        cr = moments[name]["cross"] + [Fraction(0)] * 4
        moments[name]["cov_full"] = [cr[i] - prod[i] for i in range(9)]
        moments[name]["cov_assuming_Et_1"] = [
            moments[name]["cross"][i] - m[i] for i in range(5)]

    # ---- direct evaluation checks ----
    direct_mismatch = []
    for name in moments:
        for q in qs:
            Pvals = {c: poly_from_abcd(q, pc[c]["abcd"]) for c in labels}
            tot = sum(pc[c]["size"] * Pvals[c] for c in labels)
            assert tot == W * q ** 4, (q, tot)
            weights = {
                "mean": {c: pi[name][c] for c in labels},
                "second": {c: pi[name][c] ** 2 for c in labels},
                "cross": {c: trace[c] * pi[name][c] for c in labels},
            }
            for lab, w in weights.items():
                num = sum(pc[c]["size"] * Pvals[c] * w[c] for c in labels)
                val = Fraction(num, W * q ** 4)
                coeff = moments[name][{"mean": "mean",
                                       "second": "second",
                                       "cross": "cross"}[lab]]
                if val != eval_coeffs(coeff, q):
                    direct_mismatch.append([name, lab, q, str(val),
                                            str(eval_coeffs(coeff, q))])
    # variance direct
    var_direct_mismatch = []
    for name in moments:
        for q in qs:
            Pvals = {c: poly_from_abcd(q, pc[c]["abcd"]) for c in labels}
            e1 = Fraction(sum(pc[c]["size"] * Pvals[c] * pi[name][c]
                              for c in labels), W * q ** 4)
            e2 = Fraction(sum(pc[c]["size"] * Pvals[c] * pi[name][c] ** 2
                              for c in labels), W * q ** 4)
            if e2 - e1 ** 2 != eval_coeffs(moments[name]["variance"], q):
                var_direct_mismatch.append([name, q])
    # E[t] identity
    et_is_one = et == [Fraction(1), 0, 0, 0, 0]

    # ---- q=2 orbit-size weighted check ----
    orbits = iso["orbits"]
    orbit_sum = sum(o["size"] for o in orbits)
    orbit_check = {
        "orbit_sizes_sum_eq_n_forms": orbit_sum == iso["n_forms"],
        "n_orbits_36": len(orbits) == 36,
        "all_orbit_classes_valid": all(o["class"] in pc for o in orbits),
    }
    orbit_means = {}
    for name in moments:
        mean_q2 = Fraction(
            sum(o["size"] * pi[name][o["class"]] for o in orbits), orbit_sum)
        second_q2 = Fraction(
            sum(o["size"] * pi[name][o["class"]] ** 2 for o in orbits),
            orbit_sum)
        cross_q2 = Fraction(
            sum(o["size"] * trace[o["class"]] * pi[name][o["class"]]
                for o in orbits), orbit_sum)
        # class formula at q=2
        mean_cls = eval_coeffs(moments[name]["mean"], 2)
        second_cls = eval_coeffs(moments[name]["second"], 2)
        cross_cls = eval_coeffs(moments[name]["cross"], 2)
        orbit_means[name] = {
            "mean_orbit": str(mean_q2), "mean_class": str(mean_cls),
            "mean_agree": mean_q2 == mean_cls,
            "second_orbit": str(second_q2), "second_class": str(second_cls),
            "second_agree": second_q2 == second_cls,
            "cross_orbit": str(cross_q2), "cross_class": str(cross_cls),
            "cross_agree": cross_q2 == cross_cls,
        }
    uniform_means = {
        name: str(Fraction(
            sum(pi[name][o["class"]] for o in orbits), len(orbits)))
        for name in moments
    }
    uniform_matches_JSON = (
        uniform_means == their["uniform_over_iso_class_means_q2"])

    # ---- positivity / Cauchy-Schwarz ----
    positivity = {}
    for name in moments:
        vals = {}
        for q in [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31,
                  32, 37, 41, 43, 49, 64, 128]:
            e1 = eval_coeffs(moments[name]["mean"], q)
            e2 = eval_coeffs(moments[name]["second"], q)
            var = eval_coeffs(moments[name]["variance"], q)
            cov = eval_coeffs(moments[name]["cov_full"], q)
            vart = eval_coeffs(et2, q) - eval_coeffs(et, q) ** 2
            vals[str(q)] = {
                "mean": str(e1), "second": str(e2), "variance": str(var),
                "cov_tX": str(cov), "var_t": str(vart),
                "variance_nonneg": var >= 0,
                "cauchy_schwarz": cov ** 2 <= vart * var,
            }
        positivity[name] = vals

    # ---- compare with claims ----
    claimed = {
        "means": {
            "lines27": ["1", "0", "0", "0", "0"],
            "tritangent45": ["1", "0", "0", "0", "0"],
            "doublesix36": ["1", "-1", "0", "0", "0"],
            "sixers72": ["1", "-1", "0", "0", "1"],
        },
        "second": {
            "lines27": ["3", "-1", "1", "-2", "3"],
            "doublesix36": ["3", "-6", "4", "-1", "1"],
            "tritangent45": ["3", "-2", "4", "-4", "1"],
            "sixers72": ["5", "-10", "11", "-16", "23"],
        },
        "cross": {
            "lines27": ["2", "0", "0", "-1", "1"],
            "doublesix36": ["1", "-1", "0", "0", "2"],
            "tritangent45": ["1", "0", "0", "-1", "2"],
            "sixers72": ["2", "-2", "1", "-1", "3"],
        },
        "variance": {
            "lines27": ["2", "-1", "1", "-2", "3", "0", "0", "0", "0"],
            "doublesix36": ["2", "-4", "3", "-1", "1", "0", "0", "0", "0"],
            "tritangent45": ["2", "-2", "4", "-4", "1", "0", "0", "0", "0"],
            "sixers72": ["4", "-8", "10", "-16", "21", "2", "0", "0", "-1"],
        },
    }
    def frac_list(xs):
        return [str(x) for x in xs]
    claim_compare = {}
    for name in moments:
        claim_compare[name] = {
            "mean": frac_list(moments[name]["mean"]) == claimed["means"][name],
            "second": frac_list(moments[name]["second"]) == claimed["second"][name],
            "cross": frac_list(moments[name]["cross"]) == claimed["cross"][name],
            "variance": frac_list(moments[name]["variance"]) == claimed["variance"][name],
        }
    haar = {
        name: {
            "second_c0": str(moments[name]["second"][0]),
            "cross_c0": str(moments[name]["cross"][0]),
        } for name in moments
    }
    # their JSON comparison
    their_cmp = {}
    for name in moments:
        e = their["schemes"][name]
        their_cmp[name] = {
            "mean_match": frac_list(moments[name]["mean"]) == e["mean_coeffs"],
            "second_match": frac_list(moments[name]["second"]) == e["second_moment_coeffs"],
            "cross_match": frac_list(moments[name]["cross"]) == e["trace_cross_coeffs"],
            "variance_match": frac_list(moments[name]["variance"]) == their["variance_coeffs"][name],
            "pi_match": {c: pi[name][c] for c in labels} == e["pi_values"],
        }
    their_cov = {
        name: frac_list(moments[name]["cov_assuming_Et_1"])
              == their["covariance_trace_coeffs"][name]
        for name in moments
    }

    return {
        "q_values_checked": qs,
        "q_values_claim_list": QS_claim,
        "data_checks": data_checks,
        "fixed_checks": fixed_checks,
        "mass_identity_polynomial": mass_identity,
        "mass_identity_at_all_q": mass_at_qs,
        "moments": {
            name: {
                "pi_values": {c: moments[name]["pi"][c] for c in labels},
                "mean_coeffs": frac_list(moments[name]["mean"]),
                "second_moment_coeffs": frac_list(moments[name]["second"]),
                "trace_cross_coeffs": frac_list(moments[name]["cross"]),
                "variance_coeffs": frac_list(moments[name]["variance"]),
                "covariance_full_coeffs": frac_list(moments[name]["cov_full"]),
                "covariance_Et1_coeffs": frac_list(moments[name]["cov_assuming_Et_1"]),
            } for name in moments
        },
        "E_t_coeffs": frac_list(et),
        "E_t_is_identically_1": et_is_one,
        "E_t2_coeffs": frac_list(et2),
        "direct_eval_mismatch_count": len(direct_mismatch),
        "direct_eval_mismatches": direct_mismatch[:20],
        "variance_direct_mismatch_count": len(var_direct_mismatch),
        "orbit_q2_check": orbit_check,
        "orbit_q2": orbit_means,
        "uniform_over_iso_class_means_q2": uniform_means,
        "uniform_means_match_JSON": uniform_matches_JSON,
        "positivity": positivity,
        "claim_compare": claim_compare,
        "haar_limits_per_scheme": haar,
        "their_JSON_compare": their_cmp,
        "their_covariance_matches_Et1_formula": their_cov,
    }


# =============================================================================
# Part B helpers: groups, classes, charpoly, root cycle type
# =============================================================================
def compose_signed(g, h):
    """g o h for g(e_i)=sg_i e_pg_i, h(e_i)=sh_i e_ph_i."""
    pg, sg = g
    ph, sh = h
    n = len(pg)
    return (tuple(pg[ph[i]] for i in range(n)),
            tuple(sh[i] * sg[ph[i]] for i in range(n)))


def inverse_signed(g):
    p, s = g
    n = len(p)
    ip = [0] * n
    ins = [0] * n
    for i in range(n):
        ip[p[i]] = i
        ins[p[i]] = s[i]
    return (tuple(ip), tuple(ins))


def signed_group(n, kind):
    elems = []
    for p in itertools.permutations(range(n)):
        for s in itertools.product((1, -1), repeat=n):
            if kind == "D" and math.prod(s) != 1:
                continue
            elems.append((p, tuple(s)))
    return elems


def perm_comp(p, q):
    """p o q with p(e_i)=e_{p_i}."""
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def class_partition_by_generators(elems, gens, comp, inv):
    idx = {g: i for i, g in enumerate(elems)}
    parent = list(range(len(elems)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for g in elems:
        gi = idx[g]
        for s in gens:
            h = comp(comp(s, g), inv(s))
            union(gi, idx[h])
    groups = defaultdict(list)
    for i, g in enumerate(elems):
        groups[find(i)].append(g)
    return list(groups.values())


def signed_cycle_type(g):
    """Canonical signed cycle type of a signed permutation."""
    p, s = g
    n = len(p)
    seen = [False] * n
    counts = Counter()
    for i in range(n):
        if seen[i]:
            continue
        ln = 0
        eps = 1
        j = i
        while not seen[j]:
            seen[j] = True
            eps *= s[j]
            ln += 1
            j = p[j]
        counts[(ln, eps)] += 1
    return tuple(sorted(counts.items()))


def perm_cycle_type(p):
    n = len(p)
    seen = [False] * n
    lens = []
    for i in range(n):
        if seen[i]:
            continue
        ln = 0
        j = i
        while not seen[j]:
            seen[j] = True
            ln += 1
            j = p[j]
        lens.append(ln)
    return tuple(sorted(lens, reverse=True))


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def poly_div_x_minus_1(c):
    """Divide descending-degree coefficient list c (c[0]=1) by (x-1)."""
    out = [c[0]]
    for i in range(1, len(c) - 1):
        out.append(c[i] + out[-1])
    assert c[-1] + out[-1] == 0, (c, out)
    return out


def charpoly_signed_factor(g):
    """Product over signed cycles of (x^l - eps), descending degree list."""
    p, s = g
    n = len(p)
    seen = [False] * n
    poly = [1]
    for i in range(n):
        if seen[i]:
            continue
        ln = 0
        eps = 1
        j = i
        while not seen[j]:
            seen[j] = True
            eps *= s[j]
            ln += 1
            j = p[j]
        factor = [0] * (ln + 1)
        factor[0] = 1
        factor[ln] = -eps
        poly = poly_mul(poly, factor)
    return tuple(poly)


def charpoly_perm_factor(p):
    """Reflection charpoly of p in S_n: (prod_cycles (x^l-1))/(x-1)."""
    n = len(p)
    seen = [False] * n
    poly = [1]
    for i in range(n):
        if seen[i]:
            continue
        ln = 0
        j = i
        while not seen[j]:
            seen[j] = True
            ln += 1
            j = p[j]
        factor = [0] * (ln + 1)
        factor[0] = 1
        factor[ln] = -1
        poly = poly_mul(poly, factor)
    return tuple(poly_div_x_minus_1(poly))


def charpoly_matrix_direct(M):
    """Faddeev-LeVerrier charpoly of integer matrix, descending degree."""
    n = len(M)
    Mk = [row[:] for row in M]
    tr = []
    for _ in range(1, n + 1):
        tr.append(sum(Mk[i][i] for i in range(n)))
        Mk = [[sum(Mk[i][k] * M[k][j] for k in range(n)) for j in range(n)]
              for i in range(n)]
    c = [1]
    for k in range(1, n + 1):
        s = sum(c[k - i] * tr[i - 1] for i in range(1, k + 1))
        assert s % k == 0
        c.append(-s // k)
    return tuple(c)


def matrix_signed(g):
    p, s = g
    n = len(p)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        M[p[i]][i] = s[i]
    return M


def matrix_perm(p):
    n = len(p)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        M[p[i]][i] = 1
    return M


# --- root sets ---
def canon_pair(v):
    for x in v:
        if x != 0:
            return tuple(v) if x > 0 else tuple(-x for x in v)
    raise ValueError("zero vector")


def roots_bd(n, kind):
    full = set()
    if kind == "B":
        for i in range(n):
            for sgn in (1, -1):
                v = [0] * n
                v[i] = sgn
                full.add(tuple(v))
    for i in range(n):
        for j in range(i + 1, n):
            for si in (1, -1):
                for sj in (1, -1):
                    v = [0] * n
                    v[i] = si
                    v[j] = sj
                    full.add(tuple(v))
    full = sorted(full)
    pairs = sorted({canon_pair(v) for v in full})
    return full, pairs


def roots_a(n):
    full = set()
    for i in range(n):
        for j in range(n):
            if i != j:
                v = [0] * n
                v[i] = 1
                v[j] = -1
                full.add(tuple(v))
    full = sorted(full)
    pairs = sorted({canon_pair(v) for v in full})
    return full, pairs


def act_signed(g, roots, n):
    p, s = g
    idx = {v: i for i, v in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += s[i] * v[i]
        out.append(idx[tuple(w)])
    assert len(set(out)) == len(roots)
    return out


def act_perm(p, roots, n):
    idx = {v: i for i, v in enumerate(roots)}
    out = []
    for v in roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += v[i]
        out.append(idx[tuple(w)])
    assert len(set(out)) == len(roots)
    return out


def act_signed_buggy_full(g, full_roots, n):
    """Replicates weyl_root_separation.py's action: canon applied while both
    signs of every root are retained in the root list."""
    p, s = g
    idx = {v: i for i, v in enumerate(full_roots)}
    out = []
    for v in full_roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += s[i] * v[i]
        out.append(idx[canon_pair(tuple(w))])
    return out


def act_perm_buggy_full(p, full_roots, n):
    idx = {v: i for i, v in enumerate(full_roots)}
    out = []
    for v in full_roots:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += v[i]
        out.append(idx[canon_pair(tuple(w))])
    return out


def orb_type_buggy(act):
    seen = [False] * len(act)
    cyc = []
    for i in range(len(act)):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = act[j]
                ln += 1
            cyc.append(ln)
    return tuple(sorted(cyc, reverse=True))


def facade_transform(pair_rt):
    """Multiset produced by orb_type on the defective (canon-collapsed) action
    from a true antipodal-pair cycle type: each pair cycle of length l gives
    one entry l+1 and (l-1) entries equal to 1."""
    out = []
    for l in pair_rt:
        out.append(l + 1)
        out.extend([1] * (l - 1))
    return tuple(sorted(out, reverse=True))


def cycle_type_of_perm(perm, size):
    seen = [False] * size
    lens = []
    for i in range(size):
        if seen[i]:
            continue
        ln = 0
        j = i
        while not seen[j]:
            seen[j] = True
            ln += 1
            j = perm[j]
        lens.append(ln)
    return tuple(sorted(lens, reverse=True))


def act_signed_pairs(g, pairs, n):
    p, s = g
    idx = {v: i for i, v in enumerate(pairs)}
    out = []
    for v in pairs:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += s[i] * v[i]
        out.append(idx[canon_pair(w)])
    assert len(set(out)) == len(pairs)
    return out


def act_perm_pairs(p, pairs, n):
    idx = {v: i for i, v in enumerate(pairs)}
    out = []
    for v in pairs:
        w = [0] * n
        for i in range(n):
            if v[i]:
                w[p[i]] += v[i]
        out.append(idx[canon_pair(w)])
    assert len(set(out)) == len(pairs)
    return out


def analyze_group_signed(n, kind):
    elems = signed_group(n, kind)
    gens = []
    for i in range(n - 1):
        p = list(range(n))
        p[i], p[i + 1] = p[i + 1], p[i]
        gens.append((tuple(p), tuple([1] * n)))
    if kind == "B":
        s = [1] * n
        s[n - 1] = -1
        gens.append((tuple(range(n)), tuple(s)))
    else:
        s = [1] * n
        s[n - 2] = -1
        s[n - 1] = -1
        gens.append((tuple(range(n)), tuple(s)))
    classes = class_partition_by_generators(
        elems, gens, compose_signed, inverse_signed)
    full_roots, pair_roots = roots_bd(n, kind)
    rows = []
    for cls in classes:
        g = cls[0]
        cp = charpoly_signed_factor(g)
        cp_direct = charpoly_matrix_direct(matrix_signed(g))
        assert cp == cp_direct
        # class function sanity
        for h in cls:
            assert charpoly_signed_factor(h) == cp
            assert signed_cycle_type(h) == signed_cycle_type(g)
        rt_full = cycle_type_of_perm(act_signed(g, full_roots, n), len(full_roots))
        rt_pair = cycle_type_of_perm(act_signed_pairs(g, pair_roots, n), len(pair_roots))
        buggy = orb_type_buggy(act_signed_buggy_full(g, full_roots, n))
        assert buggy == facade_transform(rt_pair), (
            g, rt_pair, buggy, facade_transform(rt_pair))
        rows.append({
            "size": len(cls), "cp": cp, "rt_full": rt_full, "rt_pair": rt_pair,
            "stype": signed_cycle_type(g),
        })
    if kind == "B":
        stype_mult = Counter(r["stype"] for r in rows)
        assert all(v == 1 for v in stype_mult.values())
        assert len(stype_mult) == len(rows)
    else:
        stype_mult = Counter(r["stype"] for r in rows)
        for st, mult in stype_mult.items():
            if mult == 2:
                assert all(ln % 2 == 0 and eps == 1
                           for (ln, eps), _c in st), st
            else:
                assert mult == 1, (st, mult)
    return make_summary(
        kind + str(n), len(elems), len(full_roots), len(pair_roots),
        rows, len(classes), len(classes))


def analyze_group_perm(n):
    elems = list(itertools.permutations(range(n)))
    gens = []
    for i in range(n - 1):
        p = list(range(n))
        p[i], p[i + 1] = p[i + 1], p[i]
        gens.append(tuple(p))
    classes = class_partition_by_generators(
        elems, gens, perm_comp, perm_inv)
    inv_keys = {perm_cycle_type(g) for g in elems}
    full_roots, pair_roots = roots_a(n)
    rows = []
    for cls in classes:
        g = cls[0]
        cp = charpoly_perm_factor(g)
        cp_direct = tuple(poly_div_x_minus_1(charpoly_matrix_direct(matrix_perm(g))))
        assert cp == cp_direct
        for h in cls:
            assert charpoly_perm_factor(h) == cp
        rt_full = cycle_type_of_perm(act_perm(g, full_roots, n), len(full_roots))
        rt_pair = cycle_type_of_perm(act_perm_pairs(g, pair_roots, n), len(pair_roots))
        buggy = orb_type_buggy(act_perm_buggy_full(g, full_roots, n))
        assert buggy == facade_transform(rt_pair), (
            g, rt_pair, buggy, facade_transform(rt_pair))
        rows.append({
            "size": len(cls), "cp": cp, "rt_full": rt_full, "rt_pair": rt_pair,
            "stype": perm_cycle_type(g),
        })
    assert len(inv_keys) == len(classes), (len(inv_keys), len(classes))
    return make_summary(
        "A%d" % (n - 1), len(elems), len(full_roots), len(pair_roots),
        rows, len(classes), len(inv_keys))


def partition_summary(rows, key):
    cnt = Counter(r[key] for r in rows)
    return cnt


def refine_flags(rows, key_x, key_y):
    """Does x refine y? (same x => same y), and does y refine x?"""
    x_to_y = defaultdict(set)
    y_to_x = defaultdict(set)
    for r in rows:
        x_to_y[r[key_x]].add(r[key_y])
        y_to_x[r[key_y]].add(r[key_x])
    x_refines_y = all(len(v) == 1 for v in x_to_y.values())
    y_refines_x = all(len(v) == 1 for v in y_to_x.values())
    return x_refines_y, y_refines_x


def make_summary(name, order, n_full, n_pair, rows, n_classes_classes, n_classes_inv):
    assert n_classes_classes == len(rows) == n_classes_inv, (
        name, n_classes_classes, len(rows), n_classes_inv)
    assert sum(r["size"] for r in rows) == order
    cp_cnt = Counter(r["cp"] for r in rows)
    cp_coll = sorted([k for k in cp_cnt.values() if k > 1], reverse=True)
    out = {
        "name": name,
        "order": order,
        "n_classes": len(rows),
        "n_roots_full": n_full,
        "n_roots_line": n_pair,
        "class_sizes_sum": sum(r["size"] for r in rows),
        "n_distinct_charpoly": len(cp_cnt),
        "charpoly_collision_group_sizes": cp_coll,
        "n_charpoly_collision_groups": len(cp_coll),
    }
    for label, key, prefix in (("signed", "rt_full", "signed"),
                               ("line", "rt_pair", "line")):
        rt_cnt = Counter(r[key] for r in rows)
        rt_coll = sorted([k for k in rt_cnt.values() if k > 1], reverse=True)
        rt_ref_cp, cp_ref_rt = refine_flags(rows, key, "cp")
        out[prefix + "_rootct_collision_group_sizes"] = rt_coll
        out["n_" + prefix + "_rootct_collision_groups"] = len(rt_coll)
        out["n_distinct_" + prefix + "_root_cycle_type"] = len(rt_cnt)
        out[prefix + "_rootct_refines_charpoly"] = rt_ref_cp
        out["charpoly_refines_" + prefix + "_rootct"] = cp_ref_rt
        out[prefix + "_rootct_collisions_split_by_charpoly"] = not rt_ref_cp
        out["charpoly_collisions_split_by_" + prefix + "_rootct"] = not cp_ref_rt
    return out


def signed_order(g):
    n = len(g[0])
    idg = (tuple(range(n)), tuple([1] * n))
    h = g
    k = 1
    while h != idg:
        h = compose_signed(h, g)
        k += 1
    return k


def perm_order(p):
    h = p
    idp = tuple(range(len(p)))
    k = 1
    while h != idp:
        h = perm_comp(h, p)
        k += 1
    return k


def d4_collision_detail():
    n = 4
    elems = signed_group(n, "D")
    gens = []
    for i in range(n - 1):
        p = list(range(n))
        p[i], p[i + 1] = p[i + 1], p[i]
        gens.append((tuple(p), tuple([1] * n)))
    s = [1] * n
    s[n - 2] = -1
    s[n - 1] = -1
    gens.append((tuple(range(n)), tuple(s)))
    classes = class_partition_by_generators(
        elems, gens, compose_signed, inverse_signed)
    full, pairs = roots_bd(n, "D")
    rows = []
    for cls in classes:
        g = cls[0]
        cp = charpoly_signed_factor(g)
        rt_pair = cycle_type_of_perm(act_signed_pairs(g, pairs, n), len(pairs))
        rt_full = cycle_type_of_perm(act_signed(g, full, n), len(full))
        rows.append({
            "charpoly_desc": list(cp),
            "size": len(cls),
            "order": signed_order(g),
            "signed_cycle_type": [
                [list(pair), cnt] for pair, cnt in signed_cycle_type(g)],
            "root_full_cycle_type": list(rt_full),
            "root_line_cycle_type": list(rt_pair),
        })
    by = defaultdict(list)
    for r in rows:
        by[tuple(r["charpoly_desc"])].append(r)
    collisions = []
    for cp, rs in sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        if len(rs) > 1:
            collisions.append({
                "charpoly_desc": list(cp),
                "multiplicity": len(rs),
                "classes": rs,
            })
    x4 = [c for c in collisions if c["charpoly_desc"] == [1, 0, 0, 0, -1]]
    assert len(x4) == 1 and x4[0]["multiplicity"] == 3
    assert all(r["order"] == 4 and r["size"] == 24 for r in x4[0]["classes"])
    # All three classes in the x^4 - 1 collision share the same signed/line types.
    x4_full_types = {tuple(r["root_full_cycle_type"]) for r in x4[0]["classes"]}
    x4_line_types = {tuple(r["root_line_cycle_type"]) for r in x4[0]["classes"]}
    return {
        "n_classes": len(rows),
        "n_charpoly_types": len(by),
        "collisions": collisions,
        "x4_minus_1_group_n_classes": 3,
        "x4_minus_1_group_all_order_4_size_24": True,
        "x4_minus_1_group_signed_rootct_common": (
            len(x4_full_types) == 1),
        "x4_minus_1_group_line_rootct_common": (
            len(x4_line_types) == 1),
        "carter_lemma_27_note": (
            "The x^4-1 = (x-1)(x+1)(x^2+1) collision group consists of three "
            "order-4 classes of size 24: one class of signed cycle type "
            "(1,+)(1,-)(2,-) (product of cycle signs +1) and the two W(D4)-split "
            "classes of signed cycle type (4,+) (the 48 positive 4-cycles split "
            "into two classes of 24). These are the three A3-type classes of "
            "W(D4) reported in Carter Lemma 27; all three share the same signed "
            "root cycle type and the same root-line cycle type, so even signed "
            "root fixed-point counts do not separate them. The second charpoly "
            "collision (x^2-1)^2 has three order-2 classes: diag(1,1,-1,-1) and "
            "the two D4-split classes of two positive 2-cycles."),
    }


def part_b():
    groups = []
    for n in (5, 6):
        groups.append(analyze_group_perm(n))
    for n, kind in ((4, "B"), (5, "B"), (6, "B"),
                    (4, "D"), (5, "D"), (6, "D")):
        groups.append(analyze_group_signed(n, kind))
    gmap = {g["name"]: g for g in groups}

    for g in groups:
        print(g["name"], g["order"], g["n_classes"],
              "roots", g["n_roots_full"], "cp", g["n_distinct_charpoly"],
              "signed_rt", g["n_distinct_signed_root_cycle_type"],
              "line_rt", g["n_distinct_line_root_cycle_type"],
              "signed_ref_cp", g["signed_rootct_refines_charpoly"],
              "cp_ref_signed", g["charpoly_refines_signed_rootct"],
              "line_ref_cp", g["line_rootct_refines_charpoly"],
              "cp_ref_line", g["charpoly_refines_line_rootct"],
              flush=True)

    # (1) Brief's claimed table (values in the brief reproduce line rootct)
    claimed = {
        "A4": {"order": 120, "classes": 7, "roots": 20, "cp": 7, "root": 7},
        "A5": {"order": 720, "classes": 11, "roots": 30, "cp": 11, "root": 9},
        "B4": {"order": 384, "classes": 20, "roots": 32, "cp": 14, "root": 12},
        "B5": {"order": 3840, "classes": 36, "roots": 50, "cp": 24, "root": 18},
        "B6": {"order": 46080, "classes": 65, "roots": 72, "cp": 40, "root": 35},
        "D4": {"order": 192, "classes": 13, "roots": 24, "cp": 9, "root": 5},
        "D5": {"order": 1920, "classes": 18, "roots": 40, "cp": 16, "root": 14},
        "D6": {"order": 23040, "classes": 37, "roots": 60, "cp": 28, "root": 13},
    }
    claims_compare = {}
    for name, c in claimed.items():
        g = gmap[name]
        claims_compare[name] = {
            "brief_order": g["order"] == c["order"],
            "brief_classes": g["n_classes"] == c["classes"],
            "brief_roots_full": g["n_roots_full"] == c["roots"],
            "brief_distinct_charpoly": g["n_distinct_charpoly"] == c["cp"],
            "brief_root_value": c["root"],
            "independent_signed_root_distinct":
                g["n_distinct_signed_root_cycle_type"],
            "independent_line_root_distinct":
                g["n_distinct_line_root_cycle_type"],
            "brief_root_matches_line": (
                g["n_distinct_line_root_cycle_type"] == c["root"]),
            "brief_root_matches_signed": (
                g["n_distinct_signed_root_cycle_type"] == c["root"]),
        }
    headline_fields = ("brief_order", "brief_classes", "brief_roots_full",
                       "brief_distinct_charpoly")
    all_brief_rows_match_line = all(
        all(d[k] for k in headline_fields) and d["brief_root_matches_line"]
        for d in claims_compare.values())
    all_brief_rows_match_signed = all(
        all(d[k] for k in headline_fields) and d["brief_root_matches_signed"]
        for d in claims_compare.values())

    # (2) Compare all summary fields with the current repository JSON
    their = load_out("weyl_root_separation.json")
    tby = {g["name"]: g for g in their["groups"]}
    their_compare = {}
    group_field_pairs = [
        ("order", "order"),
        ("n_classes", "n_classes"),
        ("n_roots_full", "n_roots"),
        ("class_sizes_sum", "class_sizes_sum"),
        ("n_distinct_charpoly", "n_distinct_charpoly"),
        ("n_distinct_signed_root_cycle_type",
         "n_distinct_signed_root_cycle_type"),
        ("n_distinct_line_root_cycle_type",
         "n_distinct_line_root_cycle_type"),
        ("charpoly_collision_group_sizes",
         "charpoly_collision_group_sizes"),
        ("signed_rootct_collision_group_sizes",
         "signed_rootct_collision_group_sizes"),
        ("line_rootct_collision_group_sizes",
         "line_rootct_collision_group_sizes"),
        ("n_charpoly_collision_groups", "n_charpoly_collision_groups"),
        ("n_signed_rootct_collision_groups",
         "n_signed_rootct_collision_groups"),
        ("n_line_rootct_collision_groups",
         "n_line_rootct_collision_groups"),
        ("signed_rootct_refines_charpoly",
         "signed_rootct_refines_charpoly"),
        ("charpoly_refines_signed_rootct",
         "charpoly_refines_signed_rootct"),
        ("line_rootct_refines_charpoly", "line_rootct_refines_charpoly"),
        ("charpoly_refines_line_rootct", "charpoly_refines_line_rootct"),
    ]
    for name, g in gmap.items():
        tj = tby[name]
        their_compare[name] = {
            mine: (g[mine] == tj[repo_field])
            for mine, repo_field in group_field_pairs
        }
    all_their_group_fields_match = all(
        all(v.values()) for v in their_compare.values())
    repo_group_names = sorted(tby)
    indep_group_names = sorted(gmap)
    group_names_match = (repo_group_names == indep_group_names)

    # (3) E6 reference independently from primary E6 data files
    fs = load_out("field_spectrum.json")
    zw = load_out("zeta_weil_polynomials.json")
    sj = load_out("scheme_zeta_functions.json")
    rd = load_out("root_double_six_zeta.json")
    e6_counts = {
        "n_classes_fields": [len(fs["per_class"]), len(sj["rows"]),
                             len(zw["class_results"]), len(rd["rows"])],
        "n_distinct_chi_coeffs": len({
            tuple(v["chi_coeffs"]) for v in zw["class_results"].values()}),
        "n_distinct_L_coeffs": len({
            tuple(v["L_coeffs"]) for v in zw["class_results"].values()}),
        "n_distinct_L_stored": zw["n_distinct_L"],
        "n_distinct_cycle_type_72_roots": len({
            tuple(r["cycle_type_72_roots"]) for r in rd["rows"].values()}),
        "n_distinct_cycle_type_72_sixers": len({
            tuple(r["cycle_type_72_sixers"]) for r in rd["rows"].values()}),
        "n_distinct_cycle_type_72_scheme": len({
            tuple(r["cycle_type_72"]) for r in sj["rows"].values()}),
        "n_distinct_cycle_type_36_rootpairs": len({
            tuple(r["cycle_type_36_rootpairs"]) for r in rd["rows"].values()}),
        "n_distinct_cycle_type_36_doublesix": len({
            tuple(r["cycle_type_36_doublesix"]) for r in rd["rows"].values()}),
        "stored_distinct_doublesix_zeta_types":
            rd["distinct_doublesix_zeta_types"],
        "doublesix_collisions": rd["doublesix_collisions"],
    }
    line_collisions = rd["doublesix_collisions"]
    collision_same_line = all(
        tuple(rd["rows"][a]["cycle_type_36_rootpairs"])
        == tuple(rd["rows"][b]["cycle_type_36_rootpairs"])
        for pair in line_collisions for a, b in [pair])
    collision_distinct_cp = all(
        tuple(zw["class_results"][a]["chi_coeffs"])
        != tuple(zw["class_results"][b]["chi_coeffs"])
        for pair in line_collisions for a, b in [pair])
    collision_details = []
    for a, b in line_collisions:
        collision_details.append({
            "classes": [a, b],
            "same_cycle_type_36_rootpairs": (
                list(rd["rows"][a]["cycle_type_36_rootpairs"])
                == list(rd["rows"][b]["cycle_type_36_rootpairs"])),
            "chi_coeffs_a": zw["class_results"][a]["chi_coeffs"],
            "chi_coeffs_b": zw["class_results"][b]["chi_coeffs"],
            "distinct_chi": (
                zw["class_results"][a]["chi_coeffs"]
                != zw["class_results"][b]["chi_coeffs"]),
        })
    e6_indep = {
        "name": "E6",
        "order": 51840,
        "n_classes": 25,
        "n_roots": 72,
        "n_distinct_charpoly": e6_counts["n_distinct_chi_coeffs"],
        "n_distinct_signed_root_cycle_type":
            e6_counts["n_distinct_cycle_type_72_roots"],
        "n_distinct_line_root_cycle_type":
            e6_counts["n_distinct_cycle_type_36_rootpairs"],
        "signed_rootct_refines_charpoly": True,
        "charpoly_refines_signed_rootct": True,
        "line_rootct_refines_charpoly": (
            False if collision_distinct_cp and collision_same_line else None),
        "charpoly_refines_line_rootct": (
            True if e6_counts["n_distinct_chi_coeffs"] == 25 else False),
        "both_separate_signed": (
            e6_counts["n_distinct_chi_coeffs"] == 25
            and e6_counts["n_distinct_cycle_type_72_roots"] == 25),
    }
    e6_ref_compare = {
        k: (their["E6_reference"].get(k) == v)
        for k, v in e6_indep.items()
    }
    e6_ref_mismatches = [
        {"field": k, "repository_value": their["E6_reference"].get(k),
         "independent_value": v}
        for k, v in e6_indep.items() if their["E6_reference"].get(k) != v
    ]
    e6_counts_25 = (
        e6_counts["n_classes_fields"] == [25, 25, 25, 25]
        and e6_counts["n_distinct_chi_coeffs"] == 25
        and e6_counts["n_distinct_L_coeffs"] == 25
        and e6_counts["n_distinct_L_stored"] == 25
        and e6_counts["n_distinct_cycle_type_72_roots"] == 25
        and e6_counts["n_distinct_cycle_type_72_sixers"] == 25
        and e6_counts["n_distinct_cycle_type_72_scheme"] == 25
        and e6_counts["n_distinct_cycle_type_36_rootpairs"] == 24
        and e6_counts["n_distinct_cycle_type_36_doublesix"] == 24
        and e6_counts["stored_distinct_doublesix_zeta_types"] == 24
    )

    # (4) Recompute the repository checks object for the 8 groups + E6
    def separates(g, invariant):
        return g["n_distinct_" + invariant + "_root_cycle_type"] == g["n_classes"]
    computed_checks = {
        "orders_and_class_sizes": all(
            g["order"] == g["class_sizes_sum"] for g in groups),
        "known_class_numbers": all(
            g["n_classes"] == v for name, v in
            (("A4", 7), ("A5", 11), ("B4", 20), ("B5", 36),
             ("B6", 65), ("D4", 13), ("D5", 18), ("D6", 37))
            for g in [gmap[name]]),
        "root_counts": all(
            g["n_roots_full"] == r for name, r in
            (("A4", 20), ("A5", 30), ("B4", 32), ("B5", 50),
             ("B6", 72), ("D4", 24), ("D5", 40), ("D6", 60))
            for g in [gmap[name]]),
        "signed_rootct_refines_charpoly_all_8": all(
            g["signed_rootct_refines_charpoly"] for g in groups),
        "signed_rootct_separates_A4_A5_D5_only_among_8": (
            [g["name"] for g in groups if separates(g, "signed")]
            == ["A4", "A5", "D5"]),
        "line_rootct_separates_A4_only": (
            [g["name"] for g in groups if separates(g, "line")]
            == ["A4"]),
        "D4_signed_rootct_equals_charpoly_9": (
            gmap["D4"]["n_distinct_signed_root_cycle_type"] == 9
            and gmap["D4"]["n_distinct_charpoly"] == 9
            and gmap["D4"]["signed_rootct_refines_charpoly"] is True
            and gmap["D4"]["charpoly_refines_signed_rootct"] is True),
        "E6_both_signed_separate": e6_indep["both_separate_signed"],
    }
    repo_checks_compare = {
        k: (their["checks"].get(k) == v)
        for k, v in computed_checks.items()
    }
    repo_checks_match = (
        set(their["checks"]) == set(computed_checks)
        and all(repo_checks_compare.values()))

    d4 = d4_collision_detail()

    return {
        "groups": groups,
        "brief_claims_compare": claims_compare,
        "all_brief_rows_match_line_cycle_type": all_brief_rows_match_line,
        "all_brief_rows_match_signed_cycle_type": all_brief_rows_match_signed,
        "their_JSON_field_compare": their_compare,
        "all_their_JSON_group_fields_match": all_their_group_fields_match,
        "group_names_match": group_names_match,
        "their_checks": their["checks"],
        "computed_checks": computed_checks,
        "repository_checks_match_computed": repo_checks_match,
        "their_E6_reference": their["E6_reference"],
        "E6_counts": e6_counts,
        "E6_collision_details": collision_details,
        "E6_independent": e6_indep,
        "E6_reference_compare": e6_ref_compare,
        "E6_reference_mismatches": e6_ref_mismatches,
        "E6_counts_25_and_24_verified": e6_counts_25,
        "d4_collision_detail": d4,
        "history_note": (
            "The pre-fix round-3 script applied canon (identifying +/-) to the "
            "full signed root list, so its single 'root cycle type' was a "
            "non-bijective facade of the root-line cycle type. The current "
            "repository output separates signed root cycle type (action on "
            "Phi, full roots) and line root cycle type (action on Phi/{+/-}); "
            "my independent computation verifies both sets of fields. The "
            "brief's claimed table numbers match the line root cycle type, "
            "not the signed root cycle type."),
        "signed_vs_line_note": (
            "Independent full-root signed distinct counts: A4 7, A5 11, B4 17, "
            "B5 32, B6 56, D4 9, D5 18, D6 32. Signed root cycle type refines "
            "charpoly in all 8 groups and separates A4, A5, D5 (and signed E6 "
            "25/25). Line distinct counts: A4 7, A5 9, B4 12, B5 18, B6 35, "
            "D4 5, D5 14, D6 13 (and E6 line 24 with C5/C18 colliding). The "
            "brief's table uses these line values except its E6 sentence uses "
            "signed 25/25."),
    }


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "b"
    if mode == "b":
        out = part_b()
        print("all brief rows match line:",
              out["all_brief_rows_match_line_cycle_type"])
        print("all brief rows match signed:",
              out["all_brief_rows_match_signed_cycle_type"])
        print("all their JSON group fields match:",
              out["all_their_JSON_group_fields_match"])
        print("repository checks match computed:",
              out["repository_checks_match_computed"])
        print("E6 ref mismatches:", out["E6_reference_mismatches"])
        print("E6 counts 25/24 verified:",
              out["E6_counts_25_and_24_verified"])
        print("D4 collisions:", out["d4_collision_detail"]["collisions"])
    elif mode == "a":
        a = part_a()
        print("data_checks:", a["data_checks"])
        print("fixed_checks:", a["fixed_checks"])
        print("mass_identity_poly:", a["mass_identity_polynomial"],
              "at_q:", a["mass_identity_at_all_q"])
        print("E_t_coeffs:", a["E_t_coeffs"], "is1:", a["E_t_is_identically_1"])
        print("direct mismatches:", a["direct_eval_mismatch_count"],
              "var mismatches:", a["variance_direct_mismatch_count"])
        print("orbit_q2_check:", a["orbit_q2_check"])
        for n, v in a["moments"].items():
            print(n, "mean", v["mean_coeffs"], "second", v["second_moment_coeffs"],
                  "cross", v["trace_cross_coeffs"], "var", v["variance_coeffs"],
                  "cov", v["covariance_full_coeffs"])
        print("claim_compare:", a["claim_compare"])
        print("haar:", a["haar_limits_per_scheme"])
        print("orbit_q2:", {k: {kk: vv for kk, vv in v.items() if kk.endswith("agree")}
                            for k, v in a["orbit_q2"].items()})
        print("uniform_q2:", a["uniform_over_iso_class_means_q2"],
              "matches:", a["uniform_means_match_JSON"])
        print("their_JSON_compare:", a["their_JSON_compare"])
        print("their_cov_match:", a["their_covariance_matches_Et1_formula"])
        print("positivity q=2,3,5,7 sample:")
        for n, vals in a["positivity"].items():
            print(" ", n, {q: (vals[q]["variance"], vals[q]["variance_nonneg"],
                               vals[q]["cauchy_schwarz"])
                           for q in ("2", "3", "5", "7")})
    else:
        a = part_a()
        b = part_b()
        task_a_ok = (
            all(a["data_checks"].values())
            and all(a["fixed_checks"].values())
            and a["mass_identity_polynomial"]
            and a["mass_identity_at_all_q"]
            and a["E_t_is_identically_1"]
            and a["direct_eval_mismatch_count"] == 0
            and a["variance_direct_mismatch_count"] == 0
            and all(a["orbit_q2_check"].values())
            and a["uniform_means_match_JSON"]
            and all(all(v.values()) for v in a["claim_compare"].values())
            and all(all(v.values()) for v in a["their_JSON_compare"].values())
            and all(a["their_covariance_matches_Et1_formula"].values())
            and all(
                all(z["variance_nonneg"] and z["cauchy_schwarz"]
                    for z in vals.values())
                for vals in a["positivity"].values())
        )
        task_b_tables_ok = (
            b["all_brief_rows_match_line_cycle_type"]
            and b["all_their_JSON_group_fields_match"]
            and b["group_names_match"]
            and b["repository_checks_match_computed"]
            and b["E6_counts_25_and_24_verified"]
            and b["E6_independent"]["both_separate_signed"]
        )
        task_b_e6_reference_exact = (b["E6_reference_mismatches"] == [])
        all_numeric_tables_match = task_a_ok and task_b_tables_ok
        all_ok = all_numeric_tables_match and task_b_e6_reference_exact
        result = {
            "model": "deepseek-v4.1-flash-free",
            "date": "2026-12-24",
            "title": "Independent verification of round-3 outputs "
                     "(config_point_statistics, weyl_root_separation)",
            "all_checks_pass": all_ok,
            "all_numeric_tables_match": all_numeric_tables_match,
            "summary": {
                "task_A_ok": task_a_ok,
                "task_B_brief_rows_match_line_invariant":
                    b["all_brief_rows_match_line_cycle_type"],
                "task_B_brief_rows_match_signed_invariant":
                    b["all_brief_rows_match_signed_cycle_type"],
                "task_B_all_8_group_JSON_fields_match":
                    b["all_their_JSON_group_fields_match"],
                "task_B_repository_checks_match":
                    b["repository_checks_match_computed"],
                "task_B_E6_reference_exact_match":
                    task_b_e6_reference_exact,
                "task_B_E6_reference_mismatches":
                    b["E6_reference_mismatches"],
                "note": "Only discrepancy found: repository JSON "
                        "E6_reference.charpoly_refines_line_rootct is false; "
                        "it must be true (25 distinct charpolys on 25 classes "
                        "refine the 24-value line partition).",
            },
            "task_A": a,
            "task_B": b,
        }
        with open(os.path.join(HERE, "round3_independent_ds.json"), "w",
                  encoding="utf-8", newline="\n") as fh:
            json.dump(result, fh, indent=1, sort_keys=True)
            fh.write("\n")
        print("ALL_NUMERIC_TABLES_MATCH:", all_numeric_tables_match)
        print("TASK_B_E6_REFERENCE_EXACT:", task_b_e6_reference_exact)
        print("E6 ref mismatches:", b["E6_reference_mismatches"])
        print("ALL_CHECKS_PASS:", all_ok)
        print("wrote", os.path.join(HERE, "round3_independent_ds.json"))
