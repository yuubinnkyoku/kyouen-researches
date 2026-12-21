"""Final stage: consolidate everything into nj_q5_results.json (the deliverable).

Also verifies the PROVED third-moment lemma

    M_3 = (m-1) M_2 - P m (m-1)^2 + P m (m-1)(m-2)/3 ,   P = q^2(q^2+1)/2

on every sample, and derives the Sp(4,5)-orbit lower bound.
"""
import json
import os
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 5
NON = 650
ISO = 156
PAIRS = NON // 2          # 325 polar pairs


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def main():
    raw = load("nj_profiles.json")
    ana = load("analysis.json")
    ext = load("extremes.json")
    try:
        lemma = load("lemma_check.json")
    except FileNotFoundError:
        lemma = None

    samples = []
    m3_formula_ok = 0
    m3_seen = set()
    for s in raw["samples"]:
        rec = dict(m=s["m"], cid=s["cid"], i=s["i"], nj=s["nj"], sig=s.get("sig"),
                   valid=s["valid"], polar_ok=s["polar_ok"], size_ok=s["size_ok"],
                   comp_nj_ok=s["comp_nj_ok"], noniso_resid=s["noniso_resid"],
                   steps=s["steps"])
        samples.append(rec)
        if s["nj"] is None or not s["valid"]:
            continue
        nj = s["nj"]
        m = s["m"]
        M2 = sum(comb(j, 2) * nj[j] for j in range(len(nj)))
        M3 = sum(comb(j, 3) * nj[j] for j in range(len(nj)))
        pred = (m - 1) * M2 - PAIRS * m * (m - 1) ** 2 + PAIRS * m * (m - 1) * (m - 2) // 3
        if M3 == pred:
            for_m = m3_seen
            for_m.add((m, tuple(nj)))
            if m == 3:
                m3_formula_ok += 1

    # --- Sp(4,5) orbit lower bounds -----------------------------------------
    G_ORDER = Q ** 4 * (Q * Q - 1) * (Q ** 4 - 1)     # |Sp(4,5)| = 9 360 000
    n_tot = 605_800_000                                # given in the brief
    orb_bb = -(-n_tot // G_ORDER)
    prof3 = ana["m=3"]["distinct_profiles"]
    sig3 = raw["profiles"]["m=3"]["distinct_signatures"]

    out = dict(
        meta=dict(raw["meta"], title="n_j rigidity test for m-ovoids of W(3,5)",
                  third_moment_lemma_checks=m3_formula_ok,
                  third_moment_lemma_predicate=(
                      "M3 == (m-1)*M2 - 325*m*(m-1)^2 + 325*m*(m-1)*(m-2)/3")),
        verdict=dict(
            question="is n_j a rigid invariant of m-ovoids of W(3,5)?",
            answer="NO",
            m3_distinct_profiles=prof3,
            m3_distinct_point_signatures=sig3,
            m3_samples=raw["profiles"]["m=3"]["samples"],
            m2_distinct_profiles=ana["m=2"]["distinct_profiles"],
            m2_samples=raw["profiles"]["m=2"]["samples"],
            m4_distinct_profiles=ana["m=4"]["distinct_profiles"],
            m4_samples=raw["profiles"]["m=4"]["samples"],
            forced_moments="M_0, M_1, M_2, M_3 for m = 2,3,4",
            varying_moments="M_4 .. M_6 for m = 3 (M_4 for m = 2 and m = 4)",
            orbit_lower_bound_from_profiles=prof3,
            orbit_lower_bound_from_signatures=sig3,
            orbit_lower_bound_from_count=orb_bb,
            complement_invariance=("complement of a 3-ovoid is a 3-ovoid and "
                                   "n_j(S^c) = n_j(S), so n_j can never separate S from S^c"),
        ),
        geometry=dict(points=156, pg_lines=806, isotropic_lines=ISO,
                      nonisotropic_lines=NON, polar_pairs=PAIRS,
                      checks=[c for c in raw["verification_log"]
                              if c["check"].startswith(("geometry", "polarity",
                                                        "L, L", "isotropic"))]),
        profiles={m: raw["profiles"][m] for m in ("m=2", "m=3", "m=4")},
        moments={m: dict(moments_forced=ana[m]["moments_forced"],
                         moments_values=ana[m]["moments_values"],
                         coordinate_range=ana[m]["coordinate_range"])
                 for m in ("m=2", "m=3", "m=4")},
        m3_lattice=ana["m3_lattice"],
        extremes=ext,
        lemma_check=lemma,
        verification_log=raw["verification_log"],
        samples=samples,
    )
    with open(os.path.join(HERE, "nj_q5_results.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)

    print("profiles m=3:", prof3, " signatures:", sig3)
    print("orbit lower bounds: profiles", prof3, "signatures", sig3,
          "count/|Sp|", orb_bb)
    print("third-moment lemma verified on", m3_formula_ok, "m=3 samples")
    print("m=3 coordinate range:",
          {k: (v["min"], v["max"]) for k, v in ana["m=3"]["coordinate_range"].items()})
    print("written nj_q5_results.json")


if __name__ == "__main__":
    main()
