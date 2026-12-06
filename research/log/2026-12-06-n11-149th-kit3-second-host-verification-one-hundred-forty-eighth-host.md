# n11 session log: 148th host kit 8 - second-host verification of the 149th host kit 3 (2026-12-06)

Long-term lane, 148th host execution, eighth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 149th host kit 3 (commit 0f4e1c30) verified the 148th host kit
3 (commit 674a23c2), itself the second-host verification of the
147th host kit 3's sibling window: the merge-aware structural
closeout chain audit of the window (451ff71a, 23801146] - the first
merge-bearing window in the audit series (3 merges of 14 commits),
with the walk-order trap on 437caaa6, diff signatures and content
probes. This kit re-verifies the 149th kit 3 itself, making this
host the second host to reproduce the 149th kit 3 capture and -
transitively, through the byte-identical 148th kit 3 output
(868beb2d...) - a third independent reproduction of that output.

## What was done

1. Mirrored the 149th kit 3 payload from main (5 files; 3-entry
   manifest matching; all 5 git blob sha1 equal to the live tree
   pins, recomputed locally). Mirrored the 148th kit 3 payload the
   same way as the driver input (5 files; 3-entry manifest; all 5
   git blob sha1 equal to the main listing).
2. Ran the 149th kit 3 driver twice unchanged: rc=0 both,
   byte-identical, and byte-identical with the 149th host's
   published capture (9808b402...), ALL GATES PASS (34 gate lines).
   Each run internally re-executes the unchanged 148th kit 3
   verifier twice (its own determinism gate), which re-derives the
   merge first-parent characterization offline (32062f52 ==
   b8443670, 2e0c6e0c == union(2ccc042c, 49e8327e), 437caaa6 ==
   95886868) and confirms the walk-order trap on 437caaa6.
3. Tamper propagation control: a single-character additions tamper
   (1247 -> 1248) in the 148th kit 3 shipped window-audit JSON is
   rejected by the unchanged 149th driver with rc=1 on exactly
   eight gates (1.2/1.3/1.4/2.1/2.2/2.4/2.5/3.2) - fail-closed
   through the manifest, git-blob-pin, sha256-pin, live-execution
   and commit-record comparison layers.
4. Built and published this verification kit (driver with embedded
   sha256/git-blob-sha1 pins of both mirrored kits, negative
   controls T1-T3, 24 checks). Driver bug caught during bring-up
   by its own crash: the T1 tamper parsed the first "additions": 
   value with a comma-delimited scan, but that value is the last
   field of its object and is followed by a newline before any
   comma; fixed to a regex digit capture. Data unchanged; final two
   runs byte-identical with the shipped capture.

## Result

The 149th host kit 3 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and the 148th kit 3 published output is now reproduced
byte-exactly by three independent hosts. FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit audits reproducibility of a merge-aware
repository closeout-chain structural audit and its second-host
verification; it performs no game-theoretic measurement and makes
no claim about any verdict.
