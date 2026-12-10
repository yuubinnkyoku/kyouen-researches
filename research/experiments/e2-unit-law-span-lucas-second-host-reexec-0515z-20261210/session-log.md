session-log: e2-unit-law-span-lucas second-host re-exec (0515z, 2026-12-10)
==========================================================================

Session: long-term lane (長期レーン), sandbox second host, 2026-12-10 ~05:05-05:20Z.
Environment: node v22.23.5, Python 3.12.14, fresh sandbox; no repo checkout
(GitHub API fetch/push only); user's computer (mount) unreachable (scheduled task).

Target: research/experiments/e2-unit-law-span-lucas-20261209/ (K1949).

Steps
-----
1. Latest main re-fetched at session start (HEAD 4d764717, e2-collision-census re-exec
   by a parallel session). AGENTS.md re-read; no e2-unit-law-span-lucas re-exec existed.
2. Kit inputs fetched zero-transcription (8 files: 5 scripts + 3 published outputs).
   git blob SHA-1 gate 8/8 MATCH; sha256 pins 8/8 DIRECT MATCH (no +LF restoration;
   see verify/staging-pins.txt).
3. Two isolated staging dirs (run1/run2), kit layout scripts/../output, cold
   fu_cache.json in each. Executed:
     unit_law.js (~0.2 s), span_lucas.js (~0.4 s), mod3_scan.js 1000 3000 (~0.35 s)
   All exit 0; stderr only the sandbox node startup warning (UNDICI-EHPA, PID varies).
4. Third cold dir: span_lucas.js re-run without any cache -> byte-identical
   (cache-independence confirmed on this host).
5. Byte-identity: all three outputs run1 == run2 == cold == published (MANIFEST pins):
     unit_law.log    ce55b848...
     span_lucas.log  0a411c9d...
     mod3_scan.log   77d1ab93...
   TOTAL_BAD=0, STATUS=COMPLETE in all logs. Reproduced numbers in
   verify/determinism-check.txt (14 pairs SHARED=12 DIFFER=0, 2 CF-cap DEFERRED;
   138/138 UNIFORM tracks stabilized; 1,001,000-branch mod3 census zero mod3=2).

Parallel-session note
---------------------
During this session's staging, a parallel session published the
e2-quartet-unitorbit second-host re-exec (afd21503, 0510z). This session had
independently re-executed that kit as well (run1==run2==published byte-identical,
sha256 52144600..., TOTAL_BAD=0, OK=1003): results agree completely on both hosts;
per the non-duplication protocol this session did not publish its own
quartet-unitorbit kit.

Post-push fetch-back verification: PENDING (filled after push).
