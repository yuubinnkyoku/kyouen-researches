# n11 class-11426 closeout cross-read pre-registration (0200z, script-first)

Authored 2026-12-10 ~01:33-02:05Z by the long-term-lane repo-side scheduled
session (third sandbox host for these instruments; mount unreachable).

## Purpose

The parallel b3532c44 session claimed (00:27Z commit context) it is re-running
the stalled class-11426 lane (r7805 pp2 .. r7839) in its own sandbox copy with
completion expected ~01:50Z and a completion kit expected on main
~02:00-02:30Z. Before that kit arrives, this kit fixes IN ADVANCE:

1. a fresh machine-verified stall observation of the synced-root lane
   (third time point after 0054Z and 0108Z), and
2. the cross-read protocol that the completion kit will be held to, with all
   expectation pins staged and re-verified in this kit's inputs.

This is the repo's standing script-first preregistration convention: the
cross-read criteria are published BEFORE the measured artifact exists, so the
cross-read cannot be tuned to whatever the completion kit happens to contain.

## Machine-verified observations (this session, checker output/)

`scripts/crossread_prereg_11426.py` (pure stdlib, deterministic) run twice,
byte-identical (sha256 9837876d...), exit 0, stderr empty:
CROSSREAD_PREREG11426_OK=35 BAD=0.

- S2: all 311 frozen files of the 2150z freeze manifest (kit commit 0d38eafc)
  re-hashed byte-exact at the 0133Z observation point. Frozen scope unchanged
  since 21:31:10Z (0054Z and 0108Z observations already published in 5b7bab06).
- S3: virtual frozen-rows log reconstruction reproduces 4648 B,
  sha256 5a4f6365... (the manifest's lane11426.log.frozenrows pin).
- S4: stall markers -- latest artifact still r7805.15000000.pp1.out
  @21:31:10Z; r7805 pp2/pp3/pp4 absent; no r7806+ files; no DONE marker file;
  log last line still "21:31:03 START r7805 key=1155314110628429824:0 legal=98";
  no LANE11426_DONE log line. The mount driver has not resumed for >= 4h02m,
  further strengthening the reclaim justification (no interaction with the
  lane was made by this session; double-start prohibition).
- S5: obligation spot checks on the frozen rows, node-exact vs the pinned
  predictions (49ea3c1f...): r7783 gate 2 15410484 30000000 / third
  2 17725822 30000000 pair-identical; r7785 2 5507293 / 2 6252973 @15M;
  r7786 2 4003276 / 2 4657487 @15M; r7788 2 4990242 / 2 5835523 @15M;
  r7784 two-impl-open form gate 1 26104448 30000000 / third
  0 30000001 30000000 indef; r7819 pending (row 39 of 59, not yet reached).
- S6: pair-B expectation cross-consistency -- r7788's pinned expectation
  equals r7721's published 9001 lane raws (results-gate-9001.csv row 7721 and
  the raw-done block), gate 2 4990242 15000000 / third 2 5835523 15000000
  pair-identical.
- S7: this host reproduces the pinned closeout verifier mid-lane baseline:
  verify_closeout_ranks35.sh (sha256 c083eeb6..., staged byte-exact in
  scripts/) run twice against the synced-root stalled lane gives
  CLOSEOUT11426V1_OK=270 BAD=0, exit 0, run1 == run2 == the published 2150z
  kit verifier-live-run1/run2 (sha256 8ac79588..., 13895 B). This is the
  third host to reproduce that baseline (after the 2150z authoring host and
  the 0110z second host), establishing this session's execution environment
  as validated for the closeout cross-read.

## Preregistered cross-read protocol for the completion kit

When the b3532c44 completion kit appears on main, the cross-read session will:

1. re-fetch latest main, re-hash the kit MANIFEST (all files), and stage the
   kit zero-transcription (batch fetch, pad-forced tool-result save,
   byte-exact extraction, sha256 gate before use);
2. verify frozen-scope byte-identity: the kit's r7781-r7804 raws must be
   byte-identical to the 311 pins of the 2150z freeze manifest (the sandbox
   lane copy was taken from the same frozen state; any divergence is a FAIL);
3. run the pinned verify_closeout_ranks35.sh 11426 twice against the
   completed lane (staged at the authoring path): expect the 59 rows
   accounted for (CLOSED rows gate==third 4/4 node-exact pair-identical;
   r7784 TWO-IMPL-OPEN), the backward-dup obligations r7783/r7785/r7786/r7819
   verified node-exact vs the pinned table, pair B r7788==r7721 verified
   node-exact, S4 same-key map exact, S5 r7783 30M escalation reproduced
   (15M rung 4/4 INDET), LANE11426_DONE found, run1==run2 byte-identical,
   BAD=0;
4. verify the r7784 row keeps exactly the two-impl-open form (gate
   1 26104448 30000000 / third 0 30000001 30000000 indef); the external
   third-60M battery resolution (WIN(1) @31,079,135, kits 71cf1999 +
   98d0e19b + 57e940a9 + 5b7bab06) remains adoption-pending and is
   chain-owner-only;
5. record verdicts as NOT consumed; all rows stay adoption-pending scratch.

If the completion kit does not match this protocol (missing raws, divergent
frozen rows, verifier BAD>0), the cross-read records the divergence as an
experimental fact and does NOT adopt anything.

## Staged inputs (re-published pins, byte-exact)

- input/freeze-manifest-11426.csv (sha256 ca0ee60a...; originally 0d38eafc)
- input/dup-partner-predictions-11426.txt (sha256 49ea3c1f...; originally the
  1715z predictions kit)
- input/results-gate-9001.csv (sha256 4fc97acb...) and input/raw-done-9001.txt
  (sha256 021edbeb...; originally the 2110z delta-census kit inputs)
- scripts/verify_closeout_ranks35.sh (sha256 c083eeb6...; originally the 1650z
  closeout-verifier kit)

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only; nodes are df-pn ledger
values, not distances. check.py/build.py not run (no repo checkout;
convention disclosure). Mount unreachable (scheduled task without the
desktop app); the synced knowledge root is the only lane-adjacent state read
(disclosed, with --lane alt-path control in the checker).
