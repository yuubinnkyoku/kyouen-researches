# MANIFEST — three-row-q4-whale-1e15-20261231 (0750z fast lane)

Kit for the F=6-system (K_min=6, 11 mults) 1e15 extension:
complete enumeration of the 3-row q=4 whale family (pattern route, 17 | s),
the partA route (41 | s, p <= 1e4), the gap6 dual route (41 | s, 1e4 < p <= 1e5),
plus three-way verification of all 23 spans.

## scripts/
- whale6_patterns.js — pattern route (17 | s): 80 pattern cases, exact span test.
  Usage: `node whale6_patterns.js run 1e15 35,49,70,98,105,126,140,147,175,189,196 out.txt`
- partA_smallprimes.js — partA route (41 | s, cofactor prime p <= 1e4).
  Usage: `node partA_smallprimes.js 41 10000 1e15 out.txt`
- gap6_check_1e15.js — gap6 route (41 | s, 1e4 < p <= 1e5), fast exact square test
  with provably exhaustive float prefilter (|s - sqrt(c)*p^3| <= 1 + 3*2^-53*s < 2).
  Usage: `node gap6_check_1e15.js 1000000000000000`
- verify_hits.js — span verification for a single (s, mult) with full factorization.
- window_scan.js — naive window sweep (no structure assumptions), 5e10 windows.
  Usage: `node window_scan.js <lo> <hi> out.txt`
- window_scan_all.sh — 20-window sweep driver (1e15, 5e10 each).

## output/
- whale_1e15.log — primary pattern-route run (339 s; 80 cases, 3,414,252 tuples,
  224,688 factored, 22 hits)
- whale_1e15_rerun_check.txt — determinism: re-run (156 s) byte-identical dump
- whale6_hits_1e15_verified.txt — 23 spans, three-way verification records
- partA_1e15_summary.txt — partA route summary (442,029 candidates, 2 runs agree,
  1 F=6 row: mult=70, s=783,549,840,636,831, the v_17=4 leg found only here)
- gap6_check_1e15.txt — gap6 route: (1e4,1e5] primes, 49,567,179 pairs, 0 spans
- gap6_crosscheck_1e15.txt — Hensel cross-check of the gap6 square test
- gap6_fast_1e14_validation.txt — fast-vs-published field-for-field validation at 1e14
- scan10_regrep_1e15.txt — scan_10@1e17 re-grep over the 1e15 window (0 rows)
- windows_1e15.txt — naive 20-window sweep, field-identical, 0 miss
- hits_1e15_all.txt — final 23-row span table (all 11 mults, F=6 system)

## checksums
sha256 5ae06c1917ecd89ddc890a92e35536c3c189d11c4c5a62ef0371267cb81aafec whale6_patterns.js
sha256 7fb33872f95f3d82c5d62daafda5f28ae57c7f6fca9f330a0621f76c859d00d6 partA_smallprimes.js
sha256 937ba4c64d4aeef268e0b9006e46dc1e88fe5c5aec047990350d7e1c5ad84a09 gap6_check_1e15.js
sha256 89181564aa3ebfbe41f7e169c9dcfbb1906816b1313dc0bf3832dfe95c1d4532 verify_hits.js
sha256 e97fc6febf0fffcf4c93cd27c3360542799c42b90b6af566591c69f16fc1753b window_scan.js
sha256 8820bdb6ca18ff96d48fb88c8454c63a4d60c1c10de7a73bae12b59354cbbcfb window_scan_all.sh
sha256 20e536da2f909bb4ffa0b88c8628ef15e2c0eafaca52b2f8da27ce39763b8842 whale_1e15.log
sha256 3202755b02438fde13a23e5db1fba2bb98518eb05582106f81666e12e251a390 whale_1e15_rerun_check.txt
sha256 79e46499c22c03f5b3971812e5149efc2b23aa2131f94b8ccbaaabba73b4e39d whale6_hits_1e15_verified.txt
sha256 cc5c84e8ec7b11ab85e14c780510f9ba3d843e18e5f2aa93bd32cff64833d109 partA_1e15_summary.txt
sha256 d5b9f38510917cb7b29f86b6d985a20a0467b71bb161c76771bf03738a11682a gap6_check_1e15.txt
sha256 1d3073be6255924aa9da015c2a4628c9db18f022d8441097ef84642ce1c2aba9 gap6_crosscheck_1e15.txt
sha256 8c84e5f432a725241d170cc9db9c666ea493a232f2a836069450e9dada6e2a5b gap6_fast_1e14_validation.txt
sha256 60b9caf54ea46bcbcbd0c409eb13b28337c44f472f93a0354aca52301f66bfd0 scan10_regrep_1e15.txt
sha256 92992913f9ec8c8a5db6dfe947df5c3d27e6b7896a03e82df74cb6734c2546de windows_1e15.txt
sha256 d74a646f0964028ad2fcac007d7311d73783cd75d8b0aeca4d242627bac50636 hits_1e15_all.txt
sha256 8da436b08d6a149ab091647ce8941471f5465312c3d1dfb6ac50adb1272ae875 README.md

## 2026-12-31 follow-up (0750z lane, same session)

- output/mult126_density_heuristic.md — mult=126 growth curve (20 points), dominant-mult
  linear growth law (42/21/84), 17-distinct-Pell-kernel observation, quantified failure of
  naive random-integer models (10^3-10^5 overshoot), Pell-orbit counting skeleton, and a
  falsifiable prediction N_126(1e16) in [100, 200]. Heuristic analysis, not a theorem.
  sha256 220a3d3eb0597c595c7aa64bb3f4b0ad8df25d531ee24c221e649fad3bf092ec mult126_density_heuristic.md

## provenance
- Declared in research/log/2026-12-31-0750z-fast-lane-whale-1e15-declaration.md (commit 97dc2340).
- Scripts whale6_patterns.js / partA_smallprimes.js imported unchanged from
  research/experiments/three-row-q4-whale-1e14-20261231/scripts/ (0633z kit, K8282).
- All 23 spans cross-verified: combo_verify (ratio/self-conjugacy) + naive window
  sweep (0 miss) + scan_10@1e17 re-grep (0 rows) + determinism re-runs.
