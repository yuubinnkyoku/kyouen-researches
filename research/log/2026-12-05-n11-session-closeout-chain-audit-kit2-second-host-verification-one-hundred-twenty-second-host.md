# 2026-12-05 n11 122nd host kit 2: second-host verification of the 117th kit 7

122nd long-term-lane execution, second kit of the session,
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No
measurements.

## What was done

Second-host verification of the 117th kit 7 (commit 6ea5319d, the
117th host's session-closeout chain audit of its six published
second-host-verification kits, window [1268917e, a6ecd56e]), the
oldest outstanding verification debt, deferred since the 118th
host because the 117th script costs ~8 min per run on this 1-core
profile and needs a ~119-path mirror.

- Input integrity: 159 git blob sha1 pins verified at the repo
  root -- the 117th kit 7's five published files, the 23 pins its
  script embeds directly (18 published artifacts of the six 117th
  kits plus the 116th closeout namespace), the recursive pin
  closure down through the 116th/115th/114th/113th/112th
  verification chains to the 102nd-host input kits, and the 12
  unpinned kit files (README + session log per kit) that its
  line-sum layer reads. All 159 pins are published in the kit
  script, so any future host can rebuild the exact mirror from
  the pin list alone -- the "needs a 119-path mirror" gap is
  closed permanently.
- Self-claim recount: the 117th kit 7's five published files
  recount exactly (script md5 ad6dfdcb... / 563 lines, output
  md5 d3d58732... / 59 lines); the six 117th kits' embedded
  tables recount exactly (SCR_MD5, OUT_MD5, OUT_LINES
  39/39/38/47/50/40, additions 937/935/926/762/814/1101 as the
  line sums of the six kits' five published files each).
- Unchanged re-execution: two standalone detached runs of the
  117th kit 7 script on this host, both exit 0 with FAILURES: 0
  and byte-identical to the published output (md5 d3d58732... /
  59 lines), ~8 min wall each; the kit embeds a single
  re-execution (single by design, disclosed: ~8 min per run is
  far over the 300 s bash cap, so the kit itself must be run
  detached on this profile). Total byte-identical executions of
  the 117th kit 7 script: the 117th host's original two, this
  host's two standalone, this kit's two embedded (six across two
  hosts).
- Negative controls A-D all fire (tampered pin, tampered
  published-output byte, tampered self-claim md5; no-op replace
  guards).

FAILURES: 0; two consecutive kit runs byte-identical (md5
95c182e1b3d06416cab8f33613312fb0, 34 lines, ~8 min per run).
Script md5 19e33b2ef057680d8d0fe37e7c78519b (868 lines).

## Incidents and lessons (disclosed)

- Workspace reset mid-session (third documented occurrence of
  the timeout-reset failure mode): a compute-heavy one-shot
  closure extractor hit the sandbox 120 s default bash timeout
  and the reset wiped the workspace. The 122nd host kit 1 was
  already published and its Knowledge entry saved, so no
  published evidence was lost; the mirror was rebuilt from
  scratch. Root cause: the extractor's variable-resolution loop
  was unbounded and a self-referential assignment chain made it
  spin forever. Lessons: compute-heavy one-shot python also
  needs an explicit timeout_seconds; variable-resolution passes
  must be capped (8 suffice for these 3-deep chains).
- First re-execution attempt FAILURES: 5 (kits 1/3/4/5 not
  byte-identical to published outputs): the mirror lacked the
  114th kit chain because the 115th script's pin table references
  it via variables (SCR114-style concatenations) that a
  literal-only extractor misses. Fixed with a variable-resolving
  extractor; afterwards both standalone runs and both kit runs
  came back clean. The 12 unpinned kit files (README + session
  log per kit) surfaced as a FileNotFoundError and were fetched
  and pinned.
- Detached execution pattern (setsid + poll under the 3-minute
  idle-gap limit) carried four ~8 min runs to completion without
  another reset.

## Deferred to future hosts

- Measurement rows still awaiting a measurement host: 13758 gate
  battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
  651-703.
- Next closeout window starts after adf63123 (the 121st host's
  kits 2-4 commits included).
- A third-host rerun of the 117th kit 7 now needs only the
  published 159-pin list and one detached run.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity and
published arithmetic only; no measurement was made.

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged; no measurement possible
  on this audit-only profile).
- Verification chain: the 117th kit 7 (6ea5319d) is now
  second-host-verified with six byte-identical executions across
  two hosts and its full mirror closure published; the deferred
  since 118th-host verification debt is cleared. Hosts 104-122
  all audit-only.
- All numbers in this log are machine-recounted from pinned
  bytes; the kit script embeds every input and re-derives every
  check.
