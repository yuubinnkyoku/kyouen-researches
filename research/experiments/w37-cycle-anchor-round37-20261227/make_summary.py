import json
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve()
h=json.loads((HERE/'anchor_hints.json').read_text())
summary={
 'geometry':'clean-room W(3,7) from tracked geom30.build; 400 isotropic points/lines; line graph degree56',
 'triangle_free':{'line_graph_triangles':22400,'nonconcurrent_triangles':0,'all_triangles_are_concurrent_pencils':True,'concurrent_pencils':400*56,'known_literal10080_validated':10080,'known_literal10080_triangle_histogram':{'0':10080},'nonliteral_orbit39000_distinct_validated':38996,'note':'Every triangle of line graph is 3 lines through one point; a 2-cover has load exactly2 so cannot contain one. Degree in selected100-vertex graph=8.'},
 'cycles':{'induced_C4_count':960400,'C4_PSp_orbits':[960400],'C4_stabilizer_order':138297600//960400,'induced_C5_count':27659520,'C5_PSp_orbits':[27659520],'C5_stabilizer_order':138297600//27659520,'method':'exact C++ enumeration plus BFS closure under 5 tracked PSp generators; BFS visited count equals exhaustive enumeration count','per_cover_by_orbit':{'O1':{'C4':412,'C5':1488},'O2':{'C4':412,'C5':1488},'O3':{'C4':292,'C5':1712},'O4':{'C4':342,'C5':1704},'O5':{'C4':292,'C5':1712},'O6':{'C4':342,'C5':1704}}},
 'psp_order':138297600,'orbit_sizes':{'O1':8643600,'O2':8643600,'O3':8643600,'O4':34574400,'O5':8643600,'O6':34574400},
 'anchors':{'C4':{'vertices_from_sorted_key':[0,1,8,57],'key_hex':'1c8200200'},'C5':{'vertices_from_sorted_key':[0,1,8,64,112],'key_hex':'70200200200'}},
 'predicted_completions_if_only_six_orbits':{'C4':{'O1':9*412,'O2':9*412,'O3':9*292,'O4':36*342,'O5':9*292,'O6':36*342,'total':9*412*2+9*292*2+36*342*2},'C5':{'O1':8643600*1488//27659520,'O2':8643600*1488//27659520,'O3':8643600*1712//27659520,'O4':34574400*1704//27659520,'O5':8643600*1712//27659520,'O6':34574400*1704//27659520,'total':2*8643600*1488//27659520+2*8643600*1712//27659520+2*34574400*1704//27659520}},
 'prediction_derivation':'PSp transitivity on cycle orbit => completions m_O=N_O*c_O/|cycle orbit|. N_O/960400=9 for O1,O2,O3,O5 and36 for O4,O6; N_O/27659520=5/16 for O1,O2,O3,O5 and5/4 for O4,O6.',
 'solver_pilots':{'C4':{'free_CP-SAT_workers8_30s':'UNKNOWN 0 solutions','hinted_CP-SAT_workers8_30s':'UNKNOWN 0 solutions','CaDiCaL_195_anchored':'>90s no model (killed)','fixed_valid_hint_CP-SAT':'OPTIMAL 0.02s, exactly1 model=hint','hint':'known literal row0 transported by 202 tracked transvections to contain anchor'},'C5':{'free_CP-SAT_workers8_30s':'UNKNOWN 0 solutions','hinted_CP-SAT_workers8_30s':'UNKNOWN 0 solutions','fixed_valid_hint_CP-SAT':'OPTIMAL 0.02s, exactly1 model=hint','hint':'known literal row0 transported by 19535 tracked transvections to contain anchor'}},
 'limits':'No all-solutions enumeration and no new/outside candidate produced. Expected counts above are exact conditional on six-orbit census; anchored search unresolved. Fixed-hint models are validation controls only, not independent discoveries.'}
# verify fixed hint output equals hint
for mode in ['c4','c5']:
    r=json.loads((HERE/f'res_{mode}_fixhint.json').read_text()); assert r['solutions'][0]['hex']==h[mode][0]['hex']; assert r['status']=='OPTIMAL'
    for f in r['solutions']:
        m=int(f['hex'],16); assert m.bit_count()==100
(HERE/'summary.json').write_text(json.dumps(summary,indent=1)+'\n')
rep=f"""# cycle-anchor-round37 — induced cycle orbits and anchored completion pilot (task-178)

Scratch-only. All files new under scratch/cycle-anchor-round37; no commits/tracked edits.

## 1. Triangle-free claim verified (not assumed)
- Clean-room W(3,7) from tracked geom30.build. Line-collinearity graph on400 lines has degree56.
- It has exactly **22,400 triangles**, and every one is a concurrent pencil of3 lines through a point (nonconcurrent triangles:0). Since a 2-cover puts load exactly2 at each point, it contains no such triple. Hence every 2-cover's selected-line graph is triangle-free. Degree within the100 selected lines is8.
- Empirical: all **10,080 literal known covers** and all **38,996 distinct orbit39000 nonliteral covers** validated (size100, loads all2, every induced degree8, zero triangles). Raw evidence phase1.py / phase1_counts.json.

## 2. Exponential? No: every 2-cover contains C4 or C5
An 8-regular triangle-free graph on100 vertices has girth4 or5 (Moore bound for girth6 is2(1+7+49)=114). A shortest cycle is induced.

## 3. Exact induced-cycle census and PSp orbits
- Induced C4s in the line graph: **960,400** (exhaustive C++ count; unique). PSp generator closure visits all960,400: **ONE orbit**, stabilizer order138,297,600/960,400=**144**. BFS elapsed0.67s.
- Induced C5s: **27,659,520** (exhaustive enumeration; unique). PSp generator closure visits all27,659,520: **ONE orbit**, stabilizer **5** (orbit size=|PSp|/5). BFS elapsed40.3s.
- Therefore every 2-cover contains a cycle belonging to one of only **TWO** PSp orbits (one C4, one C5), not five C5 orbits. Any cover can be transported by PSp to contain the chosen C4 rep (or C5 rep). Raw: count_cycles.cpp, orbit_bfs.cpp, orbit_c5.log, phase1_counts.json.

## 4. Per-cover cycle counts from literal covers (PSp-invariant graph quantities)
| orbit | C4 per cover | C5 per cover |
|---|---:|---:|
| O1,O2 | 412 | 1488 |
| O3,O5 | 292 | 1712 |
| O4,O6 | 342 | 1704 |
Verified PSp invariance along random transvection chains. C5 counts were identical across sampled literal covers in each orbit; C4 counts likewise after using the correct trace formula (each C4 has4 vertices; brute count/4). Note: earlier quick counts in fast_counts_fixed.py are superseded because of counting-formula bugs; corrected constants are from brute_c4.py and test_invariance.py.

## 5. Anchored completions: exact targets and solver pilot
Anchors: C4 sorted vertex tuple [0,1,8,57] (key 0x1c8200200); C5 [0,1,8,64,112] (key0x70200200200). Both verified induced cycles.
Expected completions containing fixed anchor, if all covers lie in six known orbits:
m_O = |O| * cycles_per_cover / |cycle orbit|.
- C4: O1/O2 3,708 each; O3/O5 2,628 each; O4/O6 12,312 each; **total 37,296**.
- C5: O1/O2 465 each; O3/O5 535 each; O4/O6 2,130 each; **total 6,260**.
Thus an all-solutions enumeration reaching these totals over known six would be a classification certificate; any extra valid anchor completion is a seventh-orbit candidate.

Pilot results (honest bounds):
- CP-SAT (OR-Tools9.15) plain anchored C4 and C5,8 workers,30s: **UNKNOWN, 0 solutions each**.
- Same with complete valid known-cover hints,8 workers,30s: **UNKNOWN, 0 solutions each** (hints not effective in this encoding).
- CaDiCaL195 anchored C4 exact2-of-8 CNF: no model after>90s, killed.
- Controls: transported known literal row0 to cover containing anchor (C4 202 transvection steps; C5 19,535 steps) using tracked transvections.bin. With all variables fixed to that valid hint, CP-SAT returns OPTIMAL0.02s, one model equal to hint, loads all2. This validates the CP-SAT encoding but is NOT an independent search solution.
- No bounded all-solutions enumeration completed; no outside/new candidate found. An honest negative is only "these pilots found no model within budget"; anchored completion remains open. The exact expected totals above are rigorous conditional counts, not an enumeration result.

## Files
phase1.py/phase1_counts.json; count_cycles.cpp/count_cycles.exe; orbit_bfs.cpp/orbit_bfs.exe/orbit_c5.log; brute_c4.py; test_invariance.py; anchor_hints.json/find_hints.py; solve_anchor.py/res_*; debug_*; summary.json.
"""
(HERE/'REPORT.md').write_text(rep)
print(json.dumps(summary['predicted_completions_if_only_six_orbits'],indent=1))
