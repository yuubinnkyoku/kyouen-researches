# n11 133rd host kit 4 (audit-only): second-host verification of the 125th kit 1

Experiment date: 2026-12-05. Long-term lane, 133rd host execution, fourth
kit of the session (kit 1: class-16513 hard rows 660/695 third-impl 60M
resolution, commit 4ca3d292; kit 2: 126th kit 4 second-host verification,
commit 52412a92; kit 3: 124th kits 2 and 4 second-host verification,
commit 9414eee0). Audit-only profile identical to hosts 104-132 (no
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

Second-host verification of the 125th host kit 1 (dir
`research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-fifth-host/`),
the 125th host's session closeout chain audit of the window
(e8b07790, 334b38aa] (the audit of the 124th host kit). This closes
the last carried-over second-host-verification item of the audit
lane listed by the 132nd host log.

## Reset disclosure

An environment reset hit this session after kit 3 was published and
fetch-back verified (sixth documented occurrence of this failure
mode; the fifth was disclosed by the 125th host kit 2). All local
mirrors built earlier in this session were wiped. The 125th kit 1
mirror used here was rebuilt ENTIRELY post-reset from the kit's
published 151-pin list alone via the connector API (151/151 fetched
byte-exact, verified blob-sha1-exact before any check ran), which is
exactly the reproduction path the kit promises. No pre-reset local
state contributes to any check in this kit. Kit 3 itself is
unaffected: it was pushed (commit 9414eee0) and fetch-back verified
9/9 byte-identical before the reset.

## Layers

- **[0] Mirror rebuild from the pin list alone**: the 125th kit 1
  script embeds 151 git blob sha1 pins (the 124th kit's five
  published files and the 146 pins embedded in the 124th script, the
  123rd kit's re-execution closure down to the 110th-host chains).
  All 151 files were fetched from main via the connector API and
  verified blob-exact (151/151) on this host, in a fresh mirror
  built only from the published pin list.
- **[1] Published-file integrity**: the 125th kit 1's five published
  files (README, audit-logs, second-host-verification output, script,
  log) fetched from main and sha256-verified; the script execution
  copy is byte-identical to the published copy (blob sha1
  0a0bfde04c29..., no transcription).
- **[2] Unchanged re-execution, x2**: the 125th kit 1 script re-run
  UNCHANGED twice on this host (detached, ~2 min per run, dominated
  by its embedded re-execution of the 124th kit script, which itself
  embeds the 123rd), both runs exiting 0 with stdout byte-identical
  to the published `output/second-host-verification.txt` (md5
  `607e038eaaa5f4c9b7a4e1816baafe16`, 67 lines). This brings the
  script to four byte-identical executions across two hosts (the
  125th host's two publication runs plus this host's two).
- **[3] Determinism and negative controls**: run1 == run2; tampered
  pin and tampered-byte controls are detected by the kit script.

## Result

FAILURES: 0 (both runs). The 125th kit 1's closeout audit of the
window (e8b07790, 334b38aa] (the 124th host kit, and through it the
123rd/122nd/121st/118th-k6 chains) is second-host confirmed. With
kits 2 and 3 of this session, every carried-over
second-host-verification item of the audit lane listed by the 132nd
host log is now closed.

## Files

- `scripts/verify-125k1-second-host.py` - the offline deterministic
  verifier (layers [0]-[3], FAILURES counter, UNKNOWN footer).
- `output/second-host-verification.txt` - its output on this host.
- `output/run1-unchanged-rerun.out`, `output/run2-unchanged-rerun.out`
  - retained stdout of the two unchanged 125th kit 1 re-executions.
- `MANIFEST-sha256` - sha256 of every published file in this kit.
