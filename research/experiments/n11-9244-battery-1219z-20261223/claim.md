# claim (1219z): class-9244 battery from-scratch stake (u62 band rank 151, the eleventh u62-band queue item) — CLOSED (STOP_AT_WIN terminal 2/62, WIN child 321506 dual-service 9244+13811, first WIN witness for 9244, second cross-battery WIN witness row for 13811)

- Session context: 1219z long-lane instance. Self-label 1219z. This
  session first staked and closed the class-8910 battery (rank 150,
  STOP_AT_WIN terminal 2/62, WIN child 198915 dual-service 5947+8910,
  first WIN witness for both classes; stake 5e3bc645d6, closure raws
  9dae3cf25d, closure docs b9cf192032) and did not touch any other
  in-flight battery (4508/4933/6126/6536/6538/7626/7710/7869/7118 all
  owned by other hosts). This 9244 stake is the next unclaimed
  u62-band queue item.
- Pre-push re-checks (12:40-12:4xZ): claims listing has no 9244
  entry; search_code 0 matches for 9244-battery and n11-9244
  anywhere; the experiment directory n11-9244-battery-1219z-20261223
  did not exist. Ranks 139-150 are all claimed/closed (3984 closed;
  4508 2115z lineage/1131z takeover; 4933 parallel host; 6126 0907z;
  6536 0100z; 6538 1045z; 6653 CLOSED; 7118 1050z lineage; 7626
  0510z; 7710 1041z; 7869 1117z; 8910 CLOSED this session). Rank 151
  = 9244@62 (groups_served 3) is the next unclaimed item.
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce...; fetched full, 663,972 B / 12,083 data lines).
  The extraction filter (rows whose serves_classes contains the
  class, in published priority order, output "s5_index key legal")
  re-reproduces keys-7869 (4ea2e2bd304a...) and keys-8910
  (fee37f1c5144...) byte-exact against the same CSV on this host ->
  **keys-9244.txt is the 25th consecutive extraction**: 62 keys,
  legal mean 104.129 (min 86, max 113), 0 dup kid, 0 dup key,
  0 winchild, sha256 37ab0817090c5673b32cfdec8195371e29f75dd41cd954
  25e2ed0beb5934efd6 (pinned in MANIFEST-sha256).
- Serves-classes closure: **{9244, 14568, 13811, 11172, 1924, 8316,
  5231, 6271}**; 7 dual-service keys, one per partner class: 252057
  (14568), 321506 (13811), 321521 (11172), 83421 (1924), 299497
  (8316), 195970 (5231), 199257 (6271).
- Registry cross-check: addendum-8 post-state rebuilt on this host
  from the published 11 chain files (published-verdict-rows.csv +
  addendum new-verdict-rows 1450z/1500z/1650z/1720z/1750z-b/1720z-
  add5/2020z-add6/addendum7 + costchild-verdict-16246.csv +
  costchild-verdict-6653.csv) = **2,244 pair-unique rows / 2,194
  unique kids / 101 WIN rows / 111 kits, 0 verdict conflicts — all
  matching the published addendum-8 post-state pins**, plus the
  published 8910 closure delta (costchild-verdict-8910.csv, 2 rows:
  198915 WIN(1) dual 5947+8910, 273954 LOSS(2)). Intersection with
  the 62 keys: **0 registry pre-measured keys, 0 WIN rows among the
  62 -> 9244 is not citation-closable**; a from-scratch battery is
  required.
- In-flight raws-derived pre-measured keys (serves-driven sweep over
  the partner batteries: 14568 battery 1550z 2 done / 13811 battery
  2250z 5 done / 11172 battery 0550z 6 done / 8316 battery 0600z 3
  done / 5231 battery 1000z 22 done / 6271 battery 0600z 2 done —
  none contains its dual-service key; no battery exists for 1924):
  **0 additional pre-measured keys. Total pre-measured = 0 -> 62
  first cold-starts.**
- Dual-closure note: all 7 dual-service keys are first cold-starts;
  **a WIN on any of them would close a second class** (dual-closure
  WIN pattern; partners 14568/13811/11172 closed batteries,
  8316/5231/6271 in-flight, 1924 no battery).
