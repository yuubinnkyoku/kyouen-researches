# n11 preregistration: class-6203 third-60M escalation battery (r2263, r2267, r2268) — 0950z Dec 13

Session: 2026-12-13 0900z long-term-lane session (scheduled, parallel-run
aware). Baseline main at this push: `20bdc108` (09:35:54Z). **Standard
11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, S2 and every closure class UNKNOWN at all times. No verdict is
consumed by this experiment; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping, not win/loss distance.**

## 1. Motivation (machine-established this session)

This session's cross-lane noderatio v3 + corroboration-gap reconciliation
(dump of all lane `.done`/`.third.done` files, snapshot 09:24:40Z, 2,520
gate rows) found that of the 36 gate-resolved/third-INDET-at-30M rows,
35 are closed by published escalation batteries (31 `third60m` battery
rows incl. r724/r730 180th, r989/r1814/r2026 221st, r2280 0845z-today;
r660 in-lane 100M thirdx; r2280 today) and exactly 3 remain OPEN:

- **r2263** (class 6203): gate LOSS(2) @26,185,778 @30M; third 30M INDET.
- **r2267** (class 6203): gate WIN(1) @27,507,768 @30M; third 30M INDET.
- **r2268** (class 6203): gate WIN(1) @25,817,476 @30M; third 30M INDET.

All three were disclosed as gate-only (excluded from the two-impl count)
in the 227th-host kit (`n11-class6203-segment-2221-2275-battery-...`,
2026-12-08). No third-60M/100M escalation for them exists on main as of
`20bdc108` (searched); the Dec-8 03:3xZ corroboration-gap census that
declared "OPEN gap set EMPTY" predates the 6203 lane's completion
(11:51:07Z Dec 8) and did not include them.

## 2. Row facts (verified against the 173rd lane mount + 227th kit)

Worklist sha256 pin `202992f5434aeeaa...` (fleet-common), third_impl.js
pin `08ea958ff59c3234...`, k18.input.csv pin `40a6aa78aa4eb769...`
(all three re-verified by sha256 on the 6203 lane mount before staging).

| row | key (lo:hi) | legal | gate (lane .done) | lane-log START cross-check |
|-----|-------------|-------|------------------|----------------------------|
| 2263 | 1152923737989844992:128 | 97 | `2 26185778 30000000` | 11:13:14 key/legal match |
| 2267 | 1152923737989840900:128 | 94 | `1 27507768 30000000` | 11:24:46 key/legal match |
| 2268 | 1152923738023395328:128 | 93 | `1 25817476 30000000` | 11:35:50 key/legal match |

## 3. Pre-registered predictions (falsifiable, from noderatio v3: 2,455
confirmed rows, third/gate mean 1.1624, sd 0.0197, min 1.1109, max 1.2427)

- All three rows resolve DECISIVELY at the 60M third cap (predicted third
  nodes = gate x r, r in [1.11, 1.243]):
  - r2263: point 30.43M, range [29.07M, 32.50M] — LOSS(2) expected.
  - r2267: point 31.98M, range [30.55M, 34.19M] — WIN(1) expected.
  - r2268: point 30.01M, range [28.66M, 32.09M] — WIN(1) expected.
- Third verdict value equals the gate verdict value (two-impl agreement)
  for all three rows.
- A/B pair node-identical on fields 1-8,10- (wallS excluded), status
  clean, for all three rows.
- Falsifiers: any INDET at 60M; any verdict mismatch vs gate; any A/B
  node mismatch; any k18cal third-prefix deviation from
  `third,k18cal,5,88,88,2,3206199,1825665`.

## 4. Protocol

Pinned third_impl.js pair (A/B independent runs) at cap 60,000,000 per
row, following the 180th-host r724/r730 and 221st-host r989/r1814/r2026
precedents. Resume-safe (per-side output skipped if it already ends with
a verdict line); reset-safe (outputs on the knowledge mount; engine
restored from the battery `third/`). One core, `nice -n 19`, deadline
+1h. k18cal third-prefix chain check before the rows. Battery staging
dir: `_n11-6203-r2263-r2267-r2268-third60m-battery/` on the knowledge
mount; kit publication to main after pair verification.

Verdicts NOT consumed; 11x11 UNKNOWN.
