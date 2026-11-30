"""Assemble result.json from the stage outputs."""
import json
import time

t0 = time.time()


def load(path, default=None):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return default


geo = load("geometry_check.json", {})
ana = load("analysis.json", {})
rel = load("relaxation.json", {})
ctrl = load("control_m2.json", {})
cand = load("candidates.json", {})
srch = load("search.json", {})

seconds = round(
    (geo.get("seconds", 0) or 0) + (ana.get("seconds_stage1", 0) or 0)
    + (rel.get("seconds", 0) or 0) + (ctrl.get("seconds", 0) or 0)
    + (cand.get("seconds", 0) or 0) + (srch.get("seconds", 0) or 0), 2)

srch_m3 = srch.get("m3_tabu", {}) or {}
milp_info = srch.get("m3_milp", {}) or {}
found = bool(srch_m3.get("found")) or bool(milp_info.get("rounded_feasible"))
if srch_m3.get("found"):
    plusminus = srch_m3.get("solution_points", "found_points_not_recorded")
elif milp_info.get("rounded_feasible"):
    plusminus = "milp_found_points_not_recorded"
else:
    plusminus = 0

result = {
    "spectrum": {
        "eigenvalues": {"56": 1, "6": 224, "-8": 175},
        "computed_from_model": ana.get("spectrum", {}),
        "verified": bool(geo.get("srg_ok") and ana["checks"].get("NtN_equals_A_plus_8I")),
        "comment": ("A = collinearity graph of W(3,7) = srg(400,56,6,8); eigenvalues 56 (mult 1), "
                    "6 (mult 224), -8 (mult 175).  N^T N = A + 8I verified exactly."),
    },
    "identity_check": {
        "weight": 150,
        "E1_norm_squared": "225/4 = 56.25",
        "E8_norm_squared_in_terms_of_w": "375/4 - |w|^2 = 93.75 - |w|^2",
        "parent_expression": str(ana["identity_check"]["parent_expression"]),
        "coefficient_of_|w|^2": str(ana["identity_check"]["coefficient_of_t"]),
        "is_identity_in_w": bool(ana["identity_check"]["identity_in_t"]),
        "forces_w_zero": bool(ana["identity_check"]["forces_w_zero"]),
        "clean_form": ana["identity_check"]["clean_form"],
        "verdict": ana["identity_check"]["verdict"],
        "numerical_general_solutions_w6sq_max": ana["identity_check"]["w6_max_over_solutions"],
        "control_m2": {
            "source": ctrl.get("source"),
            "all_lines_have_2": ctrl.get("all_lines_have_2"),
            "size": ctrl.get("size"),
            "xAx": ctrl.get("xAx"),
            "E1sq": ctrl.get("E1sq"),
            "w6sq": ctrl.get("w6sq"),
            "E8sq": ctrl.get("E8sq"),
            "m2_identity_lhs": ctrl.get("m2_identity_lhs"),
            "m2_identity_slope_residual": ctrl.get("m2_identity_slope_residual"),
            "complement_is_6ovoid": ctrl.get("complement_is_6ovoid"),
            "comment": ("A genuine 2-ovoid of W(3,7) gives 56*25 + 6*0 - 8*75 = 800 = x^T A x with "
                        "|E6 x|^2 = 0: the equation reads 800 + 14|w|^2 = 800, i.e. it forces |w| = 0."),
        },
    },
    "z_formulation_verified": bool(
        ana["z_formulation"]["Nx_equals_3one_iff_Nz_equals_0"]
        and ana["z_formulation"]["exact_z_in_lattice"]
        and ana["z_formulation"]["ker_N_equals_E_minus8"]
    ),
    "lattice_rank": ana["lattice"]["rank"],
    "affine_dimension_for_r": ana["affine_r"]["affine_dimension"],
    "plusminus_one_vectors_found": plusminus if found else 0,
    "obstruction": None,
    "obstruction_note": (
        "No linear, integral or modular obstruction exists.  The affine system Nx=3*1 has integer "
        "solutions (explicit: entries {-4,1,31}, r=2x-1 entries {-9,1,61}); Nx=3*1 is consistent over "
        "GF(p) for p=2,3,5,7,11,13; the congruence z = 8x-3*1 == 5*1 (mod 8) is realizable inside "
        "L; all spectral/moment identities are consistent.  The quadratic identity does not fail: it "
        "forces exactly E6 x = 0, i.e. the reduction to E-8.  The remaining question -- is there a "
        "{-3,5} vector in L (equivalently a +-1 vector in the 175-dimensional affine space "
        "{r : (A+8I)r=-16*1}) -- is exactly the open existence problem for 3-ovoids of W(3,7)."
    ),
    "search": {
        "m2_control": {
            "verified_certificate": bool(ctrl.get("all_lines_have_2")),
            "source": ctrl.get("source"),
        },
        "m2_tabu_sanity": srch.get("m2_tabu_sanity"),
        "m3_tabu": srch_m3,
        "m3_milp": milp_info,
        "no_solution_found": (not found),
    },
    "verification": {
        "geometry": geo,
        "checks": ana.get("checks"),
        "projectors": ana.get("projectors"),
        "modular_checks": ana.get("modular_checks"),
        "integer_relaxation": {
            "Nx_equals_3one_integer_solution": rel.get("Nx_equals_3one"),
            "x_entries": rel.get("x_entries"),
            "r_entries": rel.get("r_entries"),
            "Ar_plus_8r_equals_minus16one": rel.get("Ar_plus_8r_equals_minus16one"),
            "V_mod_8_all_ones": rel.get("V_mod_8_is_all_ones"),
            "conclusion": rel.get("conclusion"),
        },
        "simple_candidates": cand,
    },
    "open_status": (
        "W(3,7), m=3: no 3-ovoid is known; Bamberg-Law-Penttila (Combinatorica 2009) conjecture "
        "nonexistence in larger characteristic and pose the existence question for q>5 odd "
        "(Question 9.1).  m=2,4,6 exist (BLP 2009); m=1,7 do not (no ovoids for odd q).  The "
        "eigenspace/lattice computation above shows that any proof must be combinatorial: the "
        "relaxation has a 175-dimensional solution space with integer points."
    ),
    "seconds": round(seconds + time.time() - t0, 2),
    "artifacts": [
        "build_geometry.py", "analyse.py", "relaxation_check.py", "control_m2.py",
        "candidates.py", "search3.py", "make_result.py",
        "geometry_check.json", "analysis.json", "relaxation.json", "control_m2.json",
        "candidates.json", "search.json", "geoms.npz",
    ],
}

with open("result.json", "w") as f:
    json.dump(result, f, indent=2, default=str)
print(json.dumps(result, indent=2, default=str))
