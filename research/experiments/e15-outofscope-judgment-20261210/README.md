# e15-outofscope-judgment-20261210

E15: BigInt shared-cycle-algebra CF judgment machine for the 38 out-of-scope
branches (4*Delta' >= 2^53), plus full re-validation of the 57 in-scope
branches against the pinned e12.log. This is the first machine that judges
principal-ness of classes on branches whose discriminant exceeds the float64
safe range, using exact BigInt period algebra instead of per-class cycle walks.

## What the machine is

Per branch, every class is switched (phase A+B1) into its reduced CF state
(hp/hq, hit bookkeeping, per-prime mod-l transfer vectors). Classes whose
reduced entry states coincide share one cycle; the machine walks each
**distinct cycle once** in BigInt, matching all pending entry states during
the walk, and records events (|Q|=1 states), per-prime transfer matrices T,
event CP matrices, and 1024-step stride-prefix snapshots. Judgment is then
algebraic: v = CP_j * T^(k+wrap) * CP_pi^-1 * v_r evaluated per event per
prime, over a window of r + 2*lambda + 128. Constructions are pure BigInt
(e15ConstructAt) and are verified in-machine by four checks: the Pell equation
alpha^2 - D*gamma^2 = N, gcd(alpha,gamma)=1, the congruence alpha = z*gamma
(mod M), and aL | g*alpha.

Differential verification: for lambda <= 256 every class is judged both by
direct walk (e13CF semantics) and by the algebra path, and the two must agree
(diffAlg=0/N in the run logs). For 500000 >= lambda > 256 the first class of
each branch is additionally cross-verified by a direct walk (firstClsDirect).

## Provenance

`scripts/make_e15.py` regenerates `e15_outofscope_judgment.js` byte-identical
from the sha256-pinned `e11_corelock.js` (41291ee2, e11-corelock kit) and
`e13_block.js` (118281a6, e13-constructive-points kit), splicing e13 lines
1..382 (boundary asserted: line 381 closes e13CensusCat, line 382 is the
empty separator, line 383 starts S7a) ahead of `e15_block.js` +
`e15_main.js` + `e15_sections.js`. The prefix re-runs e11's S0-S6 verbatim
(all 8 input blob pins, census reproduction, core-lock, point-level checks;
E11_TOTAL_BAD=0) and provides the e13 machinery and the pinned e12.log rows.

Run protocol (this session, ~200 s per run):

```
NODE_NO_WARNINGS=1 node scripts/e15_outofscope_judgment.js <input_dir_with_the_8_pinned_inputs>
```

run1 == run2 byte-identical (sha256 9a014fd6..., 34,216 B each), exit 0 x2,
E15_TOTAL_BAD=0.

## Results

### S1: in-scope re-validation (57 branches)

57/57 branches reproduce the pinned e12.log machine columns exactly:
classes, DEAD, live, hardFpp, D2, D3, boundD3, principal-live, census
main/flip/both/neither, unrealized-live, unresolved=0. Internal sums: exact
neither 412 (e12: 412), boundD3 5032 (e12: 5032).

**Erratum (carried over from e14, here made explicit in the log line): the
e12 `cycle` column is NOT the machine's max cycle length.** For
pos(12385,109) the e12 row says cycle=1273422 while the true per-branch cycle
census is {635311, 636773, 1270614, 1273422} over 1296 classes (4 distinct
cycles, matched in 1.6 s of BigInt walking); e13CF itself returns lam=26 for
the pos(37,1) class-0 calibration where e12 says cycle=14. The e12 cycle
column corresponds to a sqrt(D)-period-like quantity (often 2x the largest
reduced-cycle lambda, sometimes other multiples) and is not compared by S1.
All *machine* columns match on all 57 branches.

### S2: wave-1 out-of-scope judgment (13 branches)

Selected by the session lambda measurements (data/lambda-measurements.jsonl):
the 13 out-of-scope branches with representative-class lambda <= 1.5M.
7560 classes judged, unres=0, diffAlg=0 everywhere, boundD3 2440 -> exact
neither 68, constructions 33 (125 skipped: firstPrimHit > 25000 cap, kept as
bound). Per branch (pl = principal-live, census main/flip/both/neither):

| branch | classes | boundD3 | pl | neither | maxlam | constr |
|---|---|---|---|---|---|---|
| neg(33973,17876) | 432 | 114 | 1 | 0 | 22 | 1 |
| neg(46804,28013) | 594 | 204 | 1 | 0 | 32 | 1 |
| pos(21865,3074) | 81 | 24 | 1 | 0 | 24 | 1 |
| neg(13108,9113) | 198 | 36 | 10 | 4 | 3650 | 10 |
| neg(10996,7877) | 252 | 54 | 7 | 0 | 51436 | 2 |
| neg(24373,12356) | 1296 | 486 | 21 | 14 | 240124 | 3 |
| pos(28225,1261) | 1296 | 400 | 18 | 6 | 339820 | 1 |
| neg(8465,8356) | 594 | 204 | 30 | 18 | 439764 | 4 |
| pos(53954,5017) | 162 | 4 | 4 | 0 | 681414 | 1 |
| neg(67076,46693) | 144 | 18 | 3 | 0 | 827164 | 2 |
| pos(53353,1405) | 1782 | 688 | 20 | 4 | 1314868 | 3 |
| neg(36037,18721) | 135 | 48 | 2 | 0 | 1313790 | 2 |
| pos(10933,3265) | 594 | 160 | 40 | 22 | 1464192 | 2 |

Nine explicit neither-point certificates (branch, class#, g, z, alpha, gamma,
firstPrimHit) are printed in the run logs with hundreds-to-thousands of
digits; each satisfies the four in-machine checks and is independently
re-checkable from the printed values alone.

### S3: neither-orbit bound arithmetic

neither-orbit (class-level) bound: 20432 -> **18060** = e12 judged-57 exact
neither 412 + wave-1 exact neither 68 + kept boundD3 17580 on the 25
remaining unjudged out-of-scope branches. (The e12-era decomposition was 412
+ 20020 over 38 unjudged branches.)

## Data files (session measurements, not part of the run1/run2 artifact)

- `data/out-of-scope-38-branches.jsonl`: all 38 out-of-scope branches
  (4*Delta' >= 2^53), D-ascending, with per-branch hardFpp/D2/D3/boundD3/
  nLive from the e11 dump (95/95 bound match, E11_TOTAL_BAD=0). boundD3 sum
  = 20020, matching e12.log line 156.
- `data/lambda-measurements.jsonl`: representative-class CF period lambda
  per branch, measured this session by a deterministic step-cap BigInt walk
  (feas4 method: walk the reduced CF until state recurrence; ~10M steps/s).
  29 branches attempted, 28 measured (lambda 5 .. 171,635,415), 1 timeout
  (pos(2062141,205), lam=-1). NOTE: these are representative-class periods;
  the per-branch maxlam in the run logs (max over all classes' cycles) is a
  different and generally larger quantity (e.g. neg(24373,12356): measured
  239365, maxlam 240124).
- Session observation (probe_mu): all probed classes enter the reduced
  state within mu <= 2 steps after the switch, motivating the shared-cycle
  design (per-branch BigInt walking cost is a few distinct cycles, not one
  walk per class).

## Scope and status

- Wave-1 covers 13 of 38 out-of-scope branches; 25 remain unjudged (kept
  boundD3 17580). The 9 deepest (D up to 3.2e28, e.g. neg(17305348,12046613))
  have representative lambda unmeasured or > 1.5M and are future waves.
- 11x11 empty-board outcome: UNKNOWN. This kit changes no verdict; verdicts
  are NOT consumed; WIN/LOSS adjudication is chain-owner-only. pn/dn and
  solved counts are not distances or outcomes.
- check.py/build.py not run (no repo checkout in this environment; standing
  disclosure). Author computer unreachable this session.
