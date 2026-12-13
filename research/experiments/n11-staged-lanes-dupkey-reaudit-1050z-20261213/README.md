# n11 staged-lanes dupkey/pin-prose third-party re-audit (1050Z, 2026-12-13)

Systematic re-audit of the duplicate-key and pin-obligation prose of
ALL staged-not-launched n11 lanes (classes 4725 / 6239 / 8247 / 8816 /
10237 / 14102 / 7948), applying the 8522-staging lesson (a ledger-only
partner lookup misses battery-measured rows; the raw-done snapshot must
be checked too). Motivation: these seven stagings predate that lesson;
a missed ARMED pin would surface only at lane completion, wasting a
full lane run. Read-only; no lane file touched.

## Method

Independent re-derivation of every segment's full dup structure from
the pinned probe-worklist.csv
(202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa),
then partner-status determination from BOTH sources (0830z census
ledger parts AND raw-done snapshot) plus byte-level partner raw
checks on the knowledge mount. stdlib only; single deterministic
script, transcript published verbatim.

## Result: ALL SEVEN STAGINGS ACCURATE (no missed pins, no wrong statuses)

- 4725 (rows 2332-2387): dups r2377=r363 (backward, cache-sourced
  WIN(1) via r544end.cache, snapshot 0 battery raws -> first-battery
  rule correct) + r2380=r7038 (forward, unmeasured). Legal 82-103,
  hi0=41. CLAIMS CONFIRMED.
- 6239 (rows 2444-2499): r2464=r1430 (backward ARMED: 167th-class5160
  gate WIN(1) @3,826,299 + third 1 @4,445,847 pair-identical, verified
  in snapshot AND mount raws) + r2468=r3627, r2499=r2560 (forward,
  unmeasured; the r2499/r2560 MUTUAL pair spans the 6239/8247 staged
  pair exactly as claimed). CLAIMS CONFIRMED.
- 8247 (rows 2556-2611): r2558=r1415 (backward ARMED: gate WIN(1)
  @4,318,696 + third 1 @5,010,375 pair-identical) + r2560=r2499
  (MUTUAL) + r2580=r3646 (forward, unmeasured). CLAIMS CONFIRMED.
- 8816 (rows 2612-2667): r2653=r128 (backward, cache-sourced LOSS(2)
  via r544end.cache, snapshot 0 battery raws -> the r2653=r128
  first-battery/corroboration framing stands) + r2651=r5494,
  r2667=r12397 (forward, unmeasured). Legal 78-103, hi0=0.
  CLAIMS CONFIRMED.
- 10237 (rows 3060-3115): r3087=r1515 (backward ARMED: 169th-class14743
  gate LOSS(2) @6,064,545 + third 2 @6,931,559 pair-identical) +
  6 forward unmeasured (r3064=r11063, r3065=r12981, r3067=r17433,
  r3073=r4772, r3093=r63237, r3101=r18018). CLAIMS CONFIRMED.
- 14102 (rows 3284-3339): r3338=r634 (backward, GATE-ONLY pin:
  143rd-asm-14103 result=2 @7,230,832 @15M re-read from
  results-gate-14103.csv row 634; no third pin exists, exactly as
  claimed) + r3293=r26286 (forward, unmeasured). CLAIMS CONFIRMED.
- 7948 (rows 4535-4591, 57 rows): r4535=r246 (backward,
  cache-sourced LOSS(2) via r544end.cache, snapshot 0 battery raws)
  + 8 forward unmeasured group-dups incl. two 3-way keys
  (r4538=r6063=r24825, r4546=r6440=r24961). Legal 78-104, hi0=29.
  CLAIMS CONFIRMED.

Cross-cutting confirmations: every dup row and partner class/key in
the seven READMEs matches the worklist re-derivation exactly; the
three cache-sourced partners (r363/r128/r246) have NO battery raws in
the snapshot (so "no node-exact pin possible" is correct); the three
battery-measured partners (r1430/r1415/r1515) are ABSENT from the
census ledger (battery rows live only in the snapshot -- the exact
inverse asymmetry of the 8522 lesson, both directions now
machine-observed); the 14102 gate-only pin source CSV row matches.

## Verdict

The launch pipeline's staged lanes are safe to launch in any order
the coordinator chooses. Pin obligations at measurement time:
- 6239 r2464: reproduce WIN 1 @3,826,299 gate / 1 @4,445,847 third
- 8247 r2558: reproduce WIN 1 @4,318,696 gate / 1 @5,010,375 third
- 10237 r3087: reproduce LOSS 2 @6,064,545 gate / 2 @6,931,559 third
- 14102 r3338: reproduce gate 2 @7,230,832 @15M (gate only; third is
  a NEW two-impl measurement)
- 4725 r2377 / 8816 r2653 / 7948 r4535: first battery measurement,
  corroborate-or-flag vs the cache verdicts WIN(1) / LOSS(2) /
  LOSS(2) respectively.

## Epistemic status

Standard 11x11 empty board remains UNKNOWN. No verdict consumed
anywhere; all values above are adoption-pending scratch battery
values or inherited cache verdicts; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention).
Scheduled task; user's computer not reachable.
