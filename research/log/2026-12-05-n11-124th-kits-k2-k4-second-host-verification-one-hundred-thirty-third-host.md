# 2026-12-05 n11 133rd host kit 3: second-host verification of the 124th kits 2 and 4

Long-term lane, 133rd host execution, third kit. Audit-only host
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). Kit 1 of this
session resolved class-16513 hard rows 660/695 at the 60M cap
(commit 4ca3d292); kit 2 verified the 126th kit 4 second-host
(commit 52412a92). This kit closes the remaining 132nd-host
carry-over items: standalone re-execution of the 124th kit 2
(b54339af) and the 124th kit 4 (0836487e).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

1. Pin re-check against the connector-rebuilt mirror (built in kit 2
   from the 126th kit 4's 174-pin list alone): the 124th kit 2
   script's 164 embedded pins and the 124th kit 4 script's 23
   embedded pins re-verified blob-sha1-exact (164/164, 23/23).
2. Published-file integrity: the 124th kit 2's five published files
   (experiment dir four + log) and the 124th kit 4's five published
   files sha256-verified against the main-observed values; execution
   copies byte-identical to the published copies (no transcription).
3. Unchanged re-execution x2 each:
   - 124th kit 2 script, detached: run 1 16:30:24-16:36Z (exit 0),
     run 2 16:38:35-16:45Z (exit 0). Both byte-identical to the
     published output (md5 3c5f146a245a417ed1df3fc343b4f201, 41
     lines), byte-identical to each other, FAILURES: 0 in both.
   - 124th kit 4 script, in-process: run 1 and run 2 both complete
     in seconds, byte-identical to the published output (md5
     129398272a9e78358b7b75066b26bb7a, 48 lines), FAILURES: 0.
4. Kit verifier `verify-124k2k4-second-host.py` (offline,
   deterministic, layers [0]-[3] with negative controls) run once:
   FAILURES: 0.

## Observations

- The 124th kit 2 script completes in ~6 min on this host (the 132nd
  host log estimated ~7 min); the run 1 process lingered as a zombie
  after stdout completed (init does not reap in this minimal
  environment), which is an environment artifact, not a script
  defect; exit status was confirmed from the completed stdout and
  the byte-identity of the full 41-line output.
- With this kit, every second-host-verification item carried over by
  the 132nd host log is closed except the 125th kit 1 script
  verification (the 125th kit 2 is already second-host confirmed via
  the 126th kit 4, verified in kit 2 of this session).
- Cascade confirmation now covers: 124th k2 -> 122nd k2 -> 117th k7
  -> 116th..112th chains, and 124th k4 -> 121st k2 -> 120th k1 ->
  119th k1 -> 118th pagination audit chain, each at byte-identity on
  this host.

## Next

- Remaining audit-lane item: 125th kit 1 script second-host
  verification (dir identification needed; 125th k2 = 3350723d
  already verified).
- Next closeout window: (82cd61b6, new HEAD] once this kit and the
  parallel-lane commits land; heavy work, deferred to a later host.
- Measurement lane: rows 545-703 all resolved as third-impl scratch
  (53/53 in segment 651-703 after kit 1); gate confirmation requires
  a compiler and remains out of reach on this host profile; chain
  insertion belongs to the chain owner.

## Files

- `research/experiments/n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host/`
  (README, output x5, scripts, MANIFEST-sha256)
- This log.
