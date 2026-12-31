# MANIFEST — three-row-q4-absence-ladder-20261231

Fast lane 0510z session (declared in commit 96580bad). All files produced
locally by `scripts/ladder_scan.js` and `scripts/resolve_unres.js` unless
noted. Sizes are bytes.

## scripts/
- ladder_scan.js — main engine (selftest / pell60 / classify2 / cands / run /
  finish modes). BigInt-only, no deps. Includes corrected binary-search
  isqrtBig (linear-correction version hangs at 17^46+), SCAN_PLAN with
  F>=22 -> 1e28, G2 known-maxf gate fixed to 11.
- resolve_unres.js — offline uncapped Brent-rho resolution of scan candidates
  that exceed the in-scan rho cap (used once, scan_16).
- gap6_check.js — independent re-verification of K8272's closure of the
  search6@1e13 pmax=1e4 gap (K8270 kit), by a different method: enumerates
  the exact gap class s^2+8 = c p^6, p split in (1e4, 21544],
  c <= (Smax^2+8)/p^6, as direct perfect-square tests. Self-test on the
  known mult=14 span. Takes Smax as an argument (reusable for the 1e14 whale,
  where the correct pbound is 46,415, not K8272's stated 24,117).
- gap6_crosscheck.js — reproduces K8272's own route: verifies via Hensel
  roots that no gap prime has a progression base in [3, Smax].
- search6_1e14_chunk.js — s-range-chunked re-run of the engine's search6 for
  the 1e14 whale (stretch (c) of the declaration): uses the published
  engine's factorS/multFromFac/henselRoot verbatim; validated byte-identical
  to the engine at 1e13 (4 chunks, 172,831 rows). Execution recipe in
  output/search6_chunk_validation.txt (16 chunks, one per call; the merged
  row file is too large for the repo — publish analysis only).

## output/
- selftest.txt — search11 dump reproduction (104 spans, 101 rejects, 0
  mismatches) + unit checks. PASS.
- report_{10,12,16,18,22,28,30,36,40,42}_*.txt — per-scan completion reports
  with counts and gates G1..G4. ALL PASS. scan_10 G1 reproduces the published
  104 search11 spans exactly.
- hits_{10,12,16,18,22,28,30,36,40,42}_*.txt — all spans found per scan
  (s, factorization, D, S, mult). hits_10 has 9480 rows (~576 KB); hits_16
  includes the resolved mult=34 span appended by resolve_unres.js.
- cand_*.meta.json / cand_*.txt (not pushed except meta) — candidate
  enumeration metadata. Raw cand_*.txt files are large (up to 1.7 MB) and are
  regenerable from the scripts; only meta jsons are pushed.
- unres_16_*.txt — the single disclosed unresolved candidate (rho cap).
- resolved_16.txt — its offline factorization and combo verification.
- first_occurrences_verified.txt — the 17 new exact first occurrences with
  full factorizations and combo verification records.
- ladder_classify2.txt — classification of all 145 forced mults <= 200
  (12 prevFound + 133 ladder; ladder = 17 new found + 116 absent), with
  best S=0 / S=1 exponent patterns per mult.
- ladder_table.txt — final one-row-per-mult table (m, K_min^odd, status,
  bound, source).
- pell60_table.json — Pell family k<=60: s_k, W_k factorization, D, S, mult.
- pell60_recheck.txt — independent recompute summary, MATCH-60/60 vs
  published pell46_report.json, s_60 = 1.212e46, Pell mult set, S=1 absence
  conclusion.
- mult40_corrigendum.txt — the mult=40 first-occurrence record correction
  (exact first occurrence 64,888,833 from K8269 census, re-verified).
- gap6_check_1e13.txt — gap class enumeration at 1e13: 299 primes, 4,709
  pairs, 0 spans. Independent re-verification of K8272 (different method).
- gap6_crosscheck_1e13.txt — Hensel-root cross-check (K8272's route):
  0 progression bases in range, PASS.
- search6_chunk_validation.txt — chunk-runner validation (byte-identical at
  1e13) + whale execution recipe + chunk 0/8 partial result disclosure.

## Not pushed (regenerable / reference-only)
- cand_*.txt raw candidate lists (large), ckpt_*.json scan checkpoints,
- first_occurrence.js, combo_verify_big.js, pell46.js, pell46_report.json,
  pell_span_verify.js, mult22_scan.js, search11_dump.txt, forced_mults_200.txt,
  search6_1e13_report.txt — these mirror already-published kit
  three-row-q4-mult-factorization-20261231 / pell kit scripts or are inputs
  fetched from the repo; the two pushed scripts plus the published kits
  reproduce everything.

## Reproduction sketch
1. node scripts/ladder_scan.js selftest   (needs search11_dump.txt from the
   published mult-factorization kit in the working directory)
2. node scripts/ladder_scan.js run F Smax (per SCAN_PLAN: 10@1e17, 12@1e19,
   16@1e23, 18@1e24, 22/28/30/36/40/42@1e28)
3. node scripts/ladder_scan.js pell60
4. node scripts/ladder_scan.js finish     (ladder_table.txt)
Runtimes: scan_10 ~7 min, scan_12 ~5 min, scan_16 ~4 min, others seconds,
pell60 ~3 min on one core.


## 2026-12-31 update (0633z whale lane)

ladder_table.txt was updated in place by the whale-1e14 lane (see
../three-row-q4-whale-1e14-20261231/ and K8282): the 11 F=6 rows.
mult=126 -> FOUND(new) 73279847655963 (combo-verified); the other 10
F=6 mults (35,49,70,98,105,140,147,175,189,196) -> absent<=1e14
(scan_6@1e14, pattern-enumeration + partA + gap6, see that kit).


## 2026-12-31 update (0750z whale-1e15 lane)

ladder_table.txt was updated in place again by the whale-1e15 lane (see
../three-row-q4-whale-1e15-20261231/ and K8283): the same 11 F=6 rows.
mult=35 -> FOUND(new) 674227909592904 and mult=70 -> FOUND(new)
303986011051617 (both combo-verified); mult=126 -> FOUND(prev) with 17
spans <= 1e15; the remaining 8 F=6 mults (49,98,105,140,147,175,189,196)
-> absent<=1e15 (scan_6@1e15, pattern-enumeration + partA + gap6, see
that kit).
