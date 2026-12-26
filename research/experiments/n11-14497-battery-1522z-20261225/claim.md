claim (1522z): class-14497 battery - u62-band viable_rank 171 =
14497@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 171 =
  14497@62 (62 unknown, 0 winchild, groups_served 3); ranks 155-170
  all claimed or closed at the pre-push re-check (10502 CLOSED by the
  1523z/1330z lineage with the 53162 WIN child earlier this hour; 9496
  1423z active 54/62; 12741 0830z/1425z active; 6126 1410z active;
  11038 2135z active); no 14497 battery claim, experiment directory
  or battery commit in the tip re-check (list_commits + search_commits
  "14497" only dual-partner mentions in the 11038 stake docs).
- Keys: 62 keys, 37th consecutive extraction (filter verified
  byte-exact against keys-9609 AND keys-12225 AND keys-12253 AND
  keys-12255 AND keys-12741, 5/5), sha256
  af5a9b55a50d97172daf9246a01fcacde6f1ef5bf91e127408325bd24bb45013,
  legal mean 107.694 (min 88 max 115), 0 dup, 0 winchild.
- Serves closure {8176, 9176, 11038, 11941, 14497}; dual-service 4
  keys (295049/349989/251892/388535). Targeted intersection (partner
  classes {8176, 9176, 11038, 11941}): 388535 (11038 kit 1649z,
  LOSS(2) @15M, per-key raws published -> reused byte-exact, 5-file
  set, git blob sha1 verified; the 11038 battery is active - a future
  re-measure of this key would be a cross-host consistency record,
  not a conflict); 251892 (9176 kit 1230z, LOSS(2) @15M, per-key raws
  published -> reused byte-exact, 5-file set, git blob sha1
  verified); 295049 (8176 kit 1050z old-format: done + legal raws
  only, no per-key gate/third raws, 273111 precedent -> cold
  re-measure; the addendum-8 registry row pins gate 4,394,334 /
  third 5,048,979 @15M LOSS(2) for an independent cross-check);
  349989 (in keys-11941.txt but unmeasured by the 11941 battery) ->
  first cold start. addendum-8 registry: exactly 1 dual-key hit
  (295049, LOSS row), 0 WIN rows -> not citation-closable. -> 2
  pre-measured (reused raws) + 1 cold re-measure + 59 first
  cold-starts, no WIN conflict.
- Kit: sed 12741 -> 14497 from the 0830z 12741 kit (inverse
  roundtrip 6/6 byte-exact, 0 natural tokens both directions, engine
  pins unchanged: jsreplay 845856175d... / third_impl 08ea958ff59c...
  / k18.csv ece228430fce...).
- k18cal START PASS 15:32:19Z (gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit 2/2
  PASS on the pre-measured keys (251892 nodes 4,286,320; 388535
  nodes 6,527,664, both matching the published raws).
- 14497 measurement owned by this host (1522z lineage, continuing
  the same long-term lane as the 0830z 12741 stake); parallel
  instances should not duplicate; a foreign publish on this kit
  triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0010z takeover #3 lineage, 2026-12-26)

- The 2125z takeover #2 lineage stayed silent (orphan stake
  ec45ad2b ~00:27Z); this session re-bridged the kit
  (evidence 7ba8bb01, 153 files blob-sha1 exact), k18cal
  START PASS 00:28:51Z (6th host), fixed audit 46/46, and
  ran runners r4/r5 through a ~01:11Z env reset (recovery
  59e13654: re-bridge 161 raws verified, k18cal START
  01:21:46Z 7th host, fixed audit 53/53) to the STOP_AT_WIN
  terminal. Closure is a scope extension of the takeover #3
  measurement stake, disclosed here.
- Terminal state: 59/62 measured - 58 LOSS(2) + 471057
  WIN(1) @15M battery (gate pp1-pp4 WIN node-exact
  7,792,260, third A/B pair-identical WIN 9,148,614 clean,
  legal 92) - the first WIN witness for class 14497.
  3 keys unmeasured (78469, 285571, 180623), moot per
  stop-first-win.txt (STOP_FIRST_WIN 471057 01:38:21Z).
- Closure pipeline on the full done set: merge_raw 236
  gate / 126 third rows (priority-order full rebuild);
  build_verdict 59 rows, 0 flagged rows, 0 gate==third
  mismatches or pair mismatches, 4 third-escalation keys
  (458154/490079/490256/490288, all resolved LOSS(2) @30M
  A30/B30 pairs); fixed audit 58 PASS + 471057 WIN-flags
  only (WIN-gate-row / WIN-third-row, the 8910/14204
  convention; all other 471057 invariants hold); k18cal
  START 00:28:51Z / 01:21:46Z + END 01:42:29Z PASS (all
  brackets gate 2,794,769 / third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 node-exact).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's alone.
