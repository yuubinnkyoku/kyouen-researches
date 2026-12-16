# n11 pin-horizon batch 40 (cross-cap) claim (0338z, 2026-12-16)

Claim-before-measure for pin-horizon forward-side batch 40: fifth and
final cross-cap closure batch. Claimed by the 0329z long-lane session.

## Scope

Two far rows of the last remaining cross-cap group, from a fresh
whole-mount marker walk taken this session (03:36:41Z: 6,552 marker
lines; zero markers for r27534 / r39955 anywhere on the mount).
Current claim state on main at claim time: batch 37 (r8793==r1632,
r43784==r1033) claimed by the parallel 0253z continuation at
00593845; batch 38 (r740 group: r30418, r49628) claimed and closed by
the 0315z session at 25501e7f; batch 39 (r1749 group: r39243, r56312)
claimed by the 0315z continuation at 9b29d39f and NOT touched here.
The r1768 group is a 3-member group (partner + two far rows, partner
gate @15M + clean third @30M, 15M third INDEF):

| far row | partner | key (lo:hi) | legal | partner gate @15M | partner third @30M |
|---|---|---|---|---|---|
| r27534 | r1768 | 1155314076268625920:128 | 83 | 83,0,15000000,1,14993767 | 5,83,83,1,17828670,9942182,...,clean (nodes 17,828,670) |
| r39955 | r1768 | 1155314076268625920:128 | 83 | 83,0,15000000,1,14993767 | 5,83,83,1,17828670,9942182,...,clean (nodes 17,828,670) |

Partner ledger was re-read verbatim from the lane raws on the
knowledge mount this session (r1768: _n11-173rd-class6040-lane,
output/r1768.15000000.pp1-4.out and output/r1768.third.A/B.30000000);
gate 4/4 pass agreement and third A/B pair identity re-verified
before pinning. Full verbatim third ledger is pinned in the driver.

Selection note (cheapest-first, group-complete): after batches 37-39,
the only remaining cross-cap group is r1768 (partner gate 14,993,767,
the most expensive of the eight). This batch closes the whole r1768
group (both far rows), in ascending probe order (r27534 first, then
r39955). With batch 39 (parallel) this empties the cross-cap
exclusion set entirely; the only open pin-horizon obligations after
b39+b40 are r634 (gate-only; class 14102 staged lane) and r2026
(INDEF-third).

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
- Keys are compared as strings only (1731z erratum 83cf1608).
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (re-hashed this session from the 230th lane copies; same pins as
  batches 31-39 and the 30M side).

## Disclosure

- Both far rows are UNSTAGED (no lane directory for their serving
  classes 6004 / 6037; no markers for r27534 / r39955 anywhere on the
  mount per the 03:36:41Z walk).
- Group membership verified against the pinned probe worklist
  (sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
  this session: group [1768, 27534, 39955] (same key, legal 83).
- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict.
- The 11x11 empty board remains UNKNOWN.
