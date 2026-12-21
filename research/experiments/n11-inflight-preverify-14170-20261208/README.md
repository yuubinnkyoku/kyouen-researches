# n11 inflight preverify: class-14170 lane (rows 5912-5969, 58 rows)

Read-only LIVE snapshot ~23:14-15Z 2026-12-08, taken by the ~22:49Z
long-term-lane session, which reclaimed this lane (2nd reclaim, claim
46b7c60b 22:55:59Z, pushed BEFORE relaunch) and relaunched the driver
(22:56Z, and again 23:09Z / 23:12Z after two hosting-env resets; the
driver was at r5935 at snapshot time). This kit is NOT the lane's own
assembler output; it is an independent from-scratch re-derivation,
adapted from the published 14171 preverify (ad398fa2 kit), reading the
primary per-pass transcripts directly from the knowledge mount.

## Machine results (preverify-output.txt, PREVERIFY_BAD=0, 19 PASS)

- Pins 4/4 fleet-identical: host_bin 36542394eb3f7ab0..., third_impl.js
  08ea958ff59c3234..., probe-worklist.csv 202992f5434aeeaa...,
  k18.input.csv 40a6aa78aa4eb769... (full sha256 in parser).
- Facts vs worklist: 58/58 key+legal+serving_class(14170) match;
  58/58 input.csv field-exact.
- Gate re-derivation: 24 rows node-exact (4/4 per cap), 0 INDET.
- Third re-derivation: 21/24 A/B node-identical at the resolving cap;
  2 third-INDET (below); 1 third-pending disclosed (r5935, gate
  LOSS(2) @11,696,697 @15M done, third pair in flight at snapshot).
- Aggregate: 24 measured = 7 WIN [5913, 5914, 5916, 5919, 5929, 5930,
  5931] / 17 LOSS / 0 INDET; two-impl 21/24.
- k18cal: gate 88,0,15000000,2,2794769 x2 + third 2 @3,206,199/1,825,665
  (fleet values).
- Done markers: 21+2 consistent; 122 .err files all 0 bytes; 8 driver
  generations in the lane log.
- Cap asymmetry: r5912, r5934 (third cap != gate cap; verdict-only
  cross-cap comparison per the ledger-v2 pair rule).

## Third-INDET rows (external 60M battery pending; r2746/r1564 precedent)

- **r5919**: gate WIN(1) @24,981,947 @30M decisive (15M INDET ->
  30M escalation); third A runlimit at BOTH attempted caps --
  @15M (nodes 15,000,001, second 7,687,768) and @30M (nodes 30,000,001,
  second 15,222,405); .third.done carries the indef marker; B skipped
  per protocol. Key 1152921504606847009:68719476738, legal 97.
- **r5931**: gate WIN(1) @26,656,768 @30M decisive; third A runlimit
  at BOTH caps -- @15M (second 7,556,348) and @30M (second 15,069,742);
  indef marker. Key 1152921504606851104:68719476738, legal 104.

Both rows need an external 60M third battery (preregistration BEFORE
launch, per the 245th host kit / 49ce0d8a precedent) to close the third
side. No dupkey partner exists for either key, so no cross-lane pin is
available.

## Dupkey (re-derived from the pinned worklist; intra 0)

Backward (partners in rows 1..5911):
- **r5929 = r1278 (class-12857): CLOSED node-exact** -- gate WIN(1)
  @6,295,954 @15M and third WIN(1) @7,348,597 @15M pair-identical on
  both sides (r1278 raws: _n11-164th-class12857-lane). Independently
  re-derived here from primary transcripts; consistent with the 2100Z
  census dup-group record.
- r5947 = r597 (class-13758): obligation pin LOSS(2) @12,769,284 @15M
  gate (r597 raws: _n11-143rd-gate-lane, gate-only). r5947 pending.
- r5954 = r649 (class-14103, WIN-keyed): obligation pin WIN(1)
  @4,207,891 @15M gate. r5954 pending.
- r5960 = r5794 (14161 lane, running), r5964 = r5853 (14165 lane,
  running), r5969 = r2779 (14171 lane, running), r5967 = r5910 (14168
  lane, running): partners unmeasured; whichever side measures first
  sets the node pin.

Forward: none (rows 5970+ hold no key in this segment).

## Epistemic state

11x11 empty board UNKNOWN; all closure classes (incl. 14170) UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; in-flight rows disclosed, not
verdict-claimed. check.py/build.py not run (no repo checkout, per
convention).
