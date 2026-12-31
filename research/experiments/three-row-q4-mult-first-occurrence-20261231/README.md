# three-row-q4-mult-first-occurrence-20261231 (K8270)

3xM q=4 comp2: exhaustive first-occurrence search for **forced** mult values
(mult values that cannot be realized with all split exponents f <= 5),
executed by the 2026-12-31 0200z fast lane under the declaration
`research/log/2026-12-31-0200z-fast-lane-mult-first-occurrence-declaration.md`
(commit 9bbcc7d4).

## Context

K8269 (proved): mult(s) = (D-S)/2 with D = prod_{p=1(8), p^e || s^2+8} (e+1),
S = 1 iff all split exponents are even. The 9e7 census left mult = 11 and 14
absent. The 0130z continuation (commit 25673f04) certified both first
occurrences (11 @ 2176072747695 to 1e16, 14 @ 146335776 to 1e11) and the
census erratum, and left declaration scopes (c), (e) and the mult=14
1e11->1e12 extension to this lane. This kit delivers those scopes.

## Results (see output/results_summary.txt for the full record)

1. **Achievability classification (exact)**: m is realizable with all
   split exponents f <= 5 iff (2m is 5-smooth) or (2m+1 = 3^a 5^b).
   60 of the mult values 1..100 are forced (need some f >= 6); 145 of 1..200.
2. **Exhaustive search** (every forced-mult span has some split p with
   p^6 | s^2+8, so enumerating all s <= Smax on the p^6 progressions of all
   split primes p <= (Smax^2+8)^(1/6) is complete):
   - search6 to Smax = 1e13: 295 split primes, 833003 candidates,
     172831 spans fully factored. Complete for every forced mult <= 1e13.
   - search11 to Smax = 1e15 (mult=11-specific, p^10 classes): 992
     candidates, 205 spans. Complete for mult=11 <= 1e15.
3. **First occurrences of forced mults** (all constructive-verified,
   canonical equation checked in BigInt per hit, solutions distinct):
   11@2176072747695 (0130z lane, reproduced here), 14@146335776 (ditto),
   21@14749565021, 28@1953632727, 42@158512925985, 44@4192066648144,
   56@9098353151, 63@1065169016901, 84@90831182509, 168@8082200976753.
4. **Absences**: 51 forced mults <= 100 (135 <= 200) proven absent <= 1e13.
   The smallest mult with no known occurrence remains 17 (absent <= 1e13).
5. **mult=14 extension**: 368 spans <= 1e11 (matches the 0130z count
   exactly), 3630 <= 1e12, 34006 <= 1e13; first occurrence unchanged.

## Verification gates (all PASS)

- G1 (`scripts/crosscheck.js`): this pipeline vs the independent K8269
  root-sieve census engine - all s <= 1e5 full factorization identical,
  3000 random s in [1e5, 1e6] mult identical, census aggregates at 1e6
  identical to published values.
- G2 (`first_occurrence.js validate`): Hensel progression sets vs direct
  scans for (p,k) = (17,3),(41,3),(17,4),(89,2) to 3e6: exact matches;
  Hensel roots r^2 = -8 mod p^k verified for 8 primes x k in {1,2,3,6,10}.
- G3 (`scripts/combo_verify.js selftest`): constructive window system on
  9 known spans (3, 63, 915, 48, 309, 14487, 2248083, 73923069, 63977712),
  including the published solution sets (e.g. 915 -> (58,126),(72,161),
  (128,369)).
- G4: all 10 winners constructive-verified (output/winners_constructive.txt):
  combos = D, hits = mult = (D-S)/2, selfConj = S, canonical equation
  a2*(s-a2) = 2*a1*(s-a1)+2 in BigInt, solutions pairwise distinct.
- Cross-engine agreement with the 0130z lane: all 8 published mult=11
  hits appear in this lane's search11 dump with identical factorizations.

## Files

- `scripts/first_occurrence.js` - classifier + search engine + validator
  (modes: classify / search6 / search11 / validate)
- `scripts/combo_verify.js` - constructive Z[sqrt2] verification
  (BigInt-native prime entries; adapted from the K8269 combo_windows.js)
- `scripts/crosscheck.js` - G1 gate against the K8269 census engine
- `output/results_summary.txt` - consolidated record (this README in full)
- `output/forced_mults_200.txt` - forced mult classification m <= 200
- `output/search6_1e12_report.txt`, `search6_1e13_report.txt`,
  `search11_1e15_report.txt` - run reports (first occurrences, histograms)
- `output/search11_1000000000000000.txt` - all 205 p^10-class spans <= 1e15
  with full factorizations
- `output/search6_1000000000.txt` - the 1e9 candidate dump (20 spans)
- `output/winners_constructive.txt` - per-winner constructive verification
  (all solutions listed)

Reproduction: `node scripts/first_occurrence.js search6 10000000000000`
(~2 min at 1e13), `node scripts/first_occurrence.js search11 1000000000000000`,
`node scripts/combo_verify.js selftest`, `node scripts/crosscheck.js`.

## Conventions disclosure

No verdicts consumed; 11x11 empty-board UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain owner's
prerogative; repo check tools not executed (no local checkout; disclosure
per lane convention); user PC unreachable (scheduled task). K number is
provisional (K8270); renumber at integration per AGENTS.md.
