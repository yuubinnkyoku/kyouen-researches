# n11 112th host (audit-only), kit 5: retrospective out-of-sample validation of the per-row and decisive-subset scoring rules

Experiment date: 2026-12-04. Long-term lane, 112th host execution,
fifth kit of the session. Profile identical to hosts 104-111:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

Kits 2 and 3 pre-registered the scoring instrument for the
upcoming gate-battery measurements in two layers:

- per-row rule: measured gate g_i must lie in
  [fit(t_i) - env*t_i, fit(t_i) + env*t_i], where fit is the
  ratio-model OLS on clean pairs (a = 1.1229, b = -0.01657) and
  env = 0.0191 is the 36-pair LOO envelope;
- decisive-subset total rule: sum(g_i) in [point - env*sum(t_i),
  point + env*sum(t_i)] (envelope band), falsification outside
  [point - 2*env*sum(t_i), point + 2*env*sum(t_i)]; capped/INDET
  rows are excluded from the decisive subset.

Kit 4 validated the exchangeability bootstrap (kit 3's total-band
method) on the 95th-to-97th wave structure of the 12643 class.
This kit validates the OTHER two registered rules on the same
published wave-to-wave data: the model is refit on the 95th-wave
clean pairs ONLY (23 pairs, rows 492-519), a history-only LOO
envelope is computed, and both rules are replayed against the
97th-wave actuals (rows 520-528, all clean, so the decisive
subset is all 9 rows). The 96th host could have run exactly this
instrument before the 97th wave was measured; the 97th-wave
measurement predates this analysis. It is a genuine
retrospective out-of-sample test of the RULES.

## Result (FAILURES: 0, deterministic)

- History-only refit (23 clean pairs): OLS 1.1385/-0.01759, LOO
  envelope_h 0.0192. Parameter drift vs the full 36-pair fit
  moves the 9-row point by only 0.02M (0.04% of the point).
- **Per-row rule: 9/9 fresh rows INSIDE the history-only band**
  [fit_h(t_i) - env_h*t_i, fit_h(t_i) + env_h*t_i]; worst fresh
  relative residual 0.0116 = 61% of envelope_h (the band is not
  vacuously wide on these rows).
- **Decisive-subset total rule: actual 47.03M INSIDE the envelope
  band [45.93M, 48.03M] and the falsification band
  [44.88M, 49.08M]** (history-only fit and envelope). Reference
  test against the published envelope 0.0191 (in-sample for the
  constant): also INSIDE.
- Negative controls: A (+20% gate tamper on the largest fresh row
  -> per-row OUT, total outside the envelope band but inside the
  falsification band - the registered two-layer division of
  labor), B (5% history gate tamper -> refit and envelope move -
  the instrument reads the history bytes), C (x1.5 fresh-third
  transcription error, under the cap -> per-row OUT and total
  outside the envelope band) all fire.
- Honest scope note: a third error large enough to trip the 15M
  cap removes the row from the decisive subset BY DESIGN;
  detecting such errors is the measurement layer's job (pair A/B
  verification, the r529 determinism checkpoint), not the scoring
  layer's.
- Input integrity: 8/8 git blob sha1 checks (same input set as
  kits 3-4); full instrument rebuilt from raws (OLS
  1.1229/-0.01657, envelope 0.0191); the 97th-wave thirds are
  cross-anchored against the recovered premeasure on all 9 rows.

## What this does and does not mean

This validates the RULES (the per-row conditional band and the
decisive-subset total band) retroactively, not any future
prediction: it shows the registered scoring instrument had
out-of-sample credibility on the one published wave-to-wave test
the 12643 class affords. It does not measure anything new, does
not consume any verdict, and does not show the rules cannot
misfire later (9 rows is a small sample). The 11x11 empty board
remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-perrow-rule-retrovalidation-one-hundred-twelfth-host/scripts/perrow-rule-retrovalidation-one-hundred-twelfth-host.py <repo_root>
```

Output: `output/perrow-rule-retrovalidation.txt` (md5
`556e6f6311591b0fcb0c1bf4df4fa329`), deterministic across runs.
Session verifications are recorded in `output/audit-logs.txt`.
