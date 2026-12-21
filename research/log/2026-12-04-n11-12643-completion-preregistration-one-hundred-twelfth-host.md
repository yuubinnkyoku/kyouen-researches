# 2026-12-04 n11 112th host kit 3 (audit-only): falsifiable pre-registration for the 12643 completion (rows 529-544)

Host: 112th long-term-lane execution, third kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API).
Session-start HEAD `cc205fd2`; kit 1 published at `c50cb407`; kit 2
published at `d89bd1df`.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

Run-order candidate 1 (rows 529-544, closing class 12643) has no
measured thirds - the ledger carries one heuristic transfer constant
for all 16 rows - so kit 2's total pre-registration does not apply.
This kit registers what IS falsifiable before any measurement host
runs, published as
`research/experiments/n11-12643-completion-preregistration-one-hundred-twelfth-host/`
(script md5 `6ebe4188`, output md5 `9c5fb506`, deterministic,
FAILURES: 0). After this session **all five run-order candidates have
published falsifiable pre-registrations** (candidates 2/3/4: kit 2
totals; candidate 5: the 108th's 16513 total; candidate 1: this kit).

1. **Input integrity**: 11/11 git blob sha1 checks (111th fetch-back
   list re-verified by kit 2; frontier file `cb833b56` and recovered
   12643 premeasure `dd1e95c5` connector-corroborated this host).
2. **Model rebuild from raws**: OLS 1.1229/-0.01657, LOO envelope
   0.0191 (kit 2's envelope definition, published values
   reproduced).
3. **Class history cross-verified**: 37 thirds (492-528; 5 capped
   rows at 30M, A/B node-identical). Recovered premeasure agrees on
   all 22 clean overlap rows; the one capped overlap row (504) is
   asserted as the legitimate 15M-vs-30M pair (15000001/17033104).
   r529's single-pass 10,897,398 ranks 30/37 (81st percentile,
   consistent with the 108th's p81 note).
4. **Heuristic provenance closed**: HEURISTIC:4915606 IS r522's
   measured third (both artifacts); ledger pred_gate 4,264,780 ==
   fit(4915606); cond_ratio 0.8676 == model ratio; the constant
   sits at rank 16/37, below the class median 5,714,857.
5. **Row anchoring**: 16 rows, 0 mismatches on key/hi/legal/s5/class
   across ledger/facts/frontier; all fresh (in_chain_r528end=0).
6. **Distributional pre-registration (exchangeability bootstrap,
   3 RNG algorithms, 2000 trials each)**: 16-row all-decisive
   model-expected total sum fit(third_i) predicted [76.9M, 127.9M]
   (P5-P95, MT; LCG64/SplitMix64 agree to a few M); **falsification
   outside [67.5M, 143.3M] (P0.5-P99.5)** - falsifies the
   exchangeability assumption (or a transcription), never a
   verdict. Contrast: the ledger's heuristic-constant total 16 x
   4,264,780 = 68.2M sits below the band because the transfer
   constant is below the class median; both are planning numbers.
7. **Cap-count pre-registration**: 5/37 history thirds above 15M
   (p=0.1351); X ~ Binomial(15, p), E[X]=2.03, P(X>=6)=0.0102;
   **band [0, 5] capped rows among 530-544, 6+ falsifies
   exchangeability**; plan ~2 x 30M third escalations.
8. **r529 determinism checkpoint**: fresh third pair must be A=B
   AND exactly 10,897,398 (97th precedent: 9/9 fresh pairs
   reproduced recovered values node-identically); deviation
   falsifies engine/chain-state identity and stops the run.
9. **Conditional scoring rule (kit-2 form)**: per row
   fit(t_i) x (1 +/- 0.0191); decisive subset
   [sum fit(t_i) +/- 2 x 0.0191 x sum t_i]; capped/INDET rows
   excluded from subset sums, not scored.
10. **Negative controls**: A (tampered key), B (tampered r522 third
    breaking two-artifact provenance), C (tampered r529 checkpoint),
    D (tampered legal) all fire.

## Honest observations

- The first run reported FAILURES: 3, all draft-script bugs caught
  by the kit's own checks: (1) the RECOV blob entry carried the
  14103 premeasure's sha (copy error from kit 2's list; the 11th
  blob check caught it); (2) the frontier parser assumed a header
  but the 99th frontier file has NO header (175 lines = rows
  529-703), so all 16 anchor checks fired; (3) the overlap check
  expected 24 rows (correct: 23, since r529 is outside the 492-528
  history) and initially scored capped row 504's legitimate
  15M-vs-30M difference as a disagreement. Also fixed in the same
  pass: random.Random needs an .index() adapter, and the first LOO
  draft used a different envelope definition than kit 2 (kept-row
  max vs excluded-row residual), which would have drifted from the
  published 0.0191 convention.
- The recovered premeasure covers only 492-504 and 519-529 (24
  rows), not 505-518; the 95th gate-segment covers those. The
  class history is assembled from three artifacts and every
  overlap is machine-verified rather than trusted.
- The exchangeability assumption is the falsifiable content of the
  distributional band: the 15 fresh rows are specific frontier
  positions, not random draws; the band registers exactly the
  assumption a measurement can refute. The conditional scoring rule
  (layer 9) does not depend on exchangeability at all.

## Next candidates (measurement host pending, run order unchanged)

1. 529-544 measurement (12643 completion; r529 checkpoint
   10,897,398; exchangeability band [67.5M, 143.3M]; cap-count band
   [0, 5]).
2. 13758 gate battery 50 rows (r580 checkpoint pred 2,206,495;
   total band [244.6M, 255.7M], falsification [239.1M, 261.3M]).
3. 14103 WIN 11 rows (total band [113.4M, 118.6M], falsification
   [110.8M, 121.2M]).
4. 14103 LOSS + fresh 648/650 (40-row total band [236.8M, 247.6M],
   falsification [231.4M, 253.0M]).
5. 16513 651-703 (108th total [264M, 414M]; >414M falsifies the
   transcription).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**
