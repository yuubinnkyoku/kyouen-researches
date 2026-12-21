session-log: e2-bigunit-pairverify second-host re-exec (0535z, 2026-12-10)
=========================================================================

Session: long-term lane (長期レーン), sandbox second host, 2026-12-10 ~05:26-05:40Z.
Environment: node v22.23.5, Python 3.12.14, fresh sandbox; no repo checkout
(GitHub API fetch/push only); user's computer (mount) unreachable (scheduled task).

Target: research/experiments/e2-bigunit-pairverify-20261209/ (K1950).

Steps
-----
1. Latest main re-fetched before starting this target (HEAD 03c55ae7, this
   session's own branch-orbit-closure fetch-back fill); no bigunit-pairverify
   re-exec existed. Noted new s11-lane commit e44646c6 (e14, fix to e13's CF
   far-field primitive criterion) - unrelated path, no conflict.
2. Kit contents verified by directory listing: the repo holds only
   README.md + 3 scripts + 2 outputs. The README-described heavy scripts
   (probe_periods.js / bigunit.js / pair2_mod.js) and their outputs are NOT in
   the repo (lost in the author-side OOM resets per the target README's own
   history section). Re-exec scope = necessity_scan.js v3 only; disclosed in
   README/verify files of this kit.
3. Inputs fetched zero-transcription (5 files). branches_110.txt (e9935149...)
   and common.js (926350c4...) byte-identical to the copies gate-verified in
   tonight's e2-unit-law-span-lucas re-exec.
4. Two isolated dirs (run1/run2): `node scripts/necessity_scan.js 1000`
   ~3.5-4.5 s per run, both exit 0. stdout = report (21 data lines + final
   wall-clock line), stderr = 1 progress data line + node startup warning.
5. Comparisons: run1 == run2 == published with only the "done in <X>ms" line
   differing (4311/3398 vs published 4767 ms); all data lines raw-identical,
   including all 12 DEAD-CERT samples and the 14/14 pair check. Progress data
   line raw-identical; ms + PID are environment noise (the published copy
   contains the author's own PID 341 - same sandbox capture convention as the
   span111 kit).
6. Push: kit 10 files + research/log entry.

Post-push fetch-back verification (filled after push)
----------------------------------------------------
Commit 2b14673f fetched back (10 files: 9 kit files + research/log entry) and
compared byte-exact against the local staged originals: 10/10 MATCH, no repair
needed (all files are small; no chunked push required for this kit).
