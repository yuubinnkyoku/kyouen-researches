# scratch/y0-global-round23 — task-105 full global CP-SAT for fixed Y0

New gitignored scratch only (~0.15 MB). No tracked edits, no commits. Reporter:
`y0-global23`. Full evidence: `REPORT.md`; machine-readable aggregate:
`results_summary.json`; independent audit: `audit.txt`.

## Result in one line

**No global improvement and no proof.** Full residual (300 free lines, choose
100, no fixed lines) OR-Tools CP-SAT w16 seed1, 1200 s: status **FEASIBLE**,
objective **I=408 / Q=8 / E=16** (the tracked `E16:0` hint mask itself), dual
bound **raw 400 = I>=400, Q>=0, E>=0** only. No E0 / E<16 witness, no new E16
mask, no global non-existence proof; fixed-Y0 residual remains open.

## Evidence summary

* Geometry (`geom.py`, tracked frame file): 400 points, 300 free lines, 6 free
  lines per point, Y0 loads all 2. Hints from tracked round21 `results_summary`
  independently recomputed: four E16 (I=408), three E24 (I=412).
* Exact objective scaling: I=sum_p C(L_p,2), E=2*I-800=2*(I-400)=2Q, Q
  nonnegative integer. Compact model uses integer convex-hull chord inequalities
  `I_p >= a L_p - a(a+1)/2` (a=1..5), tight at integer loads, plus valid cut
  sum I_p >= 400; minimizes integer I. Main progress lines: only initial bound
  400, hint incumbent 408 at 1.43 s, search start 1.44 s, then no bound or
  incumbent change until timeout 1200.53 s. Effort: 38.0M branches, 3.89M
  conflicts across 16 workers.
* LP relaxations (`lp_probe.py`, HiGHS): chords-only optimum 400 (Q=0);
  pair-AND plus Q>=0 cut 400; combined 400; pair-AND alone -400 (no valid Q
  cut). Root LP hits Q=0 at uniform x_l=1/3; gap is integrality only.
* Pilots: compact+element and combined pair-AND, 8 s w16 each, ended UNKNOWN
  during setup with no incumbent (raw domain bound 0; no useful E bound);
  not used for claims. No second long run within timebox.

## Files / reproduce

```powershell
cd scratch/y0-global-round23
python geom.py
python lp_probe.py
python solve_full.py --model compact --time 1200 --workers 16 --seed 1 --hint e16:0 --tag main_compact_w16_seed1 --out main_compact_w16_seed1.json *> logs/main_compact_w16_seed1.log
python validate_result.py
python summarize.py
```

Deliverables: `REPORT.md`, `README.md`, `results_summary.json`, raw
`main_compact_w16_seed1.json` + `logs/main_compact_w16_seed1.log`, `audit.txt`,
scripts `geom.py`, `solve_full.py`, `lp_probe.py`, `validate_result.py`,
`summarize.py`, `tracked_hints.json`, pilots and `lp_probe.json/log`.
