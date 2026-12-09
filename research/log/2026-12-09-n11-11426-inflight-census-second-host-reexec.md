# n11 11426 mid-flight census second-host re-execution (2230z, 2026-12-09)

Session: 2026-12-09 ~21:43Z long-term-lane scheduled task (no mount
access). Kit:
`research/experiments/n11-11426-inflight-census-second-host-reexec-2230z-20261209/`.

## Finding

The 2150z frozen-scope mid-flight census of the in-flight class-11426
lane (kit `n11-11426-inflight-census-2150z-20261209`, commit
`0d38eafc`) re-executes on a second host from its pinned published
blobs alone, byte-identically:

- `MIDFLIGHT11426_OK=303 BAD=0`, exit 0, stderr empty, both runs.
- reexec-run1 == reexec-run2 == the published census-run1/run2
  (sha256 `c0ca073ca4d2ab11f5730026fdbcccd8455820004130fdec0b98ef9687e110a7`).

This confirms (1) the frozen-scope determinism claim across hosts and
independent knowledge-root syncs, (2) sync-pipeline integrity (all 311
frozen files re-hash identically on a second sync), and (3) that the
authoring environment is not needed to reproduce the census. Both
sandbox sessions observed the same sync-lag point (last synced
artifact r7805 pp1, 21:31:10Z), corroborating the 2150z session's
resolution of its driver-liveness observation (sync lag, not driver
death; driver pid 470 alive per prereg `71cf1999`).

All 12 MANIFEST-sha256 pins of the source kit verified before use
(zero-transcription batched fetch, byte-exact extraction). The
published script ran unmodified on the first try.

## Context

Same session as the r7784 third-60M battery third-party verification
(`98d0e19b`): that kit verifies the battery outputs against the
pre-registered forms; this kit verifies the lane-side frozen census.
The live-lane monitoring and the post-LANE11426_DONE closeout remain
with the 2150z mount-side-adjacent session / later runs (queue order
11426 -> 11779).

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py/build.py not run (no repo checkout, per convention);
computer unreachable (scheduled task).
