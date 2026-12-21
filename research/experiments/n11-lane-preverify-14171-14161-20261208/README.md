# n11 in-flight lane preverify: 14171 + 14161 (rank-13/rank-14 closeout-queue lanes; read-only) — NEW r2746 gate-only LOSS corroboration gap flagged

Experiment date: 2026-12-08 (~17:18-17:20Z snapshots). Session:
16:15Z long-term-lane session, continued after context compaction
(same session that published the 233rd r3006 kit ae72149e, the 234th
r1564 kit 50e457ef, the r1564/r1572 battery staging takeover
afeaceab, the 25835/16008/34912 preverify kits bc65310c/8a451d95,
and the session log 7f6470b6).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (14171,
14161 included) are UNKNOWN at all times. No verdict is consumed;
every row remains adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner.**

## What this is

Independent read-only re-derivation of the completed rows of the
14171 (218th host lane, rows 2724-2779) and 14161 (220th host lane,
rows 5738-5795) lanes, launched ~15:12Z by a parallel session and
never preverified until now. Uses the published fixed
`preverify_lane.py` (byte-identical sha256
`707a762c1d509302dfc4267527f6ee286600e824b1f77aaf0c8b4b05397fdbf9`,
same script as the 14165/15453/14168 kit 4fd02116, the 15601/34197
kit 32d87ccf and the 25835/16008/34912 kits bc65310c/8a451d95).
From-scratch parser; the lanes' own assemble/consolidate scripts
are NOT used; the lane directories are NOT written (reports live in
this kit). Both lanes' drivers were live and progressing at
snapshot time; these are in-flight snapshots, not closeouts. One
lane per invocation (the 16:15Z session's 3-lane batch preverify
timeout incident lesson).

## Results

### class-14171 (rows 2724-2779, 56; snapshot 17:18Z)

- 26 rows complete (7 WIN / 19 LOSS / 0 gate-indef), 30 pending.
  **BAD=0.**
- 25/26 rows: gate 4/4 node-exact (or documented 30M escalation),
  third A/B node-identical at the resolving cap, key_ok vs the
  pinned worklist, full two-impl agreement (gate verdict == third
  verdict). 6 rows needed a 30M third escalation to corroborate a
  15M gate verdict (r2729/r2734/r2739 + r2746-class below); all
  corroborated except r2746.
- **r2746 NEW gate-only LOSS corroboration gap** (same class as the
  r3006 gate-only WIN gap closed by the 233rd kit, and the r1564
  gap closed by the 234th kit): gate LOSS(2) @28,655,829 @30M,
  4/4 node-exact (`replay,0,5,93,0,30000000,2,28655829,...` on all
  four passes), key 1152921504607109152:70368744177666 legal=93;
  third side A INDET @30M runlimit:cap
  (`third,2746,5,93,93,0,30000001,15622130,192.50,...,runlimit:cap`),
  third.done `0 30000001 30000000 indef`, side B not run (lane
  protocol records indef after side A hits the cap). No WIN/LOSS
  conflict; the third implementation simply did not resolve within
  the 30M cap. Gate/third node ratio precedent (r3006: gate 25.8M
  -> third 30.5M, ratio 1.18) puts the expected r2746 third
  resolution around ~34M nodes, within a 60M cap. **A third-60M
  battery for r2746 is the indicated closeout, pre-registered
  separately before launch.**

### class-14161 (rows 5738-5795, 58; snapshot 17:20Z)

- 26 rows complete (6 WIN / 20 LOSS / 0 gate-indef), 32 pending.
  **BAD=0. Zero corroboration gaps.**
- All 26 rows: gate 4/4 node-exact (or documented 30M escalation),
  third A/B node-identical at the resolving cap, key_ok, full
  two-impl agreement. 5 rows needed a 30M third escalation to
  corroborate a 15M gate verdict (r5740/r5742/r5753/r5762 WIN,
  r5757/r5763 LOSS); all corroborated.

## Dupkey cross-check (first measurements)

For every measured row of both lanes, the worklist key
(lo:hi) was cross-checked against:

1. the 1530Z census ledger (ledger-measured-rows.csv parts 1+2,
   probe_order/lo/hi/verdict columns), and
2. the live done-rows of all 10 other active lanes (25835, 16008,
   34912, 15601, 34197, 5160, 5746, 14165, 14168, 15453; 288 done
   rows at check time).

**Zero hits.** All 52 measured rows are first measurements of
their keys; no node-exact reproduction obligation is created by or
against these rows in the current fleet state. (Method sanity
check: the same lookup on r3013's key returns the known
r657-r665/r3013 143rd-asm-16513 ledger family, so the lookup is
demonstrably able to find dupkeys.)

## Reports

- `output/report-14171-1718z.txt` — full per-row table, 26 rows.
- `output/report-14161-1720z.txt` — full per-row table, 26 rows.

## Epistemic state

Standard 11x11 empty board UNKNOWN; 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and every closure class
UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes/wall_s are df-pn bookkeeping. check.py and
build.py not run (no repo checkout, per standing disclosure).
