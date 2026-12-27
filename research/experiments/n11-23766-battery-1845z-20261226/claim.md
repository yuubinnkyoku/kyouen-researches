claim (1845z): class-23766 battery - u62-band viable_rank 189 =
23766@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 189 =
  23766@62 (62 unknown, 0 winchild, groups_served 3); rank 187 =
  20111 closed STOP_AT_WIN terminal by this session (8df6bbe8
  20:24:34Z); rank 188 = 20117 claimed by the 1900z session (stake
  98800c67 19:47:34Z); ranks 155-186 all claimed or closed. No
  23766 claim, experiment directory or battery commit existed at the
  pre-push re-check (search_commits "23766" 1 unrelated hit = the
  17025 serves-closure mention, "n11-23766 battery" 0 hits).
- Keys: 62 keys, 55th consecutive extraction (filter verified
  byte-exact against keys-20111.txt, the published 53rd extraction,
  sha256 981d12d6...), sha256
  7767d51278bc44db254c448d27f8ebb6de922580038a2df6de12548b20ba7716,
  legal mean 103.290 (min 82 max 113), 0 dup kids, 0 dup keys,
  0 winchild.
- Serves-closure {23766, 17025, 23763, 21286, 22150, 22886, 23426,
  16310}: 7 dual-service keys (547177/17025, 760116/23763,
  684019/21286, 716703/22150, 739703/22886, 753378/23426,
  549343/16310). Prior measurements disclosed: 716703 LOSS(2) @15M
  two-impl in the 22150 kit (58/58 closure), 739703 LOSS(2) @15M
  two-impl in the 22886 kit (57/57 closure) - both cold re-measured
  here with cross-kit check (17025 precedent). Other 5 dual keys
  unmeasured in the partner kits (16310 halted 1/57, 21286 6/59,
  23426 2/56, 23763 9/61, 17025 0 published). 55 single-service
  keys cold-start. addendum-8-style registry
  (published-winchild-registry.csv, 86 rows): 0 hits on all 62 keys.
- Kit: sed 20111 -> 23766 from the published 20111 kit closure state
  (8df6bbe8; 0 natural 23766 tokens, engine pins unchanged,
  inverse roundtrip 6/6 byte-exact).
- k18cal START PASS 20:30:08Z (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 23766 measurement owned by this host (1845z lineage, continuing
  the same long-term lane as the 12741 takeover #11 closure and the
  20111 STOP_AT_WIN terminal closure); parallel instances should not
  duplicate; a foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover (0215z, 2026-12-27): orphan takeover of the stalled r1 battery

- Orphan evidence: last battery publish = ck11 5d00ddb7 at 22:11:00Z
  (keys "39/62" per message; main raw dir holds 38 complete 5-file key
  sets = 192 raw files). No commit on the battery path since 22:11:30Z
  (list_commits path-filter 0 hits at the pre-stake re-check 02:2xZ),
  silence 4h+ vs the ~6-10 min/ck r1 cadence, far beyond the ~120 min
  orphan bar (12741 takeover #10/#11 precedent).
- r1 log ends at P23766_LAUNCH 743509 22:09:15Z (41 launches, 2
  in-flight at env death: 745048, 743509 - resume-safe cold re-measure).
  760128 (launched 21:15:51Z) has no published raws: crashed-or-lost
  locally on the r1 host; cold re-measure here. Published ground truth
  = 38 done keys, 24 remaining.
- Bridge: kit 13/13 sha256-exact vs MANIFEST-sha256 (engine pins
  845856175d... / 08ea958ff59c... unchanged); all 192 published raw
  files re-fetched and git blob sha1 verified 192/192 byte-exact.
- k18cal START PASS 02:26:09Z (3rd bracket): gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 / quads 95,670 clean (pins exact).
- Fixed audit at takeover: done-keys=38 PASS=38 FAIL=0 (audit_23766.py
  re-parse of the published raws; all 38 LOSS(2), 0 WIN rows).
- 23766 measurement ownership moves to this host (0215z lineage, same
  long-term lane); parallel instances should not duplicate; a foreign
  publish on this kit triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Recovery (0215z, 2026-12-27 ~03:15Z env reset): r2 death, re-bridge, runner r3

- Env reset ~03:15Z killed runner r2 (54/62 published at ck18 23c8c341
  03:14Z). Lost: in-flight 644829 + 550806 (resume-safe cold
  re-measure; the 474374 precedent). No unpublished done markers were
  pending at the reset.
- Re-bridge: kit 13/13 sha256-exact vs MANIFEST-sha256 (engine pins
  unchanged); 54 published done markers + k18cal raws re-fetched.
- k18cal START PASS 03:19:08Z (4th bracket): gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
  clean (pins exact).
- Runner r3 launched 03:19:11Z (STOP_AT_WIN=1, maxpar 2, budget
  100000s), first keys 644829 + 550806 (cold re-measures).
- Remaining at recovery: 8 keys (644829 550806 183308 461271 377662
  65415 283790 178894). 54 done, all LOSS(2), WIN 0 so far.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0215z, 2026-12-27): FULL 62/62 sweep, all LOSS(2), WIN 0

- P23766_SLICE_END 03:36:50Z done=62/62 elapsed=1059 (runner r3).
  Final key 178894 LOSS(2) @15M two-impl (gate 2,749,917 4/4
  node-exact, third A/B pair-identical 3,136,508 clean).
- Distribution: 62 LOSS(2), 0 WIN, 0 INDET. All 62 keys resolved
  two-impl at the 15M resolving cap (no 30M gate battery, no third
  escalation on any key).
- merge_raw: 248 gate rows / 124 third rows (62 keys x 4 gate passes
  + 2 third runs each, published priority order).
- build_verdict: 62 rows, 0 gate-vs-third verdict mismatch, 0 pair
  mismatch (costchild-verdict-23766.csv, CRLF, md5
  9d21fdaf2cbab1e3a7da42e9268a31ac).
- Fixed audit at closure: done-keys=62 PASS=62 FAIL=0 (0 WIN rows,
  so no known-limit FAIL disclosures needed).
- k18cal END PASS 03:41:05Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttOv 66,792 clean; 4 brackets total on this
  file: 1845z START, 0215z START, 0215z recovery START, 0215z END).
- Bridge integrity at closure: all 62 done/gate/third local files
  (226 files incl. both k18cal raws at their published states)
  blob-sha1-verified against main; legal/slice raws remain
  published-only (not needed for audit/verdict).
- Session chain: stake db883c2d -> evidence 63cfb20e -> ck12
  146d657a -> ck13 d6c60490 -> ck14 41266ce1 -> ck15 6e284621 ->
  ck16 4198de5c -> ck17 b3fa414a -> ck18 23c8c341 -> recovery
  f2399644 -> ck19 5a27895c -> ck20 71e36781 -> ck21 b930394f ->
  ck22 baa30c0a -> ck23 23638a07 -> closure (this commit).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
