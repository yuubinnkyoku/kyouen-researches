# cycle-anchor-round37 — induced cycle orbits and anchored completion pilot (task-178)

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
Verified PSp invariance along random transvection chains. C5 counts were identical across sampled literal covers in each orbit; C4 counts likewise after using the correct trace formula (each C4 has4 vertices; brute count/4). Note: earlier buggy counting-script outputs were deleted; corrected constants are independently from brute_c4.py (divided by4 because each C4 is counted at its4 vertices) and trace formula test_invariance.py (412,342,292).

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
