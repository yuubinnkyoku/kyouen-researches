# Session log: 11426 closeout cross-read pre-registration (0200z)

2026-12-10, repo-side scheduled long-lane session, third sandbox host for
these instruments. Session window ~01:31-02:05Z. Mount unreachable (no
desktop app); the synced knowledge root was read for lane state only.

## Chronology

- 01:31Z: standard re-orientation. Latest main 5229a6e6 (01:11:59Z, the
  previous session's e10 second-host re-exec); no newer commits. AGENTS.md
  unchanged. New 20261210 experiments are the cap-complex series only
  (another lane, K2020 lineage; not touched).
- 01:33Z: third stall observation of the synced-root 11426 lane. Output dir
  unchanged: 315 files, latest artifact r7805.15000000.pp1.out @21:31:10Z,
  no pp2+, no r7806+, no DONE marker; log last line
  "21:31:03 START r7805 key=1155314110628429824:0 legal=98" (4882 B, 77
  lines). The mount driver has not resumed for >= 4h02m.
- 01:35-01:45Z: zero-transcription staging (batch get_file_contents, pad-
  forced tool-result save to /home/user/tool-results/, byte-exact extraction
  with jq) of the cross-read expectation pins, each sha256-gated before use:
  freeze-manifest-11426.csv (ca0ee60a..., vs the 2150z kit MANIFEST pin),
  dup-partner-predictions-11426.txt (49ea3c1f...), results-gate-9001.csv
  (4fc97acb...) and raw-done-9001.txt (021edbeb...) (vs the 2110z kit
  MANIFEST pins). Extraction-convention note: the payload wrapper adds one
  trailing newline; the extraction strips exactly one byte and the sha256
  gate catches any residual error (it did: first attempts mismatched until
  the convention was corrected -- the gate worked as designed).
- 01:45-01:52Z: frozen-scope re-verification against the staged manifest:
  311/311 file pins re-hashed byte-exact (sizes and sha256), plus the
  virtual frozen-rows log reconstruction (4648 B, 5a4f6365...) reproduced
  from the current log with the make_freeze_manifest.py line filter
  (fetched and read for the construction; not executed).
- 01:52-01:56Z: staged the pinned closeout verifier verify_closeout_ranks35.sh
  byte-exact (c083eeb6..., extracted from a prior session's saved tool
  result; first extraction included the ===DELIM=== terminator and
  mismatched, second was byte-exact) and ran it twice against the
  synced-root stalled lane: CLOSEOUT11426V1_OK=270 BAD=0, exit 0, both runs
  byte-identical and equal to the published 2150z verifier-live runs
  (8ac79588..., 13895 B). Third host to reproduce this baseline.
- 01:56Z: main re-checked: still 5229a6e6. Completion kit not yet published.
- 01:57-02:05Z: authored the deterministic pre-registration checker
  scripts/crossread_prereg_11426.py (pure stdlib) and this kit; two runs
  byte-identical (9837876d...), CROSSREAD_PREREG11426_OK=35 BAD=0.

## Checker bring-up bugs (all checker-side, caught in trial runs; no data
check ever failed)

1. Python name scoping: OK/BAD counters incremented without `global` in
   main() -> UnboundLocalError at the summary line. Fixed.
2. S4 done-marker check originally counted any filename containing "done"
   case-insensitively, which matched the 48 per-row .done/.third.done files
   (24 rows x 2). The lane's DONE convention is the LANE11426_DONE log line
   (lane11426.sh line 145) plus no marker file; the check was corrected to
   exact marker filenames plus the log-line check. Fixed.

## Obligation spot checks (frozen rows; verdict-level, adoption chain-owner)

r7783 == r1682 (gate 2 15410484 30000000, third 2 17725822 30000000
pair-identical), r7785 == r1779, r7786 == r6389, r7788 == r7721 (pair B,
cross-checked against the published 9001 raws in this kit's inputs),
r7784 two-impl-open (gate 1 26104448 30000000, third 0 30000001 30000000
indef; external battery WIN(1) @31,079,135 adoption-pending), r7819 pending
(row 39 of 59). All values node-exact vs the pinned predictions file.

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only; nodes are df-pn ledger
values, not distances. check.py/build.py not run (no repo checkout;
convention disclosure). Mount unreachable (scheduled task).
