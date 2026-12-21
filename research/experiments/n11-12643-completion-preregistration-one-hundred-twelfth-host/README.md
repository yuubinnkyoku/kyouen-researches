# n11 112th host (audit-only), kit 3: falsifiable pre-registration for the 12643 completion (rows 529-544)

Experiment date: 2026-12-04. Long-term lane, 112th host execution,
third kit of the session. Profile identical to hosts 104-111:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

Run-order candidate 1 (rows 529-544, closing class 12643) has NO
measured thirds: the ledger carries a single heuristic transfer
constant for all 16 rows. Kit 2 of this session therefore could
not pre-register a battery total for it. This kit registers what
IS falsifiable before any measurement host runs, so that after
this session every one of the five run-order candidates has a
published, falsifiable pre-registration (candidates 2/3/4: kit 2
totals; candidate 5: the 108th's 16513 total; candidate 1: this
kit).

1. **Input integrity**: 11/11 git blob sha1 checks (the 111th
   fetch-back list re-verified by kit 2 this session, plus the
   99th frontier file and the recovered 12643 premeasure,
   corroborated by the connector).
2. **Model rebuild from raws**: 36 clean pairs, OLS
   1.1229/-0.01657, LOO envelope 0.0191 (published values
   reproduced; same raws as kits 106-112).
3. **12643 class history assembled and cross-verified**: 37
   thirds (rows 492-528; the 5 capped rows resolved at 30M with
   A/B node-identical reruns). The recovered premeasure CSV
   agrees with the 95th/97th artifacts on all 22 clean overlap
   rows; the one capped overlap row (504) legitimately differs
   (recovered = 15M cap value, history = 30M resolution) and is
   asserted as such. r529's recovered single-pass third
   10,897,398 ranks 30/37 (81st percentile, consistent with the
   108th's p81 watch-flag note).
4. **Heuristic provenance closed**: the ledger's transfer
   constant HEURISTIC:4915606 IS r522's measured third (both the
   97th results CSV and the recovered premeasure say so); the
   ledger's pred_gate 4,264,780 equals the rebuilt model's
   fit(4915606); the constant sits at rank 16/37 of the class
   history, below the median 5,714,857.
5. **Row anchoring**: all 16 rows agree on key/hi/legal/s5/class
   across the 106th ledger, the 97th facts and the 99th frontier
   inputs (0 mismatches; all fresh, in_chain_r528end=0).
6. **Distributional pre-registration (exchangeability
   bootstrap)**: treating the 15 unknown thirds (530-544) as
   exchangeable draws from the 37-row class history (with
   replacement, 2000 trials, three RNG algorithms - MT seed 110,
   hand-rolled LCG64, SplitMix64), the 16-row all-decisive
   model-expected total sum_i fit(third_i) is predicted:
   - r529 third known (10,897,398 -> fit 9.31M);
   - P5-P95 [76.9M, 127.9M] (MT; LCG64/SplitMix64 within a few M);
   - **falsification outside [67.5M, 143.3M] (P0.5-P99.5)** -
     this falsifies the exchangeability assumption (or a
     transcription), never a verdict;
   - contrast: the ledger's heuristic-constant total would be
     16 x 4,264,780 = 68.2M; the transfer constant sits below the
     class median, so the exchangeability band sits higher. Both
     are planning numbers only.
7. **Cap-count pre-registration**: the class history has 5/37
   thirds above the 15M cap (p=0.1351); for the 15 fresh thirds
   X ~ Binomial(15, p): E[X]=2.03, P(X>=6)=0.0102. **Band [0, 5]
   capped rows among 530-544; 6 or more falsifies the
   exchangeability assumption.** Plan ~2 x 30M third escalations.
8. **r529 determinism checkpoint**: the recovered value is
   single-pass (A only, B missing); the 97th precedent is 9/9
   fresh pairs (520-528) reproducing recovered values
   node-identically. **A fresh r529 third pair must be A=B AND
   equal 10,897,398 exactly**; any deviation falsifies
   engine/chain-state identity and the run must stop and
   re-anchor before any row is scored.
9. **Conditional scoring rule (post-measurement, identical in
   form to kit 2)**: per row with measured third t_i, the gate
   4-pass total must lie within fit(t_i) x (1 +/- 0.0191); any
   decisive subset's total within [sum fit(t_i) +/- 2 x 0.0191 x
   sum t_i]; capped/INDET rows are excluded from the subset sum,
   not scored.
10. **Negative controls**: A (tampered frontier-vs-ledger key), B
    (tampered r522 third breaking the two-artifact provenance),
    C (tampered r529 checkpoint value), D (tampered ledger legal)
    all fire.

## Verdict-neutral statement

Everything pre-registered above is a falsifiable planning
prediction about df-pn bookkeeping; it is not evidence about any
verdict. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/scripts/prereg-12643-completion-one-hundred-twelfth-host.py <repo_root>
```

Inputs are blob-verified before analysis (11 git blob sha1
checks). Output: `output/prereg-12643-completion.txt` (md5
`9c5fb506bd4e35dfe73c1c30585201b5`), deterministic across runs.
Session verifications are recorded in `output/audit-logs.txt`.
