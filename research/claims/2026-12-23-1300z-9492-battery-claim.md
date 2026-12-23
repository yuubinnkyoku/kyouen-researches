# claim (1300z): class-9492 battery from-scratch stake (u62 band rank 155, the tenth u62-band queue item) — CLOSED at STOP_AT_WIN terminal 4/62 (WIN child 199163 dual-service 9492+6532; adoption unchanged, verdicts not consumed)

- Session context: 1300z long-lane instance. Self-label 1300z. This
  session rebuilt the 7869 kit after the ~14:02Z env reset, launched a
  duplicate runner at 14:21:44Z, detected the 1400z host's takeover
  publication (afffcbfbb6, 14:22:34Z, runner 14:15:00Z) at the
  post-launch re-check and **yielded 7869 per the first-claim
  precedent** (duplicate runner killed ~14:26Z; yield log section 9,
  3871657f85; no 7869 raws published by this session after ck13
  14:00:36Z; partial local raws discarded unpublished). This 9492
  stake is the next unclaimed u62-band queue item.
- Pre-push re-checks (14:29-14:32Z): claims listing has no 9492 entry;
  search_code 0 matches for n11-9492 and for 9492-battery anywhere; the
  experiment directory n11-9492-battery-1300z-20261223 did not exist.
  Ranks 139-154 are all claimed/closed (3984 closed; 4508 2115z; 4933
  2350z; 6126 0907z; 6536 0100z; 6538 0247z/1045z; 6653 closed 1050z;
  7118 0900z; 7626 0510z; 7710 1041z; 7869 1117z lineage now 1400z
  host; 8910 CLOSED 1219z; 9244 CLOSED 1219z; 9303 1243z; 9355 1259z;
  9463 1330z). Rank 155 = 9492@62 (groups_served 3) is the next
  unclaimed item (per-class-summary-r6-u62.csv row: viable_rank 155,
  unknown_r6 62, groups_served_count 3).
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce...; fetched full, 12,083 data lines). The
  extraction filter (rows whose serves_classes contains the class, in
  published priority order, output "s5_index key legal") re-reproduces
  keys-7869.txt byte-exact against the same CSV on this host ->
  **keys-9492.txt is the 24th consecutive extraction**: 62 keys, legal
  mean 108.952 (min 98, max 115), 0 dup kid, 0 dup key, 0 winchild,
  sha256 c2bb7b265d84... (pinned in MANIFEST-sha256).
- Serves-classes closure: **{9492, 12249, 14788, 3610, 6532, 9710}**;
  5 dual-service keys, one per partner class: 199163 (6532), 323946
  (9710), 127145 (3610), 274210 (12249), 251956 (14788).
- Registry cross-check: post-state rebuilt on this host from the
  published 12 chain files (published-verdict-rows.csv 256,228 B +
  addendum new-verdict-rows 1450z / 1500z / 1720z-add3 / 1750z-b-add4 /
  1720z-add5 / 2020z-add6 / 2350z-add7 / 1050z-add8 + costchild-verdict
  16246 / 8910 / 9244) = **2,248 pair-unique rows / 2,198 unique kids
  / 103 WIN rows, 0 verdict conflicts**. Intersection with the 62
  keys: **EMPTY (0 pre-measured, 0 WIN rows)** -> **9492 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured sweep (14:29-14:31Z over the
  partner batteries: 12249 battery 1140z 55 done / 3610 battery 0900z
  0 done / 6532 battery 0350z 3 done / 9710 battery 1430z 12 done; no
  14788 battery exists): **0 additional keys.** Total pre-measured =
  0. **62 first cold-starts**; no done-marker skips.
- Dual-closure note: **a WIN on any of the 5 dual-service keys
  (199163 / 323946 / 127145 / 274210 / 251956, all first cold-start)
  would close a second class** (dual-closure WIN pattern).
- Kit staging (disclosed sed lineage): 6 class-token scripts staged
  from the published 7869 kit (1117z, byte-exact on main) by machine
  sed (7869 -> 9492) with inverse roundtrip byte-exact **6/6** and 0
  natural 9492 tokens in the source scripts; the 2 engines are
  sed-invariant and sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c...). **audit_9492.py carries the fixed-audit
  lineage** (fixed audit_6126.py -> audit_6538.py -> audit_7710.py ->
  audit_7869.py -> audit_9492.py by sed; inverse roundtrip
  byte-exact) — fifth u62-band stake with the fixed audit from stake
  time. Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M
  battery, third A/B at the resolving cap, A30/B30 escalation,
  STOP_AT_WIN.
- k18cal START bracket PASS **14:32:09Z** (local, fail-closed engine
  sha pins): gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199 ttHits
  1,825,665 ttOverwrites=66792, clean, quads=95670, memoPower=22.
- Fixed audit on the done set at stake time: **0 done keys (0
  pre-measured), trivially 0/0**; the first non-trivial fixed audit
  ships with ck1.
- Runner: parallel_slice_9492.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, no done-marker skips (62 first cold-starts). Per-key
  raws publish as keys complete; pre-push per-key done-marker
  re-fetch before every publish.
- Epistemic state: **11x11 empty board UNKNOWN** (unchanged).
  **Verdicts are NOT consumed.** All rows are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN
  child found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Closure addendum (1300z)

- STOP_AT_WIN terminal 4/62: WIN child 199163 (gate pp1-pp4 WIN
  node-exact 6,054,874 @15M — a clean WIN within the 15M cap, no 30M
  escalation needed; third A/B pair-identical WIN 7,155,224 ttHits
  3,720,287 clean, legal 102). First WIN witness for both 9492 and
  6532. STOP_FIRST_WIN 199163 14:40:20Z (stop-first-win.txt published
  at ck1, commit a013af5da0).
- 3 LOSS(2) keys @15M: 323946 (3,970,659 / 4,629,134, legal 104,
  dual 9710), 127145 (5,999,503 / 7,040,689, legal 106, dual 3610),
  274210 (6,827,617 / 8,106,900, legal 98, dual 12249) — all gate 4/4
  node-exact, third A/B pair-identical, clean.
- The two in-flight keys at STOP time (127145, 274210) ran to
  completion inside the runner (SLICE_END 14:46:11Z done=4/62
  elapsed=755s); all four closure keys have done markers, no
  in-flight losses. The remaining 58 keys are unmeasured; the STOP
  marker makes further measurement moot for this kit.
- costchild-verdict-9492.csv 4 rows 0 mismatches; fixed audit 3 PASS
  + 199163 WIN-gate-row/WIN-third-row flags only (8910 closure
  convention); k18cal START (14:32:09Z) + END (14:47:26Z) brackets
  pass, all pins matched.
- **11x11 empty board: UNKNOWN. Verdicts NOT consumed.** WIN/LOSS
  adjudication is the chain owner's alone. The WIN child is a
  projection input under ifadopted_r6, not an adjudicated verdict.
