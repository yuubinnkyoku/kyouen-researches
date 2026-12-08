# n11 inflight preverify: class-14168 lane (rows 5854-5911, 58 rows)

Read-only LIVE snapshot ~23:14-15Z 2026-12-08, taken by the ~22:49Z
long-term-lane session, which reclaimed this lane (2nd reclaim, claim
46b7c60b 22:55:59Z, pushed BEFORE relaunch) and relaunched the driver
(22:56Z, and again 23:09Z / 23:12Z after two hosting-env resets; the
driver was at r5879 at snapshot time). This kit is NOT the lane's own
assembler output; it is an independent from-scratch re-derivation,
adapted from the published 14171 preverify (ad398fa2 kit), reading the
primary per-pass transcripts directly from the knowledge mount.

## Machine results (preverify-output.txt, PREVERIFY_BAD=0, 18 PASS)

- Pins 4/4 fleet-identical: host_bin 36542394eb3f7ab0..., third_impl.js
  08ea958ff59c3234..., probe-worklist.csv 202992f5434aeeaa...,
  k18.input.csv 40a6aa78aa4eb769... (full sha256 in parser).
- Facts vs worklist: 58/58 key+legal+serving_class(14168) match;
  58/58 input.csv field-exact.
- Gate re-derivation: 25 rows node-exact (4/4 per cap), 0 INDET.
- Third re-derivation: 25/25 A/B node-identical at the resolving cap
  (includes r5877, closed 23:00:02Z after the 22:56Z relaunch, and
  r5878, closed after the 23:09Z relaunch).
- Aggregate: 25 measured = 5 WIN [5856, 5858, 5861, 5871, 5874] /
  20 LOSS / 0 INDET; two-impl 25/25.
- k18cal: gate 88,0,15000000,2,2794769 x2 + third 2 @3,206,199/1,825,665
  (fleet values).
- Done markers: 25/25 gate+third consistent; 119 .err files all 0 bytes;
  11 driver generations in the lane log.
- Cap asymmetry: r5865 (third cap != gate cap; verdict-only cross-cap
  comparison per the ledger-v2 pair rule).
- Live-snapshot races disclosed and excluded: r5879 gate pp1
  pass-in-progress (no replay_done marker yet; the lane script's own
  completion marker rule is applied).

## Dupkey (re-derived from the pinned worklist; intra 0)

Backward (partners in rows 1..5853):
- **r5871 = r1275 (class-12857): CLOSED node-exact** -- gate WIN(1)
  @7,055,066 @15M and third WIN(1) @8,238,527 @15M pair-identical on
  both sides (r1275 raws: _n11-164th-class12857-lane). This dup group
  is NOT in the 53ee3905 reclaim claim's list -- new closure found by
  this preverify.
- r5889 = r593 (class-13758): obligation pin LOSS(2) @2,504,702 @15M
  gate (r593 raws: _n11-143rd-gate-lane, gate-only). r5889 pending.
- r5896 = r646 (class-14103): obligation pin LOSS(2) @3,168,656 @15M
  gate. r5896 pending.
- r5902 = r5786 (14161 lane, running), r5906 = r5850 (14165 lane,
  running), r5911 = r2777 (14171 lane, running): partners unmeasured;
  whichever side measures first sets the node pin.

Forward: r5910 = r5967 (14170 lane, running; same session).

## Epistemic state

11x11 empty board UNKNOWN; all closure classes (incl. 14168) UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; in-flight rows disclosed, not
verdict-claimed. check.py/build.py not run (no repo checkout, per
convention).
