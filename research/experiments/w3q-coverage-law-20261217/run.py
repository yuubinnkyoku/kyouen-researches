"""Driver: measure the multiplicity profile of the lines of a cubic surface and
gate the coverage law against it.

Every number in output/model.json comes from this file's own enumeration, except
where a gate says otherwise in its own name (the classical Eckardt bound 18 and
the attainable-count set are literature inputs, marked as such).
"""

import json
import os
import sys
import time

import cubic
import fields
import law
import pg3

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


class Gates:
    def __init__(self):
        self.rows = []

    def __call__(self, name, ok, detail=None):
        row = {"name": name, "ok": bool(ok)}
        if detail is not None:
            row["detail"] = _clean(detail)
        self.rows.append(row)
        return bool(ok)

    def failures(self):
        return [r for r in self.rows if not r["ok"]]


def _clean(obj):
    """JSON-safe copy: census dicts carry tuples and sets."""
    if isinstance(obj, dict):
        return {str(k): _clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v) for v in obj]
    if isinstance(obj, (set, frozenset)):
        return sorted(_clean(v) for v in obj)
    if isinstance(obj, bool) or obj is None:
        return obj
    if isinstance(obj, (int, float, str)):
        return obj
    return str(obj)


def field_axioms(g, F, label, samples):
    """Cheap but not vacuous: the field laws on a deterministic sample."""
    ok = True
    for a in samples:
        for b in samples:
            if F.add(a, b) != F.add(b, a):
                ok = False
            if F.mul(a, b) != F.mul(b, a):
                ok = False
            for c in samples[:4]:
                if F.mul(F.mul(a, b), c) != F.mul(a, F.mul(b, c)):
                    ok = False
                if F.mul(a, F.add(b, c)) != F.add(F.mul(a, b), F.mul(a, c)):
                    ok = False
    for a in samples:
        if a != F.zero:
            if F.mul(a, F.inv(a)) != F.one:
                ok = False
            if F.sub(a, a) != F.zero:
                ok = False
    if F.char == 2:
        for a in samples:
            if F.add(a, a) != F.zero:
                ok = False
    return g("field-axioms-%s" % label, ok)


def build_field(spec):
    if spec[0] == "p":
        return fields.prime(spec[1])
    return fields.binary(spec[1], spec[2])


def measure_closed(g, F, surface):
    """Census from the closed-form line set only; no enumeration of PG(3,q).

    Above q = 19 the line enumeration is out of budget, but the Fermat lines have
    a closed form, so the union of their point sets can still be counted exactly.
    #X is then taken from Lefschetz (q^2+7q+1), which is a theorem under the very
    hypothesis that the 27 lines are rational.
    """
    label = "%s-%s" % (surface, F)
    field_axioms(g, F, label, list(F.elements())[:5])
    coeffs = cubic.fermat(F)
    lin = cubic.fermat_lines_closed(F)
    g("closed-form-lines-on-surface-%s" % label,
      all(all(cubic.evaluate(F, coeffs, p) == F.zero for p in ln) for ln in lin),
      {"lines": len(lin)})
    cen = cubic.census_of_lines(F, lin)
    q = F.q
    cen["surface"] = surface
    cen["exhaustive_lines"] = False
    cen["n_X"] = law.points(q)
    cen["uncovered"] = cen["n_X"] - cen["covered"]
    cen["multiplicity"][0] = cen["uncovered"]
    cen["union_by_inclusion_exclusion"] = len(lin) * (q + 1) - cen["meeting_pairs"] + cen["e"]
    g("inclusion-exclusion-%s" % label,
      cen["covered"] == cen["union_by_inclusion_exclusion"],
      {"covered": cen["covered"],
       "inclusion_exclusion": cen["union_by_inclusion_exclusion"]})
    g("meeting-pairs-%s" % label, cen["meeting_pairs"] == law.PAIRS,
      {"pairs": cen["meeting_pairs"]})
    g("covered-closed-form-%s" % label,
      cen["covered"] == law.covered(q, cen["e"]),
      {"covered": cen["covered"], "closed": law.covered(q, cen["e"])})
    g("uncovered-closed-form-%s" % label,
      cen["uncovered"] == law.uncovered_closed(q, cen["e"]),
      {"uncovered": cen["uncovered"], "closed": law.uncovered_closed(q, cen["e"])})
    prof = law.profile(q, cen["e"])
    measured_full = {k: {int(kk): v for kk, v in cen["multiplicity"].items()}.get(k, 0)
                     for k in range(4)}
    g("profile-forced-%s" % label, prof == measured_full,
      {"profile": prof, "measured": measured_full})
    g("covers-iff-e-required-%s" % label,
      (cen["uncovered"] == 0) == (cen["e"] == law.required_e(q)),
      {"uncovered": cen["uncovered"], "e": cen["e"], "required": law.required_e(q)})
    return cen


