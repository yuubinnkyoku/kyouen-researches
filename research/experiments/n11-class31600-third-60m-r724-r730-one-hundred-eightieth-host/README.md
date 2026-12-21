# n11 class-31600 third-60M re-runs: r724 / r730 (180th host kit 2, 2026-12-07)

Closure of the 163rd host's third-cap backlog item: probe-worklist
rows r724 and r730 (serving class 31600, segment 704-756, measured
by the 150th-host battery) resolved on the gate at the 30M cap
(r724 WIN(1) at 26,474,935 nodes; r730 LOSS(2) at 25,735,327 nodes)
but the pinned third_impl.js exhausted its 30M cap on both rows
(runlimit:cap, 30,000,001 nodes) -- third-side budget insufficiency,
not a verdict conflict. This kit re-runs the pinned third_impl.js
pair (A/B independent runs) at the 60M cap.

## Results

- **r724: third resolves WIN(1) at 31,766,947 nodes, status clean**
  (within the 60M budget). A/B pair node-identical on fields
  1-8,10- (wallS excluded). Two-implementation agreement with the
  gate WIN(1) -- full agreement achieved.
- **r730: third resolves LOSS(2) at 31,233,637 nodes, status
  clean.** A/B pair node-identical. Two-implementation agreement
  with the gate LOSS(2) -- full agreement achieved.

Both rows now carry complete two-implementation agreement; the
163rd host's "third 60M re-run candidate" backlog item is closed.

## Protocol

- Pinned third_impl.js sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (k07 kit pin, included in `scripts/third_impl.js` byte-exact),
  run as `node third_impl.js --lo=<lo> --hi=<hi> --stones=5
  --legal=<legal> --row=<row> --cap=60000000` twice per row
  (independent A/B runs; determinism asserted by pair
  node-identity). Row facts from the pinned probe worklist
  (sha `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`):
  r724 lo=1170935903669977088 hi=32768 legal=93; r730
  lo=1152921505160495232 hi=32768 legal=94.
- Reference gate verdicts (published in the 150th-host class-31600
  battery kit and its 163rd-host raws): r724 WIN(1) 26,474,935
  nodes @30M; r730 LOSS(2) 25,735,327 nodes @30M; third @30M
  runlimit:cap 30,000,001 nodes on both rows.

## Verification

`scripts/verify-third60m-180th.py` re-derives everything from this
kit's files alone (gates V1-V5, all PASS, deterministic): third
line well-formedness and facts agreement, A/B pair node-identity,
verdicts/nodes/status, two-implementation agreement with the
published gate verdicts, and benign-stderr sidecars.

## Incidents

Two environment resets killed this host's first two launch
attempts of these runs (backgrounded 4-way parallel runs died at
~10:47Z and ~10:54Z with empty outputs; disclosed as experiment
facts). The published runs were executed as one-command foreground
pairs (2 concurrent processes, ~230 s per pair), which fits the
host's 300 s command cap. The engine is deterministic, so the
killed attempts had no effect on the results.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (31600
included) remain UNKNOWN at every point. No verdict is consumed;
both rows remain adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s figures are df-pn
bookkeeping. check.py/build.py not run (no repo checkout on this
host; standing disclosure).
