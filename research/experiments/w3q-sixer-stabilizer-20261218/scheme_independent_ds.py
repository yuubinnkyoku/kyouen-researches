"""Independent recomputation of W(E6) scheme cycle types and zeta functions.

Model: deepseek-v4.1-flash-free
Writes all output under C:\\Users\\yuubi\\zeta_round2\\ only.
The repo is read-only; sys.dont_write_bytecode avoids creating __pycache__.
"""
import sys
sys.dont_write_bytecode = True

import itertools
import json
import os
from collections import defaultdict, Counter
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = HERE
REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
EXP = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218")
E6DIR = os.path.join(REPO, "research", "experiments", "w3q-e6-trace-set-20261217")
OUT_REPO = os.path.join(EXP, "output")
for p in (E6DIR, EXP):
    if p not in sys.path:
        sys.path.insert(0, p)

import e6  # noqa: E402

LOG_LINES = []


def log(*args):
    s = " ".join(str(a) for a in args)
    LOG_LINES.append(s)
    print(s, flush=True)


def lcm(a, b):
    return a * b // gcd(a, b)


def order_of_cycle_type(ct):
    o = 1
    for x in ct:
        o = lcm(o, x)
    return o


def cycle_type_perm(perm):
    """Cycle type (descending) of a permutation given as list/tuple."""
    n = len(perm)
    seen = [False] * n
    cyc = []
    for i in range(n):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                ln += 1
            cyc.append(ln)
    return tuple(sorted(cyc, reverse=True))


def cycle_counts(ct):
    c = Counter(ct)
    return {str(m): c[m] for m in sorted(c, reverse=True)}


def fixed_points_from_ct(ct):
    return ct.count(1)


def build_sixers_independent():
    """All 72 sixers = 6-sets of pairwise skew lines, generated from e6 data."""
    ls = e6.lines()
    meet = e6.meet_matrix()
    n = len(ls)
    # disjointness adjacency for distinct lines
    disj = [set(j for j in range(n) if j != i and meet[i][j] == 0) for i in range(n)]
    out = []

    def rec(chosen, cand):
        if len(chosen) == 6:
            out.append(frozenset(chosen))
            return
        # prune
        for idx, v in enumerate(cand):
            nxt = [w for w in cand[idx + 1:] if w in disj[v]]
            if len(chosen) + 1 + len(nxt) < 6:
                continue
            rec(chosen + [v], nxt)

    rec([], list(range(n)))
    out = sorted(set(out), key=lambda s: sorted(s))
    # validate
    assert len(out) == 72, len(out)
    for s in out:
        assert len(s) == 6
        for i, j in itertools.combinations(sorted(s), 2):
            assert meet[i][j] == 0, (i, j, meet[i][j])
    return out


def build_tritangents_independent():
    """All 45 tritangent planes = 3-sets of pairwise intersecting lines."""
    ls = e6.lines()
    meet = e6.meet_matrix()
    n = len(ls)
    out = []
    for i, j, k in itertools.combinations(range(n), 3):
        if meet[i][j] == 1 and meet[i][k] == 1 and meet[j][k] == 1:
            out.append(frozenset((i, j, k)))
    out = sorted(set(out), key=lambda s: sorted(s))
    assert len(out) == 45, len(out)
    # Also validate the h - l_i - l_j closure formulation.
    h = e6.h_class()
    idx = {tuple(v): i for i, v in enumerate(ls)}
    tris2 = set()
    for i in range(n):
        for j in range(i + 1, n):
            if meet[i][j] == 1:
                v = tuple(h[t] - ls[i][t] - ls[j][t] for t in range(7))
                kk = idx.get(v)
                if kk is not None:
                    tris2.add(frozenset((i, j, kk)))
    assert set(out) == tris2, (len(out), len(tris2))
    return out


def action_cycle_type(perm27, objects, index):
    """Return cycle type of perm27 acting on a set of frozensets of line indices."""
    n = len(objects)
    p = []
    for s in objects:
        mapped = frozenset(perm27[i] for i in s)
        p.append(index[mapped])
    assert len(set(p)) == n
    return cycle_type_perm(p)


