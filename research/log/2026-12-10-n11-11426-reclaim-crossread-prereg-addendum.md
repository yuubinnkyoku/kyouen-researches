# 2026-12-10 n11: 11426 reclaim cross-read pre-registration addendum (0255z)

Long-lane repo-side session (fifth independent observation host). Context:
the b3532c44 sandbox-side completion claim (00:27:19Z, completion
~01:50Z, kit expected 02:00-02:30Z) NEVER delivered: at this session's
02:50Z fetch, main HEAD is b735ab3f (02:42:49Z), a DIFFERENT parallel
session's sandbox-side RECLAIM claim published BEFORE launch (own lane
copy, synced root untouched, verdicts not consumed, duplicate-of-same-
primary-data disclosure). Second sandbox-session mortality event on the
11426 lane after the mount driver stall (21:31:10Z).

Because the 0200z cross-read pre-registration (498c0513) was written for
"the b3532c44 completion kit", this session published -- BEFORE the
reclaim kit exists -- the addendum kit
`research/experiments/n11-11426-reclaim-crossread-prereg-addendum-0255z-20261210/`
fixing that the same cross-read standard (R1, R3-R7 of 498c0513) applies
to the reclaim-origin kit, plus:

- R2 (new): resume-point byte-identity. The reclaim copy is one more
  provenance hop from the mount original, so the complete 315-file
  inventory of the stalled lane output dir is pinned at the 0255Z
  observation (input/resume-point-inventory-11426-0255z.csv, sha256
  45ff7048...), including the 4 non-frozen files: r7805.15000000.pp1.out
  (270 B, 4d60a752...), r7805.15000000.pp1.err (0 B), lane11426.log
  (4882 B, feb360bf...), and the lane's staged predictions copy
  (equals the published 49ea3c1f pin).
- R4: r7819 == r1901 node-exact expectation pinned from the predictions
  file: gate "1 4103300 15000000" + third "1 4729846 15000000
  pair-identical" (partner r1901 class 14338; row 39 of 59, the last
  backward-dup obligation of this lane).
- R8: if the b3532c44 kit ever lands too, the two kits are
  duplicate-of-same-primary-data (cross-reference, merge nothing).
- R9: 11779 launches only after LANE11426_DONE + cross-read (queue
  order 9001 -> 11426 -> 11779).

Machine-verified in this session (checker OK=63 BAD=0 x2,
byte-identical 7e7278df...):

- Fifth stall observation: 311 frozen files re-hashed byte-exact,
  frozenrows reconstruction reproduced (4648 B, 5a4f6365...), stall
  markers unchanged (no pp2+, no r7806+, no DONE, log last line
  START r7805), mount driver >= 5h20m unresumed. No lane interaction
  (the b735ab3f session owns the reclaim; double-start prohibition).
- Fourth host to reproduce the pinned closeout verifier mid-lane
  baseline: verify_closeout_ranks35.sh 11426 x2 against the
  synced-root stalled lane, CLOSEOUT11426V1_OK=270 BAD=0, exit 0,
  run1 == run2 == published 2150z baseline (8ac79588..., 13895 B).
- Obligation state re-verified node-exact on the frozen rows
  (r7783/r7784/r7785/r7786/r7788); r7819 pending.

Operational lessons (recorded as experimental facts): (1) sandbox
reclaim sessions are as mortal as the mount driver -- a reclaim that
dies mid-lane leaves no kit; the next session must watch for the
b735ab3f non-delivery pattern too (expected ~04:10-04:30Z). (2) The
sandbox's default jq is a reduced built-in whose fromjson is a no-op;
zero-transcription extraction requires the native toolchain
(environment upgrade), after which all staged pins matched on the
first sha256 gate.

Epistemic status: 11x11 empty board UNKNOWN. Verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner
only; nodes are df-pn ledger values, not distances. check.py/build.py
not run (no repo checkout; convention disclosure). Mount unreachable
(scheduled task).
