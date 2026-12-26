# n11-20117 battery (1900z) - 62-key STOP_AT_WIN battery

Class 20117 battery, 1900z long-term-lane sandbox session (kit
lineage 17093 -> 17113 -> 20117 via sed from the CLOSED 17113
kit; the 17113 battery was closed by the same session
immediately before, STOP_AT_WIN terminal 7/62, closure
49624962).

## Status
- Rank 188 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 1 in-flight prior
  measurement (665373, dual-service {20111, 20117}, in the
  1845z 20111 battery at stake time; re-measured cold here per
  convention), 61 cold-starts.
- Keys: 62 (sha256
  14c63d8897ff5128b19f4d1939d4c7d79f1f996206c78011de5a7a046f01f6cf),
  legal mean 104.403 (min 93 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {20117, 20111, 16635, 17004, 17180,
  18134, 18958, 19659}; 7 dual-service keys (556600/16635,
  655219/19659, 665373/20111, 547201/17004, 566239/17180,
  605912/18134, 634913/18958).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_20117.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- keys-20117.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 17113 -> 20117 from the
  published CLOSED 17113 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 20117 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake: kit + claim (this commit).
- evidence: k18cal START bracket + audit log (next commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per
  the 145020/436506 precedent) -> k18cal END PASS ->
  costchild-verdict-20117.csv + raws.

## Measurement policy
- 20117 measurement owned by this sandbox lane (1900z lineage);
  a foreign publish on this kit triggers yield per the
  first-claim precedent.
- 665373 (dual-service {20111, 20117}) is being measured
  in-flight by the 1845z 20111 battery at stake time; it is
  re-measured cold here for a cross-kit reproducibility record
  (562112/562139 same-engine precedent). STOP_AT_WIN applies
  from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.
