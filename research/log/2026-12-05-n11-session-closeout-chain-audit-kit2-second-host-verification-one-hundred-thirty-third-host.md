# n11 133rd host kit 2: second-host verification of the 126th kit 4 (2026-12-05)

Long-term lane, standard 11x11. Second kit of this session (kit 1:
class-16513 hard rows 660/695 third-impl 60M resolution, commit
`4ca3d292`). Session-start HEAD `fb21a8a3`, kit-1 push on `03caeef0`.

## Target

The oldest carried-over item of the audit lane (132nd host log):
second-host verification of the 126th host kit 4 (the 126th host's
own second-host verification of the 125th kit 2, commit `4e6b186a`),
whose unchanged re-execution takes ~6.3-6.5 min per run and must be
run detached. Provenance observation: the 132nd host's carry-over
line cites "db6de505" as the 126th k4 commit; no commit with that
prefix exists in the 126th-host session (kits 1-4: `9ebd0e78`,
`648ee2b1`, `45732d77`, `4e6b186a`). The kit directory is unambiguous;
the verification targets the published kit content. The sha
discrepancy is recorded as prose-vs-data, data unaffected.

## Work

- Mirror rebuilt from the 126th kit 4's embedded 174-pin list alone
  (each path fetched at main via the connector API, git blob sha1
  verified): 174/174 blob-exact.
- The 126th kit 4's five published files fetched and sha256-verified;
  the executed script is the published bytes.
- The 126th kit 4 script re-run UNCHANGED twice, detached (~7 min
  per run): run 1 16:12-16:19Z, run 2 16:21-16:28Z. Both runs exit 0
  with stdout byte-identical to the published
  `output/second-host-verification.txt` (md5
  `f724454b49cba96167abdd4389be21ba`, 44 lines) and to each other.
  FAILURES: 0 in both. The script now has four byte-identical
  executions across two hosts; the cascade it drives (the 125th kit
  2 -> 124th kit 2 -> 122nd kit 2 -> 117th kit 7 -> 116th..112th
  chains) is thereby second-host confirmed at every level.
- Kit verification script (offline, deterministic) re-checks the
  mirror pins, the published sha256s, the two retained run captures
  and negative controls A-D: FAILURES: 0.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. All 19 central-reply roots,
both second stones {60, 27}, both third replies {100, 108}, and every
closure class (12643, 13758, 14103, 16513 included) remain UNKNOWN at
all times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner. This kit
audits session-chain integrity and published arithmetic only; no
measurement was made.

## Carry-over

- The 124th session's other kits (`b54339af`, `0836487e`) and the
  125th kit script standalone verification remain carried over.
- Next closeout window: (82cd61b6, next HEAD].

## Published

- Kit: `research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-thirty-third-host/`
  (README, MANIFEST-sha256, output/ 3 files, scripts/ 1).
