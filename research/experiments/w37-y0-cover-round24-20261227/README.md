# scratch/y0-cover-round24 — task-111 fixed-Y0 capacity-2 exact-cover backtracking

Scratch-only, no tracked edits, no commits. Gitignored `scratch/` only (~0.6 MB).

## Result in one line

**No E0 witness; no proof.** Bounded 14-process x 99 s custom generalized Algorithm-X
capacity-2 exact-cover search: **58,281,984 states, 24,183,663 deadends,
117,365,001 propagation failures, 175,654,336 branch attempts, 167 restarts, best
partial selection depth 40/100 lines; found=false everywhere.** Fixed-Y0 residual
remains open. Full evidence in [REPORT.md](REPORT.md), aggregate in
`results_summary.json`, independent validator output in `validate_out.txt`.

## Side probes

* GF(2): incidence 400x300 rank 225, nullity 75; random kernel weights 114..188, no
  small enumeration shortcut. Tested primes 2,3,5,7,11,13,1009: rank 225 all, no
  modular contradiction.
* Tracked known 10,080 masks: all valid original-line 2-covers, but every one meets
  Y0 in 5..51 lines; zero disjoint from Y0 / zero inside free300. Y0 itself is a valid
  2-cover not among the 10,080 known masks.

## Files / reproduce

```powershell
cd scratch/y0-cover-round24
python geom.py
python gf2_probe.py
python modp_probe.py 2 3 5 7 11 13 1009
python known_check.py
.\run_portfolio.ps1 -Seconds 99     # relaunches bounded portfolio, summarizes, validates
```

Key source: `solve_cover.cpp`; input `input_free300.txt`; raw runs
`results/h*_s*.json` + `logs/h*_s*.log`; summaries `results_summary.json`,
`summarize_out.txt`, `table.md`; checks `validate_result.py`, `validate_out.txt`,
`known_check.txt`; probes `gf2_probe.json`, `modp_probe.json`.
