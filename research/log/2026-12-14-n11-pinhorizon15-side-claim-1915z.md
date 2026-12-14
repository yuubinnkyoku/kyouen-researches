# Claim (1915z): pin-horizon forward side batch 15 - r29658==r718, r53767==r718, r7852==r1844, r28318==r1229, r54536==r2078, r41116==r2188

Fifteenth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633, batch 13 claim
a02af213e, batch 14 claim d3436822e): all duplicate-key groups of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
Cheapest rows by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-14.
Host-era rows (<= 544) are excluded per the 1515z map convention.
This claim is published strictly BEFORE the batch-15 measurement
starts (claim-before-measure). Partners are already measured by
completed lanes; the expected partner ledgers below were re-read this
session from the lane outputs on the knowledge mount and are pinned
verbatim.

Group-structure disclosures:

- The r718 group (key `1152921505428930560:32768`) is exactly-3-member:
  partner r718 (150th-class31600 lane, complete gate+third ledger) plus
  TWO unmeasured members r29658 and r53767. BOTH are discharged in this
  batch (closing the group completely in one batch; the batch-13/14
  precedent discharged one member per batch, but both members carry the
  identical expected ledger and the marginal cost is one row each, so
  closing the group now is strictly cheaper than leaving an open
  obligation).
- The other four groups are exactly-2-member.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r29658 | r718 | 1152921505428930560:32768 | 740458 | 84 | 22925 | 31600 (150th) |
| r53767 | r718 | 1152921505428930560:32768 | 740458 | 84 | 23102 | 31600 (150th) |
| r7852 | r1844 | 1152921504606912544:1040 | 349968 | 90 | 11735 | 14295 (199th) |
| r28318 | r1229 | 1152921504606848001:87960930222080 | 962469 | 82 | 34906 | 34948 (163rd) |
| r54536 | r2078 | 1152921504673957888:66560 | 714461 | 108 | 22095 | 23960 (212th) |
| r41116 | r2188 | 1152921539100966912:0 | 49184 | 93 | 1030 | 1016 (172nd) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs (re-read from raws this session, 4-pass agreement
and third pair identity re-verified per partner):

- r29658 and r53767 (partner r718, 150th-class31600 lane):
  gate `84,0,15000000,2,3700113`;
  third `5,84,84,2,4241120,2408033,1152921505428930560,32768,clean,quads=95670,ttOverwrites=403949,memoPower=22`
- r7852 (partner r1844, 199th-class14295 lane):
  gate `90,0,15000000,2,3703170`;
  third `5,90,90,2,4266101,2358889,1152921504606912544,1040,clean,quads=95670,ttOverwrites=435723,memoPower=22`
- r28318 (partner r1229, 163rd-class34948 lane):
  gate `82,0,15000000,2,3714495`;
  third `5,82,82,2,4246152,2466623,1152921504606848001,87960930222080,clean,quads=95670,ttOverwrites=394139,memoPower=22`
- r54536 (partner r2078, 212th-class23960 lane):
  gate `108,0,15000000,2,3714548`;
  third `5,108,108,2,4257094,2387174,1152921504673957888,66560,clean,quads=95670,ttOverwrites=411444,memoPower=22`
- r41116 (partner r2188, 172nd-class1016 lane):
  gate `93,0,15000000,2,3719976`;
  third `5,93,93,2,4242849,2436491,1152921539100966912,0,clean,quads=95670,ttOverwrites=410497,memoPower=22`

All six rows are expected LOSS-form (result=2, matching their
LOSS-form partners). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields 1-8,10-
(wallS excluded). HARDENED and RESUME-SAFE. Any mismatch is logged as
PINHZ15_CONFLICT (finding), any WIN/LOSS disagreement is a finding,
never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
