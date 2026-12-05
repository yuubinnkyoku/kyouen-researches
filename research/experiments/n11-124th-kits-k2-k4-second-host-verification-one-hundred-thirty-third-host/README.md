# n11 133rd host kit 3 (audit-only): second-host verification of the 124th kits 2 and 4

Experiment date: 2026-12-05. Long-term lane, 133rd host execution, third
kit of the session (kit 1: class-16513 hard rows 660/695 third-impl 60M
resolution, commit 4ca3d292; kit 2: 126th kit 4 second-host verification,
commit 52412a92). Audit-only profile identical to hosts 104-132 (no
compiler toolchain, no git binary, direct network 403, node v22.23.5 +
python3 only, GitHub via the connector API). No measurements were made
in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the two remaining carried-over kits of
the 124th host session (132nd host log carry-over line: "the 124th
kits 2 and 4, standalone re-execution required"):

- **124th kit 2** (commit `b54339af`, dir
  `research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host/`),
  the 124th host's second-host verification of the 122nd kit 2 (the
  122nd host's verification of the 117th kit 7).
- **124th kit 4** (commit `0836487e`, dir
  `research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/`),
  the 124th host's fifth-host verification of the 121st kit 2
  (connector get_commit pagination audit chain).

## Layers

- **[0] Mirror pin re-check**: the 124th kit 2 script embeds 164 git
  blob sha1 pins and the 124th kit 4 script embeds 23; both sets were
  re-checked blob-exact against the mirror root on this host (164/164
  and 23/23). The mirror itself was rebuilt from the 126th kit 4's
  published pin list alone via the connector API (kit 2 of this
  session), which is exactly the reproduction path the kits promise.
- **[1] Published-file integrity**: the 124th kit 2's five published
  files (README, audit-logs, second-host-verification output, script,
  log) and the 124th kit 4's five published files fetched from main
  and retained; both scripts are byte-identical to the published
  copies used for execution (no transcription).
- **[2] Unchanged re-execution, x2 each**: the 124th kit 2 script
  re-run UNCHANGED twice on this host (detached, ~6 min per run: run 1
  16:30-16:36Z, run 2 16:38-16:45Z), both runs exiting 0 with stdout
  byte-identical to the published
  `output/second-host-verification.txt` (md5
  `3c5f146a245a417ed1df3fc343b4f201`, 41 lines). The 124th kit 4
  script re-run UNCHANGED twice (in-process, seconds), both runs
  byte-identical to its published output (md5
  `129398272a9e78358b7b75066b26bb7a`, 48 lines). This brings the kit 2
  script to four byte-identical executions across two hosts and the
  kit 4 script to four as well.
- **[3] Determinism and negative controls**: pair compares run1 ==
  run2 for both kits; tampered-pin and tampered-byte controls are
  detected by the kit script.

## Result

FAILURES: 0 (all four runs). The 124th kit 2's verification of the
122nd kit 2 / 117th kit 7 / 116th..112th chains, and the 124th kit 4's
fifth-host verification of the 121st kit 2 pagination-audit cascade,
are second-host confirmed. With kit 2 of this session (126th kit 4)
this closes every carried-over second-host-verification item of the
audit lane listed by the 132nd host log except the 125th kit 1 script
verification (125th k2 already verified by the 126th k4).

## Files

- `scripts/verify-124k2k4-second-host.py` - the offline deterministic
  verifier (layers [0]-[3], FAILURES counter, UNKNOWN footer).
- `output/second-host-verification.txt` - its output on this host.
- `output/k2-run1-unchanged-rerun.out`, `output/k2-run2-unchanged-rerun.out`
  - retained stdout of the two unchanged 124th kit 2 re-executions.
- `output/k4-run1-unchanged-rerun.out`, `output/k4-run2-unchanged-rerun.out`
  - retained stdout of the two unchanged 124th kit 4 re-executions.
- `MANIFEST-sha256` - sha256 of every published file in this kit.
