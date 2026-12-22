# n11-12213 battery (0630z, 2026-12-21) — class 12213@59 cost-child battery

Class 12213 (viable_rank 79 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `79,12213,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0630z-12213-battery-claim.md, stake daad7d27).

## Keys

- input/keys-12213.txt: the 59 class-12213-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 66..5284),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  103.254 (min 86, max 110).
- Dual-service keys (3, all disclosed): 265118 (7397+12213; the 7397 u57-band
  battery staged only serves_count-1 keys, so this key is not in that kit -
  measuring it here serves both classes' unknown counts), 158684 (4270+12213;
  partner 4270 IN FLIGHT at staging - independent re-measurement, cross-kit
  verification opportunity if the 4270 battery also measures it), 168519
  (6490+12213; partner 6490 COMPLETE 2/59 STOP_AT_WIN WIN-excluded and this
  key was not among the 2 measured keys - first measurement here). No key
  serves the in-flight 9906/10738 batteries (machine-checked from the CSV).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (inline in
  scripts/measure_12213.sh, resume-safe via k18cal-start.done /
  k18cal-end.done). Pins: gate `88,0,15000000,2,2794769` (2 passes
  node-exact), third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792.
- Per key: legal probe (third cap=1, fail-closed against the keys-file
  expected legal), gate 4 fresh-cold passes @15M (node-exact on replay
  fields), 4/4 INDET -> 30M battery (b1..b4), third A/B pair at the
  resolving cap, third INDET at cap -> A30/B30 escalation @30M,
  STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Resume-safe per-key raw + done markers; driver invoked in detached
  slices (setsid nohup) with a wall budget and polled.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a5
  3e8f34ed375e51febc3df) and third_impl.js (sha256 08ea958ff59c3234ec5ac55
  c5c40689bd0999a34e101a88ea0546800cc4a1998), staged byte-exact from the
  published 10738 kit (0615z staging 6705a6c1, same closed lineage;
  sha-verified at staging and fail-closed in the driver).
- Publication policy (env-reset lesson): publish per-key raws at every key
  completion / small batch, not only at closure.
- Env events (disclosed): (a) dual-driver incident at slice relaunch
  ~06:37Z (see ck1 note; resolved, raws deduped byte-identical, evidence
  raw-gate-passes.txt.bak + slice1-console.txt). (b) ~07:31-07:44Z the
  detached driver and its node child died silently (Koyeb remote-command
  infra error at ~07:36Z; 17 done keys and all raws intact, in-flight
  412825 lost only its legal probe). Driver relaunched 07:44:34Z, 412825
  re-measured clean LOSS(2) (resume-safe done markers + append-only raws
  worked as designed). (c) ~08:26Z staging copies of ck1/ck2 outside the
  kit dir were wiped by a second env event; the kit dir itself was intact
  and ck3 was restaged from it (no measurement data affected).

## Status

- **COMPLETE (1450z closure, 2026-12-22): STOP_AT_WIN terminal 57/59,
  WIN child 45072; see the Closure section and
  research/claims/2026-12-22-1450z-12213-closure.md.** (Earlier state:
  IN PROGRESS 33/59 published at ck3, 0 WIN.)
- k18cal START PASS at staging (both pins node-exact on this host:
  gate 2,794,769 x2 passes, third 3,206,199/1,825,665 ttOverwrites=66792).
- Keys 265118/158684/168519/350122/414203/413860/412438/409651/404952/403653/396069/385386/371516/353709/328506/414223/414014/412825/410314/406061/387272/397820/387733/374608/357500/333571/414135/413145/410942/407083/76454/399329/390027 (33): all LOSS(2) two-impl (gate 4/4
  fresh-cold node-exact; third A/B pair-identical; legal probes all match
  expected). 158684 third-INDET-at-15M escalated A30/B30 @30M (both LOSS(2)
  clean, 16,189,049 nodes node-identical).
- Dual-driver incident (0630z, self-inflicted, disclosed, resolved): slice
  relaunch at 06:37Z started a second driver while the first was mid-key
  (budget check is between keys only) -> both measured 158684 concurrently;
  duplicate pp2 blocks appended byte-identical (13,535,354 nodes both), two
  partial pp3 header blocks from killed children. Both drivers + node
  children killed (zombie-verified), raw-gate-passes.txt deduped to the
  first complete block per (key,cap,tag) (evidence: raw-gate-passes.txt.bak,
  slice1-console.txt), pp3/pp4/third re-measured clean by the restarted
  single driver - pp3 re-measurement node-identical to the killed runs
  (13,535,354). Lesson: verify the previous driver exited (SLICE_END line
  or /proc scan) before relaunching a slice.
- Dual-service cross-kit verification pending: 158684 (4270 in flight),
  168519 (6490 COMPLETE 2/59 STOP_AT_WIN, no prior row), 265118 (7397
  u57-band kit has no serves_count-2 keys).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).

## Closure (1450z, 2026-12-22)

- **STOP_AT_WIN terminal 57/59: WIN child 45072** (key
  1297036709862572032:16385, legal 92, single-service, 57th of 59 in
  priority order) = WIN(1) two-impl @15M: gate 4/4 fresh-cold node-exact
  WIN(1) 6,085,603, third A/B pair-identical WIN(1) 7,042,124/3,900,816
  @15M clean. STOP_FIRST_WIN 14:14:10Z 2026-12-21. 56 LOSS(2) two-impl
  children (55 @15M gate + 380211 @30M battery after 4/4 INDET @15M;
  third-side A30/B30 escalations: 158684 16,189,049, 402353 17,036,629).
  REMAINING 2 keys (274269, 54839) unmeasured (STOP_AT_WIN terminal; no
  completeness claim).
- 1450z closure takeover after ~36h post-stop silence (verdict CSV
  unpublished). Raw-side gaps found and repaired (all disclosed, fresh-cold
  re-measured on this host, same engines/pins/invocation; comment lines
  mark the repairs in raw-gate-passes.txt):
  - 343083 / 414246 / 414237: ALL 4 gate rows were missing from the
    published raw-gate-passes.txt (done markers 12:59:54Z / 13:03:42Z /
    13:05:41Z 2026-12-21; third rows were published). Repaired 4/4
    node-exact LOSS(2): 9,315,232 / 7,861,249 / 4,378,911
    (scripts/repair_gate_1450z.sh).
  - 364744: its pp4 block was truncated to the first comment line by the
    ~13:2xZ 2026-12-21 env reset (pp1..pp3 complete node-exact 2,075,473;
    slice4 console shows pp4 done 12:55:14Z pre-reset). Repaired pp4
    node-exact 2,075,473 (scripts/repair_364744_pp4_1450z.sh). The
    truncated comment line is left in place as reset evidence.
- Closure pipeline: build_verdict 57 rows, 0 mismatch, deterministic (md5
  477557117ebb130ff18328896ea8db3c stable across 2 runs); audit
  (scripts/audit_12213_closure.py) 56 PASS + 1 expected terminal
  signature (45072), 0 FAIL; k18cal END bracket PASS 15:21:15Z (end1/end2
  gate 2,794,769 node-exact, thirdEND 3,206,199/1,825,665
  ttOverwrites=66792; the whole published k18cal chain START/rr/rc/rc2
  is pin-consistent).
- The 1450z published-winchild registry addendum (f19e1edc05) already
  carries 45072 as a raws-derived WIN row; this closure publishes the
  verdict CSV (output/costchild-verdict-12213.csv) and the repaired gate
  raws that the registry row rests on.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
