# three-row-q4-whale-1e15-20261231

Fast lane 0750z session (declared in commit 97dc2340, publish-then-execute).
Direct continuation of the 0633z lane's search6@1e14 whale (K8282): the F=6
ladder mults {35,49,70,98,105,126,140,147,175,189,196} at Smax = 1e15.

## Headline results

1. **mult=35 first occurrence: s = 674,227,909,592,904** (S=0, D=70,
   s^2+8 = 2^3 * 17^6 * 41^4 * 833094965771017, pattern {6,4,1}).
   Exactly 2 spans <= 1e15 (second: 962,740,117,167,312, same shape).
   Absence <= 1e14 was certified by K8282; this run certifies (1e14, 1e15].
2. **mult=70 first occurrence: s = 303,986,011,051,617** (S=0, D=140,
   s^2+8 = 17^6 * 41^4 * 1873 * 723336640121, pattern {6,4,1,1}).
   Exactly 4 spans <= 1e15 (others: 451,033,333,532,481 = 17^6 * 89^4 *
   1489 * 90212979449; 713,228,017,741,671 = 17^6 * 41^4 * 8209 *
   908526458729; 783,549,840,636,831 = 17^4 * 41^6 * 19681 * 78629817209 —
   the last has v_17 = 4 and was found by the partA leg only: the 41^6
   carrier is invisible to the 17-body whale, so the multi-leg coverage
   is load-bearing).
3. **mult=126: exactly 17 spans <= 1e15** (first occurrence unchanged at
   73,279,847,655,963, K8282). All 17 have v_17 = 6 and pattern
   {6,2,2,1,1}. 14 new spans in (1e14, 1e15].
4. **The remaining 8 F=6 ladder mults {49, 98, 105, 140, 147, 175, 189,
   196} are absent <= 1e15** (bound raised from 1e14; whale 0 + partA 0 +
   gap6 0 + scan_10 re-grep 0 + Pell side none).
5. Gap class (split primes p in (1e4, 1e5]) at 1e15: EMPTY, dual route.

Knowledge item: K8283 (provisional number). Ladder table updated in place
(11 rows): `../three-row-q4-absence-ladder-20261231/output/ladder_table.txt`.

## Coverage argument (why the enumeration is complete for s <= 1e15)

Every span s <= 1e15 with mult in the target set has maxf >= 6 (K_min = 6:
2m has a prime factor > 6 in every factorization into (f_i+1), so some
split exponent is >= 6; forced-mult classification K8270). Hence some split
prime p has p^6 | s^2+8 with p <= (1e30+8)^(1/6) = 100,000. Disjoint legs:

- **S=1 patterns**: all S=1 spans <= 1.21e46 are the published Pell family
  (pell60, K8277/K8278); its mult set contains none of the 11 targets.
- **S=0, maxf >= 10**: scan_10@1e17 (published, complete for s <= 1e17)
  re-grepped first-hand this session: 9,480 rows, 0 rows with a target
  mult (`output/scan10_regrep_1e15.txt`). 1e15 < 1e17, so this leg is
  closed for the whole range.
- **S=0, maxf in {6..9}, p = 17** (the whale body, ~82.7M candidates at
  1e15): pattern enumeration (whale6_patterns.js, unchanged from the 1e14
  kit, there validated by the 1e12 exact match) — complete. 80 cases,
  3,414,252 tuples, 224,688 candidates fully factored, 17,304,269 pruned,
  22 hits, 339 s.
- **S=0, maxf in {6..9}, p in [41, 1e4]** (294 primes, 442,029 candidates):
  direct full factoring (partA_smallprimes.js, unchanged) — 1,421 s, one
  F=6 hit (the v_17=4 mult=70 span); two independent full runs this
  session produced identical histograms (`output/partA_1e15_summary.txt`).
- **S=0, maxf in {6..9}, p in (1e4, 1e5]** (2,089 gap primes): direct
  (c,p) square tests — 49,567,179 pairs, 0 spans, 13.5 s
  (`scripts/gap6_check_1e15.js`, NEW: fast square test = float prefilter +
  exact BigInt confirm; validated at 1e14 field-for-field vs the published
  gap6_check_1e14.txt, 495,043 pairs / 0 spans / identical counts) plus
  the Hensel route cross-check (gap6_crosscheck.js, 2,089 primes,
  0 progression bases in [3, 1e15]): PASS.

