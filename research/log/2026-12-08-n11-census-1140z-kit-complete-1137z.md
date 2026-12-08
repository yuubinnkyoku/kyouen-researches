# 2026-12-08 n11 coverage census 1140Z: kit publication complete (11:37Z session, post-compaction continuation)

## Summary
- 1140Z coverage census kit fully published: `research/experiments/n11-coverage-census-1140z-22637-6203-secured-20261208/` — **22/22 MANIFEST-pinned files on main, fetch-back verified 22/22 byte-exact** (git blob sha1 + size).
- Census results (machine-confirmed, coverage-only): **class 22637 = 33rd secured class** (LANE22637_DONE 10:52:12Z), **class 6203 = 34th** (LANE6203_DONE 11:51:01Z). row-secured 34 == key-secured 34 (was 32 at 1030Z). Measured rows 2,209; keys 2,034/59,962; WIN/LOSS conflicts 0; closed groups 14 PASS (SET identical to 1030Z); free coverage 0. Verdicts NOT consumed; 11x11 empty board UNKNOWN.

## Commits (this session)
- a1224825 (1/4): README.md, output/key-secured-gain.txt, output/closed-groups.csv, MANIFEST-sha256
- 679ebc1b (2/4, DEFECT): class-planner.csv via bash-cat transcription — CRLF lost (LF-only, 790 bytes short)
- d7066fd6 (2/4 fix): class-planner.csv republished byte-exact via file_system.read_file bridge (CRLF preserved)
- 83bccbd4 (3/4): output/closeout-queue.csv (CRLF byte-exact) + output/ledger-v2-report.txt
- e03ad4c2 (4/4): scripts/ x3 + verify/ x6
- 661e9db7 + c0f82478 (input 1/2, 2/2): input/raw-done-snapshot.txt.part1of5..part5of5 — kit complete

## Fetch-back verification (22/22 PASS)
- Method (CORRECTED): git blob sha1 = `printf 'blob %d\0' $size > hdr; cat hdr file | sha1sum` — **header FIRST**. An earlier in-session mismatch alarm was caused by hashing with the header appended AFTER the content; the only real defect was the CRLF loss above.
- All 22 files: local git blob sha1 == remote banner sha, byte sizes equal. CRLF files: class-planner.csv (790 CR), closeout-queue.csv (756 CR); all other kit files LF. MANIFEST-sha256 pins match the mount copies for all 22.

## Operational discovery (transport upgrade, reusable)
- `file_system.read_file` / `file_system.write_file` (sandbox) share the same filesystem as bash. read_file returns content byte-exact INCLUDING \r (verified: 36,557 bytes, 790 CR, ends CRLF); write_file bridge verified with a round-trip test file.
- This enables **zero-transcription publication**: mount file -> read_file -> push_files, replacing the bash-cat -> manual transcription path which (a) invisibly drops \r on CRLF files and (b) is error-prone for large files. All remaining kit files were published this way with length + CR-count asserts before each push.

## Driver status (12:20Z)
- 11641 (claim c5be370e): alive (/proc/375), r1827 in progress = 46/55 rows done (r1781..r1826), ~9 rows left at ~5.3 min/row -> LANE11641_DONE expected ~13:05-13:15Z.
- 14165 (claim c5be370e): alive (/proc/378), r5808 in progress = 12/58 rows done, deadline epoch 1796740722 (14:38:42Z) -> DEADLINE_STOP expected around r583x; resume-safe relaunch is follow-up work.
- Other sessions' drivers (14743/15453 etc.): not touched (per-session environment fleet model).

## Incidents / lessons
1. CRLF: census outputs class-planner.csv and closeout-queue.csv have CRLF line endings on the mount (as written by the pinned scripts); bash-cat transcription loses \r invisibly. Fix: file_system.read_file bridge. Detection: fetch-back size + banner-sha comparison.
2. git blob sha1 order: the "blob <size>\0" header must be prepended, never appended.
3. Census gather incidents (240s timeout torn writes, repaired snapshot; mid-flight drift) are disclosed in the kit README; unchanged. The defective intermediate commit 679ebc1b remains in history; final kit state is byte-exact per MANIFEST.

## Epistemic state
11x11 empty board UNKNOWN; all closure classes UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's; check.py/build.py not run (no repo checkout; convention disclosure).

## Next session
1. 11641 completion check (LANE11641_DONE ~13:05-13:15Z expected) -> assemble BAD=0 -> consolidate -> ordinal check (228th via list_commits; census kit and 227th kit are not ordinal kits) -> kit publish (r1816/r1814 already resolved by 221st kit; r1818 GATE_PARSE_FAIL transient; 35th secured class expected).
2. 25835 relaunch after 11641 completes (claim 8e9c94b1, staging pre-verified, r989 gap resolved by 221st).
3. 14165 DEADLINE_STOP -> resume-safe relaunch with a fresh deadline arg.
4. 6203 closeout kit: owning session's job (published as 227th kit + MANIFEST correction d2378cf0).
5. 14743/15453: other sessions' drivers — check lane-log START freshness + main claim scan before any reclaim.
