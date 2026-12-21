# n11 133rd host kit 2 (audit-only): second-host verification of the 126th kit 4

Experiment date: 2026-12-05. Long-term lane, 133rd host execution, second
kit of the session (kit 1: class-16513 hard rows 660/695 third-impl 60M
resolution, commit 4ca3d292). Audit-only profile identical to hosts
104-132 (no compiler toolchain, no git binary, direct network 403, node
v22.23.5 + python3 only, GitHub via the connector API). No measurements
were made in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the 126th host kit 4 (commit `4e6b186a`,
dir `research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/`),
the 126th host's own second-host verification of the 125th kit 2. This
closes the oldest carried-over item of the audit lane (132nd host log:
"the 126th k4 second-host verification, ~6.3 min/run, detached run
required").

Provenance note: the 132nd host's carry-over line cites the 126th k4
as "db6de505"; no commit with that prefix exists in this repository's
126th-host session (kits 1-4 are `9ebd0e78`, `648ee2b1`, `45732d77`,
`4e6b186a`). The kit directory is unambiguous, so this verification
targets the published kit content (the invariant); the sha discrepancy
is recorded here as an honest observation, data unaffected.

## Layers

- **[0] Mirror rebuild from the pin list alone**: the 126th kit 4
  script embeds 174 git blob sha1 pins. All 174 files were fetched
  from main via the connector API and verified blob-exact (174/174)
  on this host, in a fresh mirror built only from the published pin
  list, exactly the reproduction path the kit promises.
- **[1] Published-file integrity**: the 126th kit 4's five published
  files (README, audit-logs, second-host-verification output, script,
  log) fetched from main and retained; the script is byte-identical to
  the pinned mirror copy used for execution (no transcription).
- **[2] Unchanged re-execution, x2**: the 126th kit 4 script re-run
  UNCHANGED twice on this host (detached, ~7 min per run: run 1
  16:12-16:19Z, run 2 16:21-16:28Z), both runs exiting 0 with stdout
  byte-identical to the published
  `output/second-host-verification.txt` (md5
  `f724454b49cba96167abdd4389be21ba`, 44 lines). This brings the
  script to four byte-identical executions across two hosts (the
  126th host's two publication runs plus this host's two).
- **[3] Determinism**: the two runs on this host are byte-identical to
  each other (pair compare) and to the published output.

## Result

FAILURES: 0 (both runs). The 126th kit 4's verification of the 125th
kit 2, and through it the 124th kit 2 / 122nd kit 2 / 117th kit 7 /
116th..112th verification chains, is second-host confirmed at every
level by the unchanged cascade re-execution.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11 empty
board remains UNKNOWN.

## Reproduction

The mirror is rebuilt from the 126th kit 4's embedded 174-pin list
(fetch each path at main, verify git blob sha1), then:

```sh
python3 research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-sixth-host.py <mirror_root>
```

Run detached (~6.5 min per run on this profile; the 300 s bash cap
cannot hold one run). Compare stdout with the published
`output/second-host-verification.txt`.

## Residual risk / carry-over

- The 124th session's other kits (`b54339af`, `0836487e`) and the
  125th kit script standalone verification remain carried over.
- The next closeout window is (82cd61b6, next HEAD], which now
  contains the 131st measurement commits, the 132nd kit, this
  session's kits 1-2 and the intervening fast-lane commits.
