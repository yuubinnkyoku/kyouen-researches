# n11 in-flight lane preverify: 25835 + 16008 (rank-1 and rank-2 closeout-queue lanes; read-only) — r985 BAD disclosed as benign parser artifact

Experiment date: 2026-12-08 (~17:00-17:03Z snapshots). Session:
16:15Z long-term-lane session, continued after context compaction
(same session that published the 233rd r3006 kit ae72149e, the
r1564/r1572 battery staging takeover afeaceab, and the session log
7f6470b6).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (25835,
16008 included) are UNKNOWN at all times. No verdict is consumed;
every row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner.**

## What this is

Independent read-only re-derivation of the completed rows of the
two highest-ranked closeout-queue lanes (1530Z census ranks 1 and
2), using the published fixed `preverify_lane.py` (byte-identical
sha256
`707a762c1d509302dfc4267527f6ee286600e824b1f77aaf0c8b4b05397fdbf9`,
same script as the 14165/15453/14168 kit 4fd02116 and the
15601/34197 kit 32d87ccf). From-scratch parser; the lanes' own
assemble/consolidate scripts are NOT used; the lane directories
are NOT written (reports live in this kit). Both lanes' drivers
were live and progressing at snapshot time; these are in-flight
snapshots, not closeouts. One lane per invocation (the 16:15Z
session's 3-lane batch preverify timeout incident lesson).

## Results

### class-25835 (rows 971-1023, 53; snapshot 17:00Z)

- 47 rows complete (35 WIN / 10 LOSS / 2 gate-indef-30m),
  6 pending. **BAD=1, disclosed below as a benign parser
  artifact, not a data conflict.**
- All 47 rows: gate 4/4 node-exact (or documented INDET
  escalation), third A/B node-identical where run, key_ok vs the
  pinned worklist.
- **r985 BAD disclosure**: the parser flags "done=indef but
  transcript result=1". Machine re-derivation from the raw
  transcripts: the lane protocol resolved r985 as gate-indef-30m
  (r985.done `0 30000000 30000000 indef`, 30M 4/4 node-exact
  INDET) and third INDET @30M; the lane dir ALSO carries the
  exploratory 100M escalation transcripts (gate 4/4 node-exact
  `91,0,100000000,1,33210132` + thirdx A/B pair node-identical
  `third,r985x100m,5,91,91,1,39762602,...,clean`), which the
  170th host kit already published as r985 = WIN(1) @100M with
  two-implementation agreement. The .done marker correctly
  reflects the lane protocol state; the parser heuristic does
  not model protocol-state markers coexisting with
  already-published escalation transcripts in one directory.
  No WIN/LOSS conflict: gate 100M = third 100M = WIN(1).
- **r989** (gate WIN(1) @30M, lane third INDET @30M): its
  third-side gap is already resolved by the 221st third-60M
  battery (A/B WIN(1) pair; see the preverify correction
  fb4df9fc). Not a new gap.
- **r1009** (gate-indef-30m): resolved WIN(1) @100M with
  two-implementation agreement by the 15:15Z session's r1009
  indef-100M battery, completed 16:37:15Z this day (observed;
  kit publication belongs to that session).
- Both indef rows of the lane are therefore resolved at 100M;
  the lane's remaining open set is 6 unmeasured rows (r1016-r1021).

### class-16008 (rows 1616-1670, 55; snapshot 17:03Z)

- 44 rows complete (8 WIN / 36 LOSS / 0 indef), 11 pending.
  **BAD=0.**
- r1659: gate WIN@15M complete, third pair in flight at snapshot
  time (live driver, not a gap). All other 43 completed rows
  have full two-implementation agreement.

## Files

- `scripts/preverify_lane.py` — byte-copy of the published fixed
  parser (sha256 above; usage `preverify_lane.py <lane_dir>
  <report_path>`, read-only).
- `output/report-25835-1700z.txt`, `output/report-16008-1703z.txt`
  — full per-row tables (gate | third | key_ok | node_exact).

## Incidents

None. Read-only runs; lane dirs untouched; both drivers left
running (owned by their respective sessions' sandboxes).

Verdicts NOT consumed; 11x11 empty board UNKNOWN. check.py /
build.py not run (no repo checkout in sandbox; n11-lane
convention).
