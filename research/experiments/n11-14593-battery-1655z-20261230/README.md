# n11-14593-battery (1655z) - 63-key STOP_AT_WIN battery

Class 14593 battery, 1655z long-term-lane sandbox session (1619z
lane stake). u63-band battery: viable_rank 224 = 14593@63
(groups_served 3), from the 1450z band scan
(n11-next-bracket-r6-u63-bandscan-1450z-20261228). Ranks 212-223
resolved at stake time: 6526 done, 8459 STOP_AT_WIN terminal
(304116), 9399/10897/11868/12016/12124 owned by the 1544z/1543z/
1514z/1633z lanes (12124 at 48/63 after the RECOVERY53 handoff),
12166 owned by the 1552z lane, 12243 by the 1913z lane, 9486 +
14251 + 17121 citation-closable (1515z xcheck + 0245z re-xcheck,
chain-owner adjudication pending), 14425 owned by the 0245z lane
(WIN key 292020 at ck7). 14593 is the lowest-rank unclaimed
u63-band class and is verified NOT citation-closable at stake
time (0 overlap between its 63 keys and the published WIN-key
evidence: the 1515z 132-key sweep and the post-1515z WIN keys
304116/496101/383911/885619/562666/292020; all 5 dual partners
sit in completed pre-u63 bands).

Kit lineage: sed 12124 -> 14593 from the published 12124 kit
state at main b26f93b6 (the 1619z lane's RECOVERY53 bridge, 196/196
git-blob-SHA-1-exact; engine pins unchanged: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f; slice_end denominator
stays 63; the 6 class scripts are inverse-roundtrip-verified
byte-exact against the fetched 12124 kit files).

## Status
- Rank 224 in the u63 band (1450z band scan), per-class summary
  row "224,14593,63,63,unknown,unknown,0,3".
- Keys: 63 (sha256
  9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed),
  extracted from the frozen u63 children CSV (git blob
  607a2b14, 906,468 bytes CRLF, verified byte-exact after CRLF
  restoration on the 1619z bridge; 16,029 data rows, exactly 63
  rows serve 14593, matching unknown_r6 63), legal mean 108.952
  (min 88 max 115), 0 dup s5_index, 0 dup key, 0 winchild
  (is_1500z_winchild_key=0 on all 63 rows), published priority
  order 33..14663.
- Serves-classes dual keys 5 (the first five of the keyset, so
  the runner's first waves measure all five): 169238
  {4508, 14593} p33, 274934 {7626, 14593} p34, 369389
  {10502, 14593} p36, 251576 {9274, 14593} p373, 453620
  {13170, 14593} p807.
- Prior-measurement disclosure (dual-partner-status-u63.csv of
  the 1530z thirdparty xcheck + commit cross-reference): 4 of 5
  dual keys are WARM with published partner-kit evidence -
  169238 LOSS(2) in the 4508 kit (6f4f9342), 274934 in the 7626
  kit with 60M/200M supplements (d7cfe6c4, 81310cb6), 369389 in
  the 10502 kit with a 60M supplement (bfa990da), 453620 in the
  13170 kit (closed 3706d5b6). 251576 sits in the 9274 kit keys
  file (pre-window, status not re-verified by the 1530z xcheck).
  All 63 keys are measured fresh-cold here; the warm duals
  double as cross-kit determinism witnesses (deterministic
  engine, different lineages/hosts) - node counts must
  reproduce byte-exact.
- k18cal START PASS 16:54:47Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / 1,825,665 / ttOverwrites 66,792
  clean).
- Runner: parallel_slice_14593.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-14593.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed "12124 -> 14593" from the
  12124 kit; engine scripts jsreplay.js / third_impl.js and
  input/k18.csv byte-exact pins, unchanged).
- output/raw/ - k18cal START raw pair, per-key raw files as the
  runner produces them, done markers, audit-stake log.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
