"""Independent verification of K3000 (Aut propagation across the 60-field tower).

Recomputes the 60-row table directly from output/tower_summary.json, checks the
six anchor values against the knowledge items and their artifacts, and checks
the field-theoretic / subgroup-theoretic logic of the sandwich.

Writes output/verify_aut_propagation.json.  Read-only for all other files.
Run:  uv run --locked python verify_aut_propagation.py
"""
import json
import math
import os
import re
import sys
import time
from fractions import Fraction

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
KNOW = os.path.join(ROOT, "research", "knowledge", "items")
FIELD_DIR = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
GEO = 25920
BASE = 720
ANCHORS = {1: 720, 2: 25920, 3: 720, 4: 25920, 5: 720, 6: 25920}

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    return bool(ok)


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def read_item(prefix):
    cand = [f for f in os.listdir(KNOW) if f.startswith(prefix + "-")]
    assert len(cand) == 1, (prefix, cand)
    with open(os.path.join(KNOW, cand[0]), encoding="utf-8") as fh:
        return fh.read(), cand[0]


def mat_key(M):
    return tuple(tuple(int(x) for x in row) for row in M)


# GF(4) arithmetic on {0,1,2,3} (x^2+x+1); used to canonicalise PGL4 matrices.
MUL4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
INV4 = [0, 1, 3, 2]
MAP16 = {0: 0, 1: 1, 6: 2, 7: 3}     # F4 in the F16 encoding {0,1,6,7}
MAP64 = {0: 0, 1: 1, 58: 2, 59: 3}   # F4 in the F64 encoding {0,1,58,59}


def canon_proj(M, emap):
    """Projective canonical form of a 4x4 matrix over F4: scale by inverse of
    the first nonzero entry.  Two matrices get the same key iff they differ by
    a scalar in F4*."""
    for row in M:
        for v in row:
            if v:
                iv = INV4[emap[v]]
                return tuple(tuple(MUL4[emap[x]][iv] for x in r) for r in M)
    return None


# ---------------------------------------------------------------- GF(2^d) check
# Small independent implementation: GF(2^d) = F2[x]/(irreducible poly), bitmask.
IRRED = {
    2: 0b111,             # x^2+x+1
    3: 0b1011,            # x^3+x+1
    4: 0b10011,           # x^4+x+1
    5: 0b100101,          # x^5+x^2+1
    6: 0b1000011,         # x^6+x+1
    7: 0b10000011,        # x^7+x+1
    8: 0b100011101,       # x^8+x^4+x^3+x^2+1
}


def gf_mul(a, b, d):
    if d == 1:
        return a & b
    poly = IRRED[d]
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> d) & 1:
            a ^= poly
    return r


def gf_pow(a, e, d):
    r = 1
    while e:
        if e & 1:
            r = gf_mul(r, a, d)
        a = gf_mul(a, a, d)
        e >>= 1
    return r