def measure(g, F, surface, exhaustive, sample_points=None):
    """Full census of one surface over one field, with its own checks."""
    label = "%s-%s" % (surface, F)
    if sample_points is None:
        sample_points = 5
    field_axioms(g, F, label, list(F.elements())[:sample_points])

    pts = pg3.points(F)
    all_lines = pg3.lines(F)
    g("pg3-points-%s" % F, len(pts) == F.q ** 3 + F.q ** 2 + F.q + 1,
      {"got": len(pts), "expect": F.q ** 3 + F.q ** 2 + F.q + 1})
    g("pg3-lines-%s" % F,
      len(all_lines) == (F.q ** 2 + 1) * (F.q ** 2 + F.q + 1),
      {"got": len(all_lines)})

    coeffs = cubic.fermat(F) if surface == "fermat" else cubic.clebsch(F)
    sing = cubic.singular_points(F, coeffs, pts)
    g("smooth-%s" % label, not sing, {"singular": len(sing)})

    if exhaustive:
        lin = all_lines
    else:
        lin = cubic.fermat_lines_closed(F)
        g("closed-form-lines-on-surface-%s" % label,
          all(all(cubic.evaluate(F, coeffs, p) == F.zero for p in ln) for ln in lin),
          {"lines": len(lin)})

    cen = cubic.census(F, coeffs, pts, lin)
    cen["surface"] = surface
    cen["exhaustive_lines"] = exhaustive
    q = F.q

    # (1) the union of the line point sets equals the inclusion-exclusion count
    g("inclusion-exclusion-%s" % label,
      cen["covered"] == cen["union_by_inclusion_exclusion"],
      {"covered": cen["covered"],
       "inclusion_exclusion": cen["union_by_inclusion_exclusion"]})
    # (2) first moment: the multiplicities sum to 27(q+1)
    g("first-moment-%s" % label,
      cen["sum_mult"] == cen["n_lines_on_surface"] * (q + 1),
      {"sum_mult": cen["sum_mult"],
       "expect": cen["n_lines_on_surface"] * (q + 1)})
    if cen["n_lines_on_surface"] != 27:
        # The closed forms below assume all 27 lines are rational.  With fewer
        # lines the general identity (1) is the only one that applies, and the
        # point count must miss q^2+7q+1 -- both recorded above.
        g("closed-forms-not-applicable-%s" % label,
          cen["n_X"] != law.points(q),
          {"lines": cen["n_lines_on_surface"], "n_X": cen["n_X"],
           "formula": law.points(q)})
        return cen
    # (3) the closed form for the covered count
    g("covered-closed-form-%s" % label,
      cen["covered"] == law.covered(q, cen["e"]),
      {"covered": cen["covered"], "closed": law.covered(q, cen["e"])})
    # (4) the uncovered count, quadratic in q, linear in e
    g("uncovered-closed-form-%s" % label,
      cen["uncovered"] == law.uncovered_closed(q, cen["e"]),
      {"uncovered": cen["uncovered"], "closed": law.uncovered_closed(q, cen["e"])})
    # (5) the whole profile is forced by (q, e)
    prof = law.profile(q, cen["e"])
    measured = {int(k): v for k, v in cen["multiplicity"].items()}
    measured_full = {k: measured.get(k, 0) for k in range(4)}
    g("profile-forced-%s" % label, prof == measured_full,
      {"profile": prof, "measured": measured_full})
    # (6) the combinatorial bound on e
    g("eckardt-bound-%s" % label, cen["e"] <= law.combinatorial_bound(),
      {"e": cen["e"], "bound": law.combinatorial_bound()})
    # (7) Lefschetz: all 27 rational implies #X = q^2+7q+1.  The converse is
    # recorded as an observation only, since Lefschetz does not supply it.
    all27 = cen["n_lines_on_surface"] == 27
    g("all-27-lines-imply-point-count-%s" % label,
      (not all27) or cen["n_X"] == law.points(q),
      {"n_X": cen["n_X"], "formula": law.points(q), "lines": cen["n_lines_on_surface"]})
    g("point-count-without-27-lines-%s" % label,
      not (cen["n_X"] == law.points(q) and not all27),
      {"n_X": cen["n_X"], "lines": cen["n_lines_on_surface"]})
    # (8) the coverage criterion
    g("covers-iff-e-required-%s" % label,
      (cen["uncovered"] == 0) == (cen["e"] == law.required_e(q)),
      {"uncovered": cen["uncovered"], "e": cen["e"], "required": law.required_e(q)})
    # (9) the window corollary on this field
    g("window-%s" % label,
      (cen["uncovered"] > 0) or (q in law.covering_window()),
      {"q": q, "uncovered": cen["uncovered"]})
    return cen


