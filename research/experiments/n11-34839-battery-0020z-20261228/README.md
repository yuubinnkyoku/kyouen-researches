# n11-34839 battery (0020z) - 62-key STOP_AT_WIN battery

Class 34839 battery, 0020z long-term-lane sandbox session (kit
lineage 26226 -> 26781 -> 29951 -> 30316 -> 30541 -> 33779 ->
34070 -> 34812 -> 34848 -> 34839 via sed from the published
34848 kit state at main 7beeede0; engine pins unchanged through
the whole chain).

## Status
- Rank 210 in the u62 band (queue-prestage-r190-211.csv; ranks
  193/195/199/202/203 skipped as citation-closable per the
  2045z kit's consume-the-registry recommendation). 62 unknown
  children, 0 winchild keys, 62 cold-starts.
- Keys: 62 (sha256
  e0845d9c82a5c2cb8fac27b0f3c00a1a0ae734ebc2b609661b0724adc34
  e2c5e, the 2045z prestage pin, verified on fetch), legal mean
  105.081 (min 78 max 113), 0 dup s5_index, 0 dup key,
  0 winchild.
- Serves-classes closure {14950 29828 34106 34700 34796
  34839}; dual_service_keys 5, dual_with_claimed 5 per the
  queue row. Dual key identities CONFIRMED at stake via
  children-u62.csv (git blob 102d34da): 961471 serves {34700,
  34839} (keyset priority 84), 962146 serves {34796, 34839}
  (priority 85), 956654 serves {34106, 34839} (priority 89),
  889596 serves {29828, 34839} (priority 161), 501066 serves
  {14950, 34839} (priority 296) - the first five keys of this
  keyset. All five are cold (0 measurement commits on main; the
  only cluster kit, 14950, has 4 published done keys with 0
  intersection). All five re-measured cold here as same-engine
  cross-kit reproducibility records for the partner lines.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_34839.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  registry cross-check, dual-service + prior-measurement
  disclosures, kit lineage, k18cal START PASS).
- input/keys-34839.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 34848 -> 34839 from the
  published 34848 kit; inverse roundtrip 6/6 byte-exact;
  0 natural 34839 tokens; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.
