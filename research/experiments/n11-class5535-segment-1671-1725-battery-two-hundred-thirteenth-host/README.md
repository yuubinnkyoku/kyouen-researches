# n11 213th host: class-5535 segment 1671-1725 battery (55 rows: 9 WIN, 45 LOSS, 1 INDET at 15M/30M; two-implementation agreement 54/54 resolved rows)

Experiment date: 2026-12-07 (lane 12:48Z - 20:14Z; assemble,
consolidate and publication by the ~19:33Z long-term-lane session,
213th nominal — the session that also relaunched the dead 5535
driver at 19:45:03Z and launched the class-16513 lane at 19:35Z).
Host ordinal re-checked against main immediately before push (the
211th host published the r1690 battery at 19:59:23Z; 212nd is
reserved for the 23960-lane staging session; 213th was free).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

Pinned lane battery of probe-worklist rows 1671..1725 (55 rows, all
serving_class 5535; legal range 78..101). Intra-segment duplicate
keys: 0. Backward cross dups vs rows 1..1670: 0 (string-compared,
machine-checked at preparation). One FORWARD duplicate discovered by
the 2026-12-07 dupkey census (published separately): r1717 shares its
key with r1895 (rows 1891-1945, class 14338 lane, measured 16:47Z);
r1717 is therefore a free cross-check row and MUST reproduce r1895's
pins node-exact at assembly:
r1895 gate result=2 nodes=1,738,765 cap=15M;
r1895 third result=2 nodes=1,964,626 pair-identical.
Next frontier segment after this one: class 6040 (rows 1726-1780),
staged and partially measured (34/55 rows at publication time; its
driver died in the ~19:30Z session-boundary wave and awaits relaunch).

## Protocol (identical to all prior lane batteries)

- Pins: gate binary sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same as all prior lanes), probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (byte-identical copy; the worklist itself is not republished in
  this kit).
- k18 calibration before any row: gate 2 passes replay fields 4-8 =
  `88,0,15000000,2,2794769` (exact), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (exact).
- Gate: 4 independent fresh-cold passes @15M per row, node-exact on
  replay fields 4-8; 4/4 INDET -> 30M escalation (11 rows escalated
  at the gate: 1673, 1677, 1682, 1683, 1688, 1690, 1701, 1702, 1704,
  1716, 1724 — ten resolved LOSS/WIN at 30M, r1690 remained INDET
  (cap-exhausted 30,000,000) and is resolved separately below).
- Third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded).
- Resume-safe per pass / per row (.done / .third.done guards).

## Results (assembler re-derivation from raw transcripts, BAD=0)

- rows_total=55, measured=55, pending=0, indef=1.
- WIN (gate result=1): [1672, 1692, 1693, 1694, 1696, 1703, 1704,
  1709, 1722]
- LOSS (gate result=2): the remaining 45 rows.
- Two-implementation agreement: 54/54 resolved rows (gate verdict ==
  third verdict); the 55th row (r1690) is INDET at the lane's 30M cap
  in BOTH implementations (gate 4/4 node-exact cap-exhausted; third
  A/B pair INDET runlimit:cap at 30,000,001 nodes).
- Forward cross-check: r1717 vs r1895 PASS node-exact (r1717 gate
  result=2 nodes=1,738,765 @15M; third result=2 nodes=1,964,626
  pair-identical — byte-for-byte agreement with the class-14338
  lane's r1895, a cross-lane, cross-session, two-implementation
  reproduction; the third PASS group in the dup-group ledger).
- r1690 (the lane's only fully-INDET row): resolved LOSS at 100M by
  the separately published 211th-host battery (commit 5f408dd3): gate
  4/4 node-exact result=2 @30,363,350; third A/B node-identical
  result=2 @36,124,445. With that publication the census's entire
  INDET-at-cap backlog (rows 735, 750, 818, 847, 985, 1079, 1112,
  1119, 1254, 1690) is closed: every row now has a published 100M
  resolution.
- Bookkeeping sums (resolving rows only, r1690's cap-exhausted 30M
  excluded): gate resolving node sum 503,984,326; third resolving
  node sum 590,621,573.

Per-row values in `output/results-gate-5535.csv`; the independent
re-parse cross-check in `output/verify-report-5535.txt` (BAD=0);
consolidated raw transcripts in `output/raw-gate-passes.txt`,
`output/raw-third.txt`, `output/raw-k18cal.txt`; the lane driver log
in `output/lane5535.log`. These are measurement records only;
verdicts are NOT consumed and every row remains adoption-pending
scratch.

## Incidents (honest record)

1. **Environment resets and restarts.** Twelve LANE5535_START lines
   survive in the log (12:48:51Z pid 917 original launch; 12:52:40Z,
   13:02:26Z, 13:06:33Z, 13:49:32Z, 14:08:59Z, 15:11:35Z, 16:27:35Z,
   17:26:45Z, 18:28:12Z, 18:42:58Z, 19:45:03Z restarts after sandbox
   resets / owning-session deaths; the 19:45:03Z relaunch was by the
   publishing session after the ~19:30Z hourly-boundary death wave).
   Every relaunch honored the resume guards (SKIP/replay_done; k18cal
   SKIP via gate.ok). No duplicate-driver overlap was observed at any
   point (each relaunch was preceded by verified driver death: no new
   output files for multiple minutes with an immediate next step
   pending).

2. **30M escalation policy.** 11 rows escalated at the gate (listed
   above); 14 rows needed the 30M cap at the third (1673, 1677, 1682,
   1683, 1685, 1686, 1688, 1691, 1701, 1702, 1704, 1716, 1722, 1724).
   Only r1690 remained INDET at 30M in both implementations; per the
   lane protocol it was NOT escalated to 100M inside the lane (100M
   escalation is separate battery jurisdiction) and was resolved by
   the 211th-host battery published at 19:59:23Z.
