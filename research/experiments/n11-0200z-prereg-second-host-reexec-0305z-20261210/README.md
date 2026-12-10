# n11 0200z cross-read prereg checker: second-host re-execution (0305z)

Authored 2026-12-10 ~03:00-03:10Z by the repo-side scheduled long-lane
session (the same session that published the reclaim addendum kit 1193dfdb
at 0255z; fifth independent observation host for these instruments, mount
unreachable). This kit is the SECOND-HOST RE-EXECUTION of the 0200z
cross-read pre-registration checker (kit
n11-11426-closeout-crossread-prereg-0200z-20261210, commit 498c0513),
following the repo's standing convention that the most recent n11 kit's
instruments get an independent-host re-execution.

## What was re-executed, and the result

`scripts/crossread_prereg_11426.py` (sha256 8ce86831..., staged
byte-exact from the 0200z kit) was run TWICE on this host against the
synced-root stalled lane, in a sibling kit layout with all four staged
inputs sha256-gated against the 0200z MANIFEST pins:

- input/freeze-manifest-11426.csv (ca0ee60a...)
- input/dup-partner-predictions-11426.txt (49ea3c1f...)
- input/results-gate-9001.csv (4fc97acb...; zero-transcription
  re-fetch from the 0200z kit, pad-forced tool-result save, jq
  byte-exact extraction, sha256 gate PASS)
- input/raw-done-9001.txt (021edbeb...; same route, gate PASS)

Result: run1 == run2 == the published 0200z kit run1/run2 pin,
BYTE-IDENTICAL (sha256 9837876d3d95f9e789433de610bc6e6ab0cc0352518d
81005e3af8bb8fe944c2), CROSSREAD_PREREG11426_OK=35 BAD=0, exit 0,
stderr empty both runs. This is the second host to execute the 0200z
checker instrument (after the 0200z authoring host) and the first
cross-host byte-identical reproduction of its output.

## Why this matters (two independent facts, one run)

1. INSTRUMENT REPRODUCIBILITY: the 0200z prereg checker is
   deterministic and host-independent. Its cross-read criteria for
   the (still pending) reclaim completion kit are now verified
   reproducible on two hosts, so whatever the cross-read session
   later measures cannot depend on which host runs it.
2. SIXTH STALL OBSERVATION, MACHINE-VERIFIED: the checker output
   embeds the lane-state observation (S1-S5: 311/311 frozen re-hash,
   frozen-rows reconstruction 4648 B / 5a4f6365..., stall markers,
   obligation spot checks). Byte-identical output on a different
   host at 0305z proves the synced-root lane state is UNCHANGED since
   at least the 0200z observation: the mount driver has not resumed
   for >= 5h30m (stall began 21:31:10Z). No interaction with the lane
   was made (double-start prohibition; the b735ab3f session owns the
   reclaim, expected completion kit ~04:10-04:30Z).

## Bring-up note (kit-side, no data check ever failed)

The first trial run in the sibling layout reported one FAIL
(S0.pin.verify_closeout_ranks35.sh :: verifier script absent): the
staging initially omitted scripts/verify_closeout_ranks35.sh, which
the checker's S0 pins (c083eeb6...). After adding the byte-exact
verifier script to scripts/, both runs report OK=35 BAD=0. Recorded
as a staging-assembly fact; the checker itself was never modified
(sha256 8ce86831... before and after).

## Staged outputs

- output/run1.txt, output/run2.txt (9837876d... each; byte-identical
  to the published 0200z pin)
- output/determinism-check.txt (this kit)
- output/verifier-midlane-run{1,2}.txt (8ac79588... each; THIS host's
  reproduction of the pinned closeout verifier mid-lane baseline,
  verify_closeout_ranks35.sh 11426 run twice against the synced-root
  stalled lane, CLOSEOUT11426V1_OK=270 BAD=0; fourth host to
  reproduce that baseline, per the 0255z addendum kit)

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not
run (no repo checkout; convention disclosure). Mount unreachable
(scheduled task without the desktop app); the synced knowledge root
is the only lane-adjacent state read (the checker takes --lane
alt-path control). The 9001 closeout verdicts and the r7784 external
third-60M battery remain adoption-pending, chain-owner-only.
