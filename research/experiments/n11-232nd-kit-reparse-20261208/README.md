# n11 232nd host kit independent second-host re-parse: ALL PASS (21/21 sha pins byte-exact, r3005 100M battery verdict re-derived from raw, lane-side gate-indef-30m premise cross-checked from mount raws, REPARSE_BAD=0)

Experiment date: 2026-12-08 (~17:10-17:20Z long-term-lane session;
same session as the 231st extended re-parse 596e06a8, the
25835/16008/34912 reclaim 62bed4cb, and the 233rd kit re-parse
f448cf24). Subject:
`research/experiments/n11-indef100m-battery-class34197-r3005-two-hundred-thirty-second-host/`
(published 16:20:49Z, commit 28f66eb7; r3005 indef-100M battery,
class-34197's first gate-indef-30m row). No host ordinal claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34197
included) UNKNOWN at all times. No verdict is consumed; the row
remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping.**

## What was done (all machine-checked)

1. **Fetch-back**: all 22 files (21 kit files + MANIFEST-sha256)
   fetched from main via get_file_contents resource-text
   extraction; sha256 pin verify **21/21 byte-exact** (0 MISMATCH,
   0 MISSING).
2. **Verdict re-derivation from the kit raw transcripts**:
   - Gate @100M pp1-pp4: 4/4 node-exact **result=2 @41,580,593**
     (replay fields identical; wall_s 266/302/334/302 excluded).
   - Third @100M A/B: node-identical on all fields except wall_s
     (519.88 / 545.30): **result=2 @49,313,183**, status clean,
     within the 100M budget.
   - r3005.done `99,0,100000000,2,41580593` and
     r3005.third.done `2 49313183 100000000 pair-identical`
     consistent.
   - k18cal chain pins: gate `88,0,15000000,2,2794769` x2, third
     prefix `third,k18cal,5,88,88,2,3206199,1825665`.
   - results.md tables consistent with all raws.
   - Both implementations resolve r3005 to result=2 within the
     100M budget (agreement on the result; node counts differ
     across implementations as expected).
3. **Cross-check vs knowledge-mount primary sources** (not the kit
   README): probe worklist r3005 key 10376293542535364609:67108864
   legal 99 class 34197 matches; the class-34197 lane's own records
   confirm the battery premise — r3005.done
   `0 30000000 30000000 indef`, third.done
   `0 30000001 30000000 indef`, gate 30M pp1-4 all INDET
   (cap-exhausted at 30,000,000), third A 30M `runlimit:cap`
   @30,000,001. The escalation premise is genuine budget
   insufficiency, not a verdict conflict.

## Relation to prior verification

The parallel session's RESULT kit (75a72f6c,
`n11-r3005-indef100m-battery-20261208/`) published byte-identical
raw evidence (race disclosed in e588dcfa; the parallel kit's
script transfer corruption was corrected by 36783242). This
re-parse is an independent third derivation, performed on the
232nd kit's own published files with full sha-pin verification of
the kit artifact.

REPARSE_BAD=0. check.py / build.py not run (no repo checkout in
sandbox; n11-lane convention). No knowledge item created or
changed.
