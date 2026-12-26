"""Write configs.json for the round15 fixed-Y0 SAT portfolio.

Job order = launch priority under the concurrency cap.  The first block is the
complete 15-cube partition at point 0 (choose 2 of its 6 free lines):
every residual 2-cover must satisfy exactly one of the 15 cubes.  The second
block is a diversified full-instance multi-solver portfolio (point-only and
point+plane compact direct CNFs, random phase / permutation / clause reorder
seeds and solver-specific randomisation).
"""
from __future__ import annotations
import json
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
jobs = []

# --- 15 cubes: cadical195, compact point+plane rows, original variable order ---
for pair in combinations(range(6), 2):
    tag = f"p0_{pair[0]}{pair[1]}"
    jobs.append({
        "id": f"cube195_{tag}", "solver": "cadical195", "variant": "point_plane",
        "cube": {"point": 0, "pair": list(pair)},
        "note": "cube: point0 six free lines, chosen pair true / other four false",
    })

# --- diversified full-instance portfolio ---
def add(id, solver, variant, **kw):
    j = {"id": id, "solver": solver, "variant": variant}
    j.update(kw)
    jobs.append(j)

# Tier 1: most promising full-instance configurations
add("P01_cadical195_pp_default", "cadical195", "point_plane",
    note="compact direct point+plane CNF, CaDiCaL195 defaults")
add("P02_cadical300_pp_default", "cadical300", "point_plane",
    note="compact direct point+plane CNF, CaDiCaL300 defaults")
add("P03_cadical300_po_default", "cadical300", "point_only",
    note="round14-style point-only CNF, CaDiCaL300 defaults")
add("P04_cadical195_po_default", "cadical195", "point_only",
    note="round14-style point-only CNF, CaDiCaL195 defaults (longer rerun)")
add("P05_glucose42_pp_rndseed17", "glucose42", "point_plane",
    configure={"rnd-seed": 17, "rnd-freq": 0.05, "rnd-pol": True, "rnd-init-act": True},
    perm_seed=2026122601, reorder_seed=2026122602, phase_mode="random_p0.4", phase_seed=2026122603,
    note="Glucose4.2.1 random polarity/activities/freq + permuted/reordered CNF + random phases")
add("P06_maplechrono_pp_rndperm", "maplechrono", "point_plane",
    perm_seed=2026122610, reorder_seed=2026122611, phase_mode="random_p0.4", phase_seed=2026122612,
    note="MapleChrono randomized variable permutation, clause/literal reorder, phases")
add("P07_cadical195_pp_seed_permphase", "cadical195", "point_plane",
    configure={"seed": 1234567, "phase": 0},
    perm_seed=2026122620, reorder_seed=2026122621, phase_mode="random_p0.35", phase_seed=2026122622,
    note="CaDiCaL195 seed + phase=0 default plus perm/reorder/random phases p+=0.35")
add("P08_cadical153_pp_default", "cadical153", "point_plane",
    note="older CaDiCaL153 point+plane compact CNF defaults")
add("P09_glucose4_pp_rndperm", "glucose4", "point_plane",
    perm_seed=2026122630, reorder_seed=2026122631, phase_mode="random50", phase_seed=2026122632,
    note="Glucose4 random perm/reorder/phases (set_phases random50)")
add("P10_cadical195_pp_allfalse", "cadical195", "point_plane",
    configure={"seed": 7654321}, perm_seed=2026122640, reorder_seed=2026122641,
    phase_mode="all_false", note="CaDiCaL195 seed + all-negative preferred phases + perm/reorder")
add("P11_glucose42_po_rndseed29", "glucose42", "point_only",
    configure={"rnd-seed": 29, "rnd-freq": 0.08, "rnd-pol": True, "rnd-init-act": True},
    perm_seed=2026122650, reorder_seed=2026122651, phase_mode="random_p0.45", phase_seed=2026122652,
    note="Glucose4.2.1 random settings, point-only CNF, perm/reorder/phases")
add("P12_cadical300_pp_seed_permphase", "cadical300", "point_plane",
    configure={"seed": 424242, "phase": 0},
    perm_seed=2026122660, reorder_seed=2026122661, phase_mode="random_p0.33", phase_seed=2026122662,
    note="CaDiCaL300 seed + phase=0 + perm/reorder/random phases p+=0.33")
add("P13_mergesat3_pp_rndperm", "mergesat3", "point_plane",
    perm_seed=2026122670, reorder_seed=2026122671, phase_mode="random_p0.4", phase_seed=2026122672,
    note="MergeSat3 perm/reorder/random phases")
add("P14_lingeling_pp_rndperm", "lingeling", "point_plane",
    perm_seed=2026122680, reorder_seed=2026122681, phase_mode="random_p0.4", phase_seed=2026122682,
    note="Lingeling perm/reorder/random phases")
add("P15_glucose4_po_rndperm", "glucose4", "point_only",
    perm_seed=2026122690, reorder_seed=2026122691, phase_mode="random50", phase_seed=2026122692,
    note="Glucose4 point-only perm/reorder/random phases")
add("P16_maplechrono_po_default", "maplechrono", "point_only",
    note="MapleChrono point-only defaults")
add("P17_cadical195_po_seed_permphase", "cadical195", "point_only",
    configure={"seed": 314159, "phase": 0},
    perm_seed=2026122700, reorder_seed=2026122701, phase_mode="random_p0.4", phase_seed=2026122702,
    note="CaDiCaL195 point-only seed + phase=0 + perm/reorder/random phases")
add("P18_minisat22_pp_rndperm", "minisat22", "point_plane",
    perm_seed=2026122710, reorder_seed=2026122711, phase_mode="random50", phase_seed=2026122712,
    note="MiniSat22 point+plane random phases/perm/reorder")
add("P19_cadical195_pp_randomperm_only", "cadical195", "point_plane",
    perm_seed=2026122720, reorder_seed=2026122721, phase_mode="none",
    note="CaDiCaL195 defaults but permuted/reordered CNF (heuristic order diversity)")
add("P20_cadical195_pp_proof_default", "cadical195", "point_plane", with_proof=True,
    note="CaDiCaL195 point+plane default WITH proof logging (certificate if UNSAT)")
add("P21_cadical195_cube_proof_spare", "cadical195", "point_only", with_proof=True,
    note="reserve: point-only proof baseline (not launched in first wave)")
for j in jobs:
    j.setdefault("with_proof", False)

(HERE / "configs.json").write_text(json.dumps({"max_parallel_default": 22, "jobs": jobs}, indent=1) + "\n", encoding="utf-8")
print(len(jobs), "jobs")
for j in jobs:
    print(j["id"], j["solver"], j["variant"], "proof" if j.get("with_proof") else "")
