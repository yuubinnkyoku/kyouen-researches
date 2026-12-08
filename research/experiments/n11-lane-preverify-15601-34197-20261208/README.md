# n11 in-flight lane preverify: 15601 + 34197 (BAD=0 x2, read-only) — new r3006 gate-only WIN corroboration gap flagged

Experiment date: 2026-12-08 (~16:30Z snapshots). Session: 16:15Z
long-term-lane session (successor of the 15:07Z session that
reclaimed both lanes, claim 21872379; same session that published
the 232nd r3005 battery kit).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (15601,
34197 included) are UNKNOWN at all times. No verdict is consumed;
every row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner.**

## What this is

Independent read-only re-derivation of the completed rows of the
two in-flight lanes owned by this lane series, using the published
fixed `preverify_lane.py` (byte-identical sha256
`707a762c1d509302dfc4267527f6ee286600e824b1f77aaf0c8b4b05397fdbf9`,
same script as the 14165/15453/14168 orphan preverify kit, commit
4fd02116). From-scratch parser; the lanes' own assemble/consolidate
scripts are NOT used; the lane directories are NOT written (reports
live in this kit). Both lanes' drivers were live and progressing
at snapshot time (16:27-16:30Z); these are in-flight snapshots,
not closeouts.

## Results

### class-15601 (rows 2780-2835, 56; snapshot 16:29Z)

- 14 rows complete, **BAD=0**.
- WIN 6 [r2782, r2783, r2784, r2785, r2787, r2789] / LOSS 8
  [r2780, r2781, r2786, r2788, r2790, r2791, r2792, r2793] /
  INDET 0.
- All 14 rows: gate 4/4 node-exact, third A/B node-identical,
  two-implementation agreement, key_ok vs the pinned worklist.
- r2791: gate LOSS@15M, third resolved LOSS@30M (third 15M INDET
  escalation) — two-impl agree on result=2.

### class-34197 (rows 3004-3059, 56; snapshot 16:30Z)

- 7 rows gate-complete + 6 third-complete, **BAD=0**.
- WIN 1 [r3006] / LOSS 5 [r3004, r3007, r3008, r3009, r3010] /
  gate-indef-30m 1 [r3005].
- **r3005** (the segment's first gate-indef-30m row) is resolved
  LOSS(2) @100M with two-implementation agreement by the 232nd
  host kit published by this session
  (`n11-indef100m-battery-class34197-r3005-two-hundred-thirty-second-host`,
  commit 28f66eb7); the lane's pinned gate-indef-30m record is
  superseded for escalation purposes. A parallel session's result
  kit (75a72f6c) corroborates; race disclosed in the 232nd kit
  session log addendum (e588dcfa).
- **NEW open gap flagged: r3006 is a gate-only WIN corroboration
  gap** — gate 15M 4/4 INDET -> 30M 4/4 node-exact result=1
  @25,812,344 (r3006.done `1 25812344 30000000`), third A 15M
  INDET -> 30M INDET runlimit:cap (30,000,001 nodes;
  r3006.third.done `0 30000001 30000000 indef`, B not run per
  lane protocol). Same class as r1399 (224th kit) and r1564
  (15453): the 34197 closeout needs a third-60M battery for
  r3006 (WIN-keyed: gate/third disagreement would be an immediate
  two-impl conflict flag).
- r3010: gate LOSS@15M complete, third pair in flight at snapshot
  time (live driver, not a gap).

## Files

- `scripts/preverify_lane.py` — byte-copy of the published fixed
  parser (sha256 above; usage `preverify_lane.py <lane_dir>
  <report_path>`, read-only).
- `output/report-15601-1630z.txt`, `output/report-34197-1630z.txt`
  — full per-row tables (gate | third | key_ok | node_exact).

## Incidents

None. Read-only run; lane dirs untouched; both drivers left
running (owned by the still-live reclaiming sandbox of this lane
series).

Verdicts NOT consumed; 11x11 empty board UNKNOWN. check.py /
build.py not run (no repo checkout in sandbox; n11-lane
convention).
