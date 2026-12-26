# n11 class-14791 battery (0300z, 2026-12-26): u62-band queue item viable_rank 175

From-scratch cost-child battery for class 14791, staked by the 0300z
session (long-term lane; same n11 lane protocol as the 10502/11038/
11309/11689/12225/12253/12255/12741/14497/14693/14767/14788 lineage
kits): per-key gate 4 fresh-cold passes @15M (4/4 INDET -> 30M battery
b1-b4), third A/B pair at the resolving cap (third INDET at cap ->
A30/B30 @30M), STOP_AT_WIN, per-key 5-file immediate publication,
adoption-pending scratch.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## Queue state at stake

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 175 = 14791@62 (62 unknown, 0 winchild, groups_served 3).
- Ranks 155-174 all claimed or closed at the 03:0xZ pre-push re-check:
  155-170 as in the 14693/14767 stake READMEs; 171 = 14497 CLOSED
  (STOP_AT_WIN terminal 59/62, WIN child 471057, closure 6fd26551);
  172 = 14693 CLOSED (STOP_AT_WIN terminal 9/62, WIN child 287074,
  closure 8e32689c); 173 = 14767 (0200z lineage active, ck3 bf85ceff);
  174 = 14788 (0210z lineage active, stake 60d11c26 + evidence
  01f406bd). No 14791 battery claim, experiment directory or battery
  commit existed at the pre-push re-check (search_commits "14791"
  incidental hits only; claims and experiments listings clean).

## Keys extraction (41st consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; full 663,972-byte worklist bridged via
  get_file_contents, CRLF restored, git blob sha1
  121584c039ce3b9c59ef7c7f2942ebcf45587347 verified). Filter:
  serves_classes word match on class 14791, published priority order
  (same filter as the 37th-40th consecutive extractions).
- Filter verification: the same filter reproduces keys-14497.txt AND
  keys-14693.txt AND keys-14767.txt AND keys-14788.txt byte-exact
  (4/4).
- keys-14791.txt: 62 keys, sha256
  2aff7dcd18ec9d65470418f4472dbb2193d0b78d2dc02f77037c7249cc565d94,
  legal mean 107.871 (min 88 max 115), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- Dual-service 7 keys (s5_index): 350133 (12253+14791, legal 108),
  427888 (12549+14791, 92), 339267 (9809+14791, 96), 240247
  (6860+14791, 106), 132553 (3717+14791, 104), 145097 (6536+14791,
  108), 252032 (9496+14791, 108). A WIN on any of them would close a
  second class.

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {12253, 12549, 9809, 6860, 3717, 6536, 9496}:

- 350133: 12253 kit (1936z-20261223) measured - LOSS(2) @15M done
  22:12:51Z, gate pp1-pp4 node-exact 5,120,219, third A/B
  pair-identical 6,029,228 clean, legal 108 = expected. Per-key raws
  (5-file set) copied byte-exact, all git blob sha1 verified.
- 252032: 9496 kit (1423z-20261223) measured - LOSS(2) @15M done
  14:45:34Z, gate pp1-pp4 node-exact 5,008,420, third A/B
  pair-identical 5,884,296 clean, legal 108 = expected. Per-key raws
  (5-file set) copied byte-exact, all git blob sha1 verified.
- 145097: 6536 kit (0100z-20261223) has old-format raws (done + gate +
  legal + third, no slice log) - LOSS(2) @15M done 02:08:30Z, gate
  5,008,119, third A/B 5,874,899, legal 108 -> registry pin kept as a
  cross-check reference, cold re-measure (14693/380765 precedent; a
  cross-host consistency record once done).
- 427888: 12549 kit (0100z-20261220) has a legal probe only (no done
  marker, no gate/third raws) -> cold re-measure.
- 339267 (9809 kit 1450z-20261222), 240247 (6860 kit 1300z-20261222),
  132553 (3717 kit 2250z-20261221): no raw files -> first cold starts.
- Registry (published-winchild-registry.csv, 0900z-20261222): 0 WIN
  rows on all 62 keys -> not citation-closable, no WIN conflict.
- -> 2 pre-measured (reused raws) + 60 cold-starts (1 with an
  old-format prior measurement), no WIN conflict.

## Kit

- sed 14497 -> 14791 from the 1522z 14497 kit (scripts class-rename
  only; engines copied unchanged, pins jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...; 0 natural
  14791 tokens; inverse roundtrip 6/6 byte-exact).
- MANIFEST-sha256 regenerated (kit convention, placeholder self-line).
- k18cal START PASS 03:10:16Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit at stake: 2/2 PASS on the pre-measured keys (350133
  nodes 5,120,219; 252032 nodes 5,008,420, both LOSS(2) @15M
  standard clean, matching the published raws).

## Runner

- r1 up (maxpar 2, STOP_AT_WIN, budget 100000s; this host has 2 cores
  and no other runners, within the 4-parallel guideline).

## Epistemic state

- 2/62 done (both pre-measured reuse, LOSS(2)). 11x11 empty board
  **UNKNOWN** (unchanged); verdicts NOT consumed; all rows
  adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key 5-file
  immediate publication ("n11-14791 battery (0300z) ckN: keys M/62
  complete raws - +KID ..."), pre-push tip re-fetch, first-claim
  precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) -> closure
  docs.
- Env reset: rebuild kit from main (this stake + evidence +
  published per-key raws), k18cal START, fixed audit, runner resume.
