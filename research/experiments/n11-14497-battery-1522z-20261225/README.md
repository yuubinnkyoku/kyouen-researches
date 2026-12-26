# n11 class-14497 battery (1522z, 2026-12-25): u62-band queue item viable_rank 171

From-scratch cost-child battery for class 14497, staked by the 1522z
session (same long-term lane lineage as the 0830z 12741 stake). Same n11
lane protocol as the 10502/11038/11309/11689/12225/12253/12255/12741
lineage kits: per-key gate 4 fresh-cold passes @15M (4/4 INDET -> 30M
battery b1-b4), third A/B pair at the resolving cap (third INDET at cap
-> A30/B30 @30M), STOP_AT_WIN, per-key 5-file immediate publication,
adoption-pending scratch.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Queue state at stake

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 171 = 14497@62 (62 unknown, 0 winchild, groups_served 3).
- Ranks 155-170 all claimed or closed at the 15:2xZ pre-push re-check:
  155 = 9492 CLOSED; 156 = 9496 (1423z lineage active, ck38 54/62 at
  14:38:34Z); 157 = 9498 CLOSED; 158 = 9609 CLOSED; 159 = 10502 CLOSED
  (1523z/1330z lineage, STOP_AT_WIN terminal 56/62, WIN child 53162,
  closure b329ab7e); 160 = 10583 CLOSED (62/62 all LOSS(2)); 161 =
  11038 (2135z lineage active); 162 = 11309 CLOSED; 163 = 11689 CLOSED;
  164 = 12146 CLOSED; 165 = 12225 CLOSED; 166 = 12253 CLOSED; 167 =
  12255 CLOSED; 168 = 12741 (0830z lineage active, 1425z takeover #2);
  169 = 13170 CLOSED; 170 = 14204 CLOSED. No 14497 battery claim,
  experiment directory or battery commit existed at the pre-stake
  re-check (search_commits "14497" only returns dual-partner mentions
  in the 11038 stake README/claim; claims listing has no 14497 entry).

## Keys extraction (37th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce... verified on the
  bridged file after CRLF restoration, 663,972 bytes / 12,083 data
  lines). Filter: `awk -F',' '$6 ~ /(^| )14497( |$)/ {print $2, $3,
  $4}'` (serves_classes word match), published priority order.
- Filter verification: the same filter reproduces keys-9609.txt
  (sha256 56720a70...) AND keys-12225.txt (69dae591...) AND
  keys-12253.txt (6fe22bdb...) AND keys-12255.txt (e20dcd6cc...) AND
  keys-12741.txt (a55df131...) byte-exact (5/5).
- keys-14497.txt: 62 keys, sha256
  af5a9b55a50d97172daf9246a01fcacde6f1ef5bf91e127408325bd24bb45013,
  legal mean 107.694 (min 88 max 115), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- **Serves-classes closure: {8176, 9176, 11038, 11941, 14497}**
  (serves-driven pre-stake sweep): 4 dual-service keys, one per
  partner class: 295049 (8176, legal 88), 349989 (11941, legal 104),
  251892 (9176, legal 106), 388535 (11038, legal 106). **A WIN on any
  of them would close a second class.**

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {8176, 9176, 11038, 11941}:

- **388535: 11038 kit (1649z-20261223) measured** - done-388535.txt
  (KEY_DONE capres=15000000 res15=2 at 17:31:25Z 12-23), gate pp1-pp4
  @15M 4/4 node-exact 6,527,664 result 2, third A/B pair-identical
  7,638,512 (inner 4,073,512) clean, legal 106 = expected. Per-key
  raws (5-file set) copied byte-exact into this kit (all 5 git blob
  sha1 verified against the published files); fixed audit PASS on
  this host. LOSS(2); dual-service partner 11038 not closed by it.
  The 11038 battery is active (2135z lineage); a future re-measure of
  this key by 11038 would be a cross-host consistency record, not a
  conflict.
- **251892: 9176 kit (1230z-20261222, u60 band rank 119) measured** -
  done-251892.txt (KEY_DONE capres=15000000 res15=2 at 14:03:02Z
  12-22), gate pp1-pp4 @15M 4/4 node-exact 4,286,320 result 2, third
  A/B pair-identical 4,974,761 (inner 2,736,489) clean, legal 106 =
  expected. Per-key raws (5-file set) copied byte-exact (all 5 git
  blob sha1 verified); fixed audit PASS. LOSS(2); dual-service
  partner 9176 not closed by it.