## Verification of the hits (three independent routes)

- **Pattern enumeration** (whale): the 22 rows above.
- **Structural combo verification** (combo_verify_big.js from the mult17
  kit): all 23 spans PASS — mult=35: combos=70 hits=35; mult=70:
  combos=140 hits=70; mult=126: combos=252 hits=126; all selfConj=0
  (`output/whale6_hits_1e15_verified.txt`).
- **Naive engine window scans** (window_scan.js = the published
  search6_1e14_chunk.js candidate logic with explicit [lo,hi]; validated
  by reproducing the published 1e14 window around s=73,279,847,655,963
  field-identically): 5e10-wide s-windows around all 20 new spans
  (19 whale + the partA mult=70 span), every row reproduced
  field-identically, 0 misses (`output/whale6_hits_1e15_verified.txt`,
  `output/windows_1e15.txt`).
- **Determinism**: the whale was re-run to completion after the primary
  run; the factored-span dump is byte-identical
  (`output/whale_1e15_rerun_check.txt`). partA ran twice concurrently with
  identical histograms.

## Structure observation (mult=126 second structure, from the complete list)

All 17 mult=126 spans <= 1e15 have v_17 = 6 and pattern {6,2,2,1,1}.
Per-case walked statistics show why: the {6,2,2,1,1} case is the only
m=126 case whose CRT modulus A = 17^6 * q^2 can stay <= 1e15 (q <= 1.6e4),
giving 224,617 walked candidates, while every other m=126 pattern has
A_min = 17^6 * q1^f1 * ... > 1e15 (e.g. {6,3,2,2}: 17^6*41^3*73^2 = 8.9e15),
so all its classes die at CRT construction. The same holds for the new
mult=35 ({6,4,1}: A = 17^6*q^4 <= 1e15 for q <= 90) and mult=70
({6,4,1,1}: A = 17^6*q^4 <= 1e15 for q <= 90) spans: all have 17^6 and a
single small split prime (41 or 89) at exponent 4. This is a certified
finite-classification statement for s <= 1e15, not a density theorem.

## Reproduction

Requires first_occurrence.js / combo_verify_big.js (mult17 kit),
whale6_patterns.js / partA_smallprimes.js (1e14 whale kit) in the working
directory.

```sh
node whale6_patterns.js selftest
node whale6_patterns.js run 1e15 35,49,70,98,105,126,140,147,175,189,196 out.txt
node partA_smallprimes.js 1e15 partA.txt
node gap6_check_1e15.js 1000000000000000
node gap6_crosscheck.js 1000000000000000
node verify_hits.js <span...>
node window_scan.js <lo> <hi> out.txt
```

Runtimes (single core): whale 339 s, partA 1,421 s, gap6 13.5 s,
crosscheck 0.1 s, combo verify ~1 s/span, window scan ~10 s per 5e10
window. All deterministic (the whale/partA/gap6 runs are single-pass;
the gap6 fast square test was double-run byte-identically at 1e14).

## Not pushed (regenerable)

- `pat_1e15_whale.txt` (224,688 factored rows, ~10 MB) — regenerated by
  the whale run command above, byte-identical.
- `partA_1e15.txt` (442,029 rows, ~30 MB) — regenerated by partA.
- Per-window raw scans (19 x ~8.6k rows) — summarized in
  `output/whale6_hits_1e15_verified.txt`; regenerate with window_scan.js.

## Epistemic status

- The first occurrences of mult=35 and mult=70 are **exact** (complete
  enumeration below 1e15 on all maxf classes + certified absence
  <= 1e14 from K8272/K8280/K8282 + constructive combo verification +
  naive window reproduction).
- The absence bounds for {49,98,105,140,147,175,189,196} are certified
  finite complete enumerations at 1e15.
- 11x11 empty board UNKNOWN; verdicts not consumed; all rows
  adoption-pending scratch; WIN/LOSS determination is the chain owner's
  exclusive authority. check.py/build.py not run (no repo tooling in the
  sandbox; generated areas untouched).
