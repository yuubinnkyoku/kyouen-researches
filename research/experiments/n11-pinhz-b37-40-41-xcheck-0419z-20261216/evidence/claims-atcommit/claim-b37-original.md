# n11 pin-horizon batch 37 (cross-cap) claim (0321z, 2026-12-16)

Claim-before-measure for pin-horizon forward-side batch 37: second
cross-cap closure batch. Claimed by the 0253z long-lane session
continuation (same session as the 30M-side xcheck, the b36 cross-cap
xcheck, and the b34 orphan reclaim xcheck retrial context).

## Scope

Two far rows from the current open set (re-derived fresh this session
from the 0311z whole-mount marker walk, byte-identical to the 0253z
walk; xcheck kit n11-pinhz-b36-xcheck-0311z-20261216 X5 layer): the
two remaining exactly-2-member cross-cap groups (single far row each,
partner gate @15M + clean third @30M, 15M third INDEF), cheapest
first:

| far row | partner | key (lo:hi) | legal | partner gate @15M | partner third @30M |
|---|---|---|---|---|---|
| r8793 | r1632 | 1153202979583823872:16384 | 88 | 88,0,15000000,1,14248170 | 5,88,88,1,16791979,9277993,...,clean (nodes 16,791,979) |
| r43784 | r1033 | 1155173304957403136:1081344 | 80 | 80,0,15000000,1,14413212 | 5,80,80,1,17100117,9628484,...,clean (nodes 17,100,117) |

Partner ledgers were re-read verbatim from the lane raws on the
knowledge mount this session (r1632: _n11-171st-class16008-lane,
r1033: _n11-160th-class30565-lane); gate 4/4 pass agreement and third
A/B byte-identity re-verified per partner this session. Full verbatim
third ledgers are pinned in the driver.

## Group disclosures

- Both groups are EXACTLY-2-MEMBER (partner + one far member each),
  verified against the pinned probe worklist (sha256 202992f5...)
  this session: group [1632, 8793], group [1033, 43784].
- Both far-row serving classes are UNSTAGED (no lane dir for class
  32729 = r8793, class 19752 = r43784) and both far rows carry no
  measurement markers on the whole-mount walk (0311z).
- Cost ordering within the batch: r8793 (partner gate 14,248,170)
  before r43784 (partner gate 14,413,212); both are above the b36
  max (13,664,306) and below the remaining 3-member cross-cap groups
  (r740 13,844,050 but 2 far rows; r1749 14,876,707; r1768
  14,993,767). The exactly-2-member-first criterion follows the b36
  claim (a921473f): single-far-row groups close one group per
  measured row.

## Protocol (cross-cap extension of the dup-pin standard, unchanged from b36)

- Far-row gate: 4 independent fresh-cold passes @15M node-exact on
  replay fields 4-8, compared verbatim against the partner gate
  ledger (partner gate cap is 15M for both groups).
- Far-row third: pinned third_impl.js A/B pair @30M node-identical on
  fields 1-8,10- (wallS excluded), compared against the partner third
  ledger fields 3-8,10- (partner third cap is 30M for both groups).
- Empty/short/corrupt output is a HARD ERROR, never an INDET.
- Resume-safe: fully-done rows skipped; completed gate passes and
  completed third sides skipped.
- Keys compared as strings only (1731z erratum 83cf1608).
- Fleet pins: host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (re-hashed this session from the 230th lane copies).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
No win/loss claims are made. The 11x11 empty board remains UNKNOWN.
