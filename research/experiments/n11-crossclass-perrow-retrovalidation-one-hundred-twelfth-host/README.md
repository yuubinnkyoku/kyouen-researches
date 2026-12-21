# n11 112th host (audit-only), kit 6: cross-class, out-of-wave test of the per-row rule on the published 13758-class gate measurements

Experiment date: 2026-12-04. Long-term lane, 112th host execution,
sixth kit of the session. Profile identical to hosts 104-111:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

Kits 2-3 will score the 13758 gate battery (50 rows) with a ratio
model fitted mostly on 12643-class pairs. Kit 5 validated the
per-row rule out-of-sample within the 12643 class (95th-wave fit,
97th-wave actuals, 9/9 inside). The published record also contains
FOUR 13758-class rows whose gates were measured apart from the
model pool:

- r580, measured by the 95th host in the gate segment
  (492-519-plus-580): contemporaneous with the history wave but a
  different class;
- r574, r582, r585, the 97th-host winrows gate kit: measured in a
  later wave, never in the model pool. r574's third is
  18,493,080 > 15M (a 30M-budget row), so it is the one published
  test point of the per-row rule on an above-cap-third row - the
  configuration the battery scoring will face on rows like r597
  (t = 15,109,428).

This kit scores all four against the same history-only instrument
as kit 5 (OLS on the 95th-wave 12643 clean pairs only, 23 pairs,
envelope_h 0.0192), i.e. the strictest available out-of-sample,
cross-class configuration. It validates transfer credibility, not
the registered battery numbers (those use the full 36-pair fit
and are unchanged).

## Result (FAILURES: 0, deterministic)

- **Cross-class per-row test: 4/4 INSIDE the history-only band**
  (r580 |rel| 0.0001, r574 0.0109, r582 0.0017, r585 0.0014);
  worst residual 0.0109 = 57% of envelope_h.
- r574 is the first published test of the per-row rule on an
  above-cap-third row (third 18,493,080 > 15M, outside the model
  pool, a pure prediction target): INSIDE.
- Full-fit reference (the registered instrument): all 4 rows
  INSIDE as well.
- r580 checkpoint cross-reference: the history-only fit predicts
  2,208,151 vs the measured 2,208,019 (+0.006%); the registered
  full-fit prediction was 2,206,495 (+0.069%); both inside the
  registered checkpoint band [2158498, 2254493].
- Negative controls: A (+20% gate tamper on r574 -> OUT), B (5%
  history gate tamper -> refit moves to OLS 1.1883/-0.02070 env
  0.0472), C (halved r574 third, a transcription error landing
  under the cap -> measured gate far outside the band) all fire.
- Input integrity: 8/8 git blob sha1 checks (same input set as
  kits 3-5); full instrument rebuilt from raws (OLS
  1.1229/-0.01657, envelope 0.0191); history-only refit identical
  to kit 5 (OLS 1.1385/-0.01759, envelope_h 0.0192).

## What this does and does not mean

This validates the per-row rule's TRANSFER credibility across
class and wave, on the four published 13758-class gate
measurements. It does not measure anything new, does not consume
any verdict, and does not change any registered battery number.
Four rows is a small sample and r574 is a single above-cap-third
test point; the rules' misfire probability on the battery is not
bounded by this kit. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host/scripts/crossclass-perrow-retrovalidation-one-hundred-twelfth-host.py <repo_root>
```

Output: `output/crossclass-perrow-retrovalidation.txt` (md5
`a4f78ae72c7fd3ff28b471372c7d0755`), deterministic across runs.
Session verifications are recorded in `output/audit-logs.txt`.
