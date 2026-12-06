# n11 session log: 148th host kit 9 - second-host verification of the 149th host kit 4 (2026-12-06)

Long-term lane, 148th host execution, ninth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 149th host kit 4 (commit ba680fa3) verified the 148th host kit
1 (commit 2ccc042c), itself the second-host verification of the
147th host kit 1, the structural closeout chain audit of the fixed
window (2f90acb9, a630ca6c]: 139 commits, 746 path-instances,
961-entry ancestry, 21 kit README blob pins. The 149th kit 4 also
shipped a fresh live re-collection (head walk 1326 / tail walk
1100) with a triple agreement on every window dimension. This kit
re-verifies the 149th kit 4 itself, making this host the second
host to reproduce the 149th kit 4 capture and - transitively,
through the byte-identical 148th kit 1 capture (301c17bd...) - an
independent reproduction of the whole window audit chain.

## What was done

1. Mirrored the 149th kit 4 payload from main (5 files; 5-entry
   full-path manifest - 4 kit files + session log - all matching;
   all 5 git blob sha1 equal to the live tree pins, recomputed
   locally). Mirrored the 148th kit 1 payload (4 kit files +
   MANIFEST + session log, sha256-exact vs the pins embedded in
   the 149th driver) and the 147th kit 1 payload (3 kit files +
   MANIFEST + session log) as the driver's inputs.
2. Ran the 149th kit 4 driver twice unchanged (both session logs
   provided): rc=0 both, byte-identical, and byte-identical with
   the 149th host's published capture (7d2ef5d0...), FAILURES: 0.
   Each run internally re-executes the unchanged 148th kit 1 driver
   twice and re-derives the triple agreement offline (139/139
   window shas at fresh positions [35,174), 746/746 path-instances,
   961/961 ancestry, 21/21 blob pins).
3. Tamper propagation control: a single-digit sa tamper (98 -> 99)
   in the 148th kit 1 shipped live-recol JSON is rejected by the
   unchanged 149th driver with rc=1 on exactly eight FAIL lines
   (payload sha256 pin, both internal 148th driver runs rc=1,
   capture byte-identity, capture sha256, recol sha256 pin, both
   commit-record field comparisons), FAILURES: 8.
4. Built and published this verification kit (driver with embedded
   sha256/git-blob-sha1 pins of all three mirrored payloads,
   negative controls T1-T3, 30 checks). Driver bug caught during
   bring-up by its own fail-closed gate 1.4: the embedded driver
   sha256 pin was transcribed with 65 characters (one duplicated
   trailing character) and the gate rejected it against the
   64-character recomputed hash; fixed programmatically from the
   recomputed hash, data unchanged. Final two runs byte-identical
   with the shipped capture.

## Result

The 149th host kit 4 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 1 published capture is now reproduced
byte-exactly by three independent hosts. FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a repository
closeout-chain structural audit, its second-host verification, and
a triple-agreement fresh re-collection; it performs no
game-theoretic measurement and makes no claim about any verdict.
