# claim (1219z): class-8910 battery from-scratch stake (u62 band rank 150, the tenth u62-band queue item) — CLOSED (STOP_AT_WIN terminal 2/62, WIN child 198915 dual-service 5947+8910, first WIN witness for both classes)

- Session context: 1219z long-lane instance. Self-label 1219z. This
  session confirmed at the 12:19Z tip check that 7118 is actively owned
  by the 1050z lineage (ck20 published 12:13:39Z, 21/62, six minutes
  earlier) and did not touch it or any other in-flight battery
  (4508/4933/6126/6536/6538/7626/7710/7869 all owned by other hosts).
  This 8910 stake is the next unclaimed u62-band queue item.
- Pre-push re-checks (12:19-12:2xZ): claims listing has no 8910 entry;
  search_code 0 matches for 8910-battery and n11-8910 anywhere; the
  experiment directory n11-8910-battery-1219z-20261223 did not exist.
  Ranks 139-149 are all claimed/closed (3984 closed; 4508 2115z
  lineage/1131z takeover; 4933 parallel host; 6126 0907z; 6536 0100z;
  6538 1045z; 6653 CLOSED 62/62; 7118 1050z lineage; 7626 0510z; 7710
  1041z; 7869 1117z). Rank 150 = 8910@62 (groups_served 3) is the next
  unclaimed item.
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce...; fetched full, 663,972 B / 12,083 data lines).
  The extraction filter (rows whose serves_classes contains the
  class, in published priority order, output "s5_index key legal")
  re-reproduces keys-7869 (4ea2e2bd304a...) byte-exact against the
  same CSV on this host -> **keys-8910.txt is the 24th consecutive
  extraction**: 62 keys, legal mean 104.371 (min 78, max 113), 0 dup
  kid, 0 dup key, 0 winchild, sha256 fee37f1c5144eb223e08ebdbb972b484
  c03d2f48b7c9f9d824629736bdd96d54 (pinned in MANIFEST-sha256).
- Serves-classes closure: **{8910, 11689, 5947, 11309}**; 3
  dual-service keys, one per partner class: 273954 (11689), 198915
  (5947), 315512 (11309).
- Registry cross-check: addendum-8 post-state rebuilt on this host
  from the published 11 chain files (published-verdict-rows.csv +
  addendum new-verdict-rows 1450z/1500z/1650z/1720z/1750z-b/1720z-
  add5/2020z-add6/addendum7 + costchild-verdict-16246.csv +
  costchild-verdict-6653.csv) = **2,244 pair-unique rows / 2,194
  unique kids / 101 WIN rows / 111 kits, 0 verdict conflicts — all
  matching the published addendum-8 post-state pins**. Intersection
  with the 62 keys: **0 registry pre-measured keys, 0 WIN rows among
  the 62 -> 8910 is not citation-closable**; a from-scratch battery
  is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep over
  the partner batteries: 5947 battery 2325z 1 done / 5947 battery
  2345z 9 done — neither contains any of the 3 dual-service keys; no
  batteries exist for 11689 or 11309): **0 additional pre-measured
  keys. Total pre-measured = 0 -> 62 first cold-starts.**
- Dual-closure note: all 3 dual-service keys (273954/198915/315512)
  are first cold-starts; **a WIN on any of them would close a second
  class** (dual-closure WIN pattern, partners 11689/5947/11309).
- Kit staging (disclosed sed lineage): 8 scripts staged from the
  published 7869 kit (1117z) by machine sed (7869 -> 8910) with
  inverse roundtrip byte-exact **8/8** and 0 natural 8910 tokens in
  the source scripts (the done counter already reads /62).
  **audit_8910.py carries the fixed-audit lineage** (fixed
  audit_6126.py -> audit_6538.py -> audit_7710.py -> audit_7869.py ->
  audit_8910.py by sed; inverse roundtrip byte-exact) — fifth
  u62-band stake with the fixed audit from stake time. Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged:
  gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at the
  resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS **12:25:56Z** (local, fail-closed engine
  sha pins): gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199
  ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
  memoPower=22. Sixth independent host reproduction of the bracket.
- Fixed audit at stake time: 0 pre-measured done keys (trivially the
  empty done set); audit_8910.py audits every done key from ck1
  onward.
- Runner: parallel_slice_8910.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, no done-marker skips (all 62 first cold-starts).
  Per-key raws publish as keys complete; pre-push per-key
  done-marker re-fetch before every publish.
- Epistemic state: **11x11 empty board UNKNOWN** (unchanged).
  **Verdicts are NOT consumed.** All rows are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN
  child found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Closure addendum (1219z, 12:35:23Z) — CLOSED

- **STOP_AT_WIN terminal 2/62: WIN child 198915** (dual-service
  5947 + 8910, priority 275, measured 2nd in published priority
  order): gate 4/4 fresh-cold WIN node-exact 6,498,284 @15M; third
  A/B pair-identical WIN 7,590,846 (ttHits 4,010,319,
  ttOverwrites 3,397,058, clean, memoPower=22); legal 98 == 98;
  verdict CSV row 198915,...,1,6498284,1,7590846,15000000,identical.
- 273954 (priority 129, measured first) complete LOSS(2) @15M:
  gate 4/4 node-exact 4,858,079; third A/B pair-identical 5,698,531
  (ttHits 3,019,525, ttOverwrites 1,543,451); legal 104 == 104.
- k18cal END bracket PASS 12:38:22Z (manual; STOP_AT_WIN bypasses
  the launch loop's END block): gate pp1/pp2 node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third 3,206,199
  ttOverwrites=66,792. START and END both match every pin.
- Fixed audit at closure: 273954 PASS; 198915 flags
  WIN-gate-row/WIN-third-row only (the fixed-audit "0 WIN rows"
  invariant predates STOP_AT_WIN WIN closures; closure audit = the
  raw-side checks + build_verdict 2 rows 0 mismatches + k18cal
  brackets, per the 29828/3984 convention). audit_8910.py latent
  path bug inherited unchanged; local symlink workaround only.
- Killed-slice resume + done-marker double-append dedup disclosed
  in the kit README closure section (slice-198915.log retains the
  raw double-run record).
- **60 keys unmeasured; completeness not claimed.**
- Dual-closure effect (adoption-pending projection): 5947's
  in-flight batteries hold 10 done keys all LOSS(2) and no registry
  row exists for kit_class 5947, so 198915 is the **first WIN
  witness for 5947 AND for 8910** — under adoption (ifadopted_r6)
  the dual-closure WIN pattern closes both classes. Chain owner's
  adjudication pending; verdicts NOT consumed.
- Cross-host xcheck of the terminal key: pending per the 1500z
  closure convention.
- 11x11 empty board UNKNOWN (unchanged).