- **295049: 8176 kit (1050z-20261219) measured but old-format** - the
  kit has done-295049.txt (KEY_DONE capres=15000000 res15=2 at
  11:06:43Z 12-19) and legal-295049.txt only, no per-key gate/third
  raws (2026-12-19 old-format kit, same situation as the 273111
  precedent in the 11038 stake) -> not reusable, **cold re-measure**
  on this host. The addendum-8 registry row
  (295049,8176,...,2,4394334,2,5048979,15000000,identical) pins the
  expected node counts (gate 4,394,334 / third 5,048,979 @15M
  LOSS(2)); the cold re-measure doubles as an independent cross-host
  consistency record if node-exact.
- **349989: no raws** - the key IS in keys-11941.txt (11941 kit,
  0550z-20261222) but has no output raws (unmeasured by that battery)
  -> first cold start.
- addendum-8 registry (published-verdict-rows + addenda 1-8 +
  costchild 16246/6653): exactly 1 dual-key hit (295049 above, LOSS
  row); 0 WIN rows -> **14497 is not citation-closable**.
- -> **2 pre-measured (reused published raws byte-exact) + 1 cold
  re-measure + 59 first cold-starts; no WIN conflict.**

## Kit build and calibration

- Scripts: 8 scripts + k18.csv derived from the published 12741
  battery kit (0830z-20261225; all fetched files byte-exact against
  the published git blob sha1) by sed 12741->14497, inverse
  roundtrip (sed 14497->12741) byte-exact 6/6; 0 natural 12741/14497
  tokens in the engine files (jsreplay.js, third_impl.js, k18.csv all
  grep-clean, copied byte-identical, engine pins unchanged: jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...).
- k18cal START PASS 15:32:19Z on this host (independent host
  reproduction): gate pp1/pp2 node-exact 2,794,769 result 2 (wall
  15 s / 14 s), third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean - all pins matched. Raws shipped in this kit
  (output/raw/raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Fixed audit (audit_14497.py from kit root): 2 done keys (251892,
  388535) -> **PASS=2 FAIL=0**, exit 0.

## Protocol

- measure_one_14497.sh per key: legal probe, gate 4 fresh-cold passes
  @15M, 4/4 INDET -> 30M battery, third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 @30M; STOP_AT_WIN honored by the
  launcher. Per-key raw files use the exact row format of the lane's
  raw-gate-passes.txt / raw-third.txt so the merge is a pure
  concatenation in published priority order. Resume-safe via skip-grep
  on the per-key files.
- parallel_slice_14497.sh 100000 2: maxpar 2 (host has 2 cores),
  done-marker skip, STOP_AT_WIN.
- Per-key 5-file immediate publication ("n11-14497 battery (1522z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push per-key
  done-marker re-fetch, first-claim precedent on parallel publish.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV (build_verdict_14497.py
  + merge_raw_14497.sh priority-order full rebuild), fixed audit over
  the full done set, k18cal END, closure docs; registry addendum for
  the closure delta is the chain owner's call.

## Epistemic state (stake)

- 2/62 done (pre-measured reuse, both LOSS(2), WIN child 0).
  11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key 5-file
  immediate publication, pre-push tip re-fetch, first-claim
  precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) -> closure
  docs (10583 full-LOSS closure template or 10502 STOP_AT_WIN
  template).
- Env reset: rebuild kit from main (this stake + published per-key
  raws), k18cal START, fixed audit, runner resume.

## Closure (0010z lineage, 2026-12-26): STOP_AT_WIN terminal 59/62

- 58 LOSS(2) + 471057 WIN(1) @15M battery (first WIN witness
  for class 14497; gate pp1-pp4 WIN node-exact 7,792,260,
  third A/B pair-identical WIN 9,148,614 clean, legal 92);
  3 keys unmeasured (78469, 285571, 180623), moot per
  stop-first-win.txt (STOP_FIRST_WIN 01:38:21Z). Merge 236
  gate / 126 third rows; verdict CSV 59 rows, 0 flagged, 4
  third-escalation keys (458154/490079/490256/490288 @30M);
  fixed audit 58 PASS + 471057 WIN-flags only (8910/14204
  convention); k18cal START 00:28:51Z / 01:21:46Z + END
  01:42:29Z PASS. 11x11 UNKNOWN, verdicts not consumed;
  adjudication is the chain owner's.
