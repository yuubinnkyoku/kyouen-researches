# n11-staged-front-0720z-20261215 (STAGEFRONT, K2388 kit)

Long lane 0720z session, 2026-12-15. Closes K2387 next-tasks (b) and
(c) by reusing the K2387 kit (route_front.py) parts A/A5/B/C/D/E
verbatim (all published pins reproduce) and adding parts F and G.
Same census as K2370/K2378/K2381/K2384/K2387: 229 synthetic
positions, identical generators and LCG constants, 568,836 pairs,
126,518 level-1-UNRESOLVED.

## What this kit measures

- **STAGED-K (K2387 next-task (c))**: the ONE-route sublist walk and
  the NONE-route full walk are re-run with a per-eval
  cumulative-cost trace (probes+evals+bchecks after each D point).
  The staged-k rule walks until the k-th D point on the walked
  side(s); if the walk resolves (closure / BAND-FINAL certification
  / list exhaustion) at or before the k-th D point it takes that
  resolution, otherwise it abandons and brutes (sound: brute is the
  ground truth; no unresolved pair is ever given a verdict by the
  abandoned walk).  k grid: 1,2,3,4,6,8,12,16,24,32,48,64,inf.
- **PER-DM2 ADAPTIVE (K2387 next-task (b))**: dm2 = |D|-2 is
  constant within a position and known a priori.  Per dm2 value the
  configuration chooses brute-all (skip the 2 btest units) or
  btest + per-route strategy (route brute / scan16+brute / staged-k
  / unit budget B / full walk).  This family contains the published
  early-brute best (G0=24, B1=64, B2=24) as a special case, so its
  optimum is <= 2,848,753 by construction (machine-checked).
- **PER-(DM2, D2-BUCKET) ADAPTIVE (part G)**: adds the a-priori
  pair feature d^2 (bucketed at 4/8/16/32/64/128/inf), giving 77
  (dm2, bucket) groups; the same per-group strategy choice.
- **TIGHTENED ORACLES**: per-pair hindsight lower bounds over the
  families {brute, full walk, scan16+brute, staged-k, budget-B}
  with and without the always-paid btest.

## Headline numbers (cost units: probe/eval/bcheck/btest = 1)

- **New best sound configuration: per-(dm2, d2-bucket) adaptive
  2,618,054 = 5.07% of naive**, 230,699 (8.1%) below the published
  best early-brute 2,848,753 (5.52%).  Per-dm2 alone: 2,761,819 =
  5.35%.  All configurations here are sound (every unresolved pair
  ends resolved by certificate, walk resolution, or brute).
- **Staged-k is dominated (honest negative result, (c))**: ONE
  staged-k is monotone decreasing in k and never beats the full
  walk (k=1: 1,006,827 ... k=48: 854,554, full walk 853,848); NONE
  staged-4 = 1,010,328 beats full walk (1,541,607) and brute
  (1,542,571) but loses to the unit budget (G=24,B=24) = 850,283.
  The unit budget B remains the better parameterization.
- **Closure-event census (new structural fact)**: ONE-route
  closures are 56,252/56,463 = **99.6% at the first unknown-side
  D point** (mean cost 5.02 units), all within event 5; NONE-route
  closures never happen at event 1 (both sides needed), 53.2% at
  event 2, 87.0% by event 4, tail to event 31.
- **STAGED-NORACLE (proposition, machine-checked)**: for every
  pair, staged-k and budget-B costs are >= min(dm2, full walk
  cost), so the per-pair oracle over the extended family equals
  the published oracle3 exactly: **2,458,193 = 4.76%** (btest
  always paid).  New early-brute per-pair oracle (btest optional):
  **2,369,779 = 4.59%**.
- **Per-position hindsight oracle: 2,713,002** - per-dm2 alone
  (2,761,819) already captures 48,817-of-the-remaining position
  level adaptivity; the per-(dm2,bucket) rule goes below it
  (pair-level a-priori features beat position-level hindsight).

## Configuration table (part F/G)

| configuration | total | % of naive |
|---|---|---|
| naive | 51,612,288 | 100% |
| published best early-brute (K2387) | 2,848,753 | 5.52% |
| static staged (G,k) best | 2,967,966 | 5.75% |
| early-brute staged best (G0=24) | 2,959,398 | 5.73% |
| per-dm2 adaptive | 2,761,819 | 5.35% |
| **per-(dm2, d2-bucket) adaptive** | **2,618,054** | **5.07%** |
| per-position hindsight oracle | 2,713,002 | 5.26% |
| per-pair oracle (btest-always) | 2,458,193 | 4.76% |
| per-pair oracle (early-brute) | 2,369,779 | 4.59% |

Per-dm2 chosen strategies (census-fitted, disclosed): brute-all
for dm2 <= 10; ONE B=24/48/96/64 by dm2; NONE brute (22) /
scan16+brute (34) / B=24..96 / k=6 (83) / B=128 (95+).  The
per-(dm2,bucket) table (77 groups, median 1,265 pairs) is in the
JSON.  **These fitted choices are census-dependent measured
values, not universal constants**; on large-domain df-pn positions
(dm2 > 139 crossover, K2384) the walk side only becomes more
favorable.

## Verification

STAGEFRONT_OK checks=4,719,084 failures=0. Three runs
byte-identical (run logs sha256 74ab8741..., JSON sha256
beeca673...), stderr empty, ~22.6 s/run, stdlib only, no floats in
the accounting (int + Fraction; display-only integer division),
deterministic (fixed-seed LCG, disclosed constants). All published
K2370/K2378/K2381/K2384/K2387 pins reproduce in the verbatim
parts A/A5/B/C/D/E; part F cross-checks: traced walk totals ==
published walk counters per route (probes/evals/bchecks/closed/
certified/exhausted), staged k=inf == full walk, per-pair scan16
sums == published one/none cost_at_k[2] + unclosed_dm2_at_k[2],
(G=10,B=64) ONE and (G=24,B=24) NONE reproduced from the
per-dm2 budget accumulators, early-brute G0=24 (B 64/24) route
total reproduced (1,827,591), G=inf == brute-only residue
(9,118,357), per-dm2 adaptive <= published early-brute best,
per-(dm2,bucket) <= per-dm2, per-position oracle <= per-dm2,
tightened oracle <= published oracle (equality, STAGED-NORACLE),
group counts == unresolved.

## Files

- scripts/stage_front.py: the kit (K2387 kit verbatim + traced
  walks + parts F/G; single standalone script).
- output/stagefront-log.json: full log (parts a/a5/bc/d/e/f,
  per-position rows, 40 trace samples, per-dm2 and
  per-(dm2,bucket) tables).
- output/run{1,2,3}.{log,err}: three runs.

## Disclosure

- The 11x11 empty board remains UNKNOWN; this kit measures
  certificate machinery on synthetic positions only (same
  disclosed position families as K2370/K2378/K2381/K2384/K2387).
- The per-dm2 / per-(dm2,bucket) strategy tables are fitted on this
  census (229 positions); they are a-priori applicable (dm2 and
  d^2 are known before any walk) but the fitted optima are
  census-dependent.  11 of the 77 bucket groups have < 100 pairs
  (all small-dm2 groups that choose brute-all anyway).
- check.py / build.py not run (no repo checkout; long-lane
  convention). verdicts not consumed.
- K2388 is a provisional number confirmed free at push time.
