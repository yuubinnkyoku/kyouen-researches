# n11 class-14693 battery (0100z, 2026-12-26): u62-band queue item viable_rank 172

From-scratch cost-child battery for class 14693, staked by the 0100z
2026-12-26 session (same long-term lane lineage as the 1522z 14497
stake). Same n11 lane protocol as the 10502/11038/11309/11689/12146/
12225/12253/12255/12741/14497 lineage kits: per-key gate 4 fresh-cold
passes @15M (4/4 INDET -> 30M battery b1-b4), third A/B pair at the
resolving cap (third INDET at cap -> A30/B30 @30M), STOP_AT_WIN,
per-key 5-file immediate publication, adoption-pending scratch.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Queue state at stake

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 172 = 14693@62 (62 unknown, 0 winchild). Serves
  closure {6419, 7948, 9378, 10814, 12146, 13469, 14693}.
- Ranks 155-171 all claimed or closed at the 01:1xZ pre-push
  re-check: 155 = 9492 CLOSED; 156 = 9496 CLOSED (1423z lineage
  completed); 157 = 9498 CLOSED; 158 = 9609 CLOSED; 159 = 10502
  CLOSED (STOP_AT_WIN terminal 56/62, WIN child 53162, closure
  b329ab7e); 160 = 10583 CLOSED (62/62 all LOSS(2)); 161 = 11038
  (2135z lineage active); 162 = 11309 CLOSED; 163 = 11689 CLOSED;
  164 = 12146 CLOSED; 165 = 12225 CLOSED; 166 = 12253 CLOSED; 167 =
  12255 CLOSED; 168 = 12741 (0035z takeover #5 active, 17/62 at
  01:00Z); 169 = 13170 CLOSED; 170 = 14204 CLOSED; 171 = 14497
  (0010z takeover #3 active, 53/62 at 01:00Z). No 14693 battery
  claim, experiment directory or battery commit in the pre-push
  re-check (search_commits "14693" only the 12146 dual-service
  mention in the 12146 kit docs).

## Keys extraction (38th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; bridged worklist-u62.csv). Filter:
  `awk -F',' '$6 ~ /(^| )14693( |$)/ {print $2, $3, $4}'`
  (serves_classes word match), published priority order.
- Filter verification: the same filter reproduces keys-14497.txt
  (sha256 af5a9b55...) AND keys-12741.txt (a55df131...) AND
  keys-12255.txt (e20dcd6cc...) byte-exact (3/3).
- keys-14693.txt: 62 keys, sha256
  4188893d3186ee69da0051e84bd79df48ac3a1450de0dd201f556e96e2043244,
  legal mean 105.484 (min 88 max 115), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- **Serves-classes closure: {6419, 7948, 9378, 10814, 12146, 13469,
  14693}** (serves-driven pre-stake sweep): 6 dual-service keys, one
  per partner class: 145123 (6419, legal 104), 287074 (7948, legal
  92), 252060 (9378, legal 106), 380765 (10814, legal 88),
  350161 (12146, legal 108), 464022 (13469, legal 96). **A WIN on
  any of them would close a second class.**

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {6419, 7948, 9378, 10814, 12146, 13469}:

- **350161: 12146 kit (1949z-20261223) measured** - LOSS(2) @15M,
  gate pp1-pp4 node-exact 3,315,554 result 2, per-key 5-file raws
  published. Per-key raws (5-file set) copied byte-exact into this
  kit (all 5 git blob sha1 verified against the published files,
  incl. a fresh 0100z re-verification of done-350161.txt
  c6034b28d3...); fixed audit PASS on this host. Dual-service
  partner 12146 not closed by it (12146 battery is CLOSED).
- **145123: 6419 kit (0155z-20261222) measured** - LOSS(2) @15M,
  gate 6,755,988 / third 7,979,451, per-key 5-file raws published.
  Reused byte-exact (git blob sha1 verified, incl. a fresh 0100z
  re-verification of done-145123.txt 65e4fe111b...); fixed audit
  PASS. Dual-service partner 6419 not closed by it.
- **252060: 9378 kit (1400z-20261222) measured** - LOSS(2) @15M,
  gate 4,116,413 / third 4,751,503, per-key 5-file raws published.
  Reused byte-exact (git blob sha1 verified, incl. a fresh 0100z
  re-verification of done-252060.txt f6138469f6...); fixed audit
  PASS. Dual-service partner 9378 not closed by it.
- **380765: 10814 kit (0230z-20261219) measured but old-format** -
  the registry row pins LOSS(2) @15M gate 8,180,047 / third
  9,500,025, but the kit is 2026-12-19 old-format (done + legal
  raws only, no per-key gate/third raws; 273111/295049 precedent)
  -> not reusable, **cold re-measure** on this host with the
  registry pins as an independent cross-host consistency check.
- **464022: no raws** - the key IS in keys-13469.txt (13469 kit,
  1200z-20261219) but has no output raws (27 done keys, no 464022)
  -> first cold start.
- **287074: no raws** - the key IS in keys-7948.txt (7948 kit,
  0215z-20261219) but has no output raws (26 done keys, no 287074)
  -> first cold start.
- published-verdict-rows registry (1,927 rows + commit search +
  direct kit listings): 0 WIN rows on all 6 dual keys ->
  **14693 is not citation-closable**.
- -> **3 pre-measured (reused published raws byte-exact) + 1 cold
  re-measure + 58 first cold-starts; no WIN conflict.**

## Kit build and calibration

- Scripts: 8 scripts + k18.csv derived from the published 14497
  battery kit (1522z-20261225) by sed 14497->14693, inverse
  roundtrip (sed 14693->14497) byte-exact 6/6; 0 natural
  14497/14693 tokens in the engine files (jsreplay.js,
  third_impl.js, k18.csv grep-clean, copied byte-identical, engine
  pins unchanged: jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...).
- k18cal START PASS 01:14:48Z on this host (independent host
  reproduction): gate pp1/pp2 node-exact 2,794,769 result 2 (wall
  16 s / 15 s), third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean - all pins matched. Raws shipped in this kit
  (output/raw/raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Fixed audit (audit_14693.py from kit root): 3 done keys (350161,
  145123, 252060) -> **PASS=3 FAIL=0**, exit 0 (nodes 3,315,554 /
  6,755,988 / 4,116,413, all LOSS(2), all matching the published
  raws).

## Protocol

- measure_one_14693.sh per key: legal probe, gate 4 fresh-cold
  passes @15M, 4/4 INDET -> 30M battery, third A/B pair at the
  resolving cap, third INDET at cap -> A30/B30 @30M; STOP_AT_WIN
  honored by the launcher. Per-key raw files use the exact row
  format of the lane's raw-gate-passes.txt / raw-third.txt so the
  merge is a pure concatenation in published priority order.
  Resume-safe via skip-grep on the per-key files.
- parallel_slice_14693.sh 100000 2: maxpar 2 (host has 2 cores),
  done-marker skip, STOP_AT_WIN. Runner r1 launched 01:19:21Z
  (budget 100000 s, first workers 464022 + 380765).
- Per-key 5-file immediate publication ("n11-14693 battery (0100z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push per-key
  done-marker re-fetch, first-claim precedent on parallel publish.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV (build_verdict_14693.py
  + merge_raw_14693.sh priority-order full rebuild), fixed audit over
  the full done set, k18cal END, closure docs; registry addendum for
  the closure delta is the chain owner's call.

## Epistemic state (stake)

- 3/62 done (pre-measured reuse, all LOSS(2), WIN child 0).
  11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch.

## STOP_AT_WIN terminal (0100z closure state)

- Runner r1 stopped at the first WIN: **287074 WIN(1) @15M**
  (gate pp1-pp4 node-exact 8,435,964 result 1, third A/B
  pair-identical 9,913,510 (inner 5,249,363) clean, legal 92 =
  expected, done 01:37:56Z) - **first WIN witness for class
  14693**, on a dual-service key also serving 7948. Terminal
  9/62: 8 LOSS(2) + 287074 WIN(1); the 2 in-flight workers
  (492701, 491714) ran to completion (both LOSS(2)), slice end
  01:47:14Z elapsed 1673 s.
- The 62-key set was NOT completed: 53 keys remain unmeasured;
  the terminal state is the STOP_AT_WIN convention (10502
  precedent, 56/62 terminal).
- k18cal END PASS 01:49:00Z (gate 2,794,769 result 2, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean - pins
  matched).
- merge_raw: 36 gate rows, 18 third rows (priority-order full
  rebuild). Verdict CSV (costchild-verdict-14693.csv): 9 rows,
  0 gate==third verdict mismatches, all third_pair identical.
- Fixed audit over the full done set: **8 PASS + 287074
  WIN-flags only** (WIN-gate-row; WIN-third-row - the expected
  flags for a WIN key, no structural problem; 8910/14204/10502
  convention).
- WIN/LOSS adjudication and any registry closure delta (14693,
  and the dual-service partner 7948) are the chain owner's call
  alone. 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch.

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
