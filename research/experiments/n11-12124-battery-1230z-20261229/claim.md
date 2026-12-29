claim (1230z lane, 1230z stake): class-12124 battery - u63-band
viable_rank 219 = 12124@63 from-scratch battery (seventh u63-band
battery).

- Queue state at stake: rank 219 = 12124@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3; per-class summary row
  "219,12124,63,63,unknown,unknown,0,3"). Rank 215 = 9486 is one
  of the 7 citation-closable new classes
  (9486/16211/16865/20114/23768/33006/33879, 1515z xcheck) and is
  NOT staked, left for chain-owner citation adjudication; 12124
  is not citation-closable (absent from
  citation-closable-u63.csv; 0 of the 133-key WIN universe serves
  12124 per the 1515z complete cross-reference).
- Fleet at 12:30Z 2026-12-29 (pre-push re-check at latest main):
  34849 COMPLETE 62/62 (0909z), 10897 TERMINAL 28/63 = 27 LOSS(2)
  + 1 WIN(1) candidate 383911 adjudication-pending (1050z, ck15
  0d30d5af 12:18:54Z), 9399 in flight by the 1115z lane (11/63,
  32nd-wave recovery bf7b735e 12:18:05Z, 3 workers), 12016 in
  flight by the 1113z lane (14/63, recovery resume 20b23867
  12:16:47Z, r5), 11868 in flight by the 1110z lane (14/63,
  32nd-wave recovery note 097e2bc3 12:09:17Z), 34848 (45/62) and
  34070 (29/62) last published by the 0954z lane at 10:54Z
  (31st-wave recovery 980fe2bf), 6526 (25/63) last published by
  the 0909z lane at ~10:58Z - none of these three has published
  a 32nd-wave recovery note; their 120-min bars expire at
  12:54Z/12:58Z and they become takeover candidates then. Closed
  / not touched: 26781, 29762, 33069, 32518, 33779, 8459, 6126
  and the earlier u56-u62 terminals. Pre-push re-check: commit
  search "12124" on battery paths = 0 battery hits; no 12124
  claim, experiment directory or battery commit exists. 12124 is
  the lowest-rank unclaimed u63-band class (ranks 216-218 owned;
  rank 215 citation-closable skip).
- Keys: 63 keys extracted from the published u63 children CSV
  (research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-
  20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv,
  git blob 607a2b14, 906,468 bytes CRLF; fetched via the contents
  API, notice line stripped, 16,029 data rows re-verified,
  exactly 63 rows serve 12124, matching unknown_r6 63; published
  priority order 328..15965). keys-12124.txt sha256
  7507048536c275c64874a85f4b86d6ee3a19d833988afda2a8f8649a1aa200d6,
  legal mean 108.413 (min 92 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows).
- Serves-classes dual keys 7 (the first seven of the keyset, so
  the runner's first waves measure all seven): 350105 serves
  {12124, 14672} (priority 328), 413496 serves {12124, 13397}
  (816), 378058 serves {10738, 12124} (835), 284152 serves
  {7869, 12124} (850), 179274 serves {4763, 12124} (868), 168503
  serves {6397, 12124} (884), 274255 serves {9355, 12124} (916).
- Prior-measurement disclosure (code-search cross-reference of
  all 7 dual kids against published battery raws): 5 of 7 dual
  keys are WARM with published LOSS(2) verdicts - 168503 (6397
  kit n11-6397-battery-2325z-20261221, gate nodes 5,567,465 @15M
  4/4), 274255 (9355 kit n11-9355-battery-1259z-20261223, gate
  6,737,739), 284152 (7869 kit n11-7869-battery-1117z-20261223,
  gate 2,978,541), 378058 (10738 kit
  n11-10738-battery-0615z-20261221, gate 5,670,738 / third
  6,600,338), 413496 (13397 kit
  n11-13397-battery-0150z-20261220, gate 7,828,547 / third
  9,079,120). 2 are cold: 350105 (partner 14672 has no battery
  kit) and 179274 (in the 4763 kit keys file, never measured).
  All 63 keys are measured fresh-cold here; the 5 warm keys
  double as cross-kit determinism witnesses (deterministic
  engine, different kit lineages and hosts, 12-20..12-23
  publications vs this one) - node counts must reproduce
  byte-exact. The 56 single-service keys are cold by
  construction (12124 first appears in the u63 band).
- Kit: sed 12016 -> 12124 from the published 12016 kit state at
  main 20b23867 (kit lineage 26226 -> ... -> 6526 -> 8459 -> 9399
  -> 10897 -> 11868 -> 12016 -> 12124; bridge byte-exact:
  jsreplay / third_impl / k18.csv sha256 pins verified
  (845856175d / 08ea958ff59c / ece228430fce), 6 class scripts
  inverse-roundtrip-verified byte-exact against the fetched
  12016 kit files, 0 natural 12124 tokens in the source scripts;
  no content change beyond the class rename - the slice_end
  denominator stays 63; the audit ROOT fix of 427c0279 is
  inherited, audit_12124.py runs directly from scripts/).
- k18cal START PASS 12:26:12Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit-stake-1230z.log).
- Runner: parallel_slice_12124.sh r1, maxpar 2 (this host runs
  only this battery - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 350105 + 413496 cold first
  (dual keys priority 328 and 816).
- 12124 measurement ownership: 1230z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish before this session dies. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
