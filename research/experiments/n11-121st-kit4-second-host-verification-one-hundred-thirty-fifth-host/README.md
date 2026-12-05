# n11 135th host (audit-only), kit 2: second-host verification of the 121st kit 4 (session closeout chain audit, window (6ea5319d, b77e442a])

Experiment date: 2026-12-05. Long-term lane, 135th host execution,
second kit of the session. Audit-only profile identical to hosts
104-134 (no compiler toolchain, no git binary, direct network 403,
python3 + node, GitHub via the connector API; this host's cgroup
was measured at a 1-core CPU quota and a ~1 GB memory limit). No
measurements were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Independent second-host verification of the 121st host's kit 4
(namespace
`n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host`,
commit `50ffc1d8`), which second-host verified the 120th kit 3
(the third-host verification of the 119th kit 3, the closeout
chain audit of the 22-commit window (6ea5319d, b77e442a]). With
this session's kit 1 (the 121st kit 1, commit `bfe5c166`), this
closes both items of the 134th host kit 1's carry-over list of
unre-executed 121st-host kit scripts.

## Layers

- **[0] Input integrity**: the 121st kit 4's five published files
  (script, output, audit-logs, README, session log) are
  git-blob-sha1-exact at the repo root (5/5 pins, re-fetched at the
  current main HEAD `55534277` immediately before publication); its
  embedded PINS on the 120th kit 3's five published files recount
  (5/5, loaded as a module, no transcription); the 120th kit 3's
  own 30-pin check (its 5 pins on the 119th kit 3's published files
  plus the 119th kit 3's 25 kit-file pins) recounts exact (30/30);
  the published md5 and line-count claims recount exactly (121st
  kit 4 script md5 `f9a512e2...` 279 lines, output md5
  `1f8d9000...` 41 lines; 120th kit 3 output md5 `dfff782d...` 39
  lines); its embedded RECOL4 window recounts structurally (22
  commits, 22 dates, 0 raw-null entries, 88 paths, addsSum ==
  stats.additions 22/22).
- **[1] Unchanged re-execution recount**: this host re-executed
  the published 121st kit 4 script UNCHANGED twice standalone
  (~100 s per run on this host; both rc=0), and both captures are
  byte-identical to the 121st kit 4's published output and to each
  other. Each run internally re-executes the 120th kit 3 script,
  which re-executes the 119th kit 3 script and the five window kit
  scripts (transitively the prereg chain 112th-118th), so the
  window chain-audit content is now FIFTH-host verified and the
  121st kit 4 script has four byte-identical executions across
  two hosts.
- **[2] Prose-vs-data**: the 121st kit 4's published prose claims
  recount from its published bytes (its output md5 `1f8d9000...` /
  41 lines claim; the 120th kit 3's output md5 `dfff782d...` / 39
  lines claim; the residual-risk sentence about the (b77e442a,
  HEAD] window; the FAILURES: 0 / deterministic shape), and the
  seven phrases its script audits (PHRASES) are found in the 120th
  kit 3's published bytes.
- **[3] Negative controls**: a tampered published-file pin, a
  tampered re-execution capture byte, a tampered embedded RECOL4
  entry and a tampered md5 constant are all detected; no-op replace
  guards.

## Result

FAILURES: 0. Two consecutive verifier runs byte-identical
(deterministic, offline; ~1 s per run). The two standalone
re-execution captures are published as
`output/run1-121k4-unchanged-rerun.out` and
`output/run2-121k4-unchanged-rerun.out` (both byte-identical to
the published 121st kit 4 output, md5 `1f8d9000...`, 41 lines).

## Mirror provenance

The mirror was rebuilt from pin lists alone: the 121st kit 4's
five published files, its embedded pins (loaded as modules, no
transcription), the 120th kit 3's five published files, the 119th
kit 3's five published files, the 25 window-kit files, and the
transitive closure of the window kit scripts' referenced paths
including the prereg chain 112th-118th (~66 files total, 0
missing); every path fetched at main via the connector API and
git-blob-sha1-verified locally before any check ran. The five
pinned 121st-kit-4 files were re-fetched and re-verified
blob-exact at the current main HEAD (`55534277`) immediately
before publication.

## Verdict-neutral statement

This kit audits published arithmetic and verification-chain
integrity only; the closeout window audit verified here qualifies
published observation-instrument facts and is not evidence about
any verdict. No measurement was made. The 11x11 empty board
remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-121st-kit4-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k4-second-host-one-hundred-thirty-fifth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `a476ed54f9a8ce508975ef6db6c9285f`, 54 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 120th kit 4's own end-to-end byte-identity remains
single-host (two 135th-host attempts failed for environment
reasons; see kit 1's disclosed non-result; needs a multi-core
quota or a longer cap). The 133rd kit 3's k2 164-pin mirror
re-check and its k2 re-executions remain single-host. The next
closeout window (b154f8d2, next HEAD] remains unaudited (the
134th host kit 3 structurally re-collected (82cd61b6, b154f8d2]
but its audit content is single-host until re-executed).
