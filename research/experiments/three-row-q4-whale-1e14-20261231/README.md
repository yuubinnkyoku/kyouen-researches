# three-row-q4-whale-1e14-20261231

Fast lane 0633z session (declared in commit a7f4b43a, publish-then-execute).
Execution of the 0510z lane's stretch (c): the search6@1e14 "whale" for the
F=6 ladder mults {35, 49, 70, 98, 105, 126, 140, 147, 175, 189, 196}.

## Headline results

1. **mult=126 first occurrence: s = 73,279,847,655,963** (S=0, D=252,
   s^2+8 = 17^6 * 89^2 * 409^2 * 4073 * 41222521, pattern {6,2,2,1,1}).
   Two further mult=126 spans exist <= 1e14: 85,310,712,035,064 and
   90,965,930,234,367. All three are combo-verified (combos=252, hits=126,
   selfConj=0) and reproduced by independent naive-engine window scans.
2. **The other 10 F=6 ladder mults are absent <= 1e14** (bound raised from
   the published 1e10): 35, 49, 70, 98, 105, 140, 147, 175, 189, 196.

Knowledge item: K8282. Ladder table updated in place (11 rows):
`../three-row-q4-absence-ladder-20261231/output/ladder_table.txt`.

## Coverage argument (why the enumeration is complete for s <= 1e14)

Every span s <= Smax with mult(s) = m in the target set is covered by one of:

- **S=1 patterns**: all S=1 spans <= 1.21e46 are the published Pell family
  (pell60, K8277/K8278); its mult set contains none of the 11 targets.
- **S=0, max split exponent >= 10**: the published scans (scan_10@1e17,
  scan_12@1e19, scan_16@1e23, scan_18@1e24, scan_22/28/30/36/40/42@1e28,
  K8278) enumerate these exhaustively; grep of the published hits files
  gives 0 rows for all 11 mults (max exponent >= 10 forces a split prime
  p <= ((1e14)^2+8)^(1/10) < 1e3, inside the scans' pmax).
- **S=0, max split exponent in {6..9}**: some split prime p has
  p^6 | s^2+8 with p <= ((1e14)^2+8)^(1/6) = 46,415 (K8280 erratum).
  Three disjoint legs, by that prime:
  - **p = 17** (the whale body, ~8.29M candidates): pattern enumeration
    (`scripts/whale6_patterns.js`, new method, see below) — complete.
  - **p in [41, 1e4]** (294 primes, 44,205 candidates): direct full
    factoring (`scripts/partA_smallprimes.js`) — 0 target rows.
  - **p in (1e4, 46415]** (878 gap primes): direct (c, p) square tests
    (`scripts/gap6_check_1e14.js`, patched trial-division bound for the
    1e14 c-range) — 495,043 pairs, 0 spans; Hensel-route cross-check
    (`gap6_crosscheck.js` from the absence-ladder kit) PASS.

## The pattern-enumeration method (new)

Instead of factoring all ~8.29M whale candidates, each (mult m, S=0
pattern P, 17-exponent e in {6..9}) case is enumerated directly: the
pattern entries f >= 2 other than e get enumerated split primes q >= 41
(progressions s = +-r_q mod q^f), one entry stays free (its smallest
realization R_min tightens the bound B = (Smax^2+8)/(17^e * R_min)), and
the CRT of 17^e with all q^f gives the modulus A = 17^e * prod(q_i^f_i).
Each of the 2^(j+1) sign classes is walked (s0, s0+A, ... <= Smax; only
s0 when A > Smax) and every walked candidate is fully factored with the
engine's factorS. A case with no enumerated prime (E = {}) is handled by
the free-entry bound. Tuple budget 3M per case with smallest-f demotion.

For the 11 mults: 80 cases, 560 CRT classes, 1,552,270 tuples,
22,471 candidates factored, 10,233,573 pruned, 3 hits (all mult=126),
17-18 s single-core, deterministic (byte-identical re-runs).

## Verification

- **1e12 exact cross-validation**: on test mults {7,14,21,28,42,56,63,84}
  the pattern method finds exactly the engine's spans with v_17 >= 6:
  8,551 = 8,551 rows, 0 only-in-ref, 0 only-in-pattern, 0 mult mismatches
  (`output/pattern_1e12_validation.txt`). This covers E={} cases,
  enumeration cases and e=7/8 cases.
- **Combo verification** of the 3 hits (canonical equation, boundaries,
  duplicates): `output/whale6_hits_1e14_verified.txt`.
- **Naive engine window scans**: 5e10-wide s-windows around each hit,
  scanned with the published chunk runner (candidates from Hensel
  progressions, full factoring): each hit row reproduced field-identical
  (`output/whale6_hits_1e14_verified.txt`).
- **gap6 dual route**: direct square tests and Hensel-root progression
  check agree (0 gap spans at 1e14).

## Naive full-range track (deferred)

The independent full 16-chunk naive re-run (search6_1e14_chunk.js,
byte-identical to the engine at 1e13, published by the 0510z lane) was
started but not completed in this session: chunk 11/16 exceeded the
298 s call budget; chunks 0-6 completed pre-reset with F=6-system
mult counts matching (107,688-108,088 rows each, 0 target-mult rows;
statistics in the 0633z results log). The pattern-method track above is
complete and independently validated, so the absence/first-occurrence
claims do not depend on the naive track. The chunk recipe stays with
the absence-ladder kit (`output/search6_chunk_validation.txt`); the
remaining chunks are a mechanical continuation for a future run.

## Reproduction

Requires `first_occurrence.js` and `combo_verify_big.js` from the
published kit `three-row-q4-mult17-20261231/scripts/` (or the
mult-first-occurrence kit) in the working directory.

```sh
node whale6_patterns.js selftest
node whale6_patterns.js run 1e14 35,49,70,98,105,126,140,147,175,189,196 out.txt
node partA_smallprimes.js 1e14 partA.txt
node gap6_check_1e14.js 100000000000000
node gap6_crosscheck.js 100000000000000
node compare_pat.js <engine_1e12_ref> <pattern_1e12_out> 7,14,21,28,42,56,63,84
node combo_verify_hits.js
```

Runtimes: whale 18 s, partA 17 s, gap6 2 s, crosscheck 0.1 s, 1e12
validation ~30 s, combo verify 3 s (single core). All deterministic
(byte-identical re-runs of the whale and partA outputs verified in-session).

## Not pushed (regenerable)

- `pat_1e14_whale.txt` (22,471 factored rows, 382 KB) — regenerated by
  the whale run command above, byte-identical.
- `partA_1e14.txt` (44,205 rows, 2.6 MB) — regenerated by partA.
- `search6_1e12_ref.txt`, `pat_1e12_test.txt` — 1e12 validation inputs.
