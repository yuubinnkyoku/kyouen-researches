# 2026-12-05 n11 126th host kit 4: second-host verification of the 125th kit 2

126th long-term-lane execution, fourth kit of the session,
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements.

## What was done

Second-host verification of the 125th kit 2 (commit 3350723d, the
125th host's second-host verification of the 124th kit 2, commit
b54339af). The 125th kit 2 was published two minutes after this
host's kit 1 push; its ~6.5 min re-execution had only ever run on
its own host. This kit closes that gap on a second host.

- Input integrity: the 126th-host mirror of the 125th kit 2's
  re-execution closure is git-blob-sha1-exact at the repo root:
  174 pins (the kit's five published files and the 169 pins its
  script embeds directly -- the 124th kit 2's five published files
  and the 164 pins that script embeds, down through the 122nd kit
  2, the 117th kit 7, the 116th..112th verification chains and the
  102nd-host input kits), 174/174 exact. All 174 pins are
  published in the kit script so any future host can rebuild the
  exact mirror from the pin list alone.
- Self-claim recount: the 125th kit 2's five published files
  recount exactly (script md5 ed88d4ce... / 244 lines, output md5
  dc427512... / 41 lines); its embedded claims recount exactly
  (the 124th kit 2 script md5 3461ed5f... / 911 lines, output md5
  3c5f146a... / 41 lines; its 169-pin list a sha-exact subset of
  this kit's 174 pins), all parsed from the pinned script bytes
  and recounted with no transcription.
- Unchanged re-execution: the 125th kit 2 script re-runs once
  from the repo root, rc=0, byte-identical to its published output
  (md5 dc427512... / 41 lines). Single embedded re-run by design
  (~6.5 min per run on this 1-core profile, cascading through the
  124th kit 2, the 122nd kit 2, the 117th kit 7 and the
  116th..112th chains, over the 300 s bash cap, so the kit itself
  is run detached).
- Negative controls A-D all fire; no-op guards in place.

## Runs (all detached, all post-reset)

- Two standalone detached runs of the 125th kit 2 script: both
  rc=0 with FAILURES: 0, byte-identical to its published output
  (md5 dc427512f3e2d40bdba017bf4d863761, 41 lines), at ~6.5 min
  and ~6.2 min wall (run 1 completing 09:42:23Z; run 2 09:42Z ->
  09:48:39Z).
- Two kit runs: both rc=0 with FAILURES: 0, byte-identical (md5
  f724454b49cba96167abdd4389be21ba, 44 lines), at ~6.2 min (09:50:37Z -> 09:56:50Z)
  and ~6.2 min (09:57:12Z -> 10:03:26Z).
- The 125th kit 2 script thereby has six byte-identical
  executions across two hosts; the 124th kit 2 chain it verifies
  (and through it the 122nd kit 2, the 117th kit 7 and the
  116th..112th chains) is second-host confirmed at every level.

## Incident (disclosed)

One workspace reset hit this session between this host's kit 3
push and the start of this kit 4 (sixth documented occurrence): an
infrastructure error ("Failed to execute Koyeb remote command") on
a short poll call during a detached run wiped the sandbox
filesystem. Lost: the 174-file working mirror and one in-flight
detached run. Nothing published was lost -- kits 1-3 were already
pushed (9ebd0e78, 648ee2b1, 45732d77) with fetch-back verified
byte-equal before the reset, and their Knowledge entries saved.
During the incident entry save the head of the fast-lane Knowledge
entry was accidentally overwritten and restored in full within the
same session. This kit 4 was built entirely from published bytes
post-reset; no in-flight evidence predates the reset.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~6.5 min per run; all data embedded, no network at
run time).

## Verdict-neutral statement

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity only; no
measurement was made.
