"""Independent verification of gcd_missing_types_census.py (K3004, round 55).

Recomputed here, without importing the censused script's logic:
  * the full W(E6) group from e6.generators(), classified by
    (tr(g), tr(g^2), tr(g^3), tr(g^4)); actual powers g^k are classified for
    k=0..11, giving the raw class-power table for all 25 classes;
  * the 18-class Frobenius target map c -> class(g^d) at d=72,90,120,180,360,
    the class partitions of the 36 F2-isomorphism classes, t and point counts
    q^2+1+q*t from the actual permutation g^d, and fixed-line counts directly
    from the cycle decomposition of g^d (cross-checked against the
    cycle_type_27 formula);
  * closure as connected components (BFS, not union-find) of the graph on the
    36 reps whose edges are the available isomorphism data for proper
    subfields d'|d; checks every closure source is an actual partition, every
    component lies in one target class, every subfield used divides d, and the
    main clause of every base-change `closure_of` only invokes fields whose
    degree divides the field degree;
  * 24-type completeness from gcd(d,360), d=1..64, independently of the
    tower_periodicity JSON fields (whose contents are also compared).

Reads existing outputs only; writes output/verify_gcd_missing_types.json.
"""
import hashlib
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
sys.dont_write_bytecode = True
if E6DIR not in sys.path:
    sys.path.insert(0, E6DIR)

import e6  # noqa: E402

MISSING = [72, 90, 120, 180, 360]

CLAIMS = {
    72: {"classes": {"C1": 32, "C15": 4}, "t": {2, 7}, "n27": 32,
         "closure": 19, "bounds": (2, 19)},
    90: {"classes": {"C1": 21, "C2": 5, "C3": 4, "C4": 6},
         "t": {-1, 3, 7}, "n27": 21, "closure": 20, "bounds": (4, 20)},
    120: {"classes": {"C1": 34, "C11": 2}, "t": {-2, 7}, "n27": 34,
          "closure": 18, "bounds": (2, 18)},
    180: {"classes": {"C1": 30, "C3": 6}, "t": {-1, 7}, "n27": 30,
          "closure": 18, "bounds": (2, 18)},
    360: {"classes": {"C1": 36}, "t": {7}, "n27": 36,
          "closure": 18, "bounds": (1, 18)},
}


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def divisors(n):
    return sorted(d for d in range(1, n + 1) if n % d == 0)


def members_of(comp):
    if isinstance(comp, dict):
        return list(comp["members"])
    return list(comp)


def partition_refines(fine, coarse):
    """True iff every block of the partition `fine` sits inside one block of `coarse`."""
    idx = {r: i for i, c in enumerate(coarse) for r in c}
    return all(len({idx[r] for r in c}) == 1 for c in fine)


