# MANIFEST — three-row-q4-whale-1e14-20261231

Fast lane 0633z session (declared in commit a7f4b43a). All scripts
single-file Node.js, BigInt-only, no deps beyond
`first_occurrence.js` / `combo_verify_big.js` from the published
mult17 kit (working-directory imports). Sizes are bytes. All runs
deterministic; the whale and partA outputs were re-run byte-identical
in-session after an environment reset.

## scripts/
- whale6_patterns.js (11,959) — pattern enumeration of the
  17-progression body (the new method): modes selftest / cases / run.
  For each (mult, S=0 pattern P, 17-exponent e in {6..9}): entries f>=2
  get enumerated split primes q>=41, one entry free (R_min tightens
  B), progressive CRT over 2^(j+1) sign classes, full factoring of
  every walked candidate with the engine's factorS.
- partA_smallprimes.js (2,202) — direct full factoring of the search6
  candidate set restricted to split primes p in [41, 1e4].
- gap6_check_1e14.js (5,558) — gap6_check.js (absence-ladder kit) with
  the trial-division bound raised 100 -> 1000 primes for the 1e14
  c-range (c <= ~1e4); direct (c,p) perfect-square tests over gap
  primes in (1e4, 46415].
- compare_pat.js (1,814) — exact-set comparison of the pattern method
  against an engine reference output (used for the 1e12 validation).
- combo_verify_hits.js (353) — combo verification of the three
  mult=126 hits (requires combo_verify_big.js).

## output/
- whale6_run_1e14.txt (10,169) — full run log: selftest, all 80 case
  lines, TOTAL tuples=1552270 classes=560 factored=22471
  pruned=10233573 hits=3, HITS list.
- whale6_hits_1e14_verified.txt (1,642) — the three hits with
  factorizations, combo-verification records, and the naive-engine
  window-scan cross-confirmation rows (field-identical).
- partA_1e14_summary.txt (750) — 44,205 candidates factored, mult
  histogram, 0 rows in the 11-mult target set.
- gap6_check_1e14.txt (450) — 878 gap primes, 495,043 (c,p) pairs,
  0 spans, selftest PASS.
- gap6_crosscheck_1e14.txt (113) — Hensel-route cross-check PASS.
- pattern_1e12_validation.txt (587) — 1e12 EXACT MATCH:
  8,551 = 8,551 rows, 0 only-in-ref / only-in-pattern / mismatches.

## Not pushed (regenerable, deterministic)
- pat_1e14_whale.txt (382 KB, 22,471 factored rows) — regenerate:
  `node whale6_patterns.js run 1e14 35,49,70,98,105,126,140,147,175,189,196 out.txt`
- partA_1e14.txt (2.6 MB, 44,205 rows) — regenerate:
  `node partA_smallprimes.js 1e14 out.txt`
- search6_1e12_ref.txt / pat_1e12_test.txt — 1e12 validation inputs
  (engine search6 run and pattern run at 1e12).

## Related updates in this push
- ../three-row-q4-absence-ladder-20261231/output/ladder_table.txt —
  11 F=6 rows updated in place (mult=126 FOUND, 10 mults absent<=1e14).
- ../three-row-q4-absence-ladder-20261231/MANIFEST.md — update note.
- research/knowledge/items/K8282-mult126-first-occurrence-f6-1e14.md
- research/log/2026-12-31-0730z-fast-lane-whale-execution-results.md
