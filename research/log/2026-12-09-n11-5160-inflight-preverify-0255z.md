# n11 5160 lane third-party inflight preverify ~0255Z 2026-12-09

**Standard 11x11 empty board: UNKNOWN.** All closure classes UNKNOWN at
all times; no verdict consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only.

## Summary

Third-party (claim 526dd133 session) read-only live-snapshot
pre-verification of the 167th class-5160 lane (probe worklist rows
1396-1450, 55 rows), owned and actively driven by the parallel ~02:06Z
session. Snapshot ~02:49-02:51Z.

- **NEW FROM-SCRATCH PARSER** (`preverify_5160.py`): no owner-published
  parser existed for this lane. Field conventions re-derived from the
  raw transcripts and cross-checked against the published 34197/15601
  conventions (identical shapes). Adds V0-V4 checks (pins, 55/55
  input-vs-worklist, string-key dup scan 0/0, k18cal fleet values,
  INFLIGHT-THIRD live-race classification).
- **rows total=55 PASS=28 FAIL=0 PENDING=26 INFLIGHT-THIRD=1.
  PREVERIFY_BAD=0.** PASS verdicts: **19 WIN / 9 LOSS / 0 INDET**.
  Two-impl agreement 28/28.
- r1424 INFLIGHT-THIRD: gate 4/4 WIN(1) @15,504,428 @30M verified
  (15M escalation precondition verified); third pair not yet written
  at snapshot (owner lane active) - disclosed, not a FAIL.
- r1423 notable: two-impl WIN(1) with third escalation (gate @12,724,415
  @15M, third INDET @15M -> pair WIN(1) @15,074,979 @30M clean).
- Lane-history disclosure: lane orphaned ~23:00Z Dec-8 to 02:00:53Z
  Dec-9 (owner reclaim with SKIP chains); all 28 completed rows
  re-derive cleanly, no state damage.
- 2 runs byte-identical, exit 0 both; 436-file sha256 manifest, no
  read errors.

## Files

- `research/experiments/n11-5160-inflight-preverify-0255z-20261209/`:
  README.md, scripts/preverify_5160.py, report-run1.txt, report-run2.txt,
  manifest-5160-0255z.txt

## Epistemic footer

Standard 11x11 empty board remains UNKNOWN. Read-only third-party
snapshot; does not adjudicate, consume, or publish any verdict.
check.py/build.py not run (no repo checkout; conventional disclosure).
Computer unreachable (scheduled-task execution).
