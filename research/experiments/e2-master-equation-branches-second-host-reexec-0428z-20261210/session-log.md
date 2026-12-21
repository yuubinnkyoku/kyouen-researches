# Session log: e2-master-equation-branches second-host re-exec (0428z, 2026-12-10)

## Context

- Hourly long-term lane (n11, 長期レーン). This session's target chosen after checking latest main:
  K1944 `e2-master-equation-branches-20261209` is the root of the e2 chain and had no
  second-host re-exec kit yet (e2-e12 and e13 all had theirs; e2-wcensus-span16m downstream
  re-exec was closed earlier this session at 0410z).
- Latest main at start: 71bcc91b (own e2 fetch-back commit). At push preparation: e81466d4
  (parallel session's e13 constructive-points kit, unrelated path).

## Environment

- Vibe upgraded sandbox (Koyeb remote), node v22.23.5, jq 1.7. No ps, no /usr/bin/time.
- User's computer unreachable (scheduled task without desktop app). No repo checkout;
  all repo access via GitHub App get_file_contents / push_files with zero-transcription protocol.
- MID-SESSION INCIDENT: the remote environment died ("Failed to execute Koyeb remote command")
  and was reset to a fresh state. Lost: staging dir + a completed run1 census (discarded).
  Survived: tool-result JSONs (chat files). Staging was rebuilt from the blob-verified fetch
  artifacts (M2 scripts, M3c published outputs) and the entire two-run pipeline was executed
  after the reset. This is disclosed as an environmental fact; it does not affect validity
  because every input was re-verified by git blob sha1 after rebuild.

## Protocol

1. Fetch 6 scripts + 6 published outputs from main @71bcc91b (batches M2/M3c), pad-saved,
   extracted, git blob sha1 verified vs fetch meta: 12/12 OK.
2. Discovered the +LF law (see README): original MANIFEST pin == sha256(repo bytes + LF) for all
   12 files. Recorded, and used as an additional verification channel.
3. Executed the full 6-stage pipeline twice (run1, run2) with the exact published invocations
   (roots list read from published sporadic log headers).
4. Compared run1 vs run2 vs published+LF; timing tokens normalized where present.
5. Assembled this kit + companion log, re-fetched latest main, pushed, fetch-back verified.

## Results

- e2_master_verify.log / e2_w_census_1m.log / e2_branch_table_1m.log:
  run1 == run2 == published+LF byte-exact; raw sha256 == original MANIFEST pins (c3ee11cf /
  6e009493 / 3a64309f). Strongest possible cross-host check: second host reproduces the author's
  pinned pre-push bytes exactly.
- e2_census_60000.log / e2_sporadic_scan_x.log / e2_sporadic_scan_y.log:
  timing-normalized run1 == run2 == published+LF identical; raw diffs are wall-clock tokens only
  (2 lines / 38 tokens / 38 tokens). All point lines, span tables, root-pair lines, and
  classification lines byte-identical.
- Semantic reproduction: 208 census points (span<=60000), 106 (w,r) classes, T1-T5 all PASS,
  420 w-census points / 1333608 divisor-square tests, 212 branch classes, sporadic scans
  0 NEW on all 37 roots both directions.

## Verdicts

- 11x11 empty board: UNKNOWN (unchanged). No WIN/LOSS consumed; rulings are chain-owner only.
- check.py / build.py: not run (no repo checkout), disclosed per convention.

## Post-push record

- Push commit: 031d442e687c5480ec653a31c4d5d038a35daf3b (18 files: 17 kit + companion log research/log/2026-12-10-e2-master-equation-branches-second-host-reexec.md).
- Fetch-back verification (batch M4): 18/18 byte-exact vs local staging AND 18/18 git blob sha1 MATCH vs fetch meta. No push-artifact newline loss this time (unlike the original kit).
- This MANIFEST repin: session-log.md updated with this record, MANIFEST-sha256.txt session-log entry repinned in the same commit.
