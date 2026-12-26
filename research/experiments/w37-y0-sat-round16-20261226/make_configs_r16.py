"""Build round16 configs: symmetry-broken full-instance CaDiCaL portfolio plus
plain point-0 cube backups.  Writes configs_r16.json (scratch only)."""
from __future__ import annotations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
r15 = json.loads((HERE / "configs.json").read_text())
r15by = {j["id"]: j for j in r15["jobs"]}

jobs = []

def add(**kw):
    jobs.append(kw)

# First wave: 8 dedicated full-instance runs with exact G=Stab(Y0) symmetry break.
add(id="sb2_cad195_pp_default", solver="cadical195", variant="point_plane", sb=True, sb_orbits=2,
    note="CaDiCaL195 point+plane, lex-min SB on 2 regular free-line orbits (32 bits) under all 15 nonidentity g in Stab_GSp(Y0)")
add(id="sb3_cad195_pp_default", solver="cadical195", variant="point_plane", sb=True, sb_orbits=3,
    note="same, SB on 3 regular orbits (48 bits), near-complete canonicalization")
add(id="sb2_cad300_pp_default", solver="cadical300", variant="point_plane", sb=True, sb_orbits=2,
    note="CaDiCaL300 point+plane + SB2")
add(id="sb2_cad195_po_default", solver="cadical195", variant="point_only", sb=True, sb_orbits=2,
    note="CaDiCaL195 point-only + SB2")
add(id="sb2_cad195_pp_seeded", solver="cadical195", variant="point_plane", sb=True, sb_orbits=2,
    configure={"seed": 1234567, "phase": 0}, perm_seed=2026122610, reorder_seed=2026122611,
    phase_mode="random_p0.35", phase_seed=2026122612,
    note="CaDiCaL195 point+plane + SB2, random var permutation/clause order/random phases, seed+phase config")
add(id="sb2_glucose42_pp_rnd", solver="glucose42", variant="point_plane", sb=True, sb_orbits=2,
    configure={"rnd-seed": 17, "rnd-freq": 0.05, "rnd-pol": True, "rnd-init-act": True},
    perm_seed=2026122601, reorder_seed=2026122602, phase_mode="random_p0.4", phase_seed=2026122603,
    note="Glucose4.2 randomized point+plane + SB2")
add(id="sb2_maplechrono_pp_rnd", solver="maplechrono", variant="point_plane", sb=True, sb_orbits=2,
    perm_seed=2026122620, reorder_seed=2026122621, phase_mode="random_p0.4", phase_seed=2026122622,
    note="MapleChrono point+plane + SB2, random permutation/reorder/phases")
add(id="sb2_cad300_pp_seeded", solver="cadical300", variant="point_plane", sb=True, sb_orbits=2,
    configure={"seed": 987654321, "phase": 0}, perm_seed=2026122630, reorder_seed=2026122631,
    phase_mode="random_p0.35", phase_seed=2026122632,
    note="CaDiCaL300 point+plane + SB2, random permutation/reorder/phases, seed+phase config")

# Backup wave (only starts if a first-wave slot frees): plain round15 cubes.
for cid in ["cube195_p0_01", "cube195_p0_02", "cube195_p0_03", "cube195_p0_04",
            "cube195_p0_05", "cube195_p0_12", "cube195_p0_13", "cube195_p0_14",
            "cube195_p0_15", "cube195_p0_23", "cube195_p0_24", "cube195_p0_25",
            "cube195_p0_34", "cube195_p0_35", "cube195_p0_45"]:
    j = dict(r15by[cid]); j["note"] = j.get("note", "") + " (round16 backup; plain no SB)"
    jobs.append(j)

(HERE / "configs_r16.json").write_text(json.dumps({"max_parallel_default": 8, "jobs": jobs}, indent=1) + "\n")
print("jobs", len(jobs), "first8", [j["id"] for j in jobs[:8]])
