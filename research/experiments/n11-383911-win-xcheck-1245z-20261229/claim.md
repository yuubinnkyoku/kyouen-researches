# Claim - n11-383911-win-xcheck (1245z)

## Claimed

1. Class 383911 key 1152930309289869312:536870912 (legal 88),
   measured fresh-cold on the 1230z lane with the pinned lineage
   engines, reproduces the published 10897 ck13 measurements
   node-exact:
   - gate (jsreplay exact-replay, cap 15,000,000): pp1/pp2/pp3/
     pp4 all result=1 nodes=6,310,603.
   - third (third_impl, cap 15,000,000, memo-power 22): A and B
     both result=1 nodes=7,289,056 ttHits=4,027,191
     ttOverwrites=3,096,079 clean; A/B pair-identical except
     wall.
   - legal probe: 88.
   8/8 checks PASS (output/comparison.txt).

2. Engine identity: the two engine files used are sha256-verified
   equal to the pins published by both the 10897 kit (candidate
   producer) and the 12124 kit (fetch source), so the xcheck ran
   the same engine bytes that produced the candidate.

## Not claimed

- No WIN adjudication. result=1 at cap 15,000,000 is the
  candidate measurement reproduced, not a verdict; adjudication
  of 383911 remains the chain owner's exclusive right.
- The 11x11 empty board remains UNKNOWN. Nothing here changes any
  verdict, consumes any verdict, or closes any class.
- No claim about other keys of the 10897 battery; only key
  1152930309289869312:536870912 was re-measured.

## Provenance

- Candidate source: n11-10897-battery-1910z-20261228 ck13
  (commit 7bf98e0a), key 1152930309289869312:536870912,
  published gate nodes 6,310,603 res=1 (x4), third 7,289,056
  res=1 ttHits 4,027,191 ttOv 3,096,079 (A/B), legal 88.
- Xcheck lane: 1230z long-term-lane sandbox session,
  2026-12-29 12:32:11Z-12:44:08Z, sequential, single process,
  no shared TT, no cache reuse.
- Engines fetched from published main (12124 kit at d4edb814),
  sha256-pinned in-script.
