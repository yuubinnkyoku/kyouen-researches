# scratch/y0-orbital-round26 — task-119 sound orbital-branching exact cover for fixed-Y0 residual under H=D16

Scratch-only deliverable (~1.9 MB); **no tracked edits, no commits**. Full evidence in [REPORT.md](REPORT.md), machine-readable `results_summary.json`, per-run table `table.md`.

## Result in brief

* **No E0 witness; no UNSAT/nonexistence proof.** 18 single-thread bounded runs (10 x 360 s + 8 x 240 s = 5,520 CPU-run-s) visited **422,805,504 nodes**, all **TIMEOUT**, `found=false`, none exhausted. Best partial selection depth **50 / 100 lines**. Fixed-Y0 residual remains open.
* **Implemented** `orbital_cover.cpp`: exact capacity-2 propagation (round24 rules) + sound orbital branching under real H=D16 from tracked round25 `free_perms`. Node state (selected S, forbidden F, subgroup G<=H setwise stabilising S,F). Orbital node: choose G-orbit O of free lines, rep r=min(O); branch A forbid all O (G unchanged), branch B select r and G <- Stab_G(r)=G&FIXMASK[r]. When |G|<2 fall back to complete ordinary capacity-2 point branching. Proof in REPORT: every feasible residual Z has a G-translate in one of the two branches; by induction every H-orbit of residual solutions is covered; propagation is H-equivariant; no feasible solution excluded.
* **Invariant audit:** every node of all production runs checked with `--check` (G setwise stabilises S and F); **zero violations over 422.8M nodes**; stderr logs empty.
* **Symmetry is sound but weak here:** only **85 orbital nodes** among 422.8M; G=16 at 82 nodes, G=2 at 3, G=4/8 at 0. 256/300 free lines lie in size-16 orbits with trivial stabiliser, so the first representative selected kills symmetry; search then is ordinary exact cover. Heuristic gains: mode4 (max-gain) depth 49; mode6 + point-mode1 (slack) depth 50.
* **Validation:** (1) pure-Python reference orbital DFS vs brute force on 12 synthetic D16-regular exact-cover instances: every orbital leaf valid, leaf H-orbit set exactly equals brute-force orbit set in all 12 (e.g. 36 solutions/8 orbits covered by 18 leaves; UNSAT instance 0/0). (2) Parameterised C++ solver (`-DORB_NL=16 ...`) `--enum`: SAT instance yields 18 distinct valid leaves covering 8 orbits = brute force 36/8; UNSAT instance EXHAUSTED_UNSAT. (3) Real H action E16 trace: all 8 E16 masks in two orbits of size 4; every start lands on an E16 mask in its own H-orbit, both orbits covered; reached distinct leaves 3. **Nuance:** standard orbital branching is not lex-leader; the two lex-min E16 reps are not direct leaves, only their orbits are covered (E16 masks are near-solutions, not exact covers). See REPORT §3.3.
* Tracked inputs read-only; artifacts copied/exported into scratch: `geom.py`, `input_free300.txt`, `group_perms.txt`, `free_orbits.txt`, `e16_*.txt`, `e24_masks.txt`, `stab_results.json`, `tracked_hints.json`.

## Reproduce

```powershell
cd scratch/y0-orbital-round26
python export_data.py
python validate.py
python crosscheck_cpp_synth.py
g++ -O3 -march=native -std=c++17 -o orbital_cover.exe orbital_cover.cpp
.\run_portfolio.ps1 -Seconds 360 -Tag p1
g++ -O3 -march=native -std=c++17 -o orbital_cover_new.exe orbital_cover.cpp
.\run_portfolio2.ps1 -Seconds 240
python summarize.py
```

See REPORT §1–§5 for the soundness proof, portfolio numbers, validation evidence and honest limits.
