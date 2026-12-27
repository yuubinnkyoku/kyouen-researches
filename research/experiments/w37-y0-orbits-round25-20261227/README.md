# scratch/y0-orbits-round25 — task-115 Y0 geometric stabilizer, orbits, E16/E24 closure, lex-leader CP-SAT

Scratch-only deliverable (<1 MB); no tracked edits, no commits. Full evidence in [REPORT.md](REPORT.md), machine-readable aggregate in `results_summary.json`, group/orbit tables in `stab_results.json`.

## Results in brief

* **H = Aut_geom(Y0) = Stab_PGSp(4,7)(Y0), order 16, all in PSp, abstractly D16.** Tracked exhaustive PGSp histogram recompiled/rerun: 276,595,200 pairs, min overlap **2**, overlap100 **16** (PSp16/outer0), giving PGSp orbit of Y0 of 17,287,200 images. All 16 stabilizer matrices were directly verified to map frame points and isotropic lines onto themselves and Y0 setwise.
* **Point orbits:** 25, all size16 (semiregular). **All 400 lines:** 31 orbits (`16:21, 8:7, 4:1, 2:2`). **Y0:** 9 orbits (`16:5, 8:2, 2:2`). **Free300:** 22 orbits (`16:16, 8:5, 4:1`).
* **Special lines:** 103 and 117 form one size2 orbit, swapped by 8 elements, each fixed by D8 stabilizer of order8; D=points(103 union 117) is one regular H-orbit of 16 points. Line137 is a regular Y0 orbit member (trivial stabilizer); line302 has a size2 orbit with146 and C8 stabilizer. All three overlap-3 lines {117,137,302} lie in Y0.
* **E16:** the four tracked E16 seeds are not H-invariant. Their H-closure has **8 valid E16 masks in two orbits of size4**: tracked E16:0,E16:2 + new N4,N5 in orbit A; tracked E16:1,E16:3 + new N0,N1 in orbit B. Every mask: E=16, I=408, hist `{1:8,2:384,3:8}`, defects exactly on D, stabilizer V4 (order4). The four new E16 masks are absent from all pre-existing tracked w37-y0 text outputs. Canonical lex-min reps: orbitA=new N4 `41054120...`, orbitB=tracked E16:3 `84046200...` (global E16 min).
* **E24:** three tracked seeds each have trivial stabilizer and disjoint free H-orbits of size16 → 48 valid E24 images (45 outside tracked three; 20 of those occur in pre-existing tracked outputs, 25 not found there). Defects not in D.
* **Lex-leader CP-SAT (full 300 free lines, compact chord model, E16 canonical hint):** exact full-300-bit lex-min under all 15 nonidentity H elements, 4,500 aux Bool / 26,940 linear constraints, audited against direct lex comparison on 4,912 cases. 16 workers, seed1, 300 s: **FEASIBLE**, incumbent canonical E16 **E=16**, raw bound **400 → only E>=0**, no second solution, no bound improvement, no E0, no proof. Fixed-Y0 residual remains open.

## Reproduce

```powershell
cd scratch/y0-orbits-round25
gcc -O3 -march=native -fopenmp -std=c11 -o gsp_orbit_hist.exe <tracked research/experiments/w37-frame-pgl-orbit-20261225/tools/gsp_orbit_hist.c>
.\gsp_orbit_hist.exe <tracked .../input/frame_data.txt> gsp_hist_repro.txt
python stab.py
python solve_sb.py --time 300 --workers 16 --seed 1 --tag sb_full300_w16_s1 --out sb_full300_w16_s1.json
python make_report.py
```

Artifacts: `stab.py`, `stab_results.json`, `gsp_hist_repro.txt(.small)`, `gsp_hist_repro.log`, `gsp_orbit_hist.exe`, copied `geom.py`/`tracked_hints.json`, `solve_sb.py`, `sb_full300_w16_s1.json`, `logs/sb_full300_w16_s1.log`, `sb_search_stats.json`, `make_report.py`, `results_summary.json`, `REPORT.md`, `README.md`.
