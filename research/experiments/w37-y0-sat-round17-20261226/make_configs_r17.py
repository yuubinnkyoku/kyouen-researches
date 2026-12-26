"""Build round17 configs: all 15 plain point-0 cube CaDiCaL195 point+plane
jobs first (complete disjoint case split), then one full-instance SB2
CaDiCaL195 default arm filling the 16th logical-processor slot, then stable
round16 symmetry-broken arms as queued replacements if any cube finishes
early.  Writes configs_r17.json (scratch only).
"""
from __future__ import annotations
import json
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent

jobs = []

# Mixed-radix ordering of the 15 pairs of point-0 free lines, same ids as round15/16.
pair_ids = []
for a, b in combinations(range(6), 2):
    pair_ids.append((f"cube195_p0_{a}{b}", [a, b]))

for cid, pair in pair_ids:
    jobs.append({
        "id": cid, "solver": "cadical195", "variant": "point_plane",
        "cube": {"point": 0, "pair": pair},
        "with_proof": False,
        "note": "round17 primary: plain point-0 cube (no SB), CaDiCaL195 point+plane, dedicated wall budget",
    })

def add(**kw):
    jobs.append(kw)

# 16th active slot: strongest single full-instance symmetry-broken arm.
add(id="sb2_cad195_pp_default", solver="cadical195", variant="point_plane", sb=True, sb_orbits=2,
    note="round17 active 16th slot: CaDiCaL195 point+plane, exact lex-min SB on 2 regular free-line orbits (32 bits) under all 15 nonidentity g in Stab_GSp(Y0), default configuration")

# Queued replacements, only launched if a cube finishes early.  Every arm here
# ran to its deadline without crashing in round16 (cad300 seeded crash arm omitted).
add(id="sb2_cad195_pp_seeded", solver="cadical195", variant="point_plane", sb=True, sb_orbits=2,
    configure={"seed": 1234567, "phase": 0}, perm_seed=2026122610, reorder_seed=2026122611,
    phase_mode="random_p0.35", phase_seed=2026122612,
    note="round17 queued SB: CaDiCaL195 point+plane + SB2, random var permutation/clause order/random phases, seed+phase config (round16 stable)")
add(id="sb2_cad195_pp_seeded2", solver="cadical195", variant="point_plane", sb=True, sb_orbits=2,
    configure={"seed": 424242, "phase": 0}, perm_seed=2026122640, reorder_seed=2026122641,
    phase_mode="random_p0.5", phase_seed=2026122642, with_proof=False,
    note="round17 queued SB: independent CaDiCaL195 point+plane + SB2 random permutation/reorder/phases (round16 stable)")
add(id="sb2_cad195_pp_rnd3", solver="cadical195", variant="point_plane", sb=True, sb_orbits=2,
    perm_seed=2026122650, reorder_seed=2026122651, phase_mode="random_p0.5", phase_seed=2026122652,
    with_proof=False,
    note="round17 queued SB: CaDiCaL195 point+plane + SB2 random variable permutation/clause+literal reorder/random phases p+=0.5, no configure (round16 stable)")
add(id="sb3_cad195_pp_default", solver="cadical195", variant="point_plane", sb=True, sb_orbits=3,
    note="round17 queued SB: CaDiCaL195 point+plane, SB on 3 regular free-line orbits (48 bits), default")
add(id="sb2_cad195_po_default", solver="cadical195", variant="point_only", sb=True, sb_orbits=2,
    note="round17 queued SB: CaDiCaL195 point-only + SB2 default")
add(id="sb2_cad300_pp_default", solver="cadical300", variant="point_plane", sb=True, sb_orbits=2,
    note="round17 queued SB: CaDiCaL300 point+plane + SB2 default (unconfigured; round16 stable)")
add(id="sb2_glucose42_pp_rnd", solver="glucose42", variant="point_plane", sb=True, sb_orbits=2,
    configure={"rnd-seed": 17, "rnd-freq": 0.05, "rnd-pol": True, "rnd-init-act": True},
    perm_seed=2026122601, reorder_seed=2026122602, phase_mode="random_p0.4", phase_seed=2026122603,
    note="round17 queued SB: Glucose4.2 randomized point+plane + SB2 (round16 stable)")
add(id="sb2_maplechrono_pp_rnd", solver="maplechrono", variant="point_plane", sb=True, sb_orbits=2,
    perm_seed=2026122620, reorder_seed=2026122621, phase_mode="random_p0.4", phase_seed=2026122622,
    note="round17 queued SB: MapleChrono point+plane + SB2, random permutation/reorder/phases (round16 stable)")

out = {
    "max_parallel_default": 16,
    "active_slots_planned": 16,
    "note": "15 plain cubes first (complete partition at point0); 16th slot is the unmodified full-instance SB2 CaDiCaL195 default arm; remaining SB arms queued only for early-finished slots.",
    "jobs": jobs,
}
(HERE / "configs_r17.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("jobs", len(jobs), "active16", [j["id"] for j in jobs[:16]], "queued", [j["id"] for j in jobs[16:]])
