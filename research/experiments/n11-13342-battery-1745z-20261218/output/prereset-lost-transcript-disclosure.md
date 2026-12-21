# Pre-reset measured rows whose raw transcripts were lost (disclosure)

During the first measurement window of this session (17:41Z-18:39Z), the
following 11 class-13342 keys were measured to completion by the same
driver and pinned engines (gate 4/4 fresh-cold node-exact LOSS(2) @15M,
third A/B pair-identical LOSS(2) at the resolving cap, per-pass and done
markers all present) BEFORE the sandbox environment was reset mid-session
(known hazard, 1600z lesson). The raw transcripts of that window were
local-only and were lost in the reset.

These rows are NOT published as verdict rows in
`costchild-verdict-13342.csv` (no raw transcript = not independently
verifiable). They are disclosed as session observations only:

| s5_index | key | legal | gate verdict | gate nodes (observed) | third nodes (observed) |
|---|---|---|---|---|---|
| 460204 | 1152921505680588832:10 | 96 | LOSS(2) | 5,814,211 (pp3 seen; 4/4 node-exact per driver) | 6,793,362 |
| 460209 | 1152921505680588832:18 | 88 | LOSS(2) | 4/4 node-exact per driver (count not retained) | 10,449,748 |
| 460201 | 1152921505680588832:34 | 92 | LOSS(2) | 4/4 node-exact per driver (count not retained) | 8,064,762 |
| 460200 | 1152921505680588832:66 | 92 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460208 | 1152921505680588832:8194 | 100 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460207 | 1152921505680588832:16386 | 100 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460206 | 1152921505680588832:32770 | 100 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460205 | 1152921505680588832:65538 | 92 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460212 | 1152921505680588832:16777218 | 100 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460211 | 1152921505680588832:33554434 | 89 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |
| 460214 | 1152921505680588832:34359738370 | 100 | LOSS(2) | 4/4 node-exact per driver | pair-identical (count not retained) |

Facts that bound the loss:

- The class-level determination of this kit does NOT depend on any of these
  rows: class 13342 has THREE fully two-implementation-confirmed WIN cost
  children (460210 / 460213 / 460202), so the class is excluded_now under
  measurement adoption regardless of the LOSS rows.
- The 11 keys remain unknown in every published source (this session
  consumed no verdicts); a future session can re-measure any of them with
  the same pinned protocol if cross-check material is wanted. They have no
  frontier value while 13342 is excluded.
- The dual-service keys (116023, 800305) and the WIN keys were re-measured
  after the reset and reproduced the pre-reset values NODE-EXACTLY (see
  README), so the reset did not affect engine behavior.
