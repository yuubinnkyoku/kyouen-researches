# n11 pin-horizon batch 38 (cross-cap) claim (0322z, 2026-12-16)

Claim-before-measure for pin-horizon forward-side batch 38: third
cross-cap closure batch. Claimed by the 0315z long-lane session.

## Scope

Two far rows of the cheapest remaining cross-cap group, from the
current open-set re-derivation (fresh whole-mount marker walk at
03:15:18Z: 6,546 marker lines, 3,206 distinct marked rows; open set
== 7 groups / 10 far rows, partners {634, 740, 1033, 1632, 1749,
1768, 2026}; batch 37 (r8793==r1632, r43784==r1033) is claimed by
the parallel 0253z continuation at 00593845 and is NOT touched here).
The r740 group is a 3-member group (partner + two far rows, partner
gate @15M + clean third @30M, 15M third INDEF):

| far row | partner | key (lo:hi) | legal | partner gate @15M | partner third @30M |
|---|---|---|---|---|---|
| r30418 | r740 | 1152921505160503296:32768 | 78 | 78,0,15000000,1,13844050 | 5,78,78,1,16695205,9445112,...,clean (nodes 16,695,205) |
| r49628 | r740 | 1152921505160503296:32768 | 78 | 78,0,15000000,1,13844050 | 5,78,78,1,16695205,9445112,...,clean (nodes 16,695,205) |

Partner ledger was re-read verbatim from the lane raws on the
knowledge mount this session (r740: _n11-150th-class31600-lane);
gate 4/4 pass agreement and third A/B pair identity re-verified
before pinning. Full verbatim third ledger is pinned in the driver.

Selection note (cheapest-first, group-complete): after batch 37
takes the two exactly-2-member single-far-row groups, the cheapest
remaining cross-cap group by partner gate is r740 (13,844,050 <
r1749 14,876,707 < r1768 14,993,767). This batch closes the whole
r740 group (both far rows), in ascending probe order (r30418 first,
then r49628).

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
  (same pins as batches 31-37 and the 30M side).

## Disclosure

- Both far rows are UNSTAGED (no lane directory for their serving
  classes 31584 / 31328; no markers for r30418 / r49628 anywhere on
  the mount per the 03:15:18Z walk).
- Keys are compared as strings only (1731z erratum 83cf1608).
- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict.
- The 11x11 empty board remains UNKNOWN.
