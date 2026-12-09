# n11 ranks 3-5 closeout verifier (script-first, BEFORE any of the three lanes launches)

Authored 2026-12-09 ~16:40-17:1xZ by the long-lane session (16:18Z edition).
Companion log: `research/log/2026-12-09-n11-ranks35-closeout-verifier-1650z.md`.
Companion addendum: `input/ranks35-cross-pair-addendum.md` (the finding that
motivated S4's real expectations and the S7 block).

## Purpose

`verify_closeout_ranks35.sh <9001|11426|11779>` is the FULL-CLASS closeout
structural cross-check for closeout-queue ranks 3-5 (classes 9001 / 11426 /
11779; 59 rows each per the 1445Z class-planner; lane dirs staged as
`_n11-186th-class9001-lane`, `_n11-187th-class11426-lane`,
`_n11-188th-class11779-lane`, all unlaunched at publication time). It is the
CLOSEOUT-EDITION lineage of `verify_closeout_1016_v2.sh` (kit
`n11-1016-closeout-edition-1630z-20261209`, commit 8b63bc15) adapted to the
BACKWARD-dup polarity of ranks 3-5: per class all 4 measured keys are
backward dups whose partners are already measured with published raws
(preanalysis kit `n11-next-lanes-preanalysis-1600z-20261209`, dec6716e +
addenda 61d95637/ecab8add, `output/ranks3-5-backward-dup-pins.txt`, sha256
a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99), so the
pinned expectations are the PARTNER's gate+third values and the lane's
fresh measurements must reproduce them NODE-EXACTLY.

PUBLISHED SCRIPT-FIRST BEFORE ANY OF THE THREE LANES LAUNCHES
(40de04d3 / 8b63bc15 precedent): the 12-row kit table AND the 3 cross-pair
table are hardcoded in the script, so the script's own git blob is the
preregistration. The kit pin file is additionally sha-checked (P5,
best-effort) when the repo checkout has it.

## What it checks

- P-block: 4 fleet pins (host_bin 36542394eb..., third_impl 08ea958ff...,
  worklist 202992f5..., k18.input 40a6aa78...), the preanalysis kit pin
  file sha (P5, best-effort), k18cal gate ok + the exact third calibration
  pin inherited from the 5746 lane (d4097ba8 P7) + fleet identity vs the
  5746 lane wall-excluded (1016 v2 FINDING 2 convention), the 59-row class
  segment count derived from the worklist (P8), worklist totals
  (P9/P10: 63,758 rows / 59,962 unique keys), and the per-lane predictions
  pin file when present (P11, best-effort cross-check; the preanalysis
  checklist step 3 artifact).
- T-block: generic per-row checks for every class row derived from the
  pinned worklist (never a hardcoded range): done-format, gate 4-pass
  node-exact at the max budget, done-vs-replay, escalation rungs 4-pass
  node-exact INDET, pp err emptiness, third A/B identity at the max cap,
  third-done prefix/suffix, two-impl agreement (or the GATE-OPEN /
  TWO-IMPL-OPEN external-battery STATEs).
- S-block: the 12-row backward-dup table (keys, classes and partner
  classes re-derived from the worklist, S1; gate done and third done
  byte-exact vs the partner raws, S2/S3; PENDING/INFLIGHT degrade to
  STATE), the merged 6-pair same-key map per class (S4: 9001 = 4B+2F,
  11426 = 5B+1F, 11779 = 6B+0F, intra 0, map-exact vs the merged table),
  the r7783 30M escalation flag (S5, class 11426 only), the 3 cross-pair
  node-exact obligations (S7: gate done and third done must match
  node-exactly once both sides are measured; STATE until then), and
  closeout completeness once the lane log shows LANE<cls>_DONE (S6:
  pending/inflight 0, gate/third-done 59).

## Logic tests (fixtures, sandbox; the mount was unreachable)

Test copies differ from the published script ONLY by sed-substituting
ROOT, the four fleet pin sha256 constants (dummy fixture bytes) and the
P9/P10 worklist-size expectations; all S/T-block logic and both hardcoded
tables are byte-identical. Full rebuild is deterministic; every run x2
byte-identical:

- `fixtureE35` (class 9001 DONE-state replica; the 4 pinned rows carry the
  REAL kit node counts; a per-lane predictions file exercises the P11 PASS
  path; the 11779 partner lane carries r7904 measured identical to r7679
  for the S7 PASS path; the 11426 partner lane absent for the S7 STATE
  path): **OK=574... -> CLOSEOUT9001V1_OK=584 BAD=0**.
- `fixtureG35` (class 11426 branch coverage: r7783 with the REAL pinned
  30M values -- 15M INDET rung + decisive 30M gate + pair-identical third
  @30M, the S5 escalation path; r7840 TWO-IMPL-OPEN and r7841 GATE-OPEN
  exercise the open-row branches; r7721 partner measured identical for
  S7 PASS; r7931 partner absent for S7 STATE):
  **CLOSEOUT11426V1_OK=590 BAD=0**.
- `fixtureH35` (class 11779 corruption: (1) partner row r6416 deleted
  from the worklist, (2) k18cal nodes 3206199 -> 3206200, (3) r7903
  third.done verdict flipped 2 -> 1, (4) r7959 artifacts deleted while
  the log still claims DONE, (5) cross-pair r7822 gate node count +1 vs
  r7931): **CLOSEOUT11779V1_OK=562 BAD=11 -- all five corruptions
  detected**.

Authoring bugs caught by the fixtures BEFORE publication (the 8b63bc15
pattern): the P11 loop originally read the pipe with plain IFS so the
space-separated gate/third expectations were split mid-value (4 false
FAILs on fixtureE35); fixed with a `|`-delimited read. The first draft's
S4 expected 0 forward pairs (the kit's incomplete claim); running against
the REAL pinned worklist produced the forward-pairs FAIL that became the
cross-pair addendum finding.

## Real-data pre-launch baseline (published evidence)

Run against the REAL staged lanes (all rows PENDING, no calibration
files): `output/real-9001-run1/2.txt`, `output/real-11426-run1/2.txt`,
`output/real-11779-run1/2.txt` -- **OK=31 BAD=0 each, x2 byte-identical**
(P1-P5, P8-P10, S1 12/12, S4 4/4, S7 key/class 8/8 per class; all
measurement checks correctly STATE). This is the machine-verified
pre-launch baseline the three lanes start from.

## Usage on the execution host

```
bash verify_closeout_ranks35.sh 9001    # mid-lane or at LANE9001_DONE
bash verify_closeout_ranks35.sh 11426   # honors the r7783 30M escalation
bash verify_closeout_ranks35.sh 11779
```

Runnable mid-lane (pending rows print STATE, not FAIL). At LANE<cls>_DONE
the S6 completeness block becomes operative. BAD=0 in both the verifier and
the lane assembler, x2 byte-identical, is the closeout condition
(14165/5746 precedent).

## Limitations

- The lane ordinal was unknown at authoring time; the lane dir is
  discovered by glob `_n11-*th-class<cls>-lane` (absence or ambiguity is
  a FAIL). The staged ordinals 186th/187th/188th match.
- The 59-row segments are derived from the worklist at runtime; the
  real segments (7663..7721 / 7781..7839 / 7899..7957) are recorded in
  the addendum.
- check.py/build.py not run (no repo checkout; standing convention
  disclosure).
- No verdict is consumed anywhere; WIN/LOSS adjudication is chain-owner
  only; nodes are df-pn bookkeeping, not distance. **11x11 empty board:
  UNKNOWN.**
