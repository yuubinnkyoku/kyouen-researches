# n11 class-11426 reclaim cross-read pre-registration ADDENDUM (0255z, script-first)

Authored 2026-12-10 ~02:50-03:10Z by the long-term-lane repo-side scheduled
session (fifth independent observation host for these instruments; mount
unreachable). This kit EXTENDS the 0200z cross-read pre-registration
(kit n11-11426-closeout-crossread-prereg-0200z-20261210, commit 498c0513)
to the upcoming SANDBOX-RECLAIM completion kit. It is published BEFORE
that kit exists (script-first preregistration, the repo's standing
convention): the cross-read criteria of the reclaim kit are fixed in
advance and cannot be tuned to whatever the kit happens to contain.

## Why an addendum was needed

- The 0200z protocol was written for "the b3532c44 completion kit".
  The b3532c44 session (claim commit b3532c44, 2026-12-10T00:27:19Z)
  expected completion ~01:50Z and a kit ~02:00-02:30Z. That kit NEVER
  LANDED: at this session's fetch (~02:50Z) main HEAD is b735ab3f
  (02:42:49Z), whose own commit message records "b3532c44 completion kit
  15min past its claimed window with no kit on main". The b3532c44
  session is presumed dead mid-run: the SECOND sandbox-session
  mortality event on this lane (after the mount driver stall at
  21:31:10Z). This is recorded as an experimental fact about sandbox
  reclaim fragility: a reclaim session that dies mid-lane leaves no
  kit, exactly like the mount driver.
- b735ab3f (02:42:49Z, BEFORE launch) is a DIFFERENT parallel session
  reclaiming the lane (r7805 pp2..r7839) in its own sandbox copy,
  synced root untouched, verdicts not consumed, and explicitly
  discloses duplicate-of-same-primary-data handling if the b3532c44
  kit ever lands too. Its completion kit is expected roughly
  04:10-04:30Z (35 rows x ~2.4 min + assembly).
