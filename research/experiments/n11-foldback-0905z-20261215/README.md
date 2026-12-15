# n11-foldback-0905z-20261215 (FOLDBACK, K2394 kit)

Long lane 0905z session, 2026-12-15.  Closes K2392
next-task (b) by reusing the K2392 kit (gap_features.py) parts
A..J verbatim (all published pins reproduce, including the
part-J menus and oracles) and adding part K.  Same census as
K2370/K2378/K2381/K2384/K2387/K2388/K2389/K2390/K2392: 229
synthetic positions, identical generators and LCG constants,
568,836 pairs, 126,518 level-1-UNRESOLVED, 34,847 BOTH / 62,989
ONE / 28,682 NONE route pairs.  tests = 1,021,162; route totals
below are total - tests.

## What this kit measures (part K)

The dcls menu (2,143 groups, route 1,488,286, total 2,509,448)
is the finest a-priori sound configuration but a heavy census
fit (median group size 26).  Part K measures the size-vs-effect
trade-off of deploying it in compressed form.  Part K re-runs
the part-J census loop (same walks, same order, same 229
positions) and pins its aggregates against part J (route
counts, both oracles, all seven menu totals / group counts /
median sizes / brute-group counts) instead of repeating the
per-pair soundness checks - the walks are identical
computations already verified by part J on the same pairs
(disclosed).  Every candidate strategy is sound on every pair,
so every table constructed here is sound; compression and CV
measure cost only, never correctness.

### K1 re-fit lattice (14 a-priori keys, route totals)

| key  | definition                    | groups | refit    |
|------|-------------------------------|--------|----------|
| dm2  | (dm2)                         | 11     | 1,691,672 |
| db   | (dm2, d2bucket)  [PIN]        | 77     | 1,533,047 |
| dg   | (dm2, g)                      | 90     | 1,652,463 |
| dw   | (dm2, wk)                     | 77     | 1,549,781 |
| dgw  | (dm2, g, wk)                  | 300    | 1,502,964 |
| dbg  | (dm2, d2bucket, g)  [PIN]     | 300    | 1,501,022 |
| dbw  | (dm2, d2bucket, wk)  [PIN]    | 205    | 1,523,090 |
| dbgw | (dm2, d2bucket, g, wk) [PIN] | 377    | 1,499,867 |
| dbd  | (dm2, d2 exact)  [PIN]        | 590    | 1,495,922 |
| ddg  | (dm2, d2, g)                  | 615    | 1,495,029 |
| ddw  | (dm2, d2, wk)                  | 637    | 1,494,633 |
| ddgw | (dm2, d2, g, wk)              | 637    | 1,494,633 |
| full | (dm2, d2, g, wk, nbd) [PIN]   | 637    | 1,494,633 |
| dcls | (dm2, sign-canonical (dx,dy)) [PIN] | 2,143 | 1,488,286 |

- All seven part-J pins reproduce exactly; refinement
  monotonicity is machine-checked along all 21 lattice edges.
- **ddw == ddgw == full == 1,494,633**: given the exact d2 and
  the band bucket wk, neither g nor nbd adds anything (the
  cheap signature (dm2, d2, wk) already recovers 38,414 =
  85.8% of the 44,761 db-to-dcls route gain; dcls adds only
  6,347 more).
- g alone is a BAD key: dg (1,652,463) is worse than db; g
  only helps on top of the d2 bucket (dbg 1,501,022), while wk
  alone (dw 1,549,781) helps less than the bucket but dgw
  (1,502,964) nearly matches dbg without any bucket.

### K2 fold-back (dcls decisions voted to the coarser key)

Fold-back = the table obtained by folding the dcls DECISIONS
back to the coarser key by pair-weighted per-route plurality
(ties lexicographic; no re-fitting - exactly what compressing
the published dcls table without the census gives).  Deltas
over the same family's re-fit:

| key  | fold-back | delta | key  | fold-back | delta |
|------|-----------|-------|------|-----------|-------|
| dm2  | 2,839,795 | +1,148,123 | dbd  | 1,530,590 | +34,668 |
| db   | 1,659,644 | +126,597   | ddg  | 1,521,464 | +26,435 |
| dg   | 3,015,631 | +1,363,168 | ddw  | 1,520,153 | +25,520 |
| dw   | 1,622,576 | +72,795    | ddgw | 1,520,153 | +25,520 |
| dgw  | 1,560,794 | +57,830    | full | 1,520,153 | +25,520 |
| dbg  | 1,560,043 | +59,021    | dcls | 1,488,286 | +0 (pin) |
| dbw  | 1,592,308 | +69,218    | dbgw | 1,553,618 | +53,751 |

- Fold-back >= re-fit per family and fold-back(dcls) ==
  re-fit(dcls) are machine-checked.
- **Plurality fold-back is only viable at fine keys**: at
  (dm2) and (dm2, g) it is catastrophic (+1.15M / +1.36M) -
  the dcls decisions are heterogeneous across coarse keys and
  the vote mixes incompatible configs.  Best pure fold-back:
  (dm2, d2, wk) (== ddgw == full) at 1,520,153 with 637
  entries - still BELOW the re-fit db table (1,533,047) while
  retaining 12,894 = 28.8% of the db-to-dcls gain without
  re-fitting.

### K3 exceptions (fold-back + top-K dcls-group overrides)

