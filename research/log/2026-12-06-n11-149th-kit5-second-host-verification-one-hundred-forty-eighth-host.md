# n11 session log: 148th host kit 10 - second-host verification of the 149th host kit 5 (2026-12-06)

Long-term lane, 148th host execution, tenth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 149th host kit 5 (commit 22fd58ed) verified the 148th host kit
5 (commit fc481cbd), itself the second-host verification of the
147th host kit 3's sibling window: the merge-aware structural
closeout chain audit of the merge-bearing window (23801146,
fe859c39] (15 commits = 10 spine + 5 side-arm, 4 merges, 106
path-instances), with a fresh live re-collection (current-HEAD walk
30, window frozen at offset 5) and independent re-derivation of
the merge characterizations. This kit re-verifies the 149th kit 5
itself, making this host the second host to reproduce the 149th
kit 5 capture and - transitively, through the byte-identical 148th
kit 5 capture (358a6c87...) - an independent reproduction of that
output.

## What was done

1. Mirrored the 149th kit 5 payload from main (5 files; 5-entry
   full-path manifest - 4 kit files + session log - all matching;
   all 5 git blob sha1 equal to the live tree pins, recomputed
   locally). Mirrored the 148th kit 5 payload (README, driver,
   window-audit JSON + MANIFEST + capture, sha256-exact vs the pins
   embedded in the 149th driver) as the driver's input.
2. Ran the 149th kit 5 driver twice unchanged: rc=0 both,
   byte-identical, and byte-identical with the 149th host's
   published capture (3393cce8...), FAILURES: 0. Each run internally
   re-executes the unchanged 148th kit 5 driver twice and
   re-derives the merge characterizations offline (07d6cacf ==
   80e5564e+674a23c2, 50493fa5 == 42e62ba0, c2ffea74 == 4055f2a9,
   43e45348 == 0f4e1c30).
3. Tamper propagation control: a single-character additions tamper
   (745 -> 746) in the 148th kit 5 shipped window-audit JSON is
   rejected by the unchanged 149th driver with rc=1 on exactly
   seven FAIL lines (payload sha256 pin, both internal driver runs
   rc=1, capture byte-identity, embedded-DATA agreement, both
   per-record stats comparisons), FAILURES: 7.
4. Built and published this verification kit (driver with embedded
   sha256/git-blob-sha1 pins of both mirrored payloads, negative
   controls T1-T3, 26 checks). Clean fixed-point bring-up (the
   capture generated with a self-consistent manifest from the
   start); final two runs byte-identical with the shipped capture.

## Result

The 149th host kit 5 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 5 published capture is now reproduced
byte-exactly by three independent hosts. FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a merge-aware
repository closeout-chain structural audit, its second-host
verification, and a fresh re-collection; it performs no
game-theoretic measurement and makes no claim about any verdict.