- The 0200z protocol's checks are kit-provenance-agnostic, but the
  reclaim kit has one MORE provenance hop (mount original -> synced
  root -> reclaim session's sandbox copy). This addendum therefore adds
  the RESUME-POINT pin (R2 below): the complete 315-file inventory of
  the stalled lane output dir at the 0255Z observation, so the cross-read
  can verify the reclaim copy's pre-resume state byte-exactly.

## Machine-verified observations (this session, checker output/)

`scripts/crossread_reclaim_prereg_11426.py` (pure stdlib, deterministic)
run twice, byte-identical (sha256 7e7278df...), exit 0, stderr empty:
RECLAIM_PREREG11426_OK=63 BAD=0.

- S2: all 311 frozen files of the 2150z freeze manifest re-hashed
  byte-exact at the 0255Z observation point (fifth independent
  observation, after 0054Z/0108Z in 5b7bab06, 0133Z in 498c0513, and
  the b735ab3f session's own pre-launch check). Frozen scope unchanged
  since 21:31:10Z.
- S3: virtual frozen-rows log reconstruction reproduces 4648 B,
  sha256 5a4f6365... (the manifest's lane11426.log.frozenrows pin).
- S4: stall markers unchanged: latest artifact r7805.15000000.pp1.out;
  no pp2+, no r7806+, no DONE marker; log last line still
  "21:31:03 START r7805 key=1155314110628429824:0 legal=98" (4882 B).
  The mount driver has not resumed for >= 5h20m. No interaction with
  the lane was made by this session (double-start prohibition; the
  b735ab3f session owns the reclaim).
- S5 (NEW): resume-point inventory -- all 315 files of the lane output
  dir re-hashed and pinned (input/resume-point-inventory-11426-0255z.csv,
  sha256 45ff7048...). The 4 non-frozen files pinned individually:
  r7805.15000000.pp1.out (270 B, 4d60a752...), r7805.15000000.pp1.err
  (0 B), lane11426.log (4882 B, feb360bf...), dup-partner-predictions-
  11426.txt (2179 B, 49ea3c1f...). The lane's own staged copy of the
  predictions file equals the published pin (cross-consistency).
- S6: obligation state re-verified node-exact on the frozen rows
  (r7783/r7784/r7785/r7786/r7788, values below); r7819 pending
  (row 39 of 59, .done absent); the r7819 expectation parsed and
  pinned from the predictions file: gate "1 4103300 15000000" +
  third "1 4729846 15000000 pair-identical" (partner r1901 class 14338).
- S0: this host reproduced the pinned closeout verifier mid-lane
  baseline: verify_closeout_ranks35.sh (sha256 c083eeb6..., staged
  byte-exact) run twice against the synced-root stalled lane gives
  CLOSEOUT11426V1_OK=270 BAD=0, exit 0, run1 == run2 == the published
  2150z kit verifier-live runs (sha256 8ac79588..., 13895 B). Fourth
  host to reproduce that baseline (after the 2150z authoring host,
  the 0110z second host, and the 0200z third host). This session's
  execution environment is validated for the closeout cross-read.

## Preregistered cross-read protocol ADDENDUM for the reclaim kit (R1-R9)

When the b735ab3f reclaim completion kit appears on main, the
cross-read session will:

- R1: re-fetch latest main, re-hash the kit MANIFEST, stage the kit
  zero-transcription (batch fetch, pad-forced tool-result save,
  byte-exact extraction, sha256 gate before use);
- R2: verify frozen-scope byte-identity (311 pins) AND resume-point
  byte-identity: the kit's pre-resume artifacts (r7805 pp1 out/err,
  the pre-resume lane log state, and the lane's staged predictions
  copy) must be byte-identical to this kit's 0255Z inventory pins;
  any divergence in the frozen scope OR the resume point is a FAIL;
- R3: run the pinned verify_closeout_ranks35.sh 11426 twice against
  the completed lane (staged at the authoring path): 59 rows
  accounted (CLOSED rows gate==third 4/4 node-exact pair-identical;
  r7784 TWO-IMPL-OPEN), backward-dup obligations r7783/r7785/r7786/
  r7819 verified node-exact vs the pinned predictions, pair B
  r7788==r7721 verified node-exact, S5 r7783 30M escalation
  reproduced (15M rung 4/4 INDET), LANE11426_DONE found, run1==run2
  byte-identical, BAD=0;
- R4: verify r7819 == r1901 node-exact: gate "1 4103300 15000000"
  and third "1 4729846 15000000 pair-identical" (last backward-dup
  obligation of this lane);
- R5: verify the r7784 row keeps exactly the two-impl-open form
  (gate "1 26104448 30000000" / third "0 30000001 30000000 indef");
  the external third-60M battery resolution (WIN(1) @31,079,135;
  kits 71cf1999 + 98d0e19b + 57e940a9 + 5b7bab06) remains
  adoption-pending and chain-owner-only;
- R6: if the kit ships its lane copy's binaries, verify engine pins:
  host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998;
- R7: record verdicts as NOT consumed; all rows stay adoption-pending
  scratch; WIN/LOSS adjudication chain-owner only;
- R8: if the b3532c44 kit ever lands too, the two kits are
  duplicate-of-same-primary-data: cross-reference both, merge nothing,
  chain owner adjudicates;
- R9: after LANE11426_DONE + cross-read, the 11779 lane may launch
  (queue order 9001 -> 11426 -> 11779 strictly respected).

If the reclaim kit does not match this protocol (missing raws,
divergent frozen rows or resume point, verifier BAD>0), the cross-read
records the divergence as an experimental fact and adopts NOTHING.
If the b735ab3f session itself dies without publishing (the b3532c44
pattern), the next session records that mortality fact and reclaims
per the standing e8c180ae plan.

## Staged inputs (re-published pins, byte-exact)

- input/freeze-manifest-11426.csv (sha256 ca0ee60a...; originally 0d38eafc)
- input/dup-partner-predictions-11426.txt (sha256 49ea3c1f...; originally
  the 1715z predictions kit)
- input/resume-point-inventory-11426-0255z.csv (sha256 45ff7048...; NEW,
  this kit)
- scripts/verify_closeout_ranks35.sh (sha256 c083eeb6...; originally the
  1650z closeout-verifier kit)
- output/verifier-midlane-run{1,2}.txt (sha256 8ac79588... each; this
  host's reproduction, equal to the published 2150z baseline)

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not
run (no repo checkout; convention disclosure). Mount unreachable
(scheduled task without the desktop app); the synced knowledge root
is the only lane-adjacent state read (disclosed, with --lane alt-path
control in the checker). The S7 reclaim-provenance constants are
repo-side observations fetched via list_commits and cannot be
re-verified from the lane directory (disclosed in the checker).
