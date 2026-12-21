# n11 185th class-14102 lane r3310/r3326 GATE-cap escalation battery (1250z, 2026-12-16)

Claim: 2b3068f3 (2026-12-16T12:57:59Z, claim-before-measure; battery launch
12:58:48Z). Session: 1250z long-lane.

## What this closes

The 185th class-14102 lane (56 rows, probe worklist 3284..3339) had 52 rows
two-impl at the lane caps and 4 INDEF rows. The 1155z session resolved the
third side of all 4 (kit `n11-185th-indefesc-third-1155z-20261216`):
r3294/r3333 gate-decisive rows became two-impl, leaving r3310/r3326 as the
only complete-INDEF rows (gate 4/4 INDET @15M and @30M, lane .done
`0 30000000 30000000 indef`).

This battery escalated the GATE side of r3310/r3326. **Both rows resolved at
the first ladder rung (40M), 4/4 node-exact, with cross-impl agreement
against the 1155z third side. With this, all 56 rows of the 185th lane have
two-impl coverage** (52 lane-cap + r3294/r3333 third-escalation + r3310/r3326
gate-escalation). Adoption of the lane verdicts remains chain-owner-only.

## Results

| row | key | legal | gate @40M (4/4 node-exact) | third (1155z kit) | agree |
|-----|-----|-------|---------------------------|-------------------|-------|
| r3326 | 1189236174649032704:64 | 99 | result=2, nodes=30,494,320 | result=2, nodes=36,263,631 @40M pair | YES |
| r3310 | 1154346471676444704:0 | 91 | result=1, nodes=35,015,097 | result=1, nodes=42,089,949 @60M pair | YES |

Claimed prediction bands (claim commit 2b3068f3): r3326 ~30.1-31.6M
(actual 30.49M, in band); r3310 ~35.0-36.7M (actual 35.02M, in band).

## Battery design

- indef100m ladder precedent (170th/177th/188th/219th): 4 fresh-cold gate
  passes per cap, node-exact on replay fields 4-8; 4/4 INDET escalates
  40M -> 60M -> 100M -> recorded indef-100m. Both rows resolved at 40M, so
  no higher rung was run.
- Calibration first: k18cal gate 2 passes @15M
  (`88,0,15000000,2,2794769`, 2/2 node-exact) + third k18cal pass
  (pin-prefix `third,k18cal,5,88,88,2,3206199,1825665`).
- Pins: host_bin `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`;
  third_impl.js `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`;
  r3310.input.csv `53131ba9541806ad39d495520a8d56beb76ec8196e94718748abe60098065b2f`;
  r3326.input.csv `6288b44a5209a4f5c01fc3e84407b99e5f821002776a091ddb70d5c04b659c45`
  (both equal to the indefesc kit MANIFEST pins).
- Bank on the knowledge mount: `_n11-185th-gateesc-1250z-20261216-bank`
  (lane dir untouched; lane r3310/r3326 .done still read
  `0 30000000 30000000 indef` at kit time, see evidence/lane-raws).

## Disclosure: environment-reset death and relaunch

Launch 1 (12:58:48Z, pid 6487) died at ~13:00Z when the execution
environment reset mid r3326 40M pp-pass (no partial output retained; k18cal
PASS retained). Recorded as `ENV_RESET_DEATH record` in battery.log, then
relaunched 13:01:03Z (pid 245) under the same claim; the resume-safe per-pass
markers made the relaunch a clean restart of the in-flight pass. Both
launches are visible in battery.log (2x GATEESC1250Z_START).

## Verification

`scripts/verify_gateesc_1250z.py` (self-contained; mount layers SKIP with
disclosure if the knowledge mount is absent): k18cal pins, 4/4 node-exactness
at the resolving caps, .done marker consistency, claimed prediction bands,
cross-impl agreement with the indefesc third side (evidence copies pinned to
the indefesc kit MANIFEST sha256s), input pins, battery.log protocol order
(claim recorded, claim-before-start, death disclosure, DONE, no conflicts),
and lane non-consumption. `output/verify-run{1,2,3}.txt` are three
byte-identical runs.

## Epistemic state

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
result=1/2 is a per-row df-pn engine result, not a board verdict. The 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo checkout;
standing disclosure). Owner PC unreachable (scheduled task run).