| base | fb route | saving | positive | K50 | K90 | positive-only (entries) |
|------|-----------|--------|----------|-----|-----|--------------------------|
| db   | 1,659,644 | 171,358 | 553 | 44  | 195 | 1,487,006 (630) |
| dbg  | 1,560,043 | 71,757  | 443 | 49  | 153 | 1,488,276 (743) |
| dbgw | 1,553,618 | 65,332  | 435 | 50  | 148 | 1,488,276 (812) |
| dbd  | 1,530,590 | 42,304  | 353 | 36  | 113 | 1,488,276 (943) |

- Overriding exactly the positive-saving dcls groups gives a
  table STRICTLY BETTER than the dcls table it compresses:
  the db fold-back + 553 overrides (630 entries = 29% of
  2,143) reaches **1,487,006, 1,280 units BELOW the full dcls
  table (1,488,286)**; the finer bases reach 1,488,276
  (10 below).  The margin is the negative-saving groups, where
  the folded decision beats the group's own dcls decision.
- The savings are concentrated: 36-50 overrides recover 50%
  of the fold-back gap, 113-195 recover 90%.
- Full-override pin: fold-back - total saving == dcls re-fit
  (machine-checked per base).
- Disclosure: WHICH groups have positive saving is itself a
  census fit (hindsight); the honest generalization
  measurement is K4 below.

### K4 position-split cross-validation (the headline)

Deterministic splits pid % 2 (7 families) and pid % 5 (5
families); tables fitted on train positions only, evaluated on
the held-out positions with the fallback chain family ->
(dm2) -> global train decision (fallback usage is recorded;
db/dm2 never fall back, dcls falls back on 828 mod2 pairs).
Held-out test-cost sums (route level, all 126,518 pairs over
the folds):

| family | mod2 test | mod2 gen-loss | mod5 test | mod5 gen-loss |
|--------|-----------|---------------|-----------|----------------|
| dbg    | 1,549,476 | 52,805        | 1,542,444 | 50,773 |
| db     | 1,561,083 | 32,106        | 1,556,224 | 31,514 |
| dbgw   | 1,561,845 | 66,501        | -         | - |
| full   | 1,570,049 | 80,736        | 1,561,853 | 79,718 |
| dbd    | 1,573,352 | 82,721        | 1,557,756 | 74,411 |
| dcls   | 1,630,212 | 149,383       | 1,608,526 | 141,051 |
| dm2    | 1,772,795 | 96,093        | -         | - |

- **The dcls advantage does NOT survive position-split CV**:
  in-sample dcls is the best family (1,488,286), out-of-sample
  it is the WORST sound family on both splits (mod2 1,630,212;
  mod5 1,608,526), with generalization loss 149,383 = 4.7x
  db's 32,106.  The in-sample ranking (dcls < full < dbd <
  dbgw < dbg < db) reverses out-of-sample (dbg < db < dbgw <
  full < dbd < dcls).
- **dbg is the best out-of-sample family on both splits.**
- Train-fitted cost >= test-fold re-fit is machine-checked per
  fold and family (lower bound); the per-fold re-fit sums are
  also reported.
- Deployment takeaway for the coordinator: fit the a-priori
  table at dbg (or db) granularity; the finer keys' in-sample
  gains are census overfit, and the remaining gap is exactly
  the D-content heterogeneity that the runtime certificate-
  candidate selection observes (consistent with K2392).

### dcls strategy vocabulary

The dcls table uses only 13 distinct one-route configs
(dominated by B=10^9, the full one-sided walk, on 1,468 of the
1,768 non-brute groups) and 28 distinct none-route configs
(dominated by Bnf=10^9 on 841), plus brute_all on 375 groups -
the deployed table is (key -> config-id) with a small
vocabulary.

## Verification

- Parts A..J verbatim: all published pins reproduce (the
  part-J menus db 2,554,209 / dbg 2,522,184 / dbw 2,544,252 /
  dbgw 2,521,029 / dbd 2,517,084 / full 2,515,795 /
  dcls 2,509,448, group counts, medians, brute-group counts,
  and both oracles 2,406,646 / 2,320,054).
- Part K pins: route counts 34,847/62,989/28,682; tight and eb
  oracle re-derivation; all seven part-J menu totals/groups/
  medians/brute_groups; refinement monotonicity (21 edges);
  fold-back >= re-fit per family; fold-back(dcls) == re-fit
  (dcls); exception full-override and curve monotonicity; CV
  lower bound per fold; route coverage checks.
- FOLDBACK_OK checks=15,244,125 failures=0.  Three runs
  byte-identical (run log sha256 8a6d11cc..., JSON sha256
  c8c86179..., stderr empty).  ~95 s/run.  stdlib only, no
  floats (int arithmetic only), no randomness beyond the
  disclosed fixed-seed LCG position generators.

## Epistemic status

All measurements are proof-accounting on the same disclosed
synthetic census; nothing here consumes verdicts or decides
any position's outcome.  The 11x11 empty board remains UNKNOWN.
The re-fit/fold-back/exception tables are census fits, not
universal constants.  The CV splits are positions of the SAME
synthetic census: the result measures transfer across
positions within this census and quantifies the overfit
disclosure; transfer to real df-pn positions requires the
mount (K2392 (a)/(c) remain open).  Part K does not repeat the
per-pair soundness checks of part J (identical walks, pinned
aggregates - disclosed above).
