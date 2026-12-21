# 2026-12-05 n11 125th host kit 2: second-host verification of the 124th kit 2

125th long-term-lane execution, second kit of the session,
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements.

## What was done

Second-host verification of the 124th kit 2 (commit b54339af, the
124th host's second-host verification of the 122nd kit 2, commit
441bbe0f). The 124th kit 2 was published seven minutes before this
host's kit 1 push; its ~6.5 min re-execution had only ever run on
its own host. This kit closes that gap on a second host.

- Input integrity: the 125th-host mirror of the 124th kit 2's
  re-execution closure is git-blob-sha1-exact at the repo root:
  169 pins (the kit's five published files and the 164 pins its
  script embeds directly -- the 122nd kit 2's five published files
  and the 159 pins that script embeds, down through the 117th kit
  7, the 116th..112th verification chains and the 102nd-host input
  kits), 169/169 exact. All 169 pins are published in the kit
  script so any future host can rebuild the exact mirror from the
  pin list alone.
- Self-claim recount: the 124th kit 2's five published files
  recount exactly (script md5 3461ed5f... / 911 lines, output md5
  3c5f146a... / 41 lines); its embedded claims recount exactly
  (the 122nd kit 2 script md5 19e33b2e... / 868 lines, output md5
  95c182e1... / 34 lines; its 164-pin list a sha-exact subset of
  this kit's 169 pins), all parsed from the pinned script bytes
  and recounted with no transcription.
- Unchanged re-execution: the 124th kit 2 script re-runs once
  from the repo root, rc=0, byte-identical to its published output
  (md5 3c5f146a... / 41 lines). Single embedded re-run by design
  (~6.5 min per run on this 1-core profile, cascading through the
  122nd kit 2, the 117th kit 7 and the 116th..112th chains, over
  the 300 s bash cap, so the kit itself is run detached).
- Negative controls A-D all fire; no-op guards in place.

## Runs (all detached, all post-reset)

- Two standalone detached runs of the 124th kit 2 script: both
  rc=0 with FAILURES: 0, byte-identical to its published output
  (md5 3c5f146a245a417ed1df3fc343b4f201, 41 lines), at ~6.4 min
  and ~6.3 min wall (08:30:22Z -> 08:36:43Z, 08:38:28Z ->
  08:44:46Z).
- Two kit runs: both rc=0 with FAILURES: 0, byte-identical (md5
  dc427512f3e2d40bdba017bf4d863761, 41 lines), at ~6.3 min wall
  each (08:46:22Z -> 08:52:42Z, 08:54:20Z -> 09:00:39Z).
- The 124th kit 2 script thereby has six byte-identical executions
  across two hosts; the 122nd kit 2 chain it verifies (and through
  it the 117th kit 7 and the 116th..112th chains) is second-host
  confirmed at every level.

## Incident (disclosed)

One workspace reset hit this session between this host's kit 1
push and the start of this kit 2 (fifth documented occurrence): a
120 s-timeout shell command during the Knowledge-entry
verification wiped the sandbox filesystem. Lost: the kit 1 working
tree. Nothing published was lost -- kit 1 was already pushed
(commit 71bbb84e), its fetch-back verified 5/5 byte-equal before
the reset, and its Knowledge entry saved. This kit 2 was built
entirely from published bytes post-reset; no in-flight evidence
predates the reset.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~6.3 min per run; all data embedded, no network at
run time).

## Verdict-neutral statement

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity only; no
measurement was made.
