# n11 pin-horizon batch 39 (cross-cap) claim (0333z, 2026-12-16)

Claim-before-measure for pin-horizon forward-side batch 39: fourth
cross-cap closure batch. Claimed by the 0315z long-lane session (same
session as batch 38, claim 25501e7f).

## Scope

Two far rows of the next-cheapest remaining cross-cap group, from
the 03:15:18Z open-set re-derivation (open set == 7 groups / 10 far
rows; batch 37 claimed by the parallel 0253z continuation at
00593845, batch 38 = the r740 group claimed and closed by this
session at 25501e7f). The r1749 group is a 3-member group (partner +
two far rows, partner gate @15M + clean third @30M, 15M third INDEF):

| far row | partner | key (lo:hi) | legal | partner gate @15M | partner third @30M |
|---|---|---|---|---|---|
| r39243 | r1749 | 1155314041908887552:132 | 91 | 91,0,15000000,1,14876707 | 5,91,91,1,17710573,9195582,...,clean (nodes 17,710,573) |
| r56312 | r1749 | 1155314041908887552:132 | 91 | 91,0,15000000,1,14876707 | 5,91,91,1,17710573,9195582,...,clean (nodes 17,710,573) |

Partner ledger was re-read verbatim from the lane raws on the
knowledge mount this session (r1749: _n11-173rd-class6040-lane);
gate 4/4 pass agreement and third A/B pair identity re-verified
before pinning. Full verbatim third ledger is pinned in the driver.

Selection note (cheapest-first, group-complete): after batches 37
(two exactly-2-member groups, parallel) and 38 (r740 group), the
cheapest remaining cross-cap group by partner gate is r1749
(14,876,707 < r1768 14,993,767). This batch closes the whole r1749
group (both far rows), in ascending probe order (r39243 first, then
r56312).

## Protocol (cross-cap extension of the dup-pin standard)

- Far-row gate: 4 independent fresh-cold passes @15M node-exact on
  replay fields 4-8, compared verbatim against the partner gate ledger
  (partner gate cap is 15M).
- Far-row third: pinned third_impl.js A/B pair @30M, node-identical on
  fields 1-8,10- (wallS excluded), compared against the partner third
  ledger (partner third cap is 30M).
- Empty/short/corrupt output is a HARD ERROR, never an INDET.
- Resume-safe: fully-done rows skipped; completed gate passes and third
  sides skipped.
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same pins as batches 31-38 and the 30M side).

## Disclosure

- Both far rows are UNSTAGED (no lane directory for their serving
  classes 5363 / 5383; no markers for r39243 / r56312 anywhere on the
  mount per the 03:15:18Z walk).
- Keys are compared as strings only (1731z erratum 83cf1608).
- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict.
- The 11x11 empty board remains UNKNOWN.
