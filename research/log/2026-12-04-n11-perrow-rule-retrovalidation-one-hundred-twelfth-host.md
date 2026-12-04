# 2026-12-04 n11 112th host kit 5 (audit-only): retrospective out-of-sample validation of the per-row and decisive-subset scoring rules

Host: 112th long-term-lane execution, fifth kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API).
Session-start HEAD `cc205fd2`; kit 1 at `c50cb407`; kit 2 at
`d89bd1df`; kit 3 at `8a84804f`; kit 4 at `c0a4fab8`.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

Kits 2 and 3 pre-registered the scoring instrument for the upcoming
gate-battery measurements in two layers: the per-row conditional band
(gate in [fit(t_i) - env*t_i, fit(t_i) + env*t_i], env = the 36-pair
LOO envelope 0.0191) and the decisive-subset total rule (sum(g) in
[point - env*sum(t), point + env*sum(t)], falsification outside the
2x band, capped/INDET rows excluded). Kit 4 validated kit 3's
exchangeability bootstrap on the 95th-to-97th wave structure of the
12643 class; this kit validates the OTHER two registered rules on the
same published wave-to-wave data, published as
`research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/`
(script md5 `e67a6e22`, output md5 `556e6f63`, 38 lines, deterministic,
FAILURES: 0):

1. **Input integrity**: 8/8 git blob sha1 checks (same input set as
   kits 3-4); full instrument rebuilt from raws (OLS 1.1229/-0.01657,
   envelope 0.0191); 97th-wave thirds cross-anchored against the
   recovered premeasure on all 9 rows.
2. **History-only refit** (the out-of-sample instrument): 95th-wave
   clean pairs only, 23 pairs (rows 492-519 with third < 15M; the k18
   calibration pair and the 97th-wave winrows excluded as not
   95th-wave 12643 rows). OLS 1.1385/-0.01759, history-only LOO
   envelope_h 0.0192. Parameter drift vs the full fit moves the 9-row
   point by only 0.02M (0.04%).
3. **Per-row rule retro-test**: **9/9 fresh rows INSIDE the
   history-only band**; worst fresh relative residual 0.0116 = 61% of
   envelope_h (the band is not vacuously wide on these rows).
4. **Decisive-subset total rule retro-test**: **actual 47.03M INSIDE
   the envelope band [45.93M, 48.03M] and the falsification band
   [44.88M, 49.08M]** (history-only fit and envelope). Reference test
   against the published envelope 0.0191 (in-sample for the
   constant): also INSIDE. Consistency note: kit 4's 47.00M is the
   model-expected total, this kit's 47.03M is the measured gate sum;
   they agree to 0.06%.
5. **Negative controls**: A (+20% gate tamper on the largest fresh row
   -> per-row OUT, total outside the envelope band but inside the
   falsification band - the registered two-layer division of labor),
   B (5% history gate tamper -> refit and envelope move), C (x1.5
   fresh-third transcription error under the cap -> per-row OUT and
   total outside the envelope band) all fire.
6. **Honest scope note**: a third error large enough to trip the 15M
   cap removes the row from the decisive subset BY DESIGN; detecting
   such errors is the measurement layer's job (pair A/B verification,
   the r529 determinism checkpoint), not the scoring layer's.

## What this does and does not mean

This validates the RULES (the per-row conditional band and the
decisive-subset total band) retroactively, not any future prediction.
The 96th host could have run exactly this instrument before the 97th
wave was measured. It does not measure anything new and does not
consume any verdict; 9 rows is a small sample, so this shows
out-of-sample credibility, not a bound on the misfire probability. The
11x11 empty board remains UNKNOWN.

## Next candidates (measurement host pending, run order unchanged)

1. 529-544 measurement (12643 completion; r529 checkpoint 10,897,398;
   exchangeability band [67.5M, 143.3M] - method retro-validated by
   kit 4; cap-count band [0, 5]; per-row and total scoring rules
   retro-validated by this kit).
2. 13758 gate battery 50 rows (r580 checkpoint; total band
   [244.6M, 255.7M], falsification [239.1M, 261.3M]).
3. 14103 WIN 11 rows (total band [113.4M, 118.6M], falsification
   [110.8M, 121.2M]).
4. 14103 LOSS + fresh 648/650 (40-row total band [236.8M, 247.6M],
   falsification [231.4M, 253.0M]).
5. 16513 651-703 (108th total [264M, 414M]; >414M falsifies the
   transcription).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.**