def cycle_type(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        j = i
        length = 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            length += 1
        out.append(length)
    return sorted(out)


def perm_pow(p, k):
    res = tuple(range(len(p)))
    base = p
    while k:
        if k & 1:
            res = e6.compose(base, res)
        base = e6.compose(base, base)
        k >>= 1
    return res


def trace_key(p, oracle, ident):
    cur = ident
    vals = []
    for _ in range(4):
        cur = e6.compose(cur, p)
        vals.append(oracle.trace(cur))
    return tuple(vals)


def main():
    fs = load("field_spectrum.json")
    pm = load("class_power_map.json")
    iso = load("f2_isomorphism_classes.json")
    tp = load("tower_periodicity.json")
    out_claim = load("gcd_missing_types.json")

    input_names = [
        "field_spectrum.json", "class_power_map.json",
        "f2_isomorphism_classes.json", "tower_periodicity.json",
        "gcd_missing_types.json", "gcd_missing_types_census.log",
    ]
    input_sha = {n: sha256_file(os.path.join(OUT, n)) for n in input_names}

    pc = {r["short_label"]: r for r in fs["per_class"]}
    assert len(pc) == 25
    all_labels = sorted(pc, key=lambda s: int(s[1:]))
    class_key = {tuple(r["t_prefix"]): r["short_label"] for r in fs["per_class"]}
    assert len(class_key) == 25

    rep_class = {o["rep"]: o["class"] for o in iso["orbits"]}
    assert len(rep_class) == 36 and len(iso["orbits"]) == 36
    reps36 = sorted(rep_class)
    labels18 = sorted(set(rep_class.values()), key=lambda s: int(s[1:]))
    assert len(labels18) == 18 and set(labels18) <= set(pc)
    order18 = {c: pc[c]["order"] for c in labels18}

    # ------------------------------------------------------------------
    # Independent W(E6) enumeration: classes, powers, orders, cycle types
    # ------------------------------------------------------------------
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    group = e6.enumerate_group(e6.generators())
    group_order = len(group)
    key_counts = Counter()
    class_rep = {}
    for p in group:
        k = trace_key(p, oracle, ident)
        key_counts[k] += 1
        if k not in class_rep:
            class_rep[k] = p

    enum_keys_match = set(key_counts) == set(class_key)
    enum_counts_match = (enum_keys_match and all(
        key_counts[k] == pc[class_key[k]]["size"] for k in key_counts))
    enum_sum = sum(key_counts.values())

    raw = {}
    label_trace = {}
    label_order = {}
    order_bad = []
    trace_bad = []
    cycle_bad = []
    for lab in all_labels:
        p = class_rep[tuple(pc[lab]["t_prefix"])]
        row = []
        cur = ident
        for _k in range(12):
            row.append(class_key[trace_key(cur, oracle, ident)])
            cur = e6.compose(cur, p)
        raw[lab] = row
        tk = trace_key(p, oracle, ident)
        label_trace[lab] = tk[0]
        if tk[0] != pc[lab]["trace"]:
            trace_bad.append(lab)
        if sorted(cycle_type(p)) != sorted(pc[lab]["cycle_type_27"]):
            cycle_bad.append(lab)
        cur2 = p
        n = 1
        while cur2 != ident and n <= 20:
            cur2 = e6.compose(cur2, p)
            n += 1
        label_order[lab] = n
        if cur2 != ident or n != pc[lab]["order"]:
            order_bad.append({"class": lab, "computed": n,
                              "field_spectrum": pc[lab]["order"]})

    # The reported k=1..6 maps and the k=7..11 composition rules, against
    # actual element powers on all 25 classes.
    pm_mismatch = []
    for k in range(1, 7):
        for c in all_labels:
            if pm["power"][str(k)][c] != raw[c][k]:
                pm_mismatch.append({"k": k, "class": c,
                                    "reported": pm["power"][str(k)][c],
                                    "raw": raw[c][k]})
    rules = {
        "k0_identity": all(raw[c][0] == "C1" for c in all_labels),
        "k7_identity": all(raw[c][7] == c for c in all_labels),
        "k8_square_of_fourth": all(raw[c][8] == raw[raw[c][4]][2]
                                    for c in all_labels),
        "k9_cube_of_cube": all(raw[c][9] == raw[raw[c][3]][3]
                               for c in all_labels),
        "k10_square_of_fifth": all(raw[c][10] == raw[raw[c][5]][2]
                                    for c in all_labels),
        "k11_identity": all(raw[c][11] == c for c in all_labels),
    }
    composed_mismatch = []
    composed = {0: {c: "C1" for c in all_labels}}
    for k in range(1, 7):
        composed[k] = pm["power"][str(k)]
    composed[7] = {c: c for c in all_labels}
    composed[8] = {c: composed[2][composed[4][c]] for c in all_labels}
    composed[9] = {c: composed[3][composed[3][c]] for c in all_labels}
    composed[10] = {c: composed[2][composed[5][c]] for c in all_labels}
    composed[11] = {c: c for c in all_labels}
    for k in range(12):
        for c in all_labels:
            if composed[k][c] != raw[c][k]:
                composed_mismatch.append({"k": k, "class": c,
                                          "composed": composed[k][c],
                                          "raw": raw[c][k]})

    # ------------------------------------------------------------------
    # Closure sources: direct isomorphism classes d=2,4,5 and F8 tangent
    # d=3; then isomorphism_closure of the base-change JSONs.
    # ------------------------------------------------------------------
    sources = {}
    source_meta = {}

    f4 = load("f4_isomorphism_classes.json")["f4_isomorphism_classes"]
    sources[2] = [members_of(c) for c in f4]
    source_meta[2] = {"kind": "F4 isomorphism classes",
                      "source_file": "f4_isomorphism_classes.json"}

    f16 = load("f16_isomorphism_classes_final.json")["isomorphism_classes"]
    sources[4] = [members_of(c) for c in f16]
    source_meta[4] = {"kind": "F16 isomorphism classes (two-point complete)",
                      "source_file": "f16_isomorphism_classes_final.json"}

    f32 = load("f32_isomorphism_classes.json")["isomorphism_classes"]
    sources[5] = [members_of(c) for c in f32]
    source_meta[5] = {"kind": "F32 isomorphism classes (profile complete)",
                      "source_file": "f32_isomorphism_classes.json"}

    f8 = load("f8_isomorphism_classes.json")
    f8iso_sets = {frozenset(members_of(c))
                  for c in f8["f8_isomorphism_classes"]}
    f8tan = load("f8_base_change_geometry.json")["f8_tangent_profile"][
        "collision_groups"]
    # collision_groups lists only the non-singleton groups; add the 25
    # remaining singleton blocks to obtain the full partition.
    f8tan_partition = [list(c) for c in f8tan]
    f8covered = {r for c in f8tan_partition for r in c}
    f8tan_partition += [[r] for r in reps36 if r not in f8covered]
    f8tan_sets = {frozenset(c) for c in f8tan_partition}
    sources[3] = f8tan_partition
    source_meta[3] = {
        "kind": "F8 tangent-profile collision groups + 25 singletons",
        "source_file": "f8_base_change_geometry.json",
        "equals_f8_isomorphism_classes": f8iso_sets == f8tan_sets,
        "n_singletons_added": len(reps36) - len(f8covered),
        "f8_profile_complete_for_these_classes":
            f8.get("profile_complete_for_these_classes"),
    }

    for fn in sorted(os.listdir(OUT)):
        if not (fn.startswith("f") and fn.endswith("_base_change_geometry.json")):
            continue
        jj = load(fn)
        if not ("isomorphism_closure" in jj and "q_to" in jj
                and "n_f2_orbits" in jj):
            continue
        d = jj["q_to"].bit_length() - 1
        if d in sources:
            continue
        sources[d] = [members_of(c)
                      for c in jj["isomorphism_closure"]["components"]]
        source_meta[d] = {
            "kind": "base-change isomorphism_closure",
            "source_file": fn,
            "closure_of": jj["isomorphism_closure"].get("closure_of"),
        }

    def target_map(d):
        return {c: raw[c][d % order18[c]] for c in labels18}

    source_validation = {}
    for d, comps in sorted(sources.items()):
        flat = [r for c in comps for r in c]
        tm = target_map(d)
        # validity of the subfield claim in the closure_of text: only the
        # main clause before ';' is parsed (later clauses mention fields that
        # are explicitly declared NOT subfields / not stored).
        text = source_meta[d].get("closure_of")
        mentions_bad = []
        mentions_degrees = []
        if text is not None:
            main = text.split(";")[0]
            for tok in re.findall(r"F(\d+)", main):
                n = int(tok)
                e = n.bit_length() - 1
                if (1 << e) != n:
                    mentions_bad.append({"token": "F" + tok,
                                         "reason": "not a power of 2"})
                else:
                    mentions_degrees.append(e)
                    if d % e != 0:
                        mentions_bad.append({"token": "F" + tok,
                                             "degree": e})
        source_validation[d] = {
            "n_components": len(comps),
            "partition_of_all_36_reps": (len(flat) == 36
                                         and sorted(flat) == reps36),
            "all_components_inside_one_target_class_at_d":
                all(len({tm[rep_class[r]] for r in c}) == 1 for c in comps),
            "closure_of_main_clause_subfield_degrees":
                sorted(set(mentions_degrees)),
            "closure_of_subfield_violations": mentions_bad,
            "source": source_meta[d],
        }

    direct_source_checks = {}
    for fn in ("f4_isomorphism_classes.json",
               "f16_isomorphism_classes_final.json",
               "f32_isomorphism_classes.json",
               "f8_isomorphism_classes.json"):
        j = load(fn)
        ck = j.get("checks", {})
        direct_source_checks[fn] = {
            "all_checks_true": bool(ck) and all(v is True for v in ck.values()),
            "n_checks": len(ck),
            "checks": ck,
        }

    # Coherence of the stored closure partitions: a closure at degree d
    # should coarsen the stored closure of every available subfield e|d,
    # and of every degree named in the main closure_of clause.
    closure_coherence = {}
    for d, comps in sorted(sources.items()):
        named = []
        text = source_meta[d].get("closure_of")
        if text is not None:
            for tok in re.findall(r"F(\d+)", text.split(";")[0]):
                n = int(tok)
                e = n.bit_length() - 1
                if (1 << e) == n and e != d:
                    named.append(e)
        named = sorted(set(named))
        missing_named = [e for e in named if e not in sources]
        not_coarsen = []
        for e in named:
            if e in sources and not partition_refines(sources[e], comps):
                not_coarsen.append(e)
        for e in sorted(sources):
            if e < d and d % e == 0 and e not in not_coarsen:
                if not partition_refines(sources[e], comps):
                    not_coarsen.append(e)
        closure_coherence[str(d)] = {
            "named_subfield_degrees": named,
            "named_degrees_without_stored_closure": missing_named,
            "subfield_closures_stored": sorted(
                e for e in sources if e < d and d % e == 0),
            "does_not_coarsen_degrees": sorted(not_coarsen),
        }

    base_used_degrees = sorted(
        dd for dd in sources
        if any(dd < d and d % dd == 0 for d in MISSING))
    used_closure_coherence = {
        str(dd): closure_coherence[str(dd)] for dd in base_used_degrees}

    # ------------------------------------------------------------------
    # Per-field recomputation and comparison
    # ------------------------------------------------------------------
    fields_out = []
    field_checks = {}
    extra_sources = {}  # closures at the earlier missing degrees, computed here

    for d in MISSING:
        claimed = next(f for f in out_claim["fields"] if f["degree"] == d)
        q = 1 << d
        target = target_map(d)
        by_target = defaultdict(list)
        for r in reps36:
            by_target[target[rep_class[r]]].append(r)
        sizes = {k: len(v) for k, v in sorted(by_target.items(),
                                               key=lambda kv: int(kv[0][1:]))}
        class_to_reps = {k: sorted(v) for k, v in by_target.items()}

        # closure graph: connected components via BFS.  d=180 may use the
        # independently recomputed closure at 90; d=360 may use 72,90,120,180.
        all_sources = dict(sources)
        for prev, pcomps in extra_sources.items():
            if prev < d and d % prev == 0:
                all_sources[prev] = pcomps
        adj = defaultdict(set)
        used = sorted(dd for dd in all_sources if dd < d and d % dd == 0)
        for dd in used:
            for comp in all_sources[dd]:
                for r in comp[1:]:
                    adj[comp[0]].add(r)
                    adj[r].add(comp[0])
        seen = set()
        comps = []
        for r in reps36:
            if r in seen:
                continue
            stack = [r]
            seen.add(r)
            cc = []
            while stack:
                x = stack.pop()
                cc.append(x)
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y)
                        stack.append(y)
            comps.append(sorted(cc))
        comps.sort(key=lambda v: (-len(v), v))
        extra_sources[d] = comps

        # direct recomputation of every row
        rows = []
        t_from_powers = {}
        for r in reps36:
            cl = rep_class[r]
            p = class_rep[tuple(pc[cl]["t_prefix"])]
            pd = perm_pow(p, d)
            t_direct = oracle.trace(pd)
            tgt = target[cl]
            if t_direct != label_trace[tgt]:
                t_from_powers[r] = {"direct": t_direct,
                                    "target_class_trace": label_trace[tgt]}
            fixed = sum(1 for i, x in enumerate(pd) if x == i)
            ct = cycle_type(p)
            nlines_formula = sum(l * n for l, n in Counter(ct).items()
                                 if d % l == 0)
            n_points = q * q + 1 + q * t_direct
            rows.append({"rep": r, "class_f2": cl, "class_target": tgt,
                         "t": t_direct, "n_points": n_points,
                         "n_lines": fixed,
                         "_formula_n_lines": nlines_formula,
                         "_t_target_trace": label_trace[tgt]})

        formula_bad = [r["rep"] for r in rows
                       if r["n_lines"] != r["_formula_n_lines"]]
        trace_mismatch = {r["rep"]: r["_t_target_trace"] for r in rows
                          if r["t"] != r["_t_target_trace"]}
        # cross-check target class against the conventional gcd map
        target_gcd = {c: raw[c][math.gcd(d, 360) % order18[c]]
                      for c in labels18}
        target_agrees_gcd = target == target_gcd

        claimed_rows = {r["rep"]: r for r in claimed["rows"]}
        row_mismatches = []
        if set(claimed_rows) != set(reps36) or len(claimed_rows) != 36:
            row_mismatches.append({"rep_set": "mismatch"})
        for r in rows:
            cr = claimed_rows.get(r["rep"])
            if cr is None:
                continue
            for key in ("class_f2", "class_target", "t", "n_points", "n_lines"):
                if cr.get(key) != r[key]:
                    row_mismatches.append({"rep": r["rep"], "key": key,
                                           "claimed": cr.get(key),
                                           "computed": r[key]})

        t_values = sorted({r["t"] for r in rows})
        n27 = sum(1 for r in rows if r["n_lines"] == 27)
        orbits27 = sorted(r["rep"] for r in rows if r["n_lines"] == 27)
        target_c1_reps = sorted(r["rep"] for r in rows
                                if r["class_target"] == "C1")
        pt_hist = {str(k): v for k, v in
                   sorted(Counter(r["n_points"] for r in rows).items())}
        line_hist = {str(k): v for k, v in
                     sorted(Counter(r["n_lines"] for r in rows).items())}

        comp_sets = {frozenset(c) for c in comps}
        claim_comps = [sorted(c) for c in claimed["closure"]["components"]]
        claim_comp_sets = {frozenset(c) for c in claim_comps}

        # every used source component must sit inside a computed component
        comp_index = {r: i for i, c in enumerate(comps) for r in c}
        refines = all(len({comp_index[r] for r in comp}) == 1
                      for dd in used for comp in all_sources[dd])

        inside_target = all(len({target[rep_class[r]] for r in c}) == 1
                            for c in comps)
        claim_inside = all(
            len({target[rep_class[r]] for r in c}) == 1 for c in claim_comps)

        missing_subfields = sorted(
            dd for dd in divisors(d)
            if dd < d and dd not in all_sources)

        main_claim = CLAIMS[d]
        claims_checked = {
            "class_sizes": sizes == main_claim["classes"],
            "t_values": set(t_values) == main_claim["t"],
            "n27": n27 == main_claim["n27"],
            "closure_n": len(comps) == main_claim["closure"],
            "bounds": (len(by_target), len(comps)) == main_claim["bounds"],
        }
        field_checks[str(d)] = {
            "all_claimed_quantities_match": all(claims_checked.values()),
            "claims_checked": claims_checked,
            "class_map_all_18": target,
            "target_agrees_with_gcd_map": target_agrees_gcd,
            "class_to_reps": class_to_reps,
            "class_sizes_match": claimed["classes"]["sizes"] == sizes,
            "n_classes_match": claimed["classes"]["n"] == len(by_target),
            "class_to_reps_match": all(
                claimed["classes"]["class_to_reps"].get(k) == v
                for k, v in class_to_reps.items()),
            "t_values_match": claimed["t_values"] == t_values,
            "n27_match": claimed["n_27_line_orbits"] == n27,
            "orbits27_match":
                claimed["orbits_with_27_lines"] == orbits27,
            "n27_equals_target_C1":
                orbits27 == target_c1_reps,
            "point_histogram_match":
                claimed["point_count_histogram"] == pt_hist,
            "line_histogram_match":
                claimed["line_count_histogram"] == line_hist,
            "min_points_match": claimed["min_points"] == min(
                r["n_points"] for r in rows),
            "max_points_match": claimed["max_points"] == max(
                r["n_points"] for r in rows),
            "rows_match": not row_mismatches,
            "row_mismatches": row_mismatches,
            "row_count": len(rows),
            "n27_computed": n27,
            "t_direct_from_element_power": sorted(
                {r["t"] for r in rows}),
            "t_target_trace_mismatches": trace_mismatch,
            "fixed_points_equal_cycle_formula": not formula_bad,
            "formula_mismatch_reps": formula_bad,
            "q_match": claimed["q"] == q,
            "gcd_360_match": claimed["gcd_360"] == math.gcd(d, 360),
            "closure": {
                "n_components": len(comps),
                "components": comps,
                "claimed_n_components": claimed["closure"]["n_components"],
                "components_match_claim": claim_comp_sets == comp_sets,
                "claimed_components_inside_one_target_class": claim_inside,
                "computed_components_inside_one_target_class": inside_target,
                "subfield_degrees_used": used,
                "claimed_subfield_degrees_used":
                    claimed["closure"]["subfield_degrees_used"],
                "subfield_degrees_used_match":
                    claimed["closure"]["subfield_degrees_used"] == used,
                "extra_closure_degrees_used":
                    [dd for dd in used if dd in extra_sources
                     and dd != d],
                "all_used_degrees_divide_d": all(d % dd == 0 for dd in used),
                "source_partitions_refine_union": refines,
                "proper_subfields_without_closure_data": missing_subfields,
            },
            "bounds_computed": {"lower": len(by_target),
                                "upper": len(comps),
                                "lower_le_upper": len(by_target) <= len(comps),
                                "claimed": claimed["bounds"]},
        }

        fields_out.append({
            "degree": d,
            "gcd_360": math.gcd(d, 360),
            "q": q,
            "class_sizes": sizes,
            "class_map_all_18": target,
            "t_values": t_values,
            "n_27_line_orbits": n27,
            "orbits_with_27_lines": orbits27,
            "n_classes": len(by_target),
            "closure_components": comps,
            "n_closure_components": len(comps),
            "subfield_degrees_used": used,
            "proper_subfields_without_closure_data": missing_subfields,
            "bounds": {"lower": len(by_target), "upper": len(comps)},
        })

    # ------------------------------------------------------------------
    # 24-type completeness, independently from gcd(d,360)
    # ------------------------------------------------------------------
    divs360 = divisors(360)
    gcd64 = {math.gcd(d, 360) for d in range(1, 65)}
    missing = sorted(set(divs360) - gcd64)
    tp_keys = {int(k) for k in tp["gcd_classes"]}
    tp_lists_match = all(
        sorted(tp["gcd_classes"][str(g)]) ==
        [d for d in range(1, 65) if math.gcd(d, 360) == g]
        for g in gcd64) and tp_keys == gcd64

    # raw class-map periodicity / gcd dependence on all of d=1..360
    def sig(d):
        return tuple(raw[c][d % order18[c]] for c in labels18)

    sig_by_gcd = {}
    sig_gcd_bad = []
    for d in range(1, 361):
        g = math.gcd(d, 360)
        s = sig(d)
        if g in sig_by_gcd and sig_by_gcd[g] != s:
            sig_gcd_bad.append(d)
        sig_by_gcd[g] = s
    distinct_div_sigs = len({sig(g) for g in divs360})
    all_gcds_attained = set(sig_by_gcd) == set(divs360)
    raw_gcd_maps_match = all(
        sig(d) == sig(math.gcd(d, 360)) for d in range(1, 361))
    # the five claimed fields' independently computed target maps must equal
    # the raw class map at gcd(d,360)
    missing_maps_match = all(
        f["class_map_all_18"] ==
        {c: raw[c][math.gcd(f["degree"], 360) % order18[c]]
         for c in labels18}
        for f in fields_out
    )

    completeness = {
        "divisors_of_360": divs360,
        "n_divisors_of_360": len(divs360),
        "gcd_types_d1_64": sorted(gcd64),
        "n_gcd_types_d1_64": len(gcd64),
        "missing_gcd_types": missing,
        "five_missing_match_claim": missing == MISSING,
        "all_five_divide_360": all(360 % d == 0 for d in MISSING),
        "union_covers_all_24_divisors":
            (gcd64 | set(missing)) == set(divs360),
        "n_types_total": len(gcd64 | set(missing)),
        "tower_gcd_classes_keys_match_gcd64": tp_keys == gcd64,
        "tower_gcd_class_lists_match": tp_lists_match,
        "raw_distinct_signatures_on_24_divisors": distinct_div_sigs,
        "raw_all_24_divisors_attained": all_gcds_attained,
        "raw_sig_d_equals_sig_gcd_d_360_all_1_360": raw_gcd_maps_match,
        "raw_sig_conflicts_with_gcd": sig_gcd_bad,
        "five_missing_maps_equal_gcd_maps": missing_maps_match,
    }

    # ------------------------------------------------------------------
    # Overall verdict / discrepancies
    # ------------------------------------------------------------------
    discrepancies = []

    def note(cond, msg):
        if not cond:
            discrepancies.append(msg)

    note(group_order == 51840, "W(E6) group order != 51840")
    note(enum_keys_match and enum_counts_match,
         "trace-key classes do not match field_spectrum classes")
    note(not order_bad, "class orders mismatch")
    note(not trace_bad, "class traces mismatch")
    note(not cycle_bad, "class cycle types mismatch")
    note(not pm_mismatch, "class_power_map k=1..6 mismatch")
    note(all(rules.values()), "k=7..11 rules mismatch actual powers")
    note(not composed_mismatch, "composed k=7..11 maps mismatch actual powers")
    note(f8["checks"].get("all_36_orbits_covered", False),
         "f8 isomorphism classes do not cover 36")
    note(f8iso_sets == f8tan_sets,
         "F8 tangent collision groups != F8 isomorphism classes")
    for sd, sv in source_validation.items():
        note(sv["partition_of_all_36_reps"],
             "closure source d=%d is not a partition of 36 reps" % sd)
        note(sv["all_components_inside_one_target_class_at_d"],
             "closure source d=%d component crosses target classes" % sd)
        note(not sv["closure_of_subfield_violations"],
             "closure source d=%d mentions non-subfield F_q" % sd)
    note(all(v["all_checks_true"] for v in direct_source_checks.values()),
         "a direct isomorphism-class source has a false check")
    note(all(not v["does_not_coarsen_degrees"]
             for v in used_closure_coherence.values()),
         "a used base closure does not coarsen a stored subfield closure")
    for d, fc in field_checks.items():
        note(fc["all_claimed_quantities_match"],
             "d=%s claimed class/t/n27/closure/bounds mismatch" % d)
        for k in ("class_sizes_match", "n_classes_match", "class_to_reps_match",
                  "t_values_match", "n27_match", "orbits27_match",
                  "n27_equals_target_C1", "point_histogram_match",
                  "line_histogram_match", "min_points_match",
                  "max_points_match", "rows_match", "q_match",
                  "gcd_360_match", "target_agrees_with_gcd_map"):
            note(fc[k], "d=%s failed %s" % (d, k))
        note(fc["fixed_points_equal_cycle_formula"],
             "d=%s fixed point count != cycle formula" % d)
        note(not fc["t_target_trace_mismatches"],
             "d=%s direct trace != target class trace" % d)
        cl = fc["closure"]
        note(cl["components_match_claim"], "d=%s closure components mismatch" % d)
        note(cl["subfield_degrees_used_match"],
             "d=%s subfield degrees used mismatch" % d)
        note(cl["all_used_degrees_divide_d"],
             "d=%s uses a non-subfield closure" % d)
        note(cl["computed_components_inside_one_target_class"],
             "d=%s closure component crosses target classes" % d)
        note(cl["claimed_components_inside_one_target_class"],
             "d=%s claimed closure component crosses target classes" % d)
        note(cl["source_partitions_refine_union"],
             "d=%s union did not coarsen source partitions" % d)
        note(fc["bounds_computed"]["lower_le_upper"],
             "d=%s lower > upper" % d)
    for k, v in completeness.items():
        if isinstance(v, bool):
            note(v, "completeness failed: %s" % k)

    all_ok = not discrepancies
    result = {
        "verdict": "agree" if all_ok else "disagree",
        "all_claims_verified": all_ok,
        "discrepancies": discrepancies,
        "claim_checked": "K3004 gcd_missing_types_census.py: d=72,90,120,180,360 "
                         "class maps, counts, t, point/line histograms, "
                         "27-line orbits, closure unions/bounds, 24-type "
                         "completeness.",
        "convention": "F_{2^d}-Frobenius class map c -> class(g^d), actual "
                      "W(E6) powers; t from trace(g^d); fixed lines from "
                      "fixed points of the 27-line permutation g^d.",
        "inputs_sha256": input_sha,
        "independent_w_e6_enumeration": {
            "group_order": group_order,
            "expected_group_order": 51840,
            "n_trace_keys": len(key_counts),
            "trace_key": "(tr(g),tr(g^2),tr(g^3),tr(g^4))",
            "trace_keys_match_field_spectrum": enum_keys_match,
            "class_sizes_match_field_spectrum": enum_counts_match,
            "sum_class_sizes": enum_sum,
            "class_order_mismatches": order_bad,
            "class_trace_mismatches": trace_bad,
            "class_cycle_type_mismatches": cycle_bad,
            "reported_k1_6_mismatches": pm_mismatch,
            "actual_power_rules_k0_k7_k8_k9_k10_k11": rules,
            "composed_vs_actual_power_mismatches": composed_mismatch,
            "raw_power_table_18": {c: raw[c] for c in labels18},
            "all_power_rule_checks_pass": (
                not pm_mismatch and not composed_mismatch
                and all(rules.values())),
        },
        "direct_isomorphism_source_checks": direct_source_checks,
        "closure_source_validation": {
            str(k): v for k, v in sorted(source_validation.items())
        },
        "closure_coherence": {
            "used_base_degrees": base_used_degrees,
            "used_base_degrees_detail": used_closure_coherence,
            "all_used_base_closures_coarsen_stored_subfield_closures": all(
                not v["does_not_coarsen_degrees"]
                for v in used_closure_coherence.values()),
            "out_of_scope_incoherent_closure_degrees": sorted(
                int(k) for k, v in closure_coherence.items()
                if v["does_not_coarsen_degrees"]
                and int(k) not in base_used_degrees),
            "all_stored_closures_coherence": closure_coherence,
        },
        "fields": fields_out,
        "field_checks": field_checks,
        "completeness": completeness,
        "checks": {
            "w_e6_enumeration_and_power_rules":
                (group_order == 51840 and enum_keys_match
                 and enum_counts_match and not order_bad
                 and not trace_bad and not cycle_bad
                 and not pm_mismatch and not composed_mismatch
                 and all(rules.values())),
            "all_five_fields_recomputed_and_match": all(
                fc["all_claimed_quantities_match"] for fc in
                field_checks.values()),
            "closure_unions_and_bounds_valid": all(
                fc["closure"]["components_match_claim"]
                and fc["closure"]["computed_components_inside_one_target_class"]
                and fc["closure"]["all_used_degrees_divide_d"]
                for fc in field_checks.values()),
            "all_closure_sources_are_valid_subfield_partitions": all(
                sv["partition_of_all_36_reps"]
                and sv["all_components_inside_one_target_class_at_d"]
                and not sv["closure_of_subfield_violations"]
                for sv in source_validation.values()),
            "direct_isomorphism_source_checks_all_true": all(
                v["all_checks_true"] for v in direct_source_checks.values()),
            "used_base_closure_sources_coarsen_stored_subfields": all(
                not v["does_not_coarsen_degrees"]
                for v in used_closure_coherence.values()),
            "completeness_24_divisors": (
                missing == MISSING
                and (gcd64 | set(missing)) == set(divs360)
                and len(gcd64 | set(missing)) == 24
                and tp_keys == gcd64 and tp_lists_match
                and distinct_div_sigs == 24 and all_gcds_attained
                and raw_gcd_maps_match and missing_maps_match),
        },
        "caveats_and_notes": [
            "All closure sources used for d=72,90,120,180,360 are relations "
            "over proper subfields d'|d; BFS union is sound because "
            "F_{2^{d'}}-isomorphisms persist over F_{2^d} (d'|d) and "
            "isomorphism is transitive. No component crosses a target "
            "Frobenius class at any source degree or at the five degrees. "
            "Bound direction: the F_{2^d}-Frobenius class is an invariant of "
            "F_{2^d}-isomorphism, so distinct target W(E6) classes cannot "
            "merge and lower=#target classes; each closure component is a "
            "known F_{2^d}-isomorphic group, so every F_{2^d}-isomorphism "
            "class is a union of components and upper=#components.",
            "The upper bounds are valid but not certified sharp: F256 "
            "(degree 8) and F512 (degree 9) base-change JSONs carry no "
            "isomorphism_closure, and closure at d itself is not available. "
            "Thus the proper-subfield closures used are: d=72 misses 8,9; "
            "d=90 misses 9; d=120 misses 8; d=180 misses 9; d=360 misses "
            "8,9 (d=1 is trivially the identity relation and is omitted). "
            "The d=360 upper bound 18 in particular is far from tight if, "
            "as target class C1:36 suggests, more merging occurs over "
            "F_{2^360}); it is only a valid upper bound.  d=180 additionally "
            "uses the independently recomputed closure at 90, and d=360 "
            "uses those at 72,90,120,180 (all divide the target degree); "
            "each was verified to sit inside its own target class before "
            "use.  The reported upper bounds are valid closure counts, not "
            "claims of the exact number of isomorphism classes.",
            "Closure sources d=3 (F8) and d=5 (F32) rely on the prior "
            "profile-completeness claims; here it was checked that F8 "
            "tangent collision groups exactly equal f8_isomorphism_classes "
            "(30 classes, profile_complete_for_these_classes=True), and F32 "
            "isomorphism classes (35) come from the two-point/profile-"
            "complete file. d=2 and d=4 use the F4/F16 isomorphism-class "
            "files. Every base-change closure_of main clause was parsed: "
            "all F_q degrees it invokes divide that source's degree.",
            "The census assertion each_component_inside_one_target_class "
            "is hard-coded True; it was independently recomputed here from "
            "the raw W(E6) target maps and holds for all source and target "
            "partitions.",
            "Out-of-scope observation: the stored closure files at degree "
            "44 and 52 do not coarsen the stored F16 (degree 4) closure "
            "even though 4 divides both; they remain finer (25 blocks) than "
            "the F16 closure (22 blocks).  Neither 44 nor 52 divides any of "
            "72,90,120,180,360, so this does not affect K3004; it only "
            "shows that some prior upper bounds are loose.  Also the d=18 "
            "closure_of main clause invokes the F512 (degree 9) closure, "
            "which is not stored; the census correctly omits degree 9 from "
            "its used list.  For the five K3004 fields, every stored base "
            "closure used coarsens all stored proper-subfield closures.",
        ],
    }

    with open(os.path.join(OUT, "verify_gcd_missing_types.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", result["verdict"])
    print("W(E6) order", group_order, "classes", len(key_counts),
          "power rules ok", result["checks"]["w_e6_enumeration_and_power_rules"])
    for d in MISSING:
        fc = field_checks[str(d)]
        print("d=%d sizes=%s t=%s n27=%d closure=%d bounds=%s all_ok=%s" % (
            d, CLAIMS[d]["classes"], fc["t_direct_from_element_power"],
            fc["n27_computed"],
            fc["closure"]["n_components"],
            (fc["bounds_computed"]["lower"], fc["bounds_computed"]["upper"]),
            fc["all_claimed_quantities_match"]))
    print("discrepancies:", discrepancies)
    print("caveat: upper bounds use available subfield closures only "
          "(degree 8 and 9 closures absent); not certified sharp.")
    return result


if __name__ == "__main__":
    main()
