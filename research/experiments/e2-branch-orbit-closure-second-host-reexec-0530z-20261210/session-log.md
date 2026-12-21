session-log: e2-branch-orbit-closure second-host re-exec (0530z, 2026-12-10)
==========================================================================

Session: long-term lane (長期レーン), sandbox second host, 2026-12-10 ~05:15-05:35Z.
Environment: node v22.23.5, Python 3.12.14, fresh sandbox; no repo checkout
(GitHub API fetch/push only); user's computer (mount) unreachable (scheduled task).

Target: research/experiments/e2-branch-orbit-closure-20261209/ (K1946).

Steps
-----
1. Latest main re-fetched before starting this target (HEAD b0ad8360, partner-spectrum
   fetch-back fill by a parallel session); no branch-orbit-closure re-exec existed.
2. Kit inputs fetched zero-transcription (6 files: 3 scripts + 3 published outputs).
   sha256 pins 6/6 DIRECT MATCH (no +LF restoration needed; see verify/staging-pins.txt).
3. Two isolated staging dirs (run1/run2), kit layout scripts/../output:
     branch_orbits.js  ~0.2 s   (both runs)
     brute_q24m.js     ~0.2 s   (stdout capture; both runs)
     sweep_branches.js ~210 s   (both runs)
   All exit 0; stderr only the sandbox node startup warning (UNDICI-EHPA, PID varies).
   One transient sandbox (Koyeb) "artifact files could not be saved" error occurred
   between run2's branch_orbits and brute runs; the filesystem changes had already
   persisted (branch_orbits.log complete, hash-verified) and the environment
   recovered immediately; no run had to be discarded.
4. Comparisons:
   - branch_orbits.log: run1 == run2 == published byte-identical
     (28790936..., 257,557 bytes).
   - brute_q24m.log: run1 == run2 == published byte-identical (e587c4d8...).
   - sweep_branches.log: run1 == run2 == published with timing-token normalization
     ([0-9]+(\.[0-9]+)?s -> Ts); raw diffs confined to the 6 wall-clock values;
     all data lines (candidate counts, solutions, orbits, reconstruction status)
     raw-identical. Reproduced numbers in verify/determinism-check.txt.
5. Push: kit 11 files + research/log entry. The two 257,557-byte logs are pushed from
   chunk-verified reconstructions (9 chunks x 40 lines each, reconstruction
   hash-checked against the staged original BEFORE pushing) - the lesson recorded in
   the unit-law kit repair (single unbounded reads truncate ~60 KB) is applied here
   from the start.

Parallel-session note
---------------------
During this session, parallel sessions published e2-quartet-unitorbit (afd21503) and
e2-partner-spectrum (a45dcfa5) re-execs. This session independently re-executed both
kits as well (quartet-unitorbit: run1==run2==published byte-identical 52144600...,
TOTAL_BAD=0, OK=1003; partner-spectrum: run1==run2==published(+LF) byte-identical
72014c6d..., 850,000,017 iterations, 17 hits, TOTAL_BAD=0). Both agree completely
with the parallel publications; per the non-duplication protocol this session did not
publish its own copies of those two kits.

Post-push fetch-back verification (filled after push)
----------------------------------------------------
Commit 843b4d71 fetched back (12 files: 11 kit files + research/log entry) and
compared byte-exact against the local staged originals:

- 12/12 MATCH, including both 257,557-byte branch_orbits.log files
  (sha256 28790936... on repo == staged == target-kit MANIFEST pin) and both
  sweep_branches.log files (264c5214... / ad904296... == staged, timing lines
  as disclosed). README/MANIFEST/session-log/verify files and the log entry all
  byte-exact. No repair needed: the chunk-verified push landed complete on the
  first attempt (the unit-law kit lesson applied from the start).
