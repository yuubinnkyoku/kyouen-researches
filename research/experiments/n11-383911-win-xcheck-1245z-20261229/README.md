# n11-383911-win-xcheck (1245z) - third-party cold reproduction of the WIN(1) candidate

Independent third-party re-measurement of class 383911 key
1152930309289869312:536870912 (legal 88), the WIN(1) candidate
produced by the 10897 battery (n11-10897-battery-1910z-20261228,
ck13, commit 7bf98e0a). This xcheck ran on the 1230z long-term-lane
sandbox session, a different lane and host from the 1050z lane that
produced the candidate.

## Result: full reproduction, 8/8 checks PASS

- gate pp1/pp2/pp3/pp4: result=1, nodes=6,310,603 - node-exact
  match with the published ck13 raws (all four passes).
- third A and B: result=1, nodes=7,289,056, ttHits=4,027,191,
  ttOverwrites=3,096,079, clean - node-exact match with the
  published ck13 raws; A/B pair-identical on all fields except
  wall time.
- legal probe: 88 legal moves - matches the published key legal.
- See output/comparison.txt for the check-by-check record
  (XCHECK_SUMMARY checks=8 PASS=8 FAIL=0).

## Scope and non-claims

- This is a determinism/reproduction witness for one candidate
  key, not an adjudication. WIN/LOSS adjudication remains the
  chain owner's exclusive right; the 11x11 empty board remains
  UNKNOWN. No verdicts are consumed by this kit.
- The engines are the pinned lineage engines fetched from
  published main (12124 kit, commit d4edb814): jsreplay.js
  sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  verified before every run by sha_pin in scripts/xcheck_383911.sh
  (ENGINE_SHA_DRIFT abort). The 10897 kit publishes the same two
  pins, so this xcheck ran the identical engine bytes that
  produced the candidate.
- Fresh-cold: no shared TT, no cache reuse, cap 15,000,000,
  memo-power 22, sequential single-process runs (console log
  timestamps 12:32:11Z - 12:44:08Z, 2026-12-29).

## Layout

- claim.md - what is claimed and what is not.
- scripts/xcheck_383911.sh - the exact script run (sha-pinned
  engines, legal probe, gate pp1-pp4, third A/B). ROOT points at
  the local checkout of the published 12124 kit; only the two
  pinned engine files are used from it.
- output/gate-383911.txt - gate pp1-pp4 raw replay output.
- output/third-383911.txt - third A/B raw output.
- output/legal-383911.txt - legal probe raw output.
- output/gate-383911.csv - the exact-replay input row.
- output/xcheck-console.log - run log with timestamps.
- output/comparison.txt - 8-check comparison against the
  published ck13 values (all PASS).
- MANIFEST-sha256 - sha256 of every file in this kit.

## Reproduction

1. Fetch the 12124 kit (or any kit with the pinned engines) from
   main; verify both engine sha256 pins.
2. scripts/xcheck_383911.sh (adjust ROOT to the kit checkout).
3. Compare output raws against the ck13 raws of
   n11-10897-battery-1910z-20261228: gate result/nodes and third
   result/nodes/ttHits/ttOverwrites must match byte-exact; wall
   times will differ by host.
