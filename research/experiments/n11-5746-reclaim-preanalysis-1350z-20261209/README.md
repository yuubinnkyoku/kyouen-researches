# class-5746 reclaim pre-analysis: string-key dup-obligation map + stall state

2026-12-09 ~13:45Z third-party session. Class 5746 is the next closeout-queue
head after 14165 (1130Z census: 28/58 measured, 30 keys remaining) and its lane
(_n11-216th-class5746-lane) has been STALLED since 2026-12-08 ~22:53Z
mid-r5414-third (gate done, third missing; driver deadline expired; last
reclaim 2155Z Dec 8). This kit gives the resuming owner session a complete,
machine-checked dup-obligation map BEFORE any further measurement, so
predictions can be pinned the same way the 14165/14170 lanes did.

## Result

`audit_5746_dup_map.sh` (21 checks, M1-M11), two runs byte-identical
(AUDIT5746DUP_OK=21 BAD=0):

- 58 unique keys; 64 worklist rows carry one of them; exactly 6 multi-row
  keys, all with the 5746 row on one side:
  - `4035225266258247680:0` r140(2634) == r5390(5746)
  - `10448914085452972032:128` r178(2634) == r5391(5746)
  - `4035788216077451264:0` r360(5830) == r5412(5746)
  - `4035225266124029984:0` r487(5687) == r5442(5746)
  - `1189513251579232256:129` r491(5687) == r5443(5746)
  - `3531385057811890176:128` r384(5830) == r5445(5746)
- ALL SIX partner rows are UNMEASURED (no .done marker anywhere on the
  mount): zero discharged obligations, zero violations today.
- The three already-measured 5746-side dup rows carry pinned primary values
  (future reproduction obligations for classes 2634/5830 when they measure
  r140/r178/r360):
  - r5390: gate `2 2237400 15000000` + third `2 2535639 15000000 pair-identical` (LOSS(2))
  - r5391: gate `1 8120312 15000000` + third `1 9415663 15000000 pair-identical` (WIN(1))
  - r5412: gate `1 4696491 15000000` + third `1 5381814 15000000 pair-identical` (WIN(1))
- Stall state pinned: r5414 gate done `2 11325014 15000000`, third missing
  (0 third artifacts), queue intact (58 rows), last log line
  `22:53:01 r5414 15M 4/4 node-exact result=2 nodes=11325014`.

## Resume checklist for the next owner session (from primary raws only)

1. Reclaim the lane (last claim 2155Z Dec 8; deadline expired), re-run
   r5414's third (the driver is resume-safe: rows with .done+.third.done are
   skipped), then continue r5415-r5447 (33 rows).
2. Pin the three future dup expectations (r5442/r5443/r5445) in a
   predictions file BEFORE the driver reaches them; when the driver measures
   them, verify against this map.
3. When classes 2634/5830/5687 later measure r140/r178/r360 (and r487/r491/
   r384), the values above are the pinned partner expectations.
4. String keys only for key identity (awk numeric key_hi comparison is
   unsound beyond 2^53; see the false-positive disclosure in f477d058).

## Epistemic status

11x11 empty board remains UNKNOWN. Row verdicts are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner; nodes are df-pn
bookkeeping. check.py/build.py not executed in this sandbox (repo checkout
not present, disclosed per convention).
