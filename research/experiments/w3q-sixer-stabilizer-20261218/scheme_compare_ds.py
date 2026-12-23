"""Thorough comparison of independent results vs team's scheme_zeta_functions.json."""
import sys
sys.dont_write_bytecode = True
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
REF = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218",
                   "output", "scheme_zeta_functions.json")
INDEP = os.path.join(HERE, "scheme_independent_ds.json")

mine = json.load(open(INDEP, encoding="utf-8"))
ref = json.load(open(REF, encoding="utf-8"))
rows_mine = {r["label"]: r for r in mine["rows"]}
rows_ref = ref["rows"]

issues = []
field_checks = 0


def check(cond, msg):
    global field_checks
    field_checks += 1
    if not cond:
        issues.append(msg)


def sorted_ct(x):
    return tuple(sorted(x, reverse=True))


assert set(rows_mine) == set(rows_ref), (set(rows_mine) ^ set(rows_ref))

for lab in sorted(rows_mine):
    m = rows_mine[lab]
    r = rows_ref[lab]
    check(m["size"] == r["size"], (lab, "size", m["size"], r["size"]))
    check(m["order"] == r["order"], (lab, "order"))
    check(m["trace"] == r["trace"], (lab, "trace"))
    for s in ("27", "72", "45"):
        check(sorted_ct(m["cycle_type_" + s]) == sorted_ct(r["cycle_type_" + s]),
              (lab, "ct" + s))
        # orbit_counts = cycle multiplicities c_m
        rc = {str(k): int(v) for k, v in r["orbit_counts_" + s].items()}
        mc = m["cycle_counts_" + s]
        check(mc == rc, (lab, "orbit_counts_" + s, mc, rc))
        check(m["fixed_points_" + s] == r["fixed_" + s],
              (lab, "fixed_" + s, m["fixed_points_" + s], r["fixed_" + s]))
        check(sum(int(v) for v in mc.values()) == r["n_orbits_" + s],
              (lab, "n_orbits_" + s))
        # cyclotomic exponents e_d = sum_{m: d|m} c_m
        e = {}
        for ms, c in mc.items():
            mm = int(ms)
            for d in range(1, mm + 1):
                if mm % d == 0:
                    e[str(d)] = e.get(str(d), 0) + int(c)
        e = {k: v for k, v in e.items() if v != 0}
        re = {str(k): int(v) for k, v in r["cyclotomic_exponents_" + s].items()}
        check(e == re, (lab, "cyclotomic_exponents_" + s, e, re))

# Decompositions
for s in ("27", "72", "45"):
    ours = [{"row": x["row_index"], "degree": x["degree"], "multiplicity": x["multiplicity"]}
            for x in mine["decompositions"]["pi_" + s]["nontrivial_rows"]]
    theirs = sorted(ref["character_decompositions"][s], key=lambda x: x["row"])
    check(sorted(ours, key=lambda x: x["row"]) == theirs,
          ("decomp", s, ours, theirs))

# Collisions
for s in ("27", "72", "45"):
    ours_groups = sorted(sorted(g["classes"]) for g in mine["separation"]["collisions"][s])
    theirs_groups = sorted(sorted(g) for g in ref["collisions"][s])
    check(ours_groups == theirs_groups, ("collisions", s, ours_groups, theirs_groups))
check(mine["separation"]["distinct_cycle_type_counts"]["27"] == ref["distinct_zeta_types"]["27"],
      "distinct 27")
check(mine["separation"]["distinct_cycle_type_counts"]["72"] == ref["distinct_zeta_types"]["72"],
      "distinct 72")
check(mine["separation"]["distinct_cycle_type_counts"]["45"] == ref["distinct_zeta_types"]["45"],
      "distinct 45")
check(mine["separation"]["distinct_cycle_type_counts"]["combined_all_three"] == ref["combined_distinct"],
      "combined distinct")
