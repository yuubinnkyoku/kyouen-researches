# n11-17113 battery (1445z) - 62-key STOP_AT_WIN battery

Class 17113 battery, 1445z long-term-lane session (fifth
battery of the session; kit lineage 15246 -> 15750 -> 16562 ->
17081 -> 17093 -> 17113 via sed; the 15750, 16562, 17081 and
17093 batteries were staked, run and CLOSED by this session
immediately before, STOP_AT_WIN terminal 6/62, 3/62, 3/62 and
4/62, closures 15265f02, 3d218b2a, 8a6840a6 and 6e620286, 8
WIN(1) dual-service children total).

## Status
- Rank 186 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 2 prior-measured
  (529355 WIN same-engine, 562667 LOSS cross-version, see
  claim.md), 60 cold-starts.
- Keys: 62 (sha256
  2e39d2ebc2608e5be35d1728a2291ecfea2c0c2f59f9e49f472aecb8174e30ac),
  legal mean 105.258 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {17113, 15666, 30158, 34217, 34337,
  34513}; 5 dual-service keys (562679/34337, 562684/34513,
  562667/34217, 562477/30158, 529355/15666).
- k18cal START PASS 16:36:56Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Runner: parallel_slice_17113.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Closure
- CLOSED by the 1900z takeover #1 sandbox lane (STOP_AT_WIN
  terminal 7/62, closure data commit 49624962): 6 LOSS(2)
  @15M standard clean (562684 3,339,015 / 562679 8,381,964 /
  562667 2,614,686 / 562477 4,565,312 / 511567 11,670,686 /
  536522 8,443,809 launch-race in-flight completion, all
  third A/B pair-identical) + 529355 WIN(1) @15M two-impl
  (gate pp1-pp4 node-exact 10,487,122 4/4, third A/B
  pair-identical 12,379,707, legal 102, dual-service
  {17113, 15666}).
- Reproducibility records: 562667 cross-version (exact match
  vs the 34217 kit 0040z-20261220 published gate 2,614,686 /
  third 2,978,991 / legal 94 / LOSS(2), older engine build);
  529355 same-engine cross-kit (exact match vs the 15666
  battery closure 6acdf638 published WIN(1) row).
- 55 keys remain unmeasured (terminal at the first WIN per
  the STOP_AT_WIN policy; not a full sweep).
- k18cal START PASS 16:36:56Z (1445z host) and 19:07:04Z
  (sandbox takeover bracket); k18cal END PASS 19:42:25Z
  (sandbox, gate node-exact 2,794,769, third
  3,206,199 / 1,825,665 / 66,792 clean).
- build_verdict 7 rows 0 mismatch (costchild-verdict-17113.csv
  CRLF, md5 977a9c93751c2a5895e1741cc3630922); fixed audit
  6 PASS + 1 known-limit FAIL (529355 WIN rows, manually
  verified and disclosed per the 145020/436506 precedent).

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, prior-measurement disclosures, kit
  lineage, k18cal START PASS).
- keys-17113.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 17093 -> 17113 from the
  published 17093 kit; inverse roundtrip 6/6 byte-exact; 0
  natural 17113 tokens; engine pins unchanged: jsreplay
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
  costchild-verdict-17113.csv + raws.

## Measurement policy
- 17113 measurement owned by this host (1445z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 529355 has a prior same-engine WIN(1) measurement (15666
  battery, closure 6acdf638); it is re-measured cold here for
  a cross-kit reproducibility record (562112/562139 same-engine
  precedent). 562667 has a prior cross-version LOSS(2)
  measurement (34217 kit, 0040z-20261220, engine build
  jsreplay 6f307796... / third_impl 22625f0b... != current);
  it is re-measured cold for a cross-version reproducibility
  record (529352 precedent). STOP_AT_WIN applies from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.
