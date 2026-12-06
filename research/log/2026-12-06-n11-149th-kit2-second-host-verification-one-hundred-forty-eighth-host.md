# n11 session log: 148th host kit 7 - second-host verification of the 149th host kit 2 (2026-12-06)

Long-term lane, 148th host execution, seventh kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 149th host kit 2 (commit 4055f2a9) verified the 148th host kit 2
(commit 23801146), itself the second-host verification of the 147th
host kit 3, the structural closeout chain audit of the window
(a630ca6c, 451ff71a]. This kit re-verifies the 149th kit 2 itself,
making this host the second host to reproduce the 149th kit 2
capture and - transitively, through the byte-identical 148th kit 2
capture (78b216ee...) - a fourth host in the 147th kit 3
window-audit verification chain.

## What was done

1. Mirrored the 149th kit 2 payload from main (5 files; 3-entry
   manifest matching; all 5 git blob sha1 equal to the live tree
   pins, recomputed locally). Mirrored the 148th kit 2 payload the
   same way as the driver input (5 files; 3-entry manifest; all 5
   git blob sha1 equal to the main listing).
2. Ran the 149th kit 2 driver twice unchanged: rc=0 both,
   byte-identical, and byte-identical with the 149th host's
   published capture (64cec2e8...), ALL GATES PASS (25 gate lines).
   Each run internally re-executes the unchanged 148th kit 2 driver
   twice (its own determinism gate), which re-verifies the 147th
   kit 3 window facts offline against the shipped live-recol JSONs.
3. Tamper propagation control: a single-character additions tamper
   (1013 -> 1014) in the 148th kit 2 shipped live-recol JSON is
   rejected by the unchanged 149th driver with rc=1 on exactly
   eight gates (1.2/1.3/1.4/2.1/2.2/2.4/2.5/3.2) - fail-closed
   through the manifest, git-blob-pin, sha256-pin, live-execution
   and triple-agreement layers.
4. Built and published this verification kit (driver with embedded
   sha256/git-blob-sha1 pins of both mirrored kits, negative
   controls T1-T3, 25 checks). Driver fixed-point bring-up
   incident caught and corrected before publishing: the capture was
   first generated while the kit MANIFEST still held a placeholder
   hash for the capture itself, so that run's stdout embedded a
   gate-0.2 FAIL; the capture was regenerated at the correct fixed
   point (all 25 PASS) and the final two runs are byte-identical
   with it.

## Result

The 149th host kit 2 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 2 capture is now reproduced byte-exactly by
three independent hosts. FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a repository
closeout-chain structural audit and its two layers of second-host
verification; it performs no game-theoretic measurement and makes
no claim about any verdict.