def main():
    log("=== independent scheme cycle/zeta computation ===")
    # 0. Load fixed class labels, sizes and 27-line data from field_spectrum.json
    fs_path = os.path.join(OUT_REPO, "field_spectrum.json")
    fs = json.load(open(fs_path, encoding="utf-8"))
    per_class = fs["per_class"]
    assert len(per_class) == 25
    class_by_key = {}
    label_order = []
    for x in per_class:
        ct27 = tuple(sorted(x["cycle_type_27"], reverse=True))
        key = (x["order"], x["trace"], ct27)
        assert key not in class_by_key, ("duplicate field_spectrum key", key)
        class_by_key[key] = x
        label_order.append(x["short_label"])
    assert label_order == ["C%d" % i for i in range(1, 26)], label_order
    assert sum(x["size"] for x in per_class) == 51840
    log("Loaded field_spectrum: 25 classes, total size", sum(x["size"] for x in per_class))

    # 1. Build schemes independently
    sixers = build_sixers_independent()
    planes = build_tritangents_independent()
    six_index = {s: i for i, s in enumerate(sixers)}
    plane_index = {s: i for i, s in enumerate(planes)}
    log("Independent schemes: sixers =", len(sixers), ", tritangent planes =", len(planes))

    # Optional cross-check with helper implementations (imported read-only)
    from sixer_fixed_counts import sixers as helper_sixers
    from tritangent_fixed_counts import tritangent_planes as helper_planes
    hs = set(helper_sixers())
    hp = set(helper_planes())
    assert set(sixers) == hs, "sixer mismatch vs helper"
    assert set(planes) == hp, "plane mismatch vs helper"
    log("Sixers and tritangent planes match helper modules (as sets).")

    # 2. Enumerate W(E6)
    gens = e6.generators()
    group = e6.enumerate_group(gens)
    assert len(group) == 51840, len(group)
    oracle = e6.TraceOracle()
    log("Enumerated W(E6):", len(group))

    # aggregate per (order, trace, ct27)
    agg = defaultdict(lambda: {
        "size": 0,
        "ct27": None,
        "ct72": None,
        "ct45": None,
        "rep": None,
        "sum_fix27": 0,
        "sum_fix72": 0,
        "sum_fix45": 0,
    })
    total_fix27 = total_fix72 = total_fix45 = 0
    for perm in group:
        t_num = oracle.trace_num(perm)
        assert t_num % oracle.denom == 0
        tr = t_num // oracle.denom
        ct27 = cycle_type_perm(perm)
        o = order_of_cycle_type(ct27)
        ct72 = action_cycle_type(perm, sixers, six_index)
        ct45 = action_cycle_type(perm, planes, plane_index)
        key = (o, tr, ct27)
        assert key in class_by_key, ("unknown class key", key)
        a = agg[key]
        if a["size"] == 0:
            a["ct27"] = ct27
            a["ct72"] = ct72
            a["ct45"] = ct45
            a["rep"] = perm
        else:
            # consistency within class
            assert a["ct27"] == ct27
            assert a["ct72"] == ct72
            assert a["ct45"] == ct45
        a["size"] += 1
        f27 = fixed_points_from_ct(ct27)
        f72 = fixed_points_from_ct(ct72)
        f45 = fixed_points_from_ct(ct45)
        a["sum_fix27"] += f27
        a["sum_fix72"] += f72
        a["sum_fix45"] += f45
        total_fix27 += f27
        total_fix72 += f72
        total_fix45 += f45

    assert len(agg) == 25, len(agg)
    log("Distinct (order,trace,ct27) keys:", len(agg))
    log("Sum_g fixed points: lines =", total_fix27, ", sixers =", total_fix72,
        ", tritangents =", total_fix45)
    assert total_fix27 == 51840 and total_fix72 == 51840 and total_fix45 == 51840

    # Assert sizes match field_spectrum
    for key, x in class_by_key.items():
        assert agg[key]["size"] == x["size"], (x["short_label"], agg[key]["size"], x["size"])
        assert order_of_cycle_type(agg[key]["ct72"]) == x["order"]
        assert order_of_cycle_type(agg[key]["ct45"]) == x["order"]
    log("All 25 class sizes and orders match field_spectrum (27/72/45 orders agree).")

    # Build ordered class rows C1..C25
    rows = []
    for x in per_class:
        ct27 = tuple(sorted(x["cycle_type_27"], reverse=True))
        key = (x["order"], x["trace"], ct27)
        a = agg[key]
        rep = a["rep"]
        rows.append({
            "label": x["short_label"],
            "long_label": x.get("label"),
            "size": x["size"],
            "order": x["order"],
            "trace": x["trace"],
            "ct27": a["ct27"],
            "ct72": a["ct72"],
            "ct45": a["ct45"],
            "rep": rep,
            "fixed27": fixed_points_from_ct(a["ct27"]),
            "fixed72": fixed_points_from_ct(a["ct72"]),
            "fixed45": fixed_points_from_ct(a["ct45"]),
            "counts27": cycle_counts(a["ct27"]),
            "counts72": cycle_counts(a["ct72"]),
            "counts45": cycle_counts(a["ct45"]),
        })

    # 3. Character decomposition
    ct_path = os.path.join(OUT_REPO, "w_e6_character_table.json")
    ctab = json.load(open(ct_path, encoding="utf-8"))
    chi = ctab["character_values"]
    deg = ctab["degrees"]
    labels_chi = ctab["labels"]
    assert labels_chi == label_order, (labels_chi, label_order)
    assert len(chi) == 25 and all(len(r) == 25 for r in chi)
    G = 51840
    sizes = [r["size"] for r in rows]

    # sanity: row orthonormality (optional strong check on table)
    orth_ok = True
    for i in range(25):
        for j in range(25):
            ip = sum(sizes[k] * chi[i][k] * chi[j][k] for k in range(25))
            expected = G if i == j else 0
            if ip != expected:
                orth_ok = False
    log("Character table row orthogonality check:", orth_ok)

    def decompose(pi_vals):
        ms = []
        exact = []
        for i in range(25):
            num = sum(sizes[k] * pi_vals[k] * chi[i][k] for k in range(25))
            q, r = divmod(num, G)
            assert r == 0, ("non-integral multiplicity", i, num, G)
            ms.append(q)
            exact.append(Fraction(num, G))
        assert all(m >= 0 for m in ms), ms
        assert all(m == int(e) for m, e in zip(ms, exact))
        degree_sum = sum(ms[i] * deg[i] for i in range(25))
        # reconstruction
        recon = [sum(ms[i] * chi[i][k] for i in range(25)) for k in range(25)]
        assert recon == list(pi_vals), ("reconstruction mismatch", recon, list(pi_vals))
        norm = sum(sizes[k] * pi_vals[k] * pi_vals[k] for k in range(25))
        assert norm % G == 0
        norm_val = norm // G
        assert norm_val == sum(m * m for m in ms), (norm_val, sum(m * m for m in ms))
        return ms, degree_sum, norm_val

    pi27 = [r["fixed27"] for r in rows]
    pi72 = [r["fixed72"] for r in rows]
    pi45 = [r["fixed45"] for r in rows]
    decomp = {}
    for name, pi_vals, expected_deg in (
        ("pi_27", pi27, 27),
        ("pi_72", pi72, 72),
        ("pi_45", pi45, 45),
    ):
        ms, dsum, norm_val = decompose(pi_vals)
        assert dsum == expected_deg, (name, dsum, expected_deg)
        nontriv = [
            {"row_index": i, "degree": deg[i], "multiplicity": ms[i]}
            for i in range(25) if ms[i] != 0
        ]
        decomp[name] = {
            "degree_sum": dsum,
            "norm_squared": norm_val,
            "multiplicities": ms,
            "nontrivial_rows": nontriv,
        }
        log(name, "decomposition (zero-based row: degree x mult):",
            [(x["row_index"], x["degree"], x["multiplicity"]) for x in nontriv],
            "degree_sum=", dsum, "norm^2=", norm_val)

    # specific claim pi_45 = row 1 + row 11 + row 13 (zero-based)
    pi45_vector = [1 if i in (1, 11, 13) else 0 for i in range(25)]
    pi45_matches_claim = (decomp["pi_45"]["multiplicities"] == pi45_vector)
    log("pi_45 == row1 + row11 + row13 (degrees 1+20+24):", pi45_matches_claim)
    log("Row degrees at claimed indices:",
        {i: deg[i] for i in (1, 11, 13)})
    # Also report all rows of each degree
    by_degree = defaultdict(list)
    for i, d in enumerate(deg):
        by_degree[d].append(i)
    log("Row indices by degree:", {str(k): v for k, v in sorted(by_degree.items())})

    # 3b. Additional automated verification of expected decomposition vectors
    expected = {
        "pi_27": [1 if i in (1, 3, 11) else 0 for i in range(25)],  # 1 + chi6 + chi20
        "pi_72": [1 if i in (1, 3, 8, 11, 15) else 0 for i in range(25)],  # 1+chi6+chi15'+chi20+chi30
        "pi_45": [1 if i in (1, 11, 13) else 0 for i in range(25)],
    }
    claim_matches = {}
    for name, vec in expected.items():
        ok = decomp[name]["multiplicities"] == vec
        claim_matches[name] = ok
        log(name, "matches brief's expected row decomposition:", ok,
            "degrees:", [deg[i] for i in range(25) if vec[i]])

    # 4. Separation and collisions
    def collision_groups(ct_field):
        groups = defaultdict(list)
        for r in rows:
            groups[r[ct_field]].append(r["label"])
        return {ct: labs for ct, labs in groups.items() if len(labs) > 1}

    distinct_counts = {
        "27": len({r["ct27"] for r in rows}),
        "72": len({r["ct72"] for r in rows}),
        "45": len({r["ct45"] for r in rows}),
        "combined_all_three": len({(r["ct27"], r["ct72"], r["ct45"]) for r in rows}),
    }
    log("Distinct cycle types: 27 =", distinct_counts["27"],
        ", 72 =", distinct_counts["72"],
        ", 45 =", distinct_counts["45"],
        ", combined =", distinct_counts["combined_all_three"])
    collisions = {
        "27": collision_groups("ct27"),
        "72": collision_groups("ct72"),
        "45": collision_groups("ct45"),
    }
    for scheme in ("27", "72", "45"):
        parts = []
        for ct, labs in collisions[scheme].items():
            parts.append({"classes": labs, "cycle_type": list(ct)})
        log("Collisions", scheme + ":", [p["classes"] for p in parts])
        for p in parts:
            log("   ", p["classes"], "ct =", p["cycle_type"])

    # Check whether 27-line collisions split by 72 and by 45 individually
    split_checks = []
    for ct, labs in collisions["27"].items():
        cts72 = {rows[label_order.index(l)]["ct72"] for l in labs}
        cts45 = {rows[label_order.index(l)]["ct45"] for l in labs}
        split_checks.append({
            "classes_27": labs,
            "cycle_type_27": list(ct),
            "distinct_72_cycle_types": len(cts72),
            "split_by_72": len(cts72) == len(labs),
            "ct72": [list(x) for x in sorted(cts72)],
            "distinct_45_cycle_types": len(cts45),
            "split_by_45": len(cts45) == len(labs),
            "ct45": [list(x) for x in sorted(cts45)],
        })
    for sc in split_checks:
        log("27-collision", sc["classes_27"],
            "split by 72:", sc["split_by_72"], "(distinct", sc["distinct_72_cycle_types"], ")",
            "split by 45:", sc["split_by_45"], "(distinct", sc["distinct_45_cycle_types"], ")")

    # 5. Zeta function checks
    # Build class lookup from (order, trace, ct27) and also ct27 alone is not enough;
    # use full key from representative power.
    key_to_label = {}
    for r in rows:
        key_to_label[(r["order"], r["trace"], r["ct27"])] = r["label"]
    row_by_label = {r["label"]: r for r in rows}

    identity = e6.identity(27)
    n_checks = 0
    n_mismatches = 0
    zeta_checks_detail = {}
    per_scheme_checks = {"27": 0, "72": 0, "45": 0}
    per_scheme_mismatches = {"27": 0, "72": 0, "45": 0}
    log_derivative_checks = 0
    log_derivative_mismatches = 0

    for r in rows:
        C = r["label"]
        o = r["order"]
        # cycle multiplicities c_m
        c = {27: Counter(r["ct27"]), 72: Counter(r["ct72"]), 45: Counter(r["ct45"])}
        # formal series of Z(T) up to T^o via product prod (1-T^m)^(-c_m)
        series_coeffs = {}
        for S, n_scheme in ((27, 27), (72, 72), (45, 45)):
            N = o
            coeffs = [Fraction(0)] * (N + 1)
            coeffs[0] = Fraction(1)
            for m, mult in sorted(c[S].items()):
                # multiply by (1 - T^m)^(-mult) = sum_{k>=0} binom(mult+k-1,k) T^{mk}
                factor = [Fraction(0)] * (N + 1)
                for k in range(0, N // m + 1):
                    binom = 1
                    for t in range(1, k + 1):
                        binom = binom * (mult + t - 1) // t
                    factor[m * k] = Fraction(binom)
                new = [Fraction(0)] * (N + 1)
                for a in range(N + 1):
                    if coeffs[a] == 0:
                        continue
                    for b in range(N + 1 - a):
                        if factor[b] != 0:
                            new[a + b] += coeffs[a] * factor[b]
                coeffs = new
            assert all(x.denominator == 1 for x in coeffs)
            series_coeffs[S] = [int(x) for x in coeffs]

        # representative powers p_n = rep^n for n=1..o
        p = identity
        rep = r["rep"]
        fixed_from_powers = {}
        class_power = {}
        for n in range(1, o + 1):
            p = e6.compose(rep, p)  # rep o p
            ct27p = cycle_type_perm(p)
            t_num = oracle.trace_num(p)
            assert t_num % oracle.denom == 0
            trp = t_num // oracle.denom
            op = order_of_cycle_type(ct27p)
            key = (op, trp, ct27p)
            assert key in key_to_label, ("power not in class table", C, n, key)
            labelp = key_to_label[key]
            class_power[n] = labelp
            rp = row_by_label[labelp]
            fixed_from_powers[n] = {
                27: rp["fixed27"], 72: rp["fixed72"], 45: rp["fixed45"],
            }

        # divisor sum F_n = sum_{m|n} m c_m and zeta identity vs character values
        F = {}
        for n in range(1, o + 1):
            for S in (27, 72, 45):
                f_cycle = sum(m * mult for m, mult in c[S].items() if n % m == 0)
                # direct power/character-value check
                pi_power = fixed_from_powers[n][S]
                n_checks += 1
                per_scheme_checks[str(S)] += 1
                if f_cycle != pi_power:
                    n_mismatches += 1
                    per_scheme_mismatches[str(S)] += 1
                    log("MISMATCH divisor/char", C, n, S, f_cycle, pi_power)
                # verify divisor sum equals row value for class of g^n
                # and also equals zeta log coefficient from product series.
                F.setdefault(S, {})[n] = f_cycle
            # log-derivative check: n*a_n = sum_{k=1}^n F_k a_{n-k}
            for S in (27, 72, 45):
                a = series_coeffs[S]
                lhs = n * a[n]
                rhs = sum(F[S][k] * a[n - k] for k in range(1, n + 1))
                log_derivative_checks += 1
                if lhs != rhs:
                    log_derivative_mismatches += 1
                    log("MISMATCH zeta series", C, n, S, lhs, rhs)

        zeta_checks_detail[C] = {
            "order": o,
            "F_n_from_cycles": {str(S): {str(n): F[S][n] for n in range(1, o + 1)}
                                for S in (27, 72, 45)},
            "class_of_g_power": {str(n): class_power[n] for n in range(1, o + 1)},
        }

    log("Zeta/character checks: total =", n_checks, ", mismatches =", n_mismatches)
    log("Per-scheme checks:", per_scheme_checks, "mismatches:", per_scheme_mismatches)
    log("Zeta log-derivative series checks: total =", log_derivative_checks,
        ", mismatches =", log_derivative_mismatches)

    # Check fixed counts vs stored sixer_fixed_counts.json and tritangent_fixed_counts.json
    # (These are not scheme_zeta_functions.json; comparison after own computation.)
    fixed_count_comparison = {}
    tried_fixed_compare = False
    for fn, field in (("sixer_fixed_counts.json", "fixed_sixers"),
                      ("tritangent_fixed_counts.json", "fixed_planes")):
        path = os.path.join(OUT_REPO, fn)
        if os.path.exists(path):
            tried_fixed_compare = True
            ref = json.load(open(path, encoding="utf-8"))
            ref_by_key = {}
            for rr in ref.get("rows", []):
                k = (rr["order"], rr["trace"], tuple(sorted(rr["cycle_type"], reverse=True)))
                ref_by_key[k] = rr
            mism = []
            for r in rows:
                k = (r["order"], r["trace"], r["ct27"])
                if k not in ref_by_key:
                    mism.append({"class": r["label"], "issue": "key missing"})
                    continue
                rr = ref_by_key[k]
                if field == "fixed_sixers" and field not in rr:
                    # derive constant fixed count from fixed_hist (single key)
                    hist = rr.get("fixed_hist", {})
                    if len(hist) != 1:
                        mism.append({"class": r["label"], "issue": "fixed_hist not constant",
                                     "hist": hist})
                        continue
                    stored_val = int(next(iter(hist.keys())))
                else:
                    stored_val = rr[field]
                expected_val = r["fixed72"] if field == "fixed_sixers" else r["fixed45"]
                if stored_val != expected_val:
                    mism.append({"class": r["label"], "ours": expected_val,
                                 "stored": stored_val})
                # In tritangent file also compare fixed_sixers
                if fn == "tritangent_fixed_counts.json" and rr.get("fixed_sixers") != r["fixed72"]:
                    mism.append({"class": r["label"], "issue": "fixed_sixers",
                                 "ours": r["fixed72"], "stored": rr.get("fixed_sixers")})
            fixed_count_comparison[fn] = {
                "compared_rows": len(rows),
                "mismatches": mism,
                "match": len(mism) == 0,
            }
            log(fn, "comparison match:", len(mism) == 0, "mismatches:", mism)
        else:
            fixed_count_comparison[fn] = {"missing": True}
    if not tried_fixed_compare:
        log("stored fixed-count JSONs not found")

    # Assemble results before reading scheme_zeta_functions.json
    results = {
        "model": "deepseek-v4.1-flash-free",
        "group_order": len(group),
        "n_classes": len(rows),
        "schemes": {"27": "lines", "72": "sixers", "45": "tritangent_planes"},
        "class_sizes_total": sum(r["size"] for r in rows),
        "scheme_sizes": {"27": 27, "72": 72, "45": 45},
        "rows": [],
        "character_table": {
            "source_file": ct_path,
            "row_index_convention": "zero-based; rows in w_e6_character_table.json",
            "degrees": deg,
            "labels": labels_chi,
            "orthonormal_on_classes": orth_ok,
            "rows_by_degree": {str(k): v for k, v in sorted(by_degree.items())},
        },
        "decompositions": decomp,
        "decomposition_claims": {
            "expected_rows": {
                "pi_27": {"rows": [1, 3, 11], "degrees": [1, 6, 20]},
                "pi_72": {"rows": [1, 3, 8, 11, 15], "degrees": [1, 6, 15, 20, 30]},
                "pi_45": {"rows": [1, 11, 13], "degrees": [1, 20, 24]},
            },
            "match": claim_matches,
        },
        "separation": {
            "distinct_cycle_type_counts": distinct_counts,
            "collisions": {
                scheme: [
                    {"cycle_type": list(ct), "classes": labs}
                    for ct, labs in collisions[scheme].items()
                ]
                for scheme in ("27", "72", "45")
            },
            "collision_27_split_by_72_and_45": split_checks,
        },
        "zeta_checks": {
            "total_class_n_scheme_checks": n_checks,
            "mismatches": n_mismatches,
            "per_scheme_checks": per_scheme_checks,
            "per_scheme_mismatches": per_scheme_mismatches,
            "log_derivative_checks": log_derivative_checks,
            "log_derivative_mismatches": log_derivative_mismatches,
            "checks_detail": zeta_checks_detail,
        },
        "fixed_count_comparison": fixed_count_comparison,
        "sum_fixed_points_over_group": {
            "lines": total_fix27, "sixers": total_fix72, "tritangents": total_fix45,
        },
    }
    for r in rows:
        results["rows"].append({
            "label": r["label"],
            "long_label": r["long_label"],
            "size": r["size"],
            "order": r["order"],
            "trace": r["trace"],
            "cycle_type_27": list(r["ct27"]),
            "cycle_type_72": list(r["ct72"]),
            "cycle_type_45": list(r["ct45"]),
            "cycle_counts_27": r["counts27"],
            "cycle_counts_72": r["counts72"],
            "cycle_counts_45": r["counts45"],
            "fixed_points_27": r["fixed27"],
            "fixed_points_72": r["fixed72"],
            "fixed_points_45": r["fixed45"],
            "zeta_exponents": {
                "27": r["counts27"],
                "72": r["counts72"],
                "45": r["counts45"],
            },
        })

    indep_path = os.path.join(OUTDIR, "scheme_independent_ds.json")
    with open(indep_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=False, ensure_ascii=False)
    log("Wrote independent results:", indep_path)

    # 6. NOW read the team's scheme_zeta_functions.json and compare.
    ref_path = os.path.join(OUT_REPO, "scheme_zeta_functions.json")
    comparison = {}
    if os.path.exists(ref_path):
        ref = json.load(open(ref_path, encoding="utf-8"))
        log("Loaded reference scheme_zeta_functions.json; top-level keys:",
            list(ref.keys()) if isinstance(ref, dict) else type(ref))
        # Inspect and compare generically; explicit comparison code below.
        # We expect rows keyed by class labels or list with label fields.
        ref_rows = None
        if isinstance(ref, dict):
            for cand in ("rows", "classes", "per_class"):
                if cand in ref:
                    ref_rows = ref[cand]
                    log("Reference rows container:", cand, type(ref_rows),
                        len(ref_rows) if hasattr(ref_rows, "__len__") else "")
                    break
        if ref_rows is None:
            log("WARNING: could not auto-locate reference rows")
        else:
            if isinstance(ref_rows, dict):
                items = list(ref_rows.items())
            else:
                items = [(rr.get("label") or rr.get("short_label") or rr.get("class"), rr)
                         for rr in ref_rows]
            ref_by_label = {k: v for k, v in items if k}
            log("Reference row count:", len(ref_by_label),
                "sample keys:", list(ref_by_label.keys())[:5])
            mismatches = []
            matched = 0
            for r in results["rows"]:
                lab = r["label"]
                if lab not in ref_by_label:
                    mismatches.append({"class": lab, "issue": "missing in reference"})
                    continue
                rr = ref_by_label[lab]
                matched += 1
                # print sample structure for first row
                if lab == "C1":
                    log("Reference C1 row keys:", list(rr.keys()) if isinstance(rr, dict)
                        else type(rr))
                    log("Reference C1 row snippet:",
                        json.dumps(rr, ensure_ascii=False)[:1200])
                # Try common key names for cycle types
                for key_in_ref, our_key in (
                    ("cycle_type_27", "cycle_type_27"),
                    ("cycle_type_72", "cycle_type_72"),
                    ("cycle_type_45", "cycle_type_45"),
                    ("ct27", "cycle_type_27"),
                    ("ct72", "cycle_type_72"),
                    ("ct45", "cycle_type_45"),
                ):
                    if isinstance(rr, dict) and key_in_ref in rr:
                        val = rr[key_in_ref]
                        if isinstance(val, dict):
                            # convert counts dict back to cycle type
                            expanded = []
                            for k, v in val.items():
                                expanded.extend([int(k)] * int(v))
                            val = tuple(sorted(expanded, reverse=True))
                        else:
                            val = tuple(sorted(val, reverse=True))
                        ours = tuple(sorted(r[our_key], reverse=True))
                        if val != ours:
                            mismatches.append({
                                "class": lab, "field": key_in_ref,
                                "ours": list(ours), "reference": list(val),
                            })
            comparison = {
                "reference_file": ref_path,
                "rows_matched_by_label": matched,
                "mismatches": mismatches,
                "match": len(mismatches) == 0,
            }
            log("Reference cycle-type comparison: matched rows =", matched,
                ", mismatches =", len(mismatches))
            if mismatches:
                for m in mismatches[:20]:
                    log("  ref mismatch:", m)
        results["reference_comparison"] = comparison
    else:
        log("Reference file not found:", ref_path)
        results["reference_comparison"] = {"missing": True}

    # rewrite results with comparison appended
    with open(indep_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=False, ensure_ascii=False)
    log("Updated independent results with reference comparison:", indep_path)

    log_path = os.path.join(OUTDIR, "scheme_independent_ds.log")
    with open(log_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LOG_LINES) + "\n")
    log("Wrote log:", log_path)


if __name__ == "__main__":
    main()
