"""Integrated audit of the 64-field tower / gcd-type structure package (K3008).

Recomputes the headline invariants from the canonical maps and cross-checks all
of K3003-K3007 against each other and against the per-field tower data:

  - 64 tower rows (d=1..64), 5 extra missing-type fields (d=72,90,120,180,360);
  - 24 gcd(d,360) types, 19 in d=1..64, 11 same-partition groups + 8 singletons;
  - block counts, n27 (C1 block size), |Aut_F(66880)| = 25920 (even d) / 720 (odd d);
  - refinement poset: 24 types, 46 covers, levels 1,3,5,6,5,3,1;
  - composition monoid: map_d o map_e = map_{gcd(de,360)}, 8 idempotents;
  - every checks block in the seven core JSONs and every verify-* JSON agrees.

Writes output/tower_audit.json.
"""
import json
import os
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {r["short_label"]: r for r in fs["per_class"]}
    power = load("class_power_map.json")["power"]
    iso = load("f2_isomorphism_classes.json")
    tower = load("tower_summary.json")
    per = load("tower_periodicity.json")
    mis = load("gcd_missing_types.json")
    ref = load("tower_refinement_poset.json")
    inv = load("gcd_invariants_table.json")
    mon = load("gcd_map_monoid.json")
    autp = load("aut_propagation.json")

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)
    labels18 = sorted(set(cls_f2.values()))
    pos = {c: i for i, c in enumerate(labels)}
    M = {0: {c: "C1" for c in labels}}
    for k in range(1, 7):
        M[k] = power[str(k)]
    M[7] = {c: c for c in labels}
    M[8] = {c: power["2"][power["4"][c]] for c in labels}
    M[9] = {c: power["3"][power["3"][c]] for c in labels}
    M[10] = {c: power["2"][power["5"][c]] for c in labels}
    M[11] = {c: c for c in labels}

    def sig(d):
        return tuple(M[d % pc[c]["order"]][c] for c in labels)

    divs = [d for d in range(1, 361) if 360 % d == 0]
    info = {}
    for g in divs:
        s = sig(g)
        targets = [s[pos[cls_f2[r]]] for r in reps]
        blocks = len(set(targets))
        n27 = sum(1 for t in targets if t == "C1")
        info[g] = {"blocks": blocks, "n27": n27,
                   "n_classes_after_map": len(set(s))}
    by_g = {r["gcd_type"]: r for r in inv["rows"]}
    bc = {int(k): v for k, v in ref["block_count_by_d"].items()}

    cross_block = all(info[g]["blocks"] == bc[g] == by_g[g]["n_blocks"]
                      for g in divs)
    cross_n27 = all(info[g]["n27"] == by_g[g]["n27_C1_block_size"]
                    for g in divs)
    cross_aut = all(by_g[g]["aut_66880"] == (25920 if g % 2 == 0 else 720)
                    for g in divs)

    # tower rows: blocks from target classes
    tower_block_ok = True
    for row in tower["rows"]:
        d = row["degree"]
        g = gcd(d, 360)
        s = sig(g)
        targets = [s[pos[cls_f2[r]]] for r in reps]
        if len(set(targets)) != row["n_frobenius_classes"]:
            tower_block_ok = False
        if sum(1 for t in targets if t == "C1") != row["n_27_line_orbits"]:
            tower_block_ok = False

    # all checks blocks / verification flags
    core = {
        "tower_periodicity": load("tower_periodicity.json"),
        "gcd_missing_types": mis,
        "tower_refinement_poset": ref,
        "gcd_invariants_table": inv,
        "gcd_map_monoid": mon,
        "aut_propagation": autp,
    }
    core_checks_ok = all(all(j["checks"].values()) for j in core.values())
    core_checks_counts = {k: len(v["checks"]) for k, v in core.items()}

    v_aut = load("verify_aut_propagation.json")
    v_per = load("verify_tower_periodicity.json")
    v_mis = load("verify_gcd_missing_types.json")
    v_ref = load("verify_tower_refinement_poset.json")
    v_inv = load("verify_gcd_invariants_table.json")
    v_mon = load("verify_gcd_map_monoid.json")
    verify_flags = {
        "verify_aut_propagation": bool(v_aut["summary"]["all_checks_passed"]
                                       and v_aut["summary"]["n_failed"] == 0),
        "verify_tower_periodicity": bool(v_per["verdict"]["agrees_with_tower_periodicity"]
                                         and v_per["verdict"]["all_claims_1_to_7_verified"]),
        "verify_gcd_missing_types": bool(v_mis["all_claims_verified"]),
        "verify_tower_refinement_poset": bool(v_ref["all_checks_pass"]),
        "verify_gcd_invariants_table": bool(v_inv["all_checks_pass"]),
        "verify_gcd_map_monoid": bool(v_mon["all_checks_pass"]),
    }
    verify_ok = all(verify_flags.values())
    verify_check_counts = {
        "verify_aut_propagation": v_aut["summary"]["n_checks"],
        "verify_tower_periodicity": None,
        "verify_gcd_missing_types": None,
        "verify_tower_refinement_poset": len(v_ref["checks"]),
        "verify_gcd_invariants_table": v_inv["n_checks"],
        "verify_gcd_map_monoid": v_mon["n_checks"],
    }

    checks = {
        "core_json_checks_all_true": core_checks_ok,
        "all_six_verify_json_agree": verify_ok,
        "64_tower_rows": len(tower["rows"]) == 64,
        "5_missing_type_fields": len(mis["fields"]) == 5,
        "24_gcd_types": len(divs) == 24,
        "19_types_in_d1_64": len(per["gcd_classes"]) == 19,
        "11_groups_8_singletons": len(tower["same_partition_groups"]) == 11
                                  and per["n_singleton_partition_types"] == 8,
        "46_covers_levels": ref["n_covers"] == 46
                            and ref["level_sizes"] == [1, 3, 5, 6, 5, 3, 1],
        "8_idempotents_monoid": mon["idempotents"] == [1, 5, 8, 9, 40, 45, 72, 360],
        "24_distinct_maps": per["n_distinct_class_maps_over_1_360"] == 24,
        "cross_block_counts": cross_block,
        "cross_n27": cross_n27,
        "cross_aut_parity": cross_aut,
        "tower_rows_blocks_and_n27_recomputed": tower_block_ok,
        "18_even_6_odd_types": inv["n_even_types"] == 18 and inv["n_odd_types"] == 6,
        "aut_60_fields_30_even_30_odd": autp["n_even_degree_fields"] == 30
                                        and autp["n_odd_degree_fields"] == 30,
    }
    out = {
        "n_fields_tower": 64,
        "n_missing_fields": 5,
        "n_types": 24,
        "n_types_in_d1_64": 19,
        "n_groups": 11,
        "n_singletons": 8,
        "n_covers": 46,
        "n_idempotents": 8,
        "core_checks_counts": core_checks_counts,
        "verify_check_counts": verify_check_counts,
        "verify_flags": verify_flags,
        "checks": checks,
    }
    with open(os.path.join(OUT, "tower_audit.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("core check counts:", core_checks_counts)
    print("verify flags:", verify_flags)
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
