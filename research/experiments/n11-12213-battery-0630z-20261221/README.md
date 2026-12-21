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

## Status

- **IN PROGRESS (16/59 published at ck2, 0 WIN).**
- k18cal START PASS at staging (both pins node-exact on this host:
  gate 2,794,769 x2 passes, third 3,206,199/1,825,665 ttOverwrites=66792).
- Keys 265118/158684/168519/350122/414203/413860/412438/409651/404952/403653/396069/385386/371516/353709/328506/414223 (16): all LOSS(2) two-impl (gate 4/4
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
- Dual-service cross-kit verification: **158684 PASS node-exact against the
  published 4270-kit rows (0045z session, published 02:45:26Z - measured
  there BEFORE this battery's claim)**: gate 13,535,354 x4 passes, third
  15M INDET 7,677,307 ttOverwrites=10,805,687, A30/B30 16,189,049 /
  8,296,590 ttOverwrites=11,994,745 - every pinned field identical across
  kits/sessions/hosts. 168519 confirmed first measurement (the 6490 kit
  raw listing has no 168519 rows; only 158676/221610 were measured there).
  265118: the 7397 u57-band kit staged only serves_count-1 keys, so no
  prior row exists (its README states all serves_count 1); first
  measurement here.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
