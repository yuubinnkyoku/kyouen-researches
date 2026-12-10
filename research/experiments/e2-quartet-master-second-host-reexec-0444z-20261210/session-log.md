# Session log: e2-quartet-master second-host re-exec (0444z, 2026-12-10)

## Context

- Hourly long-term lane (n11, 長期レーン). Third re-exec target of this session, after the e2
  chain trunk closed (root K1944 at 0428z, validity-criterion K1973/K1974 at 0433z): the
  quartet master kit (K1952) is the root of the quartet sub-series (partner-orbits,
  unitorbit) and consumes the same K1947 branch-table original as the trunk kits.
- Latest main at kit preparation: 55951bd3 (own validity-criterion fetch-back commit).

## Protocol

1. Fetched 2 scripts + branch table input + 2 published outputs + README + MANIFEST
   (batch M7), git blob verified 6/6, sha256 pins 6/6 DIRECT match (no +LF adjustment;
   this kit's pins equal repo bytes).
2. Executed both scripts twice in isolated kit-layout directories (scripts resolve paths
   relative to __dirname; a first flat-layout attempt failed with ENOENT and was
   restructured - no output was produced by the failed attempt, nothing discarded).
   seed_search invoked with T_MAX=50000000 per the published log header.
3. Compared run1 vs run2 vs published byte-exactly (both scripts' outputs carry no
   timestamps; direct comparison).
4. Assembled kit + companion log, re-fetched latest main, pushed, fetch-back verified.

## Results

- quartet_master.log: run1 == run2 == published BYTE-IDENTICAL
  (98e60410..., == MANIFEST pin). TOTAL_BAD=0 / QUARTET_MASTER_PASS.
- seed_search.log: run1 == run2 == published BYTE-IDENTICAL
  (dfdf1c6f..., == MANIFEST pin). 8 seeds = known 7 + family n=5 rediscovery,
  no new seeds. TOTAL_BAD=0 / SEED_SEARCH_PASS.
- Runtime: quartet_master ~0.1s; seed_search ~220-250s per run at T_MAX=50M.

## Verdicts

- 11x11 empty board: UNKNOWN (unchanged). No WIN/LOSS consumed; rulings are chain-owner only.
- check.py / build.py: not run (no repo checkout), disclosed per convention.

## Post-push record

- Push commit: b684062dda092c97f4b120038bf04f702fcaabcf (10 files: 9 kit + companion log research/log/2026-12-10-e2-quartet-master-second-host-reexec.md). Push landed on top of parallel-session commit 1f986166 (e13 re-exec kit, unrelated path).
- Fetch-back verification (batch M8): 10/10 byte-exact vs local staging AND 10/10 git blob sha1 MATCH vs fetch meta.
- This MANIFEST repin: session-log.md updated with this record, MANIFEST-sha256.txt session-log entry repinned in the same commit.
