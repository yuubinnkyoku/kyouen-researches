# n11-34848 battery (2313z) - 62-key STOP_AT_WIN battery

Class 34848 battery, 2313z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 30541 -> 33779 ->
34070 -> 34812 -> 34848 via sed from the published 34812 kit
state at main 51fabb5e; engine pins unchanged through the whole
chain).

## Status
- Rank 209 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the
  2045z kit's consume-the-registry recommendation). 62 unknown
  children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  acd72b43d6439a7852e73259dc3c7f3d892dc0c964d88cc1de863da02a1
  64f19, the 2045z prestage pin, verified on fetch), legal mean
  108.919 (min 96 max 115), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes closure {30541 34138 34812 34848 34849};
  dual_service_keys 4, dual_with_claimed 1 per the queue row.
  Dual key identities CONFIRMED at stake via children-u62.csv
  (git blob 102d34da): 896978 serves {30541, 34848} (keyset
  priority 1), 962312 serves {34848, 34849} (priority 3), 962220
  serves {34812, 34848} (priority 44), 957064 serves {34138,
  34848} (priority 69) - the first four keys of this keyset.
  Prior measurements disclosed in claim.md: 896978 already
  LOSS(2) in the 30541 kit raws (gate 6,678,218 / third
  4,013,647, legal 108); 962220 already LOSS(2) in the 34812 kit
  raws (gate 14,549,685 / third 15M INDET -> A30/B30 8,507,993,
  legal 106); 962312 / 957064 cold (partners unclaimed or absent
  from published raws). All four re-measured cold here as
  same-engine cross-kit reproducibility records.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_34848.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service + prior-measurement
  disclosures, kit lineage, k18cal START PASS).
- input/keys-34848.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 34812 -> 34848 from the
  published 34812 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 34848 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Closure (1803z long-term lane, 2026-12-30)

- Battery COMPLETE: 62/62 children measured, 62 LOSS(2), 0
  WIN, 0 INDET outstanding (output/costchild-verdict-34848.csv,
  62 rows, 0 gate==third mismatches, 0 pair mismatches;
  two-impl concordance jsreplay gate + third_impl A/B on every
  key; 150622 and 623813 resolved at the 30M battery tier,
  623813 with the 60M supp pair; k18cal END bracket PASS
  18:22:37Z). Final fixed audit 62 done-keys: 61 PASS + 1
  expected known-limit FAIL (623813 A30-result-vs-gate, verdict
  source = the 60M A60/B60 supp pair, manually verified
  two-impl concordant). Rows remain adoption-pending scratch;
  verdicts NOT consumed; WIN/LOSS adjudication and any citation
  against this battery are the chain owner's exclusive right.
  11x11 empty board UNKNOWN.
- claim.md note: the ck66 part 2 publish (6dbac660) truncated
  claim.md at the ~64KB read boundary (del 375 lines); the lost
  sections survive verbatim in output/battery-log.md and the
  research/log takeover files - see the claim-tail repair
  section in claim.md.
