# 2026-12-05 n11 135th host kit 2: second-host verification of the 121st kit 4 (session closeout chain audit, window (6ea5319d, b77e442a])

Long-term lane, 135th host execution, second kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 + node, GitHub via the connector API; cgroup
1-core CPU quota and ~1 GB memory limit measured and disclosed in
kit 1). Continuation of this session's kit 1 (the 121st kit 1
second-host verification, commit `bfe5c166`). Pre-publication HEAD
`55534277` (K1709 addendum, fast lane, 17:53:27Z).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target selection

The 134th host kit 1's carry-over list named the 121st kits 1 and
4 (`7ce6afc6`, `50ffc1d8`) as the remaining unre-executed kit
scripts of the audit lane. Kit 1 of this session closed the 121st
kit 1; this kit takes the 121st kit 4, the closeout chain audit
fourth-host verification (window (6ea5319d, b77e442a]), closing
the carry-over list.

## Work

- Mirror rebuilt from pin lists alone: the 121st kit 4's five
  published files, its embedded pins loaded as modules (no
  transcription), the 120th kit 3's and 119th kit 3's published
  files, the 25 window-kit files, and the transitive closure of
  the window kit scripts' referenced paths including the prereg
  chain 112th-118th (~66 files, 0 missing); every fetch
  git-blob-sha1-verified locally before any check ran. The five
  pinned files were re-fetched and re-verified blob-exact at the
  pre-publication HEAD `55534277`.
- The published 121st kit 4 script re-executed UNCHANGED twice
  standalone (~100 s per run on this host): both rc=0, both
  byte-identical to the published output (md5
  `1f8d9000d33649bb16a7fba740ee79b0`, 41 lines) and to each
  other, FAILURES: 0 in both. The 121st kit 4 script thereby has
  four byte-identical executions across two hosts; each run
  internally re-executes the 120th kit 3 script, which
  re-executes the 119th kit 3 script and the five window kit
  scripts (transitively the prereg chain 112th-118th), so the
  window chain-audit content is now fifth-host verified.
- Kit verifier (offline, deterministic, layers [0]-[3] with
  negative controls) run twice: both rc=0, FAILURES: 0, stdout
  byte-identical (md5 `a476ed54f9a8ce508975ef6db6c9285f`, 54
  lines).

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. All 19 central-reply
roots, both second stones {60, 27}, both third replies {100, 108},
and every closure class (12643, 13758, 14103, 16513 included)
remain UNKNOWN at all times. Verdicts are not consumed; all rows
are adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping. This kit
audits published arithmetic and verification-chain integrity only;
no measurement was made.

## Carry-over

- The 120th kit 4's own end-to-end byte-identity remains
  single-host (two 135th-host attempts failed for environment
  reasons; needs a multi-core quota or a longer cap).
- The 133rd kit 3's k2 164-pin mirror re-check and its k2
  re-executions remain single-host.
- Next closeout window: (b154f8d2, next HEAD] (the 134th host
  kit 3 structurally re-collected (82cd61b6, b154f8d2]; its
  audit content is single-host until re-executed).
- The 16513 segment (53/53 third-impl premeasure scratch) awaits
  a compiler host for gate confirmation; chain insertion awaits
  the chain owner.

## Published

- Kit: `research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/`
  (README, MANIFEST-sha256, output/ 4 files, scripts/ 1).
- This log.
