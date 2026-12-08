# n11 in-flight lane preverify: 34912 (rank-4 closeout-queue lane; read-only) — 39/39 measured rows all-WIN with full two-implementation agreement, BAD=0

Experiment date: 2026-12-08 (~17:08Z snapshot). Session: 16:15Z
long-term-lane session, continued after context compaction (same
session that published the 25835+16008 preverify kit bc65310c
minutes earlier; same pinned parser).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34912
included) are UNKNOWN at all times. No verdict is consumed;
every row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner.**

## What this is

Independent read-only re-derivation of the completed rows of the
class-34912 lane (closeout-queue rank 4 in the 1530Z census),
using the published fixed `preverify_lane.py` (byte-identical
sha256
`707a762c1d509302dfc4267527f6ee286600e824b1f77aaf0c8b4b05397fdbf9`).
From-scratch parser; the lane's own assemble/consolidate scripts
are NOT used; the lane directory is NOT written. The lane's
driver was live and progressing at snapshot time; this is an
in-flight snapshot, not a closeout. One lane per invocation
(standing lesson).

## Results

### class-34912 (rows 1342-1395, 54; snapshot 17:08Z)

- 39 rows complete, **BAD=0**, 15 pending (r1381-r1395).
- **WIN 39 / LOSS 0 / INDET 0** — every measured row of this
  segment is a WIN so far.
- All 39 rows: gate 4/4 node-exact, third A/B node-identical,
  two-implementation agreement, key_ok vs the pinned worklist
  (39/39 `key_ok=True | node_exact=True` in the per-row table).
- Zero corroboration gaps: no gate-only WIN rows, no
  gate-indef rows, no pending thirds among completed rows.

## Files

- `scripts/preverify_lane.py` — byte-copy of the published fixed
  parser (sha256 above; usage `preverify_lane.py <lane_dir>
  <report_path>`, read-only).
- `output/report-34912-1708z.txt` — full per-row table.

## Incidents

None. Read-only run; lane dir untouched; driver left running
(owned by its session's sandbox).

Verdicts NOT consumed; 11x11 empty board UNKNOWN. check.py /
build.py not run (no repo checkout in sandbox; n11-lane
convention).