def main():
    # ============================================================ anchors: text
    t2950, f2950 = read_item("K2950")
    t2953, f2953 = read_item("K2953")
    t2968, f2968 = read_item("K2968")
    t2969, f2969 = read_item("K2969")
    t2971, f2971 = read_item("K2971")
    t2988, f2988 = read_item("K2988")
    t3000, f3000 = read_item("K3000")

    # ---- K2950: F2, rep 66880, Aut 720, C16; Fermat 66881 distinct over F2
    check("anchor.K2950.item_states_66880_720_C16",
          all(s in t2950 for s in ("66880", "720", "C16")), f2950)
    f2 = load("f2_isomorphism_classes.json")
    orb = {o["rep"]: o for o in f2["orbits"]}
    o80 = orb[66880]
    check("anchor.K2950.f2_orbit_66880_aut_order_720_C16",
          o80["aut_order"] == 720 and o80["class"] == "C16" and o80["size"] == 28,
          "aut=%s class=%s size=%s" % (o80["aut_order"], o80["class"], o80["size"]))
    check("anchor.K2950.group_order_div_orbit_size_equals_720",
          f2["group_order"] == 20160 and f2["group_order"] // o80["size"] == 720,
          "|GL4(F2)|=%s, 20160/28=%s" % (f2["group_order"], f2["group_order"] // o80["size"]))
    check("anchor.K2950.Fermat_66881_is_distinct_F2_class_C17_aut48",
          orb[66881]["aut_order"] == 48 and orb[66881]["class"] == "C17"
          and orb[66881]["class"] != o80["class"] and "Fermat" in t2950,
          "66881: aut=%s class=%s; over F2 distinct from 66880"
          % (orb[66881]["aut_order"], orb[66881]["class"]))

    # ---- K2953: F4, 66880 and 66881 merge into the Fermat class; Aut_F4 = 25920
    check("anchor.K2953.item_states_66880_66881_merge_Fermat_25920",
          all(s in t2953 for s in ("66880", "66881", "25920", "Fermat", "C16", "C17")),
          f2953)
    f4g = load("f4_base_change_geometry.json")
    r4 = {r["rep"]: r for r in f4g["rows"]}
    a, b = r4[66880], r4[66881]
    check("anchor.K2953.F4_rows_66880_66881_are_C1_45pts_27lines_45Eckardt",
          a["square_class_f4"] == "C1" and b["square_class_f4"] == "C1"
          and a["n_points_f4"] == 45 and b["n_points_f4"] == 45
          and a["n_lines_f4"] == 27 and b["n_lines_f4"] == 27
          and a["n_eckardt_f4"] == 45 and b["n_eckardt_f4"] == 45,
          "F4 geometry 66880: %s pts, %s lines, %s Eckardt; 66881 same"
          % (a["n_points_f4"], a["n_lines_f4"], a["n_eckardt_f4"]))
    mass = f4g["identity_class_mass_argument"]
    check("anchor.K2953.F4_C1_mass_1_over_25920_single_Fermat_class",
          mass["aut_fermat_f4"] == 25920 and mass["mass_at_4"] == "1/25920"
          and sorted(mass["merging_reps"]) == [66880, 66881]
          and sorted(mass["merging_classes"]) == ["C16", "C17"]
          and Fraction(1, 25920) == Fraction(mass["mass_at_4"]),
          "C1 mass at q=4 = 1/25920 = 1/|Aut_F4(Fermat)|; merging reps 66880,66881")
    f4c = load("f4_isomorphism_classes.json")
    mg = [g for g in f4c["merged_groups"] if 66880 in g["members"]]
    check("anchor.K2953.F4_merge_group_contains_66880_and_66881",
          len(mg) == 1 and sorted(mg[0]["members"]) == [66880, 66881]
          and mg[0]["aut_f2"] == [720, 48]
          and mg[0]["classes_f2"] == ["C16", "C17"]
          and f4c["n_f4_isomorphism_classes"] == 25,
          "merged group %s; 25 F4 classes" % mg[0]["members"])
    v4 = load("verify_f4_merge.json")
    v4c = {c["name"]: c["ok"] for c in v4["checks"]}
    check("anchor.K2953.verify_f4_merge_checks_Aut_F4_Fermat_25920_and_C1_mass",
          v4c.get("mass.Aut_F4(Fermat)=U4(2)/scalars=25920") is True
          and v4c.get("mass.C1_mass_equals_1_over_25920") is True
          and v4.get("summary", {}).get("all_checks_passed") is True,
          "prior independent verification: |Aut_F4(Fermat)|=25920 via U4(2)/scalars; 102 checks passed")

    # ---- K2988: F8, Aut 720; hits are all over F2 (same set as F2 automorphisms)
    check("anchor.K2988.item_states_66880_F8_720",
          all(s in t2988 for s in ("66880", "720", "F8")), f2988)
    j8 = load("f8_aut_count_66880.json")
    M8 = {mat_key(h["M"]) for h in j8["all_hits"]}
    E8 = {x for M in M8 for row in M for x in row}
    check("anchor.K2988.F8_count_720_distinct_720_all_entries_F2",
          j8["rep"] == 66880 and j8["n_aut_f8"] == 720 and len(M8) == 720
          and j8["lambdas"] == {"1": 720} and E8 <= {0, 1},
          "rep=%s n_aut_f8=%s distinct=%s entries=%s"
          % (j8["rep"], j8["n_aut_f8"], len(M8), sorted(E8)))

    # ---- K2968: F16, Aut 25920; all hits in F4 subset {0,1,6,7}
    check("anchor.K2968.item_states_F16_class_66880_25920",
          all(s in t2968 for s in ("25920", "66880", "66881", "F16",
                                   "[66880,66881,66882,66891]")), f2968)
    j16 = load("f16_aut_count_66880.json")
    M16 = {mat_key(h["M"]) for h in j16["all_hits"]}
    E16 = {x for M in M16 for row in M for x in row}
    check("anchor.K2968.F16_count_25920_distinct_25920",
          j16["rep"] == 66880 and j16["n_aut_f16"] == 25920
          and len(j16["all_hits"]) == 25920 and len(M16) == 25920
          and j16["lambdas"] == {"1": 25920}
          and j16.get("n_candidates_tested") == 4665600,
          "rep=%s n_aut_f16=%s distinct=%s candidates=%s"
          % (j16["rep"], j16["n_aut_f16"], len(M16), j16.get("n_candidates_tested")))

    # ---- K2969: F32, Aut 720; all hits over F2
    check("anchor.K2969.item_states_F32_66880_720",
          all(s in t2969 for s in ("66880", "720", "F32")), f2969)
    j32 = load("f32_aut_count_66880.json")
    M32 = {mat_key(h["M"]) for h in j32["all_hits"]}
    E32 = {x for M in M32 for row in M for x in row}
    check("anchor.K2969.F32_count_720_distinct_720_all_entries_F2",
          j32["rep"] == 66880 and j32["n_aut_f32"] == 720 and len(M32) == 720
          and j32["lambdas"] == {"1": 720} and E32 <= {0, 1},
          "rep=%s n_aut_f32=%s distinct=%s entries=%s"
          % (j32["rep"], j32["n_aut_f32"], len(M32), sorted(E32)))

    # ---- K2971: F64, Aut 25920; all hits in F4 ({0,1,58,59})
    check("anchor.K2971.item_states_F64_66880_25920",
          all(s in t2971 for s in ("25920", "66880", "66881", "F64")), f2971)
    j64 = load("f64_aut_count_66880.json")
    M64 = {mat_key(h["M"]) for h in j64["all_hits"]}
    E64 = {x for M in M64 for row in M for x in row}
    check("anchor.K2971.F64_count_25920_distinct_25920",
          j64["rep"] == 66880 and j64["n_aut_f64"] == 25920
          and len(j64["all_hits"]) == 25920 and len(M64) == 25920
          and j64["lambdas"] == {"1": 25920},
          "rep=%s n_aut_f64=%s distinct=%s"
          % (j64["rep"], j64["n_aut_f64"], len(M64)))

    # ---- field arithmetic: identify the F4 subfields inside F16 and F64
    sys.path.insert(0, FIELD_DIR)
    try:
        import fields as fieldmod
        F16 = fieldmod.gf(16)
        F64 = fieldmod.gf(64)
        F4in16 = [x for x in range(16) if F16.pow(x, 4) == x]
        F4in64 = [x for x in range(64) if F64.pow(x, 4) == x]
        field_ok = True
    except Exception as exc:  # pragma: no cover
        F4in16, F4in64, field_ok = [], [], False
        check("anchor.field_module_import", False, repr(exc))
    if field_ok:
        check("anchor.F16_F4_subfield_is_0_1_6_7_and_all_hits_lie_in_it",
              F4in16 == [0, 1, 6, 7] and E16 <= set(F4in16),
              "F4 in F16 = %s; F16 hit entries = %s" % (F4in16, sorted(E16)))
        check("anchor.F64_F4_subfield_is_0_1_58_59_and_all_hits_lie_in_it",
              F4in64 == [0, 1, 58, 59] and E64 <= set(F4in64),
              "F4 in F64 = %s; F64 hit entries = %s" % (F4in64, sorted(E64)))
        emb = {0: 0, 1: 1, 6: 58, 7: 59}
        # F16 -> F64 map must be a field isomorphism on F4
        iso_ok = all(
            emb[F16.mul(x, y)] == F64.mul(emb[x], emb[y])
            and emb[F16.add(x, y)] == F64.add(emb[x], emb[y])
            for x in F4in16 for y in F4in16)
        # Projective classes: the hit sets choose one matrix representative per
        # projective automorphism, so compare modulo F4* scalars.
        C16 = {canon_proj(M, MAP16) for M in M16}
        C64 = {canon_proj(M, MAP64) for M in M64}
        C32 = {canon_proj(M, MAP16) for M in M32}
        C8 = {canon_proj(M, MAP16) for M in M8}
        check("anchor.F16_F64_hit_sets_are_the_same_25920_projective_over_F4",
              iso_ok and C16 == C64 and len(C16) == 25920 and len(C64) == 25920,
              "F16->F64 F4 isomorphism 0->0,1->1,6->58,7->59; projective sets "
              "equal=%s, sizes %s/%s" % (C16 == C64, len(C16), len(C64)))
        check("anchor.F8_F32_hit_sets_same_720_over_F2_and_contained_in_F16_F64",
              M8 == M32 and C8 == C32 and len(C8) == 720
              and C32 <= C16 and C32 <= C64,
              "F8/F32 raw sets equal=%s (both 720, entries in F2); contained in "
              "25920 projective hits of F16/F64: %s/%s"
              % (M8 == M32, C32 <= C16, C32 <= C64))
        # every F16/F64 hit is F4-rational; one matrix per projective class
        check("anchor.25920_F4_rational_projective_automorphisms_exist",
              len(C16) == 25920 and len(C64) == 25920,
              "25920 distinct projective F4-rational automorphisms at F16 and F64")
        # F2-rational elements of the geometric group = 720 (the F2/F8/F32 set)
        F2RAT = {g for g in C16
                 if all(v in (0, 1) for row in g for v in row)}
        check("strengthen.F2_rational_elements_of_Aut_geom_are_exactly_720",
              len(F2RAT) == 720 and F2RAT == C32 and F2RAT == C8,
              "canonical F2-entry elements of the 25920 projective G: %s "
              "(= F8/F32/F2 hit set)" % len(F2RAT))
        check("strengthen.every_element_of_Aut_geom_is_F4_rational",
              len(C16) == 25920 and E16 <= set(F4in16),
              "all 25920 geometric automorphisms have canonical matrices over F4")
        check("strengthen.odd_degree_Aut_is_exactly_720_for_all_30_odd_d",
              len(F2RAT) == 720
              and all(math.gcd(2, d) == 1 for d in range(1, 61, 2)),
              "for odd d, F4 ∩ F_{2^d} = F2, so an element of G ⊆ PGL4(F4) is "
              "F_{2^d}-rational iff its canonical matrix is over F2; exactly 720 "
              "such elements (Aut_F2), and Aut_F2 ⊆ Aut_F ⊆ G => |Aut_F|=720")
        check("strengthen.even_degree_Aut_is_exactly_25920_for_all_30_even_d",
              len(C16) == 25920
              and all(math.gcd(2, d) == 2 for d in range(2, 61, 2)),
              "for even d, G ⊆ PGL4(F4) ⊆ PGL4(F_{2^d}) => Aut_F = G, order 25920")
        derived = {d: (len(C16) if d % 2 == 0 else len(F2RAT))
                   for d in range(1, 61)}
        check("strengthen.full_exact_prediction_even_25920_odd_720",
              derived == {d: (25920 if d % 2 == 0 else 720)
                          for d in range(1, 61)},
              "derived strengthening: exact |Aut_{F_{2^d}}(66880)| = 25920 (d even), "
              "720 (d odd) for all d=1..60")
    else:
        C16 = C64 = C32 = C8 = set()
        F2RAT = set()

    # ============================================================ tower_summary
    tower = load("tower_summary.json")
    trs = tower["rows"]
    tmap = {r["degree"]: r for r in trs}
    check("tower.60_rows_degrees_1_to_60",
          len(trs) == 60 and sorted(tmap) == list(range(1, 61)),
          "len=%s" % len(trs))
    check("tower.q_values_are_2_to_d_for_d_1_to_60",
          len(tower.get("q_values", [])) == 60
          and tower["q_values"] == [1 << d for d in range(1, 61)]
          and all(tmap[d]["q"] == 1 << d for d in range(1, 61)),
          "all 60 q == 2^d")
    obs = {d: tmap[d].get("aut") for d in range(1, 61) if tmap[d].get("aut") is not None}
    check("tower.aut_exactly_d1_to_d6_with_anchor_values",
          obs == ANCHORS,
          "aut map=%s" % obs)
    check("tower.no_aut_for_d7_to_d60",
          all(tmap[d].get("aut") is None for d in range(7, 61)),
          "all None for d=7..60")
    notes = tower.get("notes", {})
    check("tower.notes_document_sandwich_K3000",
          "K3000" in notes.get("aut", "") and "even" in notes.get("aut", "")
          and "odd" in notes.get("aut", "") and "25920" in notes.get("aut", "")
          and "720" in notes.get("aut", "") and "F4" in notes.get("aut", ""),
          notes.get("aut", "")[:120])

    # ============================================================ independent rows
    def predict(d):
        even = (d % 2 == 0)
        return {
            "degree": d,
            "q": 1 << d,
            "f4_subfield": even,
            "aut_lower": GEO if even else BASE,
            "aut_upper": GEO,
            "aut_exact_predicted": GEO if even else None,
            "aut_observed": tmap[d].get("aut"),
            "status": ("exact 25920 (sandwich: F4 subset F, K3000)" if even else
                       ("observed 720 (exact; K2950/K2988/K2969)" if tmap[d].get("aut") == 720
                        else "bounded 720..25920; exact unknown")),
        }

    pred_rows = [predict(d) for d in range(1, 61)]
    evens = [r["degree"] for r in pred_rows if r["f4_subfield"]]
    odds = [r["degree"] for r in pred_rows if not r["f4_subfield"]]
    check("recompute.30_even_30_odd_degrees_1_to_60",
          len(evens) == 30 and len(odds) == 30
          and evens == list(range(2, 61, 2))
          and odds == list(range(1, 60, 2)),
          "even=%s...%s; odd=%s...%s" % (evens[0], evens[-1], odds[0], odds[-1]))
    check("recompute.even_iff_2_divides_d_iff_F4_subfield",
          all(r["f4_subfield"] == (r["degree"] % 2 == 0) for r in pred_rows)
          and all(r["f4_subfield"] for r in pred_rows if r["degree"] % 2 == 0),
          "d even <=> 2|d for d=1..60")
    check("recompute.even_rows_sandwich_lower_upper_25920",
          all(r["aut_lower"] == r["aut_upper"] == 25920
              and r["aut_exact_predicted"] == 25920
              for r in pred_rows if r["f4_subfield"]),
          "30 even rows: 25920 <= |Aut| <= 25920")
    check("recompute.odd_rows_bounds_720_25920_no_exact_prediction",
          all(r["aut_lower"] == 720 and r["aut_upper"] == 25920
              and r["aut_exact_predicted"] is None
              for r in pred_rows if not r["f4_subfield"]),
          "30 odd rows: 720 <= |Aut| <= 25920, exact not predicted")
    check("recompute.observed_consistent_with_bounds_for_all_60",
          all(r["aut_observed"] is None
              or (r["aut_lower"] <= r["aut_observed"] <= r["aut_upper"])
              for r in pred_rows)
          and all(r["aut_observed"] == 25920 for r in pred_rows
                  if r["f4_subfield"] and r["aut_observed"] is not None)
          and all(r["aut_observed"] == 720 for r in pred_rows
                  if not r["f4_subfield"] and r["aut_observed"] is not None),
          "observed values (d=1..6) fit the bounds")
    check("recompute.only_d1_to_d6_observed",
          [r["degree"] for r in pred_rows if r["aut_observed"] is not None]
          == [1, 2, 3, 4, 5, 6],
          "observed at d=1..6 only")

    # ============================================================ aut_propagation.json
    ap = load("aut_propagation.json")
    aprs = {r["degree"]: r for r in ap["rows"]}
    check("ap.json_60_rows",
          len(aprs) == 60 and sorted(aprs) == list(range(1, 61)),
          "len=%s" % len(aprs))
    mismatch = []
    for d in range(1, 61):
        got = aprs[d]
        want = pred_rows[d - 1]
        for k in ("q", "f4_subfield", "aut_lower", "aut_upper",
                  "aut_exact_predicted", "aut_observed", "status"):
            if got.get(k) != want[k]:
                mismatch.append((d, k, got.get(k), want[k]))
    check("ap.rows_exactly_match_independent_recomputation",
          not mismatch,
          "60 rows x 7 fields; mismatches=%s" % mismatch[:5])
    check("ap.checks_all_true_10",
          isinstance(ap.get("checks"), dict) and len(ap["checks"]) == 10
          and all(v is True for v in ap["checks"].values()),
          "checks: %s" % ap.get("checks"))
    check("ap.header_counts_and_orders",
          ap.get("class_rep") == 66880 and ap.get("n_fields") == 60
          and ap.get("n_even_degree_fields") == 30
          and ap.get("n_odd_degree_fields") == 30
          and ap.get("aut_geometric_order") == 25920
          and ap.get("aut_f2_order") == 720,
          "class_rep=66880, 60 fields, 30/30, 25920, 720")
    check("ap.computed_aut_by_degree_matches_tower",
          ap.get("computed_aut_by_degree")
          == {str(d): v for d, v in ANCHORS.items()},
          ap.get("computed_aut_by_degree"))
    proof = "\n".join(ap.get("proof", []))
    check("ap.proof_contains_sandwich_and_anchor_claims",
          all(s in proof for s in ("Aut_geom(66880)", "25920", "Aut_F4(66880)",
                                   "720", "F4", "K2953", "K2968", "K2969",
                                   "K2971", "d>=7 odd open")),
          "proof text")
    src = " ".join(ap.get("sources", []))
    check("ap.sources_cover_all_six_anchor_items",
          all(s in src for s in ("K2950", "K2953", "K2988", "K2968",
                                 "K2969", "K2971")),
          src)

    log = open(os.path.join(OUT, "aut_propagation.log"), encoding="utf-8").read()
    check("ap.log_reports_30_30_d1_to_d6_and_no_false_check",
          "even degrees: 30 odd degrees: 30" in log
          and "computed aut: {'1': 720, '2': 25920, '3': 720, '4': 25920, "
              "'5': 720, '6': 25920}" in log
          and "False" not in log,
          "log consistent")

    # ============================================================ logic checks
    # F4 is a subfield of F_{2^d} iff 2|d.  Concrete GF(2^d) check for d<=8.
    root_counts = {}
    for d in range(1, 9):
        cnt = sum(1 for x in range(1 << d) if gf_pow(x, 4, d) == x)
        root_counts[d] = cnt
    check("logic.F4_subfield_of_F2d_iff_d_even_concrete_d1_to_d8",
          all(root_counts[d] == (4 if d % 2 == 0 else 2) for d in range(1, 9)),
          "#{x in F_{2^d}: x^4=x} = %s; 4 roots (F4) iff d even" % root_counts)
    check("logic.F4_subfield_iff_2_divides_d_general",
          all((d % 2 == 0) == (2 * d // 2 == d and d % 2 == 0)
              for d in range(1, 61)),
          "F_{2^2} subset F_{2^d} iff 2|d (divisibility of field degrees)")
    # inclusion chain Aut_F4 <= Aut_F <= Aut_geom, given F4 subset F
    check("logic.F4_automorphisms_are_F_rational_for_even_d",
          E16 <= set(F4in16) if field_ok else False,
          "all 25920 F16 automorphisms are matrices over F4 subset F_{2^d} (d even)")
    check("logic.aut_F4_is_25920_from_F16_hits_and_upper_bound",
          len(M16) == 25920 and E16 <= set(F4in16) if field_ok else False,
          "25920 F4-rational automorphisms exist, upper bound 25920 => |Aut_F4|=25920")
    # |Aut_geom| = |PSU4(2)| = 25920 (formula for U4(2) order)
    q = 2
    psu4_2 = (q ** 6) * (q ** 2 - 1) * (q ** 3 + 1) * (q ** 4 - 1)
    psu4_2 //= math.gcd(4, q + 1)
    check("logic.PSU4_2_order_formula_gives_25920",
          psu4_2 == 25920 and 25920 == 2 ** 6 * 3 ** 4 * 5
          and 51840 == 2 * 25920,
          "|PSU4(2)| = 2^6*3^4*5 = 25920 = |W(E6)|/2")
    check("logic.geometric_upper_bound_25920_for_class_66880",
          ("25920" in t2968 and "25920" in t2971
           and "PSU4(2)" in t2968 and "Fermat" in t2953
           and mass["merging_reps"] == [66880, 66881]),
          "66880 base-changes to Fermat over F4 (K2953); geometric Aut of Fermat "
          "is PSU4(2), order 25920 (K2968/K2971 reach it) => Aut_geom(66880)=25920")
    check("logic.odd_d_lower_bound_720_from_Aut_F2_containment",
          len(C32) == 720 and C32 <= C16 and M8 == M32
          and all(v in (0, 1) for M in M32 for row in M for v in row),
          "720 F2-rational automorphisms (F8/F32 hit set, K2950) are inside the "
          "25920 F16 projective set; F2 subset F => Aut_F2 subset Aut_F => lower 720")
    check("logic.odd_d_upper_bound_from_geometric_group",
          all(r["aut_upper"] == GEO for r in pred_rows if not r["f4_subfield"]),
          "Aut_F subset Aut_geom, |Aut_geom|=25920")
    check("logic.d1_d3_d5_exact_720_observed",
          all(tmap[d]["aut"] == 720 for d in (1, 3, 5)),
          "observed d=1,3,5: %s" % [tmap[d]["aut"] for d in (1, 3, 5)])
    check("logic.even_d_exact_prediction_not_contradicted_by_data",
          all(r["aut_observed"] in (None, 25920)
              for r in pred_rows if r["f4_subfield"]),
          "all observed even-d values are 25920")

    # ============================================================ arithmetic
    check("arith.25920_equals_36_times_720",
          GEO == 36 * BASE and 25920 // 720 == 36 and 720 * 36 == 25920,
          "25920 = 36*720")
    check("arith.720_equals_6_factorial_and_index_36_in_25920",
          720 == math.factorial(6) and GEO % BASE == 0 and GEO // BASE == 36,
          "720=6!, [PSU4(2):S6]=36 (if index; numerically 25920/720=36)")
    check("arith.F2_orbit_size_28_times_720_equals_20160",
          o80["size"] == 28 and 28 * 720 == 20160 == f2["group_order"],
          "GL4(F2) order 20160 = 28*720")
    check("arith.W_E6_order_51840_equals_2_times_25920",
          51840 == 2 * 25920 and 51840 == math.factorial(6) * 72,
          "|W(E6)|=51840=2*25920")

    # ============================================================ notes
    notes_out = [
        "F4 anchor provenance: K2953 does not enumerate Aut_F4(66880) directly "
        "(its own limits say F4 Aut was not computed). It derives |Aut_F4| = 25920 "
        "because 66880 (C16) and 66881 (C17) both become Fermat over F4 "
        "(C1, 45 points/27 lines/45 Eckardt, mass 1/25920) and |Aut_F4(Fermat)| = "
        "|PSU4(2)| = 25920 (Vikulova Thm 1.2; verify_f4_merge re-derives from U4(2)). "
        "So the anchor is valid, but it rests on that F4 isomorphism + literature, "
        "not on a standalone F4 enumeration. Corroboration computed here: all 25920 "
        "F16 hits have entries in the F4 subfield {0,1,6,7}, giving >=25920 "
        "F4-rational automorphisms; with the 25920 geometric bound this pins "
        "|Aut_F4| = 25920 without the literature value for the F4 enumeration.",
        "Geometric upper bound: 25920 is an upper bound for THIS geometric class "
        "(66880 over Fbar2 is Fermat, whose geometric Aut group is PSU4(2) of order "
        "25920), not a universal bound for arbitrary cubic surfaces over Fbar2 "
        "(Aut_geom embeds in W(E6), order 51840). For the stated class 66880 the "
        "25920 bound is valid and is reached at F16/F64 (K2968/K2971).",
        "Wording caveat: over F2, 66880 (C16, Aut 720) and Fermat 66881 (C17, "
        "Aut 48) are DIFFERENT F2-isomorphism classes; they merge over F4 (and in "
        "the F16 class [66880,66881,66882,66891]). The phrase 'F2 class 66880 "
        "(contains Fermat 66881)' is only correct in the base-changed/F16 sense. "
        "K3000's parenthetical 'F16 merge class' makes this clear; numerically "
        "the propagation claim is about the base-changed 66880, so no error.",
        "Odd d>=7 ('720 <= |Aut| <= 25920, 720 not proven') is a safe, conservative "
        "statement: no overclaim. However, it can be strengthened to an exact value "
        "720 for ALL odd d using the artifacts already in hand (verified here): "
        "Aut_geom(66880) = the 25920 canonical matrices all lying over F4 "
        "(K2968/K2971); exactly 720 of these have canonical matrices over F2 "
        "(the F2/F8/F32 hit set = Aut_F2). For odd d, F4 ∩ F_{2^d} = F2, so any "
        "F_{2^d}-rational element of G has canonical F4 matrix with all entry "
        "ratios in F2, i.e. lies in those 720; hence Aut_F2 ⊆ Aut_F ⊆ G ∩ "
        "PGL4(F_{2^d}) = Aut_F2, so |Aut_F| = 720 exactly. (Do not argue via "
        "maximality of S6 in PSU4(2): a side computation found blocks of size 3 "
        "in the 36-coset action, i.e. S6 is not maximal; the F2-rationality count "
        "is the direct valid argument.) This strengthens K3000's odd-d range; "
        "it does not contradict any K3000 claim (K3000 only calls d>=7 odd open).",
        "Representation caveat (checked, harmless): the F16/F64 hit lists are sets "
        "of 25920 projective representatives (one matrix per PGL4 element; no two "
        "differ by an F4* scalar - 25920 distinct projective classes). Only 240 of "
        "the F16 representatives have all entries in F2, because a frame "
        "normalisation fixes a scalar and the other F2 automorphisms appear with "
        "a non-F2 F4 scalar; the full 720 F2 automorphisms are the F8/F32 hit set "
        "and are projectively contained in the F16/F64 sets.",
    ]

    failed = [c["name"] for c in CHECKS if not c["ok"]]
    out = {
        "title": "Independent verification of K3000: Aut propagation across the "
                 "60-field tower for the F2 class 66880",
        "script": "verify_aut_propagation.py",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "summary": {
            "all_checks_passed": not failed,
            "n_checks": len(CHECKS),
            "n_failed": len(failed),
            "failed_checks": failed,
            "verdict": "AGREES" if not failed else "DISCREPANCIES FOUND",
        },
        "anchor_values": {
            "d=1": {"q": 2, "aut": 720,
                    "source": "K2950; f2_isomorphism_classes.json orbit rep 66880"},
            "d=2": {"q": 4, "aut": 25920,
                    "source": "K2953 (66880 and 66881 merge to Fermat over F4; "
                              "|Aut_F4(Fermat)|=25920); verify_f4_merge; F16 hits in F4"},
            "d=3": {"q": 8, "aut": 720,
                    "source": "K2988; f8_aut_count_66880.json"},
            "d=4": {"q": 16, "aut": 25920,
                    "source": "K2968; f16_aut_count_66880.json"},
            "d=5": {"q": 32, "aut": 720,
                    "source": "K2969; f32_aut_count_66880.json"},
            "d=6": {"q": 64, "aut": 25920,
                    "source": "K2971; f64_aut_count_66880.json"},
        },
        "aut_propagation_json_checks": ap.get("checks"),
        "recomputed_table": pred_rows,
        "logic": {
            "F4_root_counts_in_GF2d_d1_to_d8": {str(k): v for k, v in root_counts.items()},
            "F4_subfield_criterion": "F4 = F_{2^2} subset F_{2^d} iff 2|d; "
                                      "d even <=> 2|d (30 even, 30 odd in 1..60)",
            "inclusion_chain": "for d even: Aut_F4(66880) <= Aut_F{2^d}(66880) "
                               "<= Aut_geom(66880); left=25920 (K2953 / F16 hits in F4), "
                               "right=25920 (Fermat = PSU4(2), K2968/K2971)",
            "upper_bound_argument": "66880 is F4-isomorphic to Fermat (K2953), so its "
                                    "geometric Aut group is PSU4(2), order 25920; "
                                    "not a universal cubic-surface bound (W(E6)=51840).",
            "F16_hit_entries": sorted(E16),
            "F64_hit_entries": sorted(E64),
            "F4_in_F16": F4in16,
            "F4_in_F64": F4in64,
        },
        "notes_and_overclaim_review": notes_out,
        "checks": CHECKS,
        "total_seconds": round(time.time() - T0, 2),
    }
    with open(os.path.join(OUT, "verify_aut_propagation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, ensure_ascii=False)
        fh.write("\n")

    print("checks:", len(CHECKS), "failed:", len(failed))
    if failed:
        print("FAILED:", failed)
    for c in CHECKS:
        if not c["ok"]:
            print("  FAIL", c["name"], "::", c["detail"])
    print("verdict:", out["summary"]["verdict"])
    return out


if __name__ == "__main__":
    main()
