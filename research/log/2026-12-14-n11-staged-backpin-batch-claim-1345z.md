# n11 staged-lane backward-pin batch side-measurement claim (1230z session, addendum; 2026-12-14 ~13:45Z)

Session: 2026-12-14 long-term-lane session (1230z slot, sixth claim;
r7026/r7027/r2464/r2558 side kits, census kit, lane4725 reclaim,
lane6239/lane8247 launches all complete/live). Claim published
BEFORE any measurement start, per the 0845z claim protocol.

## Scope claimed

Early discharge, by side measurement, of the three backward dup
pins of staged-but-unstarted lanes whose partners carry FULL
node-count ledgers (batch of 3 rows; same method as this session's
r2464/r2558 side kits):

1. **r3087 == r1515** (class 10237 lane `_n11-223rd-class10237-lane`,
   staged 2026-12-13, output empty; partner class 14743, key
   1224979098653163520:33554434, legal 78, s5_index 358505 — pinned
   worklist lines 3088/1516, verified both directions). r1515 was
   measured by the 169th-class14743 lane: gate 4/4 LOSS(2)
   @6,064,545 @15M, third A/B pair 2 @6,931,559 @15M
   pair-identical (secondary 4,057,728, clean, ttOverwrites
   2,740,073).
2. **r6369 == r1843** (class 8522 lane `_n11-229th-class8522-lane`,
   staged, output empty; partner class 14295, key
   1152921504606847008:263184, legal 74, s5_index 305912 — worklist
   lines 6370/1844). r1843 was measured by the 199th-class14295
   lane: gate 4/4 WIN(1) @3,648,189 @15M, third pair 1 @4,152,176
   @15M (secondary 2,449,328, clean, ttOverwrites 372,529).
3. **r6370 == r1315** (same class-8522 lane; partner class 8956,
   key 1157495747856302080:262144, legal 84, s5_index 305913 —
   worklist lines 6371/1316). r1315 was measured by the
   165th-class8956 lane: gate 4/4 LOSS(2) @4,581,245 @15M, third
   pair 2 @5,290,559 @15M (secondary 2,999,883, clean, ttOverwrites
   1,173,404).

Excluded from this batch (recorded for completeness): the
class-11566 lane's backward pins r5626==r189 / r5627==r230 and the
class-7948 lane's r4535==r246 have CACHE-SOURCED partner verdicts
with no node-count pin — no node-exact reproduction is possible
from a cache entry; those lanes' own batteries remain the first
real measurements (staging READMEs already disclose this).

Protocol per row (identical to the r7026/r7027/r2464/r2558 side
kits): gate 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Expected:
- r3087: gate `78,0,15000000,2,6064545`; third result=2
  nodes=6,931,559 pair-identical.
- r6369: gate `74,0,15000000,1,3648189`; third result=1
  nodes=4,152,176 pair-identical.
- r6370: gate `84,0,15000000,2,4581245`; third result=2
  nodes=5,290,559 pair-identical.
Any deviation is reported as a FINDING, never smoothed.

## Pre-start checks (machine-checked this session)

- Worklist sha256 pin 202992f5... match; all three dup pairs
  verified both directions from the pinned worklist.
- Partner ledgers re-read this session from the lane raws
  (169th-class14743 / 199th-class14295 / 165th-class8956 output
  dirs): .done and .third.done markers + third A raws as quoted.
- bin/host_bin 36542394... and third/third_impl.js 08ea958f... pin
  match (re-verified at run time by the driver).
- No prior claims/kits for r3087 / r6369 / r6370 on main
  (searched).
- CPU budget: lane4725 + lane6239 + lane8247 drivers (3 processes,
  this session's claims) + this batch (1 foreground process at a
  time, nice 19) = 4, at the ~4 guideline.
- Inputs derived from the pinned worklist (11-field format).
- Expected wall: ~10-12 minutes total (three rows at 3.6-6.9M
  nodes/pass).

## Epistemic state

Standard 11x11 empty board UNKNOWN. Per-row df-pn gate results only;
nodes are ledger counts, not distances; all rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication chain-owner
only. The staged lanes' future lane-side measurements of these rows
must reproduce the same values (r2312 precedent; third independent
confirmation). check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention). User's computer unreachable
(scheduled task run).
