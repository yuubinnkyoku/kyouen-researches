# n11 class-12253 battery (1936z, 2026-12-23): u62-band queue item viable_rank 166

From-scratch cost-child battery for class 12253, staked by the 1936z
session (same host, immediately after the 12225 STOP_AT_WIN closure
4af5e85596). Same n11 lane protocol as the 10502/11038/11309/11689/
12225 lineage kits: per-key gate 4 fresh-cold passes @15M (4/4 INDET ->
30M battery b1-b4), third A/B pair at the resolving cap (third INDET
at cap -> A30/B30 @30M), STOP_AT_WIN, per-key 5-file immediate
publication, adoption-pending scratch.

## Keys extraction (34th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce... verified on the
  bridged file). Filter: `awk -F',' '$6 ~ /(^| )12253( |$)/
  {print $2, $3, $4}'` (serves_classes word match), published
  priority order.
- Filter verification: the same filter reproduces keys-10502.txt
  (sha256 fb438e3d...) AND keys-9609.txt (sha256 56720a70...) AND
  keys-12225.txt (sha256 69dae591...) byte-exact.
- keys-12253.txt: 62 keys, sha256
  6fe22bdb8541ae115a6578fb2fa1cbc4a41ffeb2fd73e2139c835479e1b67383,
  legal mean 108.726 (min 88 max 115), 0 duplicates,
  0 is_1500z_winchild keys.
- Dual-service 7 keys (s5_index): 350133 (12253+14791, legal 108),
  414415 (12253+12549, legal 88), 339266 (9809+12253, legal 104),
  240251 (6860+12253, legal 106), 132557 (3717+12253, legal 104),
  168531 (6536+12253, legal 106), 274282 (9496+12253, legal 108).

## Registry cross-check

- Targeted intersection analysis on the 7 dual-service keys (a key
  can only be measured by a class-X battery if it serves X, so the
  intersection with every published battery is confined to the
  partner classes {14791, 12549, 9809, 6860, 3717, 6536, 9496}):
  - 168531: 6536 kit (0100z-20261223) done/gate/third/legal raws
    published (LOSS(2) @15M, gate 4/4 node-exact 8,006,748, third
    A/B pair-identical 9,342,615 clean, legal 106, done 02:06:12Z)
    -> reused byte-exact (4-file set; the 6536 kit does not
    publish slice logs; git blob sha1 verified).
  - 274282: 9496 kit (1423z lineage, taken over by 2019z)
    done/gate/third/legal/slice raws published (LOSS(2) @15M, gate
    4/4 node-exact 13,226,823, third A/B runlimit:cap INDET @15M
    -> A30/B30 @30M pair-identical 16,083,602 clean, legal 108,
    done 14:58:38Z) -> reused byte-exact (5-file set, git blob
    sha1 verified). The 9496 battery is active (2019z resume
    21:22Z); a future 9496 re-measure of this key would be a
    cross-host consistency record, not a conflict.
  - 339266: the 9809 battery (1450z-20261222) has no output raws
    for 339266 (its published cks covered 339262/339263/339289/
    339285/132559/339276) -> cold start.
  - 240251: the 6860 battery (1300z-20261222) has no output raws
    for 240251 -> cold start.
  - 132557: the 3717 battery (2250z-20261221) has no output raws
    for 132557 -> cold start.
  - 350133 / 414415: no 14791 / 12549 battery kit exists (commit
    search 0 hits) -> cold starts.
- -> 2 pre-measured (reused published raws) + 60 first cold-starts;
  no WIN conflict; not citation-closable beyond the reused raws.
- Full registry quick-rebuild not rerun this session (env resets
  wiped the chain inputs; the pins were reproduced exactly by this
  same lineage at the 11689 stake, 32nd consecutive rebuild; the
  only registry changes since are the 11689 closure CSV (8 rows)
  and the 12225 closure CSV (6 rows), both 0 mismatches). The
  dual-service argument above makes the intersection exhaustive.

## Kit build

