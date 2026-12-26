claim (0100z): class-14693 battery - u62-band viable_rank 172 =
14693@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 172 =
  14693@62 (62 unknown, 0 winchild, serves closure {6419, 7948,
  9378, 10814, 12146, 13469, 14693}); ranks 155-171 all claimed
  or closed at the pre-push re-check (14497 0010z takeover #3
  active 53/62; 12741 0035z takeover #5 active 17/62; 6126 2315z
  takeover #5 active 31/62; 11038 2135z active); no 14693 battery
  claim, experiment directory or battery commit in the tip
  re-check (search_commits "14693" only the 12146 dual-service
  mention in the 12146 kit docs).
- Keys: 62 keys, 38th consecutive extraction (filter verified
  byte-exact against keys-14497 AND keys-12741 AND keys-12255,
  3/3), sha256
  4188893d3186ee69da0051e84bd79df48ac3a1450de0dd201f556e96e2043244,
  legal mean 105.484 (min 88 max 115), 0 dup, 0 winchild.
- Serves closure {6419, 7948, 9378, 10814, 12146, 13469, 14693};
  dual-service 6 keys (145123/287074/252060/380765/350161/464022).
  Targeted intersection (partner classes {6419, 7948, 9378,
  10814, 12146, 13469}): 350161 (12146 kit 1949z, LOSS(2) @15M
  gate 3,315,554, per-key raws published -> reused byte-exact,
  5-file set, git blob sha1 verified incl. fresh 0100z
  re-verification); 145123 (6419 kit 0155z, LOSS(2) @15M gate
  6,755,988 / third 7,979,451, per-key raws published -> reused
  byte-exact, git blob sha1 verified); 252060 (9378 kit 1400z,
  LOSS(2) @15M gate 4,116,413 / third 4,751,503, per-key raws
  published -> reused byte-exact, git blob sha1 verified); 380765
  (10814 kit 0230z old-format: done + legal raws only, no per-key
  gate/third raws, 273111/295049 precedent -> cold re-measure;
  the registry row pins gate 8,180,047 / third 9,500,025 @15M
  LOSS(2) for an independent cross-host consistency check);
  464022 (in keys-13469.txt but unmeasured by the 13469 battery,
  27 done keys) -> first cold start; 287074 (in keys-7948.txt but
  unmeasured by the 7948 battery, 26 done keys) -> first cold
  start. Registry: 0 WIN rows on all 6 dual keys -> not
  citation-closable. -> 3 pre-measured (reused raws) + 1 cold
  re-measure + 58 first cold-starts, no WIN conflict.
- Kit: sed 14497 -> 14693 from the 1522z 14497 kit (inverse
  roundtrip 6/6 byte-exact, 0 natural tokens both directions,
  engine pins unchanged: jsreplay 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 01:14:48Z (gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
  3/3 PASS on the pre-measured keys (350161 nodes 3,315,554;
  145123 nodes 6,755,988; 252060 nodes 4,116,413, all matching
  the published raws). Runner r1 launched 01:19:21Z (budget
  100000 s, maxpar 2, first workers 464022 + 380765).
- 14693 measurement owned by this host (0100z lineage, same
  long-term lane as the 1522z 14497 stake); parallel instances
  should not duplicate; a foreign publish on this kit triggers
  yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## STOP_AT_WIN terminal (0100z)

- Terminal 9/62: 8 LOSS(2) + 287074 WIN(1) @15M (gate pp1-pp4
  node-exact 8,435,964 result 1, third A/B pair-identical
  9,913,510 clean, legal 92) - first WIN witness for class
  14693, dual-service key also serving 7948. 53 keys remain
  unmeasured (STOP_AT_WIN convention, 10502 precedent).
- k18cal END PASS 01:49:00Z; merge 36/18 rows; verdict CSV 9
  rows, 0 mismatches, all pairs identical; fixed audit 8 PASS +
  287074 WIN-flags only (8910/14204/10502 convention).
- Adjudication and registry closure delta (14693, 7948) are the
  chain owner's alone. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.
