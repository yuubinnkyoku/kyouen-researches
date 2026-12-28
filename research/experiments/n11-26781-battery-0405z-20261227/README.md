# n11-26781 battery (0405z) - 62-key STOP_AT_WIN battery

Class 26781 battery, 0405z long-term-lane sandbox session (kit
lineage 20117 -> 26226 -> 26781 via sed from the CLOSED 26226 kit;
the 26226 battery was closed by the 0305z session, STOP_AT_WIN
terminal 3/62, closure 8f4b65a3).

## Status
- Rank 194 in the u62 band (queue-prestage-r190-211.csv). Rank 193
  = 26779 skipped as citation-closable (816226 WIN row, 0900z
  baseline registry, 26060 kit; adjudication remains the chain
  owner's, per the 8816/26782/7486/9435 precedent).
- 62 unknown children, 0 winchild keys, 61 cold-starts + 1
  already-measured dual-service key (800302, LOSS(2) @15M in the
  25487-26776 battery 2010z-20261218; re-measured here as a
  cross-kit node-exact reproduction).
- Keys: 62 (sha256
  62aad7b42144827449aef5fdd3f29a72e12f173c71bb0253a772dcaa61244fa1),
  legal mean 108.419 (min 96 max 115), 0 dup s5_index, 0 dup key,
  0 winchild. Extraction filter reproduction 4/4 byte-exact this
  session (keys-26781/26226/24707/26881 from the worklist,
  git blob sha1 121584c0... verified after CRLF restore).
- Serves-classes closure {15831, 17044, 24707, 25487, 26060,
  26516, 26776, 26779, 26781, 26782}; 9 dual-service keys (see
  claim.md), 7 with claimed partner kits.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_26781.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service disclosures, kit lineage,
  k18cal START PASS).
- keys-26781.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 26226 -> 26781 from the
  published CLOSED 26226 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 26781 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake + evidence: kit + claim + k18cal START bracket + audit
  log (this commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per the
  145020/436506/529355 precedent) -> k18cal END PASS ->
  costchild-verdict-26781.csv + raws.

## Measurement policy
- 26781 measurement owned by this sandbox lane (0405z lineage);
  a foreign publish on this kit triggers yield per the
  first-claim precedent. STOP_AT_WIN applies from key 1.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement records;
  class-closure adjudication is the chain owner's exclusive
  right.


## Closure (2136z long-term lane, 2026-12-28 22:19Z)
- TERMINAL full-LOSS 62/62: all 62 keys LOSS(2), WIN 0, STOP_AT_WIN
  never triggered; two-impl concordant on all 62 rows.
- 810161 (the one INDET-at-30M key at takeover) resolved by the full
  ladder: gate c1-c4 @60M LOSS(2) node-exact 53,357,376 4/4 + third
  A100/B100 @100M LOSS(2) pair-identical 65,071,618 clean (supp100
  manual addendum, supp60 pattern continued).
- Closure artifacts: costchild-verdict-26781.csv, raw-gate-passes.txt
  (264 gate rows), raw-third.txt (134 third rows), fixed audit 62/62
  PASS (audit-takeover8-2136z.log), k18cal END PASS 22:19:20Z.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; adjudication is the chain owner's
  exclusive right.