- Kit staging (disclosed sed lineage): 8 scripts staged from the
  published 8910 kit (1219z) by machine sed (8910 -> 9244) with
  inverse roundtrip byte-exact **8/8** and 0 natural 9244 tokens in
  the source scripts (the done counter already reads /62).
  **audit_9244.py carries the fixed-audit lineage** (fixed
  audit_6126.py -> audit_6538.py -> audit_7710.py -> audit_7869.py ->
  audit_8910.py -> audit_9244.py by sed; inverse roundtrip
  byte-exact) — sixth u62-band stake with the fixed audit from stake
  time; the latent ROOT path bug is inherited unchanged (local
  symlink workaround at audit time only). Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold
  @15M, 4/4 INDET -> 30M battery, third A/B at the resolving cap,
  A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS **12:43:03Z** (local, fail-closed engine
  sha pins): gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199
  ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
  memoPower=22. Seventh independent host reproduction of the bracket.
- Fixed audit at stake time: 0 pre-measured done keys (trivially the
  empty done set); audit_9244.py audits every done key from ck1
  onward.
- Runner: parallel_slice_9244.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, no done-marker skips (all 62 first cold-starts).
  Per-key raws publish as keys complete; pre-push per-key
  done-marker re-fetch before every publish. Host cap disclosure:
  this host's bash calls cap at 300 s and gate passes on battery
  keys run ~57-78 s, so the runner is driven in resume-safe slices
  (measure_one_9244.sh skip-grep; per-key files verified
  complete-line between slices).
- Epistemic state: **11x11 empty board UNKNOWN** (unchanged).
  **Verdicts are NOT consumed.** All rows are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN
  child found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Closure addendum (1219z, 13:01:51Z) — CLOSED

- **STOP_AT_WIN terminal 2/62: WIN child 321506** (dual-service
  9244 + 13811, priority 2, measured 2nd in published priority
  order): gate 4/4 fresh-cold WIN node-exact 13,556,779 @15M; third
  A/B pair-identical INDET runlimit:cap @15M (15,000,001)
  escalated A30/B30 @30M pair-identical WIN 16,032,224 (ttHits
  8,608,611, ttOverwrites 11,837,920, clean, memoPower=22) — the
  third-escalation WIN type per the 2200z ck2 escalation check;
  legal 90 == 90; verdict CSV row
  321506,...,1,13556779,1,16032224,30000000,identical.
- 252057 (priority 1, measured first) complete LOSS(2) @15M:
  gate 4/4 node-exact 8,902,390; third A/B pair-identical
  10,368,686 (ttHits 5,462,051, ttOverwrites 6,174,483); legal
  100 == 100.
- k18cal END bracket PASS 13:03:35Z (manual; STOP_AT_WIN bypasses
  the launch loop's END block): gate pp1/pp2 node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third 3,206,199
  ttOverwrites=66,792. START and END both match every pin.
- Fixed audit at closure: 252057 PASS; 321506 flags
  WIN-gate-row/WIN-third-row only (the fixed-audit "0 WIN rows"
  invariant predates STOP_AT_WIN WIN closures; closure audit = the
  raw-side checks + build_verdict 2 rows 0 mismatches + k18cal
  brackets, per the 29828/3984 convention). audit_9244.py latent
  path bug inherited unchanged; local symlink workaround only.
- Slice-cap resume between stages disclosed in the kit README
  closure section (per-key files single-append, no partial rows,
  no double appends).
- **60 keys unmeasured; completeness not claimed.**
- Dual-closure effect (adoption-pending projection): the registry
  (addendum-8 post-state) holds 5 rows for kit_class 13811
  (29727(2), 144007(2), 221274(1), 251002(2), 474845(2); 221274
  was the first WIN witness, 2250z battery) and 0 rows for
  kit_class 9244, so 321506 is the **first WIN witness for 9244
  AND the second cross-battery WIN witness row for 13811** — under
  adoption (ifadopted_r6) it closes 9244 and independently
  re-witnesses 13811. Chain owner's adjudication pending;
  verdicts NOT consumed.
- Cross-host xcheck of the terminal key: pending per the 1500z
  closure convention.
- 11x11 empty board UNKNOWN (unchanged).
