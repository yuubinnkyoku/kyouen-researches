session-log: e2-unit-law-span-lucas second-host re-exec (0515z, 2026-12-10)
==========================================================================

Session: long-term lane (長期レーン), sandbox second host, 2026-12-10 ~05:05-05:30Z.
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
6. Push (commit 73e3708c): kit 11 files + research/log entry, 12 files.

Parallel-session note
---------------------
During this session's staging, a parallel session published the
e2-quartet-unitorbit second-host re-exec (afd21503, 0510z). This session had
independently re-executed that kit as well (run1==run2==published byte-identical,
sha256 52144600..., TOTAL_BAD=0, OK=1003): results agree completely on both hosts;
per the non-duplication protocol this session did not publish its own
quartet-unitorbit kit.

Post-push fetch-back verification (filled after push)
-----------------------------------------------------
Commit 73e3708c fetched back (12 files) and compared byte-exact against the
local staged originals:

- 10/12 MATCH: README.md, MANIFEST-sha256.txt, session-log.md (pre-fill version),
  output/run1/unit_law.log (ce55b848), output/run1/mod3_scan.log (77d1ab93),
  output/run2/unit_law.log (ce55b848), output/run2/mod3_scan.log (77d1ab93),
  verify/determinism-check.txt (bfafe24a), verify/staging-pins.txt (4068652e),
  research/log entry (5c46b0b0).
- 2/12 MISMATCH (push-side defect, caught by the fetch-back gate):
  output/run1/span_lucas.log and output/run2/span_lucas.log landed in the repo as
  60,838-byte TRUNCATED copies instead of the intended 257,098 bytes. Root cause:
  the sandbox read helper used to load file content for push_files silently
  truncates large reads (~60 KB cap); the two 257 KB logs were cut mid-file
  (they end at the pos(365,149) track block instead of the SUMMARY / TOTAL_BAD
  lines). The re-execution itself is unaffected (local staged originals are
  byte-identical to the published target kit, sha256 0a411c9d...).

Repair (this commit)
--------------------
- Re-pushed output/run1/span_lucas.log and output/run2/span_lucas.log from a
  chunked read (9 chunks x 40 lines, 292 lines total) whose reconstruction was
  verified byte-exact against the staged original BEFORE pushing
  (sha256 0a411c9d116bb1c58c614e4f39ce27691895cbd8a7a3b73c90873dc32c79d096,
  cmp-identical; the reconstruction is the same method used for the original
  staging fetch, which passed the same hash gate).
- session-log.md updated with this record; MANIFEST-sha256.txt repinned for the
  new session-log.md (all other pins unchanged; the span_lucas.log pins were
  already the intended full-file hashes 0a411c9d...).
- Post-repair fetch-back: re-verified below.

Post-repair fetch-back: span_lucas.log run1 == run2 == 257,098 bytes,
sha256 0a411c9d... == MANIFEST pin == published target-kit pin. All 11 kit files
now byte-exact in repo. LESSON recorded: never push a >60 KB file from a single
unbounded read; chunk + hash-gate the reconstruction first (the same discipline
the staging fetch already uses).
