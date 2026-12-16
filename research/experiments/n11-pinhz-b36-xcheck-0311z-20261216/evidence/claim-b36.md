# n11 pin-horizon batch 36 (cross-cap) claim (0250z, 2026-12-16)

Claim-before-measure for pin-horizon forward-side batch 36: first
cross-cap closure batch. Claimed by the 0145z long-lane session
continuation (same session as b34 orphan reclaim and X5R36).

## Scope

Three far rows from the X5R36 open-set re-derivation
(research/experiments/n11-pinhz-x5r36-0250z-20261216), the three
cheapest exactly-2-member cross-cap groups (single far row each,
partner gate @15M + clean third @30M, 15M third INDEF):

| far row | partner | key (lo:hi) | legal | partner gate @15M | partner third @30M |
|---|---|---|---|---|---|
| r16166 | r1020 | 1152956688978936832:2267742732288 | 88 | 88,0,15000000,1,13472132 | 5,88,88,1,16135900,8500308,...,clean (nodes 16,135,900) |
| r36032 | r2037 | 1152925902921797632:16 | 103 | 103,0,15000000,2,13531166 | 5,103,103,2,16219979,8314089,...,clean (nodes 16,219,979) |
| r54199 | r2055 | 1152921504675004416:34359739392 | 108 | 108,0,15000000,2,13664306 | 5,108,108,2,15999731,8170768,...,clean (nodes 15,999,731) |

Partner ledgers were re-read verbatim from the lane raws on the
knowledge mount this session (r1020: _n11-156th-class25835-lane,
r2037/r2055: _n11-210th-class22637-lane); gate 4/4 pass agreement and
third A/B byte-identity re-verified per partner. Full verbatim third
ledgers are pinned in the driver.

## Protocol (cross-cap extension of the dup-pin standard)

- Far-row gate: 4 independent fresh-cold passes @15M node-exact on
  replay fields 4-8, compared verbatim against the partner gate ledger
  (partner gate cap is 15M for all three groups).
- Far-row third: pinned third_impl.js A/B pair @30M, node-identical on
  fields 1-8,10- (wallS excluded), compared against the partner third
  ledger (partner third cap is 30M for all three groups).
- Empty/short/corrupt output is a HARD ERROR, never an INDET.
- Resume-safe: fully-done rows skipped; completed gate passes and third
  sides skipped.
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (same pins as batches 31-35 and the 30M side).

## Disclosure

- This is the first batch that closes cross-cap groups: the far row is
  measured at the partner's exact cap structure (gate @15M, third @30M)
  rather than a single shared cap. The verification standard is
  unchanged: node-exact agreement with the partner ledger on every
  compared field. The strict same-cap criterion used to define the
  qualifying set (X5R35/X5R36) excluded these groups from the cheap
  set only because the partner's ledger spans two caps.
- All three far rows are UNSTAGED (no lane directory for their serving
  classes) per the X5R36 run log.
- Keys are compared as strings only (1731z erratum 83cf1608).
- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict.
- The 11x11 empty board remains UNKNOWN.
