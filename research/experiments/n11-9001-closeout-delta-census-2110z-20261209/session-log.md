# Session log: n11 9001 closeout delta census kit (2110z, 2026-12-09)

Second-host, non-mount session. Goal: machine-verify the class-9001
stage-2 census delta (the transition from the stage-1 1850Z post-state
to the post-9001 state) against the 1810Z pre-registered expectations
row, from pinned public blobs plus the lane blobs, with a newly written
census script.

## What was done

1. Zero-transcription batch fetch of 25 of the 32 public inputs from
   the published kits (tool-result JSON -> structured extraction ->
   sha256 all PIN-MATCH; the remaining 7 of the 32 are consumed via
   their pins / stage-1 report anchor). Re-ran the published
   `stage1_rederive.py` (1955z kit): OK=159 BAD=0, report byte-identical
   to the published blob (fourth host to reproduce the stage-1 chain).
2. Staged the lane blobs (`raw-done-9001.txt`,
   `results-gate-9001.csv`, `worklist-9001-segment.csv`, k18cal pair,
   `lane9001.log`, `dup-partner-predictions-9001.txt`) from the mount
   lane output directory, all sha-pinned.
3. Wrote `scripts/delta_9001.py` (S0 pins -> S1 lane raws -> S2 key
   structure -> S3 ledger accounting -> S4 census arithmetic vs the
   prereg row -> S5 r7695 profile -> S6 drain stage judgment via the
   published `drain_check.py`). First execution surfaced 5 BADs, all
   script-side interpretation bugs (below); after fixes:
   mount-strong OK=102 BAD=0 (two runs byte-identical incl. the
   constructed planner), public-only OK=86 BAD=0.

## Script interpretation bugs found and fixed (first execution; all
   caught by the checks themselves, none affected any pinned number)

1. lane log START lines carry a `HH:MM:SS START rNNNN` timestamp
   prefix and 30M escalations re-START the same row: count distinct
   row ids (62 START lines, 59 distinct).
2. worklist "dup groups 3597" counts keys with >= 2 member rows, not
   all groups (59,962 keys total).
3. the ledger csv part2of2 has NO header line (only part1 does);
   dropping one header per part lost a row (1258 vs 1259).
4. ledger-only 674 is a ROW count matched by row id / probe_order
   (ledger csv column 1), not a key-set difference; row-id matching
   reproduces 674 exactly, and 677 vs the snapshot-only 1445Z
   baseline, the difference being exactly the three 5746 anchor
   ledger rows r5442/r5443/r5445 (machine-pinned both directions).
5. closed-groups.csv is row-level (98 data rows = 49 groups x 2
   member rows); count distinct keys for "closed groups 49".

## Mount-side change noticed this session

The mount lane's full worklist moved from
`worklist-9001-segment-full.csv` (lane root) to
`input/probe-worklist.csv` during the mount session's 11426-lane
preparations. sha256 unchanged
(`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
so the mount-strong checks remain valid; the kit records the new
location. A first re-run attempt with the stale path silently degraded
to public-only mode (caught by comparing run logs, not by a failure).

## Transcription incidents

None in this kit's own staging (all blobs batch-fetched and sha-verified
before use). The two hand-transcription incidents of the earlier
1955z session (v2-run1.txt, partner-recheck.txt) were both caught by
the S0 pin gate and are recorded in that kit's session log.

## Outputs

- `output/constructed-post9001-planner.csv` - the pinned 1445Z
  planner plus the two completed drain stages (1016 stage-1 55/55,
  9001 stage-2 59/59); 11426/11779 rows left at pre-drain values.
- `verify/run1.log` / `verify/run2.log` - mount-strong runs,
  byte-identical; `verify/public-only-run.log` - public-only run;
  `verify/determinism-check.txt` - hashes.
