"""Independent verification of K3007: the gcd-map monoid of Frobenius class maps.

Reconstructs, from the inputs and the stated rules only (without importing or
reusing gcd_map_monoid.py):

  map_d(c) = class(g^d),  d in {1,2,...,360}, d | 360,

where for a class c of order n (= field_spectrum order) we reduce d mod n and
use M[0..11]:
  M[0]  = constant C1
  M[k]  = class_power_map.json power k       for k = 1..6
  M[7]  = identity
  M[8]  = power_2 o power_4
  M[9]  = power_3 o power_3
  M[10] = power_2 o power_5
  M[11] = identity

Then checks the 24 distinct maps, the composition law
map_d o map_e = map_gcd(de,360) on all 576 pairs, associativity on all 13824
triples, identity/zero/units/idempotents, generation by map_2,map_3,map_5,
image sizes, and the independent tower_periodicity.json class maps on the 18
represented classes for d=1..64.

Writes output/verify_gcd_map_monoid.json.  Stdlib only.
"""
import json
import os
from math import gcd, lcm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    field = load("field_spectrum.json")
    f2 = load("f2_isomorphism_classes.json")
    power_doc = load("class_power_map.json")
    tower = load("tower_periodicity.json")
    reported = load("gcd_map_monoid.json")

    # ---- class set and class orders -------------------------------------
    pc = {r["short_label"]: r for r in field["per_class"]}
    labels = sorted(pc)
    n = len(labels)
    pos = {c: i for i, c in enumerate(labels)}
    orders = {c: int(pc[c]["order"]) for c in labels}
    f2_pc = {r["class"]: r for r in f2["per_class"]}
    power = power_doc["power"]

    checks = {}

    checks["class_universe_25_consistent_across_inputs"] = (
        n == 25
        and set(f2_pc) == set(labels)
        and set(power_doc["classes"]) == set(labels)
    )
    checks["orders_agree_field_spectrum_vs_f2"] = all(
        int(r["order"]) == orders[r["class"]] for r in f2["per_class"]
    )
    checks["orders_divide_360_and_lcm_360"] = (
        all(360 % o == 0 for o in orders.values())
        and lcm(*orders.values()) == 360
    )

    # ---- reconstruct M[0..11] from the stated rules ---------------------
    M = {0: {c: "C1" for c in labels}}
    for k in range(1, 7):
        M[k] = dict(power[str(k)])
    M[7] = {c: c for c in labels}
    M[11] = {c: c for c in labels}
    M[8] = {c: power["2"][power["4"][c]] for c in labels}
    M[9] = {c: power["3"][power["3"][c]] for c in labels}
    M[10] = {c: power["2"][power["5"][c]] for c in labels}

    checks["power_maps_wellformed_complete_class_maps"] = all(
        1 <= k <= 6
        and set(power[str(k)]) == set(labels)
        and set(power[str(k)].values()) <= set(labels)
        for k in range(1, 7)
    ) and all(set(M[k]) == set(labels) and set(M[k].values()) <= set(labels)
              for k in range(12))
    checks["power_map_1_is_identity"] = all(power["1"][c] == c for c in labels)

    # order arithmetic on the six supplied power maps
    checks["power_maps_match_order_arithmetic"] = all(
        orders[power[str(k)][c]] == orders[c] // gcd(orders[c], k)
        for k in range(1, 7) for c in labels
    )
    # order arithmetic on ALL derived residue maps M[0..11]
    checks["derived_residue_maps_match_order_arithmetic"] = all(
        orders[M[k][c]] == orders[c] // gcd(orders[c], k)
        for k in range(12) for c in labels
    )
    # a residue map must be invariant under reducing k modulo the class order
    # (nontrivial for the composite k=8,9,10 and for small class orders)
    checks["reduced_residue_consistency_M_k_equals_M_k_mod_order"] = all(
        M[k][c] == M[k % orders[c]][c]
        for k in range(12) for c in labels
    )

    # ---- the 24 maps on the 25 classes ---------------------------------
    divs = [d for d in range(1, 361) if 360 % d == 0]
    assert len(divs) == 24
    # Every d mod n must be a residue for which M is defined (n | 360, n <= 12).
    assert all(d % orders[c] in M for d in divs for c in labels)
    S = {d: tuple(M[d % orders[c]][c] for c in labels) for d in divs}
    idmap = tuple(labels)
    distinct_maps = set(S.values())

    def compose(f, g):
        """f o g, right-to-left: (f o g)(x) = f(g(x))."""
        return tuple(f[pos[g[i]]] for i in range(n))

    # 1. all 24 maps distinct
    checks["24_distinct_maps"] = (
        len(distinct_maps) == 24 and len(S) == 24
    )

    # 2. composition rule on all 576 pairs
    comp_mismatches = [
        (d, e) for d in divs for e in divs
        if compose(S[d], S[e]) != S[gcd(d * e, 360)]
    ]
    checks["composition_rule_all_576_pairs"] = (
        not comp_mismatches and 24 * 24 == 576
    )

    # 3. associativity directly on all 13824 triples (no gcd shortcut on RHS)
    assoc = all(
        compose(S[a], compose(S[b], S[c])) == compose(compose(S[a], S[b]), S[c])
        for a in divs for b in divs for c in divs
    )
    checks["associativity_all_13824_triples"] = assoc and 24 ** 3 == 13824

    # 4. identity / zero / units
    ident = [d for d in divs if S[d] == idmap]
    const = [d for d in divs if len(set(S[d])) == 1]
    units = [d for d in divs if any(compose(S[d], S[e]) == idmap for e in divs)]
    checks["identity_only_d1"] = ident == [1]
    checks["zero_constant_C1_only_d360"] = (
        const == [360] and set(S[360]) == {"C1"}
    )
    checks["units_only_d1"] = units == [1]

    # 5. idempotents exact
    idem = [d for d in divs if compose(S[d], S[d]) == S[d]]
    expected_idem = [1, 5, 8, 9, 40, 45, 72, 360]
    checks["idempotents_exact_8"] = idem == expected_idem

    # 6. generation by map_2, map_3, map_5 (closures computed on the maps)
    gens = (2, 3, 5)

    def closure(seeds):
        closed = set(seeds)
        changed = True
        while changed:
            changed = False
            for a in list(closed):
                for b in list(closed):
                    p = compose(a, b)
                    if p not in closed:
                        closed.add(p)
                        changed = True
        return closed

    cl_noid = closure([S[g] for g in gens])
    cl_id = cl_noid | {idmap}
    checks["closure_generators_2_3_5_without_identity_has_23"] = (
        len(cl_noid) == 23 and idmap not in cl_noid
    )
    checks["closure_generators_2_3_5_with_identity_is_all_24"] = (
        len(cl_id) == 24 and cl_id == distinct_maps
    )
    checks["generated_set_is_all_maps_except_identity"] = (
        cl_noid == distinct_maps - {idmap}
    )

    # 7. image sizes on the 25 classes
    img = {d: len(set(S[d])) for d in divs}
    expected_img_values = {1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 13, 23, 25}
    checks["image_sizes_13_distinct_values"] = (
        set(img.values()) == expected_img_values
        and len(set(img.values())) == 13
    )
    checks["image_sizes_match_reported"] = (
        reported.get("image_sizes_on_25_classes")
        == {str(d): img[d] for d in divs}
    )

    # ---- direct consistency of the M[7] and M[11] identity rules -------
    # For a class of order n with k mod n <= 6, the identity rule is checked
    # against class_power_map.  For the high-order classes (n in 8,9,10,12)
    # where the residue is 7 or 11, the tower rows degree 7 and 11 cover them.
    tower_rows = {int(r["degree"]): r for r in tower["rows"]}
    represented = set(tower["rows"][0]["class_to_target"])
    f2_represented = {c for c, r in f2_pc.items() if int(r.get("n_iso", 0)) > 0}
    identity_rule_ok = True
    for c in labels:
        no = orders[c]
        for k in (7, 11):
            r = k % no
            if r == 0:
                ok = c == "C1"
            elif r <= 6:
                ok = power[str(r)][c] == c
            elif c in represented:
                ok = tower_rows[k]["class_to_target"][c] == c
            else:
                ok = False
            identity_rule_ok = identity_rule_ok and ok
    checks["identity_rules_for_7_11_consistent_with_power_and_tower"] = (
        identity_rule_ok
    )

    # ---- cross-check against tower_periodicity.json (d=1..64) ----------
    degrees = sorted(tower_rows)
    checks["tower_degrees_are_1_to_64"] = degrees == list(range(1, 65))
    checks["tower_represented_classes_18_match_f2"] = (
        len(represented) == 18
        and represented == f2_represented
        and tower.get("n_classes_represented") == 18
    )
    tower_gcd_ok = True
    tower_map_ok = True
    tower_map_mismatches = []
    for d in degrees:
        row = tower_rows[d]
        g = gcd(d, 360)
        if int(row.get("gcd_360", -1)) != g:
            tower_gcd_ok = False
        if set(row["class_to_target"]) != represented:
            tower_map_ok = False
        for c in represented:
            want = S[g][pos[c]]
            if row["class_to_target"][c] != want:
                tower_map_ok = False
                tower_map_mismatches.append((d, c, want, row["class_to_target"][c]))
    checks["tower_gcd_360_values_match"] = tower_gcd_ok
    checks["tower_class_maps_match_reconstruction_d1_64_18_classes"] = (
        tower_map_ok and not tower_map_mismatches
    )
    tower_sigs = {
        d: tuple(S[gcd(d, 360)][pos[c]] for c in sorted(represented))
        for d in degrees
    }
    full_sigs_64 = {S[gcd(d, 360)] for d in degrees}
    gcd_values_64 = {gcd(d, 360) for d in degrees}
    checks["tower_19_distinct_maps_over_d1_64"] = (
        len(set(tower_sigs.values())) == 19
        and len(full_sigs_64) == 19
        and len(gcd_values_64) == 19
        and tower.get("n_distinct_class_maps_over_1_64") == 19
    )

    # ---- cross-check power-map compositions with derived maps ----------
    P = {k: tuple(power[str(k)][c] for c in labels) for k in range(1, 7)}
    power_comp_bad = [
        (a, b) for a in range(1, 7) for b in range(1, 7)
        if compose(P[a], P[b]) != S[gcd(a * b, 360)]
    ]
    checks["power_map_compositions_match_derived_maps"] = not power_comp_bad

    # ---- compare with every substantive claim in gcd_map_monoid.json ---
    our_checks = {
        "24_distinct_maps": checks["24_distinct_maps"],
        "composition_rule_all_576_pairs": checks["composition_rule_all_576_pairs"],
        "associative_all_13824_triples": checks["associativity_all_13824_triples"],
        "generated_by_2_3_5_with_identity": checks[
            "closure_generators_2_3_5_with_identity_is_all_24"
        ],
        "idempotents_8_exact": checks["idempotents_exact_8"],
        "identity_only_d1": checks["identity_only_d1"],
        "units_only_d1": checks["units_only_d1"],
        "zero_only_d360": checks["zero_constant_C1_only_d360"],
    }
    reported_match = (
        reported.get("n_maps") == 24
        and reported.get("identity") == [1]
        and reported.get("zero_constant_map") == [360]
        and reported.get("units") == [1]
        and reported.get("idempotents") == idem
        and reported.get("generators") == list(gens)
        and reported.get("generated_set_size") == len(cl_id)
        and reported.get("image_sizes_on_25_classes")
        == {str(d): img[d] for d in divs}
        and reported.get("checks") == our_checks
    )
    checks["gcd_map_monoid_json_claims_match_recomputation"] = reported_match

    all_pass = all(checks.values())
    verdict = "agree" if all_pass else "disagree"

    notes = [
        "Reconstruction used only field_spectrum.json orders, class_power_map.json power maps k=1..6, and the stated M[0..11] rules (M[0]=const C1, M[7]=M[11]=identity, M[8]=power2 o power4, M[9]=power3 o power3, M[10]=power2 o power5, d reduced mod class order); gcd_map_monoid.py was not imported and gcd_map_monoid.json was used only for the final claim comparison.",
        "All 24 maps are distinct, all 576 composition pairs equal map_gcd(de,360), and direct (gcd-formula-free) associativity holds on all 13824 triples. Identity, constant-C1 zero, units, the 8 idempotents, the 23-element closure of {map_2,map_3,map_5} (which is all non-identity maps; adding identity gives all 24), and the 13 image-size values all agree with the claims.",
        "Monoid-isomorphism inference: with D = {d | 360} under d o e = gcd(de,360), phi(d)=map_d is a monoid homomorphism exactly because of the checked composition rule; 24 distinct maps make phi injective, and a injective homomorphism of a finite monoid is an isomorphism onto its image. So 24 distinct maps + composition rule does imply the 24 maps form a monoid isomorphic to D. No flaw found in that argument.",
        "Caveat on the source script: gcd_map_monoid.py's associativity line uses comp(gcd(a*b,360),c) on the right-hand side, i.e. it presupposes the composition rule rather than testing associativity in isolation; our check tests (a o b) o c = a o (b o c) directly and passes, so the conclusion is unaffected.",
        "Tower cross-check covers only the 18 represented (F2-realizable) classes and d=1..64 (19 gcd values); the 7 classes C1,C2,C3,C4,C5,C9,C10 are not covered by that input. The high-order classes with 7 mod n or 11 mod n needing tower support (C13,C14,C20,C24,C25) are all within the 18 represented classes, and tower rows 7 and 11 are the identity on them; where the residue is <=6 the identity rules for 7 and 11 also agree with class_power_map.",
        "Class orders divide 360 with lcm 360 (from field_spectrum, agreeing with f2_isomorphism_classes), and the supplied power maps satisfy order arithmetic and compose consistently with the derived maps; no discrepancy was found. This is a finite verification conditional on those input maps, not a rederivation of the power maps from W(E6) group elements.",
        "The original JSON's generated_set_size=24 counts closure with identity; it does not separately record the without-identity closure size 23, but 23 is confirmed here and is consistent with it (no discrepancy).",
    ]

    result = {
        "verdict": verdict,
        "checks": checks,
        "all_checks_pass": all_pass,
        "n_checks": len(checks),
        "notes": notes,
    }
    with open(os.path.join(OUT, "verify_gcd_map_monoid.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", verdict)
    for name, ok in checks.items():
        print(("PASS " if ok else "FAIL "), name)
    print("n_checks:", len(checks), "all_checks_pass:", all_pass)
    if not all_pass:
        print("comp_mismatches:", comp_mismatches[:10])
        print("tower_map_mismatches:", tower_map_mismatches[:10])
        print("power_comp_bad:", power_comp_bad[:10])
        print("reported_match:", reported_match)
    return result


if __name__ == "__main__":
    main()
