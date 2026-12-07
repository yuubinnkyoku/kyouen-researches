# n11 class-12857 segment battery (rows 1234-1287, 54 rows) — 193rd host (nominal at build time)

Lane battery for probe worklist rows 1234..1287, all serving_class 12857
(54 rows, the complete class in one battery). Same protocol as the
preceding segment batteries (34263, 34948): per row, 4 fresh-cold gate
passes at 15M node budget (node-exact on replay fields 4-8), 4/4 INDET
escalation to 30M, then a third-impl A/B pair at the resolving cap
(node-identical on fields 1-8,10-); k18 calibration row before and
after. Engine pins: bin/host_bin sha256
`36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
third/third_impl.js sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
(same as all prior lanes).

## Results (assembler BAD=0, 54/54 measured)

- Verdicts at the lane's caps: result=1 on 5 rows (1234, 1272, 1275,
  1278, 1282), result=2 on 48 rows, INDET on 1 row (r1254, 4/4 INDET at
  15M and 30M, third INDET at 30M cap).
- Caps: 52 rows resolved at 15M, 2 rows escalated to 30M (r1234
  resolved, r1254 INDET).
- Two-impl agreement: 53/53 measured rows A/B node-identical (r1254
  has no resolving third pair at the lane caps).
- Duplicate keys (string-compared): intra-segment 0; cross vs rows
  1..1233 = 2, both re-measured fresh and node-exact against their
  published pins:
  - r1264 = r560 (key 1188950370345291808:0, legal 84): third line
    nodes 2,611,493, expansions 1,564,870, ttOverwrites 12270 — exact
    match with the 96th/127th host published values on every non-wallS
    field.
  - r1271 = r613 (key 1189231776602525728:0, legal 86): third line
    nodes 2,052,695, expansions 1,176,321, ttOverwrites 1302 — exact
    match with the 128th/129th host published values on every non-wallS
    field.
- r1254 (key 1188950301626863648:0, legal 95) is the segment's only
  fully-INDET row at the lane caps. A separate 100M indef battery was
  staged for it (`_n11-188th-r1254-indef100m-battery`, ordinal
  re-checked at its own publish time); at the time of this kit's
  publication its gate stage (4/4 node-exact at 100M) had resolved
  result=1 nodes=40,839,599 on the parallel host, third pair pending.
  This kit records only the lane-level measurements; the 100M battery
  publishes separately.

## Lane driver history (honest record, in output/lane12857.log)

Four LANE12857_START banners (10:54:42Z, 11:25:26Z, 12:03:59Z,
13:26:05Z): the driver died three times mid-segment (environment
resets, including the 13:0xZ reset that killed it after r1282
third.A at 13:01:07Z); every restart was resume-safe (per-pass
.done guards, 70 SKIP lines total) and the queue completed at
13:41:50Z (LANE12857_DONE). No row was measured twice; the SKIP
guards verified 54/54 .done markers at completion.

## Kit layout

- `input/`: k18.input.csv, r1234..r1287.input.csv (54 per-row inputs),
  rows1234-1287-facts.txt (facts-vs-input cross-check 54/54 exact at
  preparation and re-verified at assembly).
- `output/`: lane12857.log (full driver log incl. restarts),
  raw-gate-passes.txt (896 tagged replay lines), raw-third.txt (110
  tagged third lines), raw-k18cal.txt (calibration gate pp1/pp2 +
  third), results-gate-12857.csv (54 rows + header),
  verify-report-12857.txt (assembler report, BAD=0).
- `scripts/`: lane12857.sh (driver), assemble_lane12857.py,
  consolidate_lane12857.py, gen_manifest.py.
- `queue.txt`: the 54-row queue.
- Probe worklist: sha256-pinned copy
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
  (byte-identical to all prior lanes' copies); not duplicated in this
  kit.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes (12857 included) remain
UNKNOWN at every point. All rows are adoption-pending scratch;
verdicts are NOT consumed; WIN/LOSS adjudication belongs to the chain
owner only. nodes/wall_s are df-pn bookkeeping. check.py/build.py not
run (no repo checkout in the measurement sandbox; disclosed per
convention).
