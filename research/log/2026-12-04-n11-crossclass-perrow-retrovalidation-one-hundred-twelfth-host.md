# 2026-12-04 n11 112th host kit 6 (audit-only): cross-class, out-of-wave test of the per-row rule on the published 13758-class gate measurements

Host: 112th long-term-lane execution, sixth kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API).
Session-start HEAD `cc205fd2`; kit 1 at `c50cb407`; kit 2 at
`d89bd1df`; kit 3 at `8a84804f`; kit 4 at `c0a4fab8`; kit 5 at
`8349f710`.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

Kits 2-3 will score the 13758 gate battery (50 rows) with a ratio
model fitted mostly on 12643-class pairs. Kit 5 validated the per-row
rule out-of-sample within the 12643 class; this kit tests the missing
piece, CROSS-CLASS transfer, on the four published 13758-class gate
measurements that sit apart from the model pool: r580 (95th-wave gate
segment, contemporaneous but cross-class) and the 97th-wave winrows
r574/r582/r585. All four are scored against the same history-only
instrument as kit 5 (95th-wave 12643 clean pairs only, 23 pairs, OLS
1.1385/-0.01759, envelope_h 0.0192). Published as
`research/experiments/n11-crossclass-perrow-retrovalidation-one-hundred-twelfth-host/`
(script md5 `1437f700`, output md5 `a4f78ae7`, 34 lines, deterministic,
FAILURES: 0):

1. **Input integrity**: 8/8 git blob sha1 checks (same input set as
   kits 3-5); full instrument rebuilt (OLS 1.1229/-0.01657, envelope
   0.0191); history-only refit identical to kit 5.
2. **Pool membership machine-checked**: the 36-pair model pool
   contains r580 and winrows r582/r585 but NOT r574 (third
   18,493,080 > 15M, a 30M-budget row, a pure prediction target).
3. **Cross-class per-row test: 4/4 INSIDE the history-only band**
   (r580 |rel| 0.0001, r574 0.0109, r582 0.0017, r585 0.0014);
   worst residual 57% of envelope_h. r574 is the first published
   test of the per-row rule on an above-cap-third row - the exact
   configuration the battery scoring will face on rows like r597
   (t = 15,109,428).
4. **Full-fit reference** (the registered instrument): all 4 rows
   INSIDE as well; the r580 full-fit pred 2,206,495 is exactly the
   registered checkpoint prediction.
5. **r580 checkpoint cross-reference**: history-only pred 2,208,151
   vs measured 2,208,019 (+0.006%); registered full-fit pred
   (+0.069%); both inside the registered checkpoint band
   [2158498, 2254493].
6. **Negative controls**: A (+20% gate tamper on r574 -> OUT), B (5%
   history tamper -> refit moves), C (halved r574 third, a
   transcription error landing under the cap -> measured gate far
   outside the band) all fire.

## What this does and does not mean

This validates the per-row rule's transfer credibility across class
and wave, on the only four published 13758-class gate measurements
that sit apart from the model pool. It does not measure anything
new, does not consume any verdict, and does not change any
registered battery number. Four rows is a small sample and r574 is a
single above-cap-third test point; the battery misfire probability is
not bounded by this kit. The 11x11 empty board remains UNKNOWN.

## Next candidates (measurement host pending, run order unchanged)

1. 529-544 measurement (12643 completion; r529 checkpoint 10,897,398;
   exchangeability band [67.5M, 143.3M] - method retro-validated by
   kit 4; cap-count band [0, 5]; per-row and total rules
   retro-validated by kit 5).
2. 13758 gate battery 50 rows (r580 checkpoint; total band
   [244.6M, 255.7M], falsification [239.1M, 261.3M]; cross-class
   transfer credibility established by this kit).
3. 14103 WIN 11 rows (total band [113.4M, 118.6M], falsification
   [110.8M, 121.2M]).
4. 14103 LOSS + fresh 648/650 (40-row total band [236.8M, 247.6M],
   falsification [231.4M, 253.0M]).
5. 16513 651-703 (108th total [264M, 414M]; >414M falsifies the
   transcription).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.**