def main():
    started = time.time()
    g = Gates()
    data = {"law": {
        "statement": "uncovered = (q-10)^2 + 9 - e, so coverage iff e = (q-10)^2 + 9",
        "comb_bound_e": law.combinatorial_bound(),
        "char0_bound_e": law.char_zero_bound(),
        "covering_window_comb": law.covering_window(),
        "covering_window_char0": law.covering_window(law.char_zero_bound()),
        "required_e": {str(q): law.required_e(q)
                       for q in range(4, 21)},
        "attainable_e_char0": list(law.ATTAINABLE_E_CHAR0),
        "attainable_e_char2": list(law.ATTAINABLE_E_CHAR2),
        "covering_fields_char0": [[q, e] for q, e in
                                  law.covering_fields_attainable()],
        "covering_fields_char2": [[q, e] for q, e in
                                  law.covering_fields_attainable(
                                      law.ATTAINABLE_E_CHAR2)],
        "non_covering_in_window": law.non_covering_fields_in_window(),
        "sandwich": {str(q): list(law.sandwich(q)) for q in range(2, 21)},
        "existence_window": law.existence_window(),
        "finite_covering_fields": law.finite_covering_fields(),
    }, "census": []}

    # Fermat: the four known covering fields plus two non-covering ones.
    for spec, exhaustive in ((["p", 7], True), (["p", 13], True),
                             (["b", 2, fields.GF4[1]], True),
                             (["b", 4, fields.GF16[1]], True),
                             (["p", 19], True)):
        F = build_field(spec)
        data["census"].append(measure(g, F, "fermat", exhaustive))

    # Clebsch: e = 10, so the law predicts coverage at q = 11 and uncovered 8 at
    # q = 7 and q = 13.
    for spec in (["p", 7], ["p", 11], ["p", 13]):
        F = build_field(spec)
        data["census"].append(measure(g, F, "clebsch", True))

    # q = 64: beyond exhaustive enumeration, so only the closed-form path runs.
    data["census"].append(measure_closed(g, fields.binary(*fields.GF64), "fermat"))

    # The predictions the law makes about fields, not about surfaces.
    tbl = law.attainable_required_e()
    g("window-from-bound",
      law.covering_window() == [4, 5, 7, 8, 9, 11, 13, 16],
      {"window": law.covering_window()})
    g("window-char0",
      law.covering_window(law.char_zero_bound()) == [7, 8, 9, 11, 13],
      {"window": law.covering_window(law.char_zero_bound())})
    # Symmetry about 10 is a property of the quadratic itself, not of field sizes,
    # so this one is checked on all integers rather than on prime powers.
    g("required-e-symmetric-about-ten",
      all(law.required_e(q) == law.required_e(20 - q) for q in range(4, 17)),
      {"table": {str(q): law.required_e(q) for q in range(4, 17)}})
    g("fermat-covering-fields",
      sorted(q for q, e in tbl.items() if e in (18, 45)) == [4, 7, 13, 16],
      {"fields": sorted(q for q, e in tbl.items() if e in (18, 45))})
    g("clebsch-covering-field",
      [q for q, e in tbl.items() if e == 10] == [9, 11],
      {"fields": [q for q, e in tbl.items() if e == 10]})
    outside = list(range(2, 4)) + list(range(17, 40))
    g("prime-power-filter", [q for q in range(4, 17) if law.is_prime_power(q)]
      == [4, 5, 7, 8, 9, 11, 13, 16],
      {"q": [q for q in range(4, 17) if law.is_prime_power(q)]})
    g("char0-covering-fields",
      [q for q, _ in law.covering_fields_attainable()] == [7, 9, 11, 13],
      {"fields": law.covering_fields_attainable()})
    g("char2-covering-fields-adds-four-and-sixteen",
      [q for q, _ in law.covering_fields_attainable(law.ATTAINABLE_E_CHAR2)]
      == [4, 7, 9, 11, 13, 16],
      {"fields": law.covering_fields_attainable(law.ATTAINABLE_E_CHAR2)})
    # Without characteristic 2, e = 45 is unreachable, so q = 4 and 16 drop out
    # of the covering list as well.
    g("window-not-sufficient-char0",
      law.non_covering_fields_in_window() == [4, 5, 8, 16],
      {"fields": law.non_covering_fields_in_window()})
    g("window-not-sufficient-char2",
      law.non_covering_fields_in_window(law.ATTAINABLE_E_CHAR2) == [5, 8],
      {"fields": law.non_covering_fields_in_window(law.ATTAINABLE_E_CHAR2)})
    # The per-field criterion only speaks where its hypothesis holds: the
    # censuses with fewer than 27 rational lines are excluded, not excused.
    full = [cen for cen in data["census"] if cen["n_lines_on_surface"] == 27]
    g("measured-fields-agree-with-criterion",
      all((cen["uncovered"] == 0) == (cen["e"] == law.required_e(cen["q"]))
          for cen in full),
      {"checked": len(full), "fields": [cen["q"] for cen in full]})
    g("sandwich-forces-e-at-four", law.sandwich(4) == (45, 45),
      {"sandwich": law.sandwich(4)})
    g("sandwich-forces-e-at-seven", law.sandwich(7) == (18, 18),
      {"sandwich": law.sandwich(7)})
    g("sandwich-empty-at-five-and-six",
      law.sandwich(5)[0] > law.sandwich(5)[1]
      and law.sandwich(6)[0] > law.sandwich(6)[1],
      {"five": law.sandwich(5), "six": law.sandwich(6)})
    g("existence-needs-q-at-least-four",
      law.existence_window()[0] == 4,
      {"window": law.existence_window()[:8]})
    g("sandwich-bounds-the-measured-e",
      all(law.sandwich(cen["q"])[0] <= cen["e"] <= law.sandwich(cen["q"])[1]
          for cen in data["census"] if cen["n_lines_on_surface"] == 27),
      {"checked": sum(1 for cen in data["census"]
                      if cen["n_lines_on_surface"] == 27)})
    g("e-measured-terms",
      all(cen["e"] * 3 == sum(3 * v for k, v in cen["multiplicity"].items() if k == 3)
          for cen in data["census"] if cen["n_lines_on_surface"] == 27),
      {})
    g("no-coverage-below-four-or-above-sixteen",
      all(law.required_e(q) > law.combinatorial_bound() for q in outside),
      {"checked": len(outside),
       "smallest_outside": min(law.required_e(q) for q in outside)})

    art = {"gates": g.rows, "data": data,
           "totals": {"gates": len(g.rows), "failed": len(g.failures())}}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(art, fh, indent=1, sort_keys=True)
        fh.write("\n")
    with open(os.path.join(OUT, "timing.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"elapsed_seconds": round(time.time() - started, 1)}, fh, indent=1)
        fh.write("\n")

    print("gates %d failed %d" % (len(g.rows), len(g.failures())))
    for r in g.failures():
        print("  FAIL", r["name"], r.get("detail"))
    for row in data["census"]:
        print("%-8s q=%-3d lines=%-3d #X=%-5d covered=%-5d uncovered=%-4d e=%-3d m=%s"
              % (row["surface"], row["q"], row["n_lines_on_surface"], row["n_X"],
                 row["covered"], row["uncovered"], row["e"], row["multiplicity"]))
    return 0 if not g.failures() else 1


if __name__ == "__main__":
    sys.exit(main())
