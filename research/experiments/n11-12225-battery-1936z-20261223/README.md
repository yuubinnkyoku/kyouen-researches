# n11 class-12225 battery (1936z, 2026-12-23): u62-band queue item viable_rank 165

From-scratch cost-child battery for class 12225, staked by the 1936z
session (same host, immediately after the 11689 STOP_AT_WIN closure
fee3a71d24). Same n11 lane protocol as the 10502/11038/11309/11689
lineage kits: per-key gate 4 fresh-cold passes @15M (4/4 INDET ->
30M battery b1-b4), third A/B pair at the resolving cap (third INDET
at cap -> A30/B30 @30M), STOP_AT_WIN, per-key 5-file immediate
publication, adoption-pending scratch.

## Keys extraction (33rd consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce... verified on the
  bridged file). Filter: `awk -F',' '$6 ~ /(^| )12225( |$)/
  {print $2, $3, $4}'` (serves_classes word match), published
  priority order.
- Filter verification: the same filter reproduces the published
  keys-10502.txt (sha256 fb438e3d...) AND keys-9609.txt (sha256
  56720a70...) byte-exact.
- keys-12225.txt: 62 keys, sha256
  69dae591a45641bead48d7f234f2df43a696e4d94e43a032ce81ff225cde45e1,
  legal mean 107.597 (min 88 max 115), 0 duplicates,
  0 is_1500z_winchild keys.
- Dual-service 6 keys: 350166 (12225+14767), 414320 (12225+13080),
  268844 (7486+12225), 162819 (4364+12225), 168563 (6503+12225),
  274315 (9463+12225).

## Registry cross-check

- Targeted intersection analysis on the 6 dual-service keys (a key
  can only be measured by a class-X battery if it serves X, so the
  intersection with every published battery is confined to the
  partner classes {14767, 13080, 7486, 4364, 6503, 9463}):
  - 274315: 9463 kit closure CSV row (LOSS(2) @15M, gate 7,013,142 /
    third 8,427,191 pair-identical, legal 108). The 9463 battery is
    CLOSED (STOP_AT_WIN at 5/62) and its per-key raws for 274315
    are published: reused byte-exact (5-file set, git blob sha1
    verified).
  - 168563: 6503 kit verdict CSV row (LOSS(2) @15M, gate 4,821,279 /
    third 5,577,600 pair-identical, legal 106). The 6503 battery
    (1230z, 8/61 done, inactive >24h) published per-key raws:
    reused byte-exact (5-file set, git blob sha1 verified).
  - 162819: the 4364 battery is COMPLETE 25/59 STOP_AT_WIN and
    162819 is NOT in its verdict CSV (unmeasured before the stop)
    -> cold start. The 4364 WIN child 162791 is not among the 62
    keys -> no WIN conflict.
  - 14767 / 13080 / 7486: no battery kit exists (commit search 0
    hits) -> cold starts.
- -> 2 pre-measured (reused published raws) + 60 first
  cold-starts; no WIN conflict; not citation-closable beyond the
  reused raws.
- Full registry quick-rebuild not rerun this session (env resets
  wiped the chain inputs; the pins were reproduced exactly by this
  same lineage at the 11689 stake, 32nd consecutive rebuild, and the
  only registry change since is the 11689 closure CSV, 8 rows,
  0 mismatches). The dual-service argument above makes the
  intersection exhaustive.

## Kit build

- sed 11689 -> 12225 from the published 1936z 11689 kit (closure
  state on main). Inverse roundtrip 6/6 byte-exact on the six
  renamed scripts; engines jsreplay.js / third_impl.js copied
  unchanged (sha256 pins 845856175d... / 08ea958ff59c...; 0 natural
  "12225" tokens in the engines, so the sed is a clean class
  rename).
- k18cal START PASS 20:57:21Z: gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttOv 66,792 clean (see raw-k18cal-*).
- Fixed audit 2/2 PASS on the pre-measured keys (168563, 274315,
  both LOSS(2), node counts match the published raws).

## Publication convention

- Per-key 5-file immediate publication ("n11-12225 battery (1936z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent on parallel publish, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only, 8910
  convention) -> closure docs (9463 closure d4a9825d01 template).
- Epistemic state: 11x11 empty board UNKNOWN, verdicts NOT consumed,
  all rows adoption-pending scratch.

## Closure (1936z, STOP_AT_WIN terminal 6/62)

- Terminal state: STOP_FIRST_WIN fired on 414320 at 21:11:27Z
  (published in ck2). Runner r1 stopped launching after the
  already-in-flight workers; 268844 and 162819 ran to completion
  (done 21:13:46Z / 21:14:15Z, published in ck3) -> both are in
  the closure. No env reset this run; nothing lost.
- Done set: 6/62 keys. WIN child 414320 (dual-service 12225+13080,
  first WIN witness for BOTH classes): gate pp1-4 WIN node-exact
  11,865,777 @15M, third A/B pair-identical WIN 14,033,081 clean,
  legal 88. 5 LOSS(2) keys, all gate 4/4 node-exact and third A/B
  pair-identical clean @15M: 274315 (pre-measured reuse, 9463 kit,
  gate 7,013,142 / third 8,427,191, legal 108), 168563
  (pre-measured reuse, 6503 kit, gate 4,821,279 / third 5,577,600,
  legal 106), 350166 (dual-service 12225+14767, gate 7,333,712 /
  third 8,589,692, legal 108, done 21:06:31Z), 268844 (dual-service
  7486+12225, gate 6,730,491 / third 7,911,219, legal 106, done
  21:13:46Z), 162819 (dual-service 4364+12225, gate 3,219,343 /
  third 3,676,599, legal 104, done 21:14:15Z).
- Merged raws: 24 gate rows / 12 third rows in published priority
  order (raw-gate-passes.txt / raw-third.txt).
- costchild-verdict-12225.csv: 6 rows, 0 gate==third verdict or
  pair mismatches.
- Fixed audit: 5 PASS + 414320 WIN-flags only (WIN-gate-row;
  WIN-third-row - the 8910 closure convention; every structural
  invariant passes).
- k18cal END PASS 21:18:10Z (START 20:57:21Z; both START and END
  gate 2,794,769 node-exact and third 3,206,199 / ttOv 66,792).
- Epistemic state: 11x11 empty board UNKNOWN (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch.