- sed 12225 -> 12253 from the 1936z 12225 kit (closure state,
  published on main as 4af5e85596). Inverse roundtrip 6/6
  byte-exact on the six renamed scripts; engines jsreplay.js /
  third_impl.js copied unchanged (sha256 pins 845856175d... /
  08ea958ff59c...; 0 natural "12253" tokens in the engines, so
  the sed is a clean class rename).
- k18cal START PASS 21:28:53Z: gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttOv 66,792 clean (see raw-k18cal-*).
- Fixed audit 2/2 PASS on the pre-measured keys (168531, 274282,
  both LOSS(2), node counts match the published raws).

## Publication convention

- Per-key 5-file immediate publication ("n11-12253 battery (1936z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent on parallel publish, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only, 8910
  convention) -> closure docs (11689/12225 closure template).
- Epistemic state: 11x11 empty board UNKNOWN, verdicts NOT consumed,
  all rows adoption-pending scratch.

## Closure (2201z, continuing the 1936z lineage; STOP_AT_WIN terminal 8/62)

- Terminal state: STOP_FIRST_WIN fired on 414415 at 22:39:18Z
  (published in ck4). Runner r2 stopped launching after the
  already-in-flight worker; 414350 ran to completion (done
  22:42:17Z, published in ck5) -> it is in the closure. No env
  reset during the measurement run; nothing lost.
- Session history: the 1936z session staked this battery
  (99af8466bd) and started runner r1 at 21:29:46Z, then died in
  an env reset with zero completions. The 2201z session detected
  the orphan (~30 min silence vs the 5-10 min per-key cadence),
  claimed the resume (eaa8514f), rebuilt the kit from main
  (24 kit files, git blob sha1 24/24 byte-exact, MANIFEST 12/12),
  re-ran k18cal START (22:07:05Z, pins identical), fixed audit
  2/2, and started runner r2 at 22:07:15Z. The lost in-flight
  pair 350133/414415 was re-measured cold; 414415 became the WIN
  witness.
- Done set: 8/62 keys. WIN child 414415 (dual-service 12253+12549,
  first WIN witness for BOTH classes): gate pp1-pp4 INDET @15M
  (nodes at cap) -> 30M battery b1-b4 WIN node-exact 16,274,939
  @30M, third A/B pair-identical WIN 19,193,240 clean, legal 88,
  done 22:39:18Z. 7 LOSS(2) keys, all gate 4/4 node-exact and
  third A/B pair-identical clean: 168531 (pre-measured reuse,
  6536 kit, gate 8,006,748 / third 9,342,615, legal 106), 274282
  (pre-measured reuse, 9496 kit, gate 13,226,823 / third escalated
  A30/B30 @30M pair-identical 16,083,602, legal 108), 350133
  (dual-service 12253+14791, gate 5,120,219 / third 6,029,228,
  legal 108, done 22:12:51Z), 339266 (dual-service 9809+12253,
  gate 8,510,887 / third 10,063,484, legal 104, done 22:22:13Z),
  240251 (dual-service 6860+12253, gate 9,045,941 / third
  10,802,440, legal 106, done 22:32:36Z), 132557 (dual-service
  3717+12253, gate 6,374,197 / third 7,508,640, legal 104, done
  22:39:39Z), 414350 (gate 5,817,452 / third 6,861,248, legal
  101, done 22:42:17Z).
- Merged raws: 36 gate rows / 18 third rows in published priority
  order (raw-gate-passes.txt / raw-third.txt).
- costchild-verdict-12253.csv: 8 rows, 0 gate==third verdict or
  pair mismatches (274282 recorded with third_cap=30000000 per
  the escalation convention).
- Fixed audit: 7 PASS + 414415 WIN-flags only (WIN-gate-row;
  WIN-third-row - the 8910 closure convention; every structural
  invariant passes).
- k18cal END PASS 22:45:08Z (START 21:28:53Z stake, 22:07:05Z
  resume; every bracket gate 2,794,769 node-exact and third
  3,206,199 / ttOv 66,792).
- Epistemic state: 11x11 empty board UNKNOWN (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch.
