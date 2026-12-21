# n11 230th host: third-60M escalation battery r1538 / r1560 / r1827 complete (3/3 rows resolved, A/B pair-identical, clean)

Experiment date: 2026-12-08 (battery staged, pre-registered
841f37fe 13:49:47Z, launched 13:49:50Z, complete 14:02:15Z; this
publication by the 2026-12-08 12:46Z long-term-lane session). Host
ordinal re-checked against main immediately before push (the 228th
and 229th host kits were published by this session 13:52-14:04Z;
no 230th+ existed).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment;
all rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Why this battery exists

Three rows resolved decisively on the gate at the 30M cap but the
pinned third_impl.js exhausted its 30M cap on each (runlimit:cap,
30,000,001 nodes, A-side; the lane protocol skips the B side on a
deterministic runlimit) - third-side budget insufficiency, not a
verdict conflict. This battery re-runs the pinned third_impl.js
pair (A/B independent runs) at the 60M cap, following the
221st-host r989/r1814/r2026 precedent.

- r1538 (class 14743, 228th kit): gate 30M WIN(1) @26,350,731
  (4/4 node-exact `93,0,30000000,1,26350731`); third 30M
  runlimit:cap. Gap first recorded by the 08:47Z session.
- r1560 (class 14743, 228th kit): gate 30M LOSS(2) @26,474,150
  (4/4 node-exact `98,0,30000000,2,26474150`); third 30M
  runlimit:cap. Found at the 14743 closeout (13:45:14Z).
- r1827 (class 11641, 229th kit): gate 30M WIN(1) @27,491,322
  (4/4 node-exact `95,0,30000000,1,27491322`); third 30M
  runlimit:cap. Found during the 11641 lane run (12:29:14Z).

## Results (independent re-parse from the raw transcripts, this kit)

| row | class | key | legal | third @60M (A==B) | gate @30M (reference) |
|-----|-------|-----|-------|-------------------|----------------------|
| r1538 | 14743 | 1152922054371049472:33554434 | 93 | WIN(1) @31,141,527, clean | WIN(1) @26,350,731 |
| r1560 | 14743 | 1152939096801280000:33554434 | 98 | LOSS(2) @31,649,011, clean | LOSS(2) @26,474,150 |
| r1827 | 11641 | 1152921504606912512:134221828 | 95 | WIN(1) @33,228,144, clean | WIN(1) @27,491,322 |

All three A/B pairs are node-identical on fields 1-8,10- (wallS
excluded; e.g. r1538 wallS A 143.09 / B 92.60); all three resolve
within the 60M budget (status clean). With the published gate
verdicts, all three rows now carry complete two-implementation
agreement: the class-14743 segment reaches 55/55 two-impl agreement
across budgets (53 in-lane + r1538 + r1560, both via this battery),
and the class-11641 segment reaches 55/55 (52 in-lane + r1814 @60M
221st kit + r1816 @100M 221st kit + r1827 via this battery).

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998`
  (k07 kit pin; `third/third_impl.js` byte-exact copy), run as
  `node third_impl.js --lo=<lo> --hi=<hi> --stones=5 --legal=<legal>
  --row=<row> --cap=60000000` twice per row (independent A/B runs;
  determinism asserted by pair node-identity on fields 1-8,10-,
  wallS excluded).
- Row facts verified from primary sources at staging (worklist awk
  derivation = lane facts file = lane log START line = lane raw
  transcripts), recorded in `scripts/run_third60m.sh`.
- Reference gate verdicts (published lane records, re-verified from
  the lane raw transcripts this session): r1538
  `93,0,30000000,1,26350731` x4; r1560 `98,0,30000000,2,26474150`
  x4; r1827 `95,0,30000000,1,27491322` x4; third @30M runlimit:cap
  30,000,001 nodes on all three rows (A-side; B skipped per lane
  protocol on deterministic runlimit).
- Resume-safe (a side .out whose last line is a well-formed
  third, verdict line is skipped); reset-safe (outputs on the
  persistent knowledge mount; engine restored from third/).

## Incidents (honest record)

1. **~13:55Z environment reset killed the battery driver mid
   r1560 A** (launched 13:49:50Z; r1538 A/B had completed).
   Measurement loss zero: the 13:55:49Z resume-safe relaunch
   confirmed the guards (`r1538 A/B SKIP (done)`) and re-ran
   r1560 A from scratch, which reproduced the same verdict and
   node count as the pre-reset partial evidence implied. The
   driver log (`output/third60m.log`) contains both START banners
   and the SKIP lines; the raw .out files carry the ground truth.
2. No other incidents; total wall time 13:49:50Z-14:02:15Z
   including the relaunch.

## Kit contents

- `README.md`, `MANIFEST-sha256` (all kit files pinned; the
  manifest itself excluded).
- `scripts/run_third60m.sh` (battery driver), `scripts/gen_manifest.py`.
- `third/third_impl.js` (pinned engine copy).
- `output/`: 6 verdict files (r1538/r1560/r1827 x A/B @60M), 6
  benign-stderr sidecars (.err; node UNDICI-EHPA experimental
  warnings only), third60m.log (driver log, both generations).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts.