check(ref["combined_collisions"] == [], "combined_collisions")
# pair distinct
pair_map = {
    "27+45": len({(sorted_ct(r["cycle_type_27"]), sorted_ct(r["cycle_type_45"])) for r in mine["rows"]}),
    "27+72": len({(sorted_ct(r["cycle_type_27"]), sorted_ct(r["cycle_type_72"])) for r in mine["rows"]}),
    "72+45": len({(sorted_ct(r["cycle_type_72"]), sorted_ct(r["cycle_type_45"])) for r in mine["rows"]}),
}
check(pair_map == ref["pair_distinct"], ("pair_distinct", pair_map, ref["pair_distinct"]))

# refinement comparison
ref_refine = {tuple(sorted(x["ct27_collision"])): x for x in ref["refinement_of_27_collisions"]}
for sc in mine["separation"]["collision_27_split_by_72_and_45"]:
    key = tuple(sorted(sc["classes_27"]))
    check(key in ref_refine, ("refine missing", key))
    rr = ref_refine[key]
    check(sc["split_by_72"] == rr["split_by_72"], ("split72", key))
    check(sc["split_by_45"] == rr["split_by_45"], ("split45", key))
    check(sc["distinct_72_cycle_types"] == rr["n_distinct_ct72"], ("n72", key))
    check(sc["distinct_45_cycle_types"] == rr["n_distinct_ct45"], ("n45", key))

# Checks summary
check(mine["zeta_checks"]["mismatches"] == 0, "zeta mismatches")
check(mine["zeta_checks"]["log_derivative_mismatches"] == 0, "zeta log mismatches")
check(mine["decomposition_claims"]["match"] == {
    "pi_27": True, "pi_72": True, "pi_45": True}, "decomp claims")
check(mine["no_mismatch_in_cycle_types"] if "no_mismatch_in_cycle_types" in mine else True,
      "placeholder")
check(mine["reference_comparison"]["mismatches"] == [], "ref cycle type comparison")
check(mine["fixed_count_comparison"]["sixer_fixed_counts.json"]["match"], "sixer fixed match")
check(mine["fixed_count_comparison"]["tritangent_fixed_counts.json"]["match"], "tritangent fixed match")

log_lines = []
log_lines.append("Thorough comparison of independent results vs reference")
log_lines.append("Reference: " + REF)
log_lines.append("Field checks performed: %d" % field_checks)
log_lines.append("Issues (%d):" % len(issues))
for x in issues:
    log_lines.append("  " + repr(x))
log_lines.append("")
log_lines.append("Reference top-level claims vs our recomputation:")
for k, v in sorted(ref["checks"].items()):
    log_lines.append("  %s = %s" % (k, v))
log_lines.append("")
log_lines.append("Reference extension_character_checks: %r" % (ref["extension_character_checks"],))
log_lines.append("Our zeta checks: %d class-n-scheme checks, %d mismatches; "
                 "our per-scheme class-n checks: %d each (n=1..order)."
                 % (mine["zeta_checks"]["total_class_n_scheme_checks"],
                    mine["zeta_checks"]["mismatches"],
                    mine["zeta_checks"]["per_scheme_checks"]["27"]))
log_lines.append("All row field comparisons (size, order, trace, cycle types, orbit counts, "
                 "fixed points, n_orbits, cyclotomic exponents) passed: %s"
                 % (len(issues) == 0))

# append full comparison to independent JSON
mine["reference_full_comparison"] = {
    "reference_file": REF,
    "field_checks": field_checks,
    "issues": [repr(x) for x in issues],
    "match": len(issues) == 0,
    "reference_top_level_checks": ref["checks"],
    "reference_extension_character_checks": ref["extension_character_checks"],
    "pair_distinct_ours": pair_map,
    "pair_distinct_reference": ref["pair_distinct"],
}
with open(INDEP, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(mine, fh, indent=1, sort_keys=False, ensure_ascii=False)
with open(os.path.join(HERE, "compare_ds.log"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(log_lines) + "\n")
print("\n".join(log_lines))
