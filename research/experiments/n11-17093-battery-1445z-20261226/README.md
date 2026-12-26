# n11-17093 battery (1445z) - 62-key STOP_AT_WIN battery

Class 17093 battery, 1445z long-term-lane session (fourth
battery of the session; kit lineage 15246 -> 15750 -> 16562 ->
17081 -> 17093 via sed; the 15750, 16562 and 17081 batteries
were staked, run and CLOSED by this session immediately
before, STOP_AT_WIN terminal 6/62 (closure 15265f02), 3/62
(closure 3d218b2a) and 3/62 (closure 8a6840a6), 7 WIN(1)
dual-service children total).

## Status
- Rank 185 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 1 prior-measured
  (532507, see claim.md), 61 cold-starts.
- Keys: 62 (sha256
  72efcd671a4365d5839f2805a33d99040fb01c019d08b6d5101e0e7ad027d08c),
  legal mean 104.29 (min 84 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {17093, 15750, 30208, 32198, 32595,
  32858}; 5 dual-service keys (562595/32198, 562608/32595,
  562616/32858, 562474/30208, 532507/15750).
- k18cal START PASS 16:14:25Z + 16:15:11Z (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Runner: parallel_slice_17093.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, prior-measurement disclosure, kit
  lineage, k18cal START PASS).
- keys-17093.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 17081 -> 17093 from the
  published 17081 kit; inverse roundtrip 6/6 byte-exact; 0
  natural 17093 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake: claim.md (this commit).
- evidence: kit + session log (next commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per
  the 145020/436506 precedent) -> k18cal END PASS ->
  costchild-verdict-17093.csv + raws.

## Measurement policy
- 17093 measurement owned by this host (1445z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 532507 has a prior same-engine WIN(1) measurement (15750
  battery, closure 15265f02); it is re-measured cold here for a
  cross-kit reproducibility record (562112/562139 same-engine
  precedent from the 17025 prep). STOP_AT_WIN applies from
  key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.
