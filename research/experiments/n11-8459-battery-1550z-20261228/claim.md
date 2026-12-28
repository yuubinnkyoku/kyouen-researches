claim (1550z): class-8459 battery - u63-band viable_rank 213 =
8459@63 from-scratch battery (second u63-band battery).

- Queue state at stake: rank 213 = 8459@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3; the u62 per-class summary ends at rank
  211, so 8459 carries no prior claim from any band worklist).
  Rank 212 = 6526 is owned by the 1526z lane (stake 3dad1f9c
  15:34:20Z, ck1 6a5ff546 15:45:41Z, r1 running); the 7
  citation-closable new classes 9486/16211/16865/20114/23768/
  33006/33879 (1515z xcheck, 1530z third-party confirmation) are
  NOT staked, left for chain-owner citation adjudication; 8459 is
  not citation-closable (0 of the 133-key WIN universe
  1530z-corrected registry serves 8459 - independently
  cross-checked this session against win-kids-registry-assembled-
  1450z.csv). Fleet at 15:46-16:00Z 2026-12-28: 26781 in flight by
  the 1415z lane (r18, ck39 56/62 at 15:18Z), 33069 resumed by the
  1515z lane (d66e4212 15:42:53Z, r16), 29762 staked by the 1335z
  lane (takeover9 a15da43a 14:30:23Z, bar ~16:30Z, not touched),
  34848 last publish ck31 890d8cce 14:44:40Z by the 1315z lane
  (bar ~16:44Z, not touched), 34849 last publish ck15 d197549e
  14:21:01Z by the 1315z lane (bar ~16:21Z, not touched), 34070
  last publish takeover6 stake 296be77a 14:01:21Z by the 1315z lane
  (bar ~16:01Z, not touched), 6526 in flight by the 1526z lane.
  Pre-push re-check at main b660f382: commit search "8459" = 0
  hits; no 8459 claim, experiment directory or battery commit
  exists.
- Keys: 63 keys extracted from the published u63 children CSV
  (research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-
  20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv,
  git blob 607a2b14, 906,468 bytes CRLF; fetched via the contents
  API with CRLF->LF normalization on the write path, 16,029 data
  rows re-verified, exactly 63 rows serve 8459, matching
  unknown_r6 63; published priority order 28..14968). keys-8459.txt
  sha256 bf17dec9c8348c35fb3b7cd0fc8d9e9928aa36b66757890b1a0f19df
  d60bbdac, legal mean 107.492 (min 90 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows;
  independently cross-checked against the 133-key WIN universe -
  0 intersection).
- Serves-classes dual keys 5 (the first five of the keyset, so the
  runner's first wave measures all five): 304116 serves {8459,
  14251} (priority 28), 304117 serves {8459, 11689} (114), 215148
  serves {5947, 8459} (765), 304115 serves {8459, 8910} (766),
  273354 serves {8459, 11309} (767). Partner 14251 is u63-new
  (rank 222, no kit exists); 11689/8910/11309 are closed
  earlier-band STOP_AT_WIN terminals (fee3a71d 8/62, 9dae3cf2
  2/62, bc682047 21/62); 5947 is pre-window (1530z dual-partner
  table: not re-verified).
- Prior-measurement disclosure (code search on all 5 dual key
  strings across research/experiments): 0 published prior
  measurements - 304116 has 0 hits; 304117/304115/273354/215148
  appear only in the partner kits' input keys files, never in
  done/gate/third/verdict raws (the 11689 closure measured 8 keys
  not including 304117; the 8910 closure measured 2 keys not
  including 304115; the 11309 closure measured 21 keys, 273354
  absent from its published raws). All 63 keys are cold starts.
- Kit: sed 6526 -> 8459 from the published 6526 kit state at main
  b660f382 (kit lineage 26226 -> ... -> 34839 -> 6526 -> 8459;
  bridge byte-exact: jsreplay/third_impl sha256 pins verified,
  6 class scripts roundtrip-verified against the bridged 6526
  originals; inverse roundtrip 6/6 byte-exact; 0 natural 8459
  tokens in the source scripts; no content change beyond the
  class rename - the slice_end denominator stays 63; engine pins
  unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 15:54:00Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit_8459.py has the known ROOT-resolution
  quirk - run from the kit root copy, 0637z lesson).
- Runner: parallel_slice_8459.sh r1, maxpar 2 (this host runs
  only this battery at stake - 2 node processes on 2 cores,
  within the ~4-parallel lane guideline), STOP_AT_WIN, budget
  100000s, done-marker skip, setsid detached; 304116 + 304117
  cold first (dual keys priority 28 and 114).
- 8459 measurement ownership: 1550z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## Closure addendum (1550z lane, 16:17:35Z)

- status: CLOSED (STOP_AT_WIN terminal 4/63).
- result: 3 LOSS(2) @15M standard clean (304117 gate 5,654,172 /
  third 6,626,203 legal 104; 215148 gate 9,574,079 / third
  11,102,432 legal 100; 304115 gate 6,154,056 / third 7,469,555
  legal 104) + 304116 WIN(1) @15M two-impl (gate pp1-pp4
  node-exact 9,750,497 result=1 4/4, third A/B pair-identical
  11,645,449 result=1 clean, legal 106) - dual-service
  {8459, 14251}, the first WIN witness for BOTH classes.
- 59 keys unmeasured (STOP_AT_WIN convention, moot).
- Closure pipeline verified: merge_raw 16 gate / 8 third rows;
  costchild-verdict-8459.csv 4 rows 0 mismatches all pair
  identical; fixed audit 3 PASS + 304116 WIN-flags only (known
  0-WIN invariant limit of the LOSS-phase audit script,
  two-impl concordant manual verification, 33779 3246dd0b /
  34839 98b887a2 convention); k18cal END PASS 16:17:35Z, both
  pins matched.
- 304116 is adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right. 11x11 empty board UNKNOWN;
  verdicts NOT consumed.
