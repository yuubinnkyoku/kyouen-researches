# Claim (2010z): pin-horizon forward side batch 26 - r17006==r1584, r13336==r1788, r19965==r1591, r20741==r1074, r49025==r1536, r54104==r2124

Twenty-sixth batch of the 1530z pin-horizon series. Early
discharge of six more cheap future pin obligations, continuing
the primary-source re-derivation protocol (batch 12 claim 5b95f633
through batch 23 claim f6d5f42550, batch 24 by this 2010z session,
batch 25 claim a37e670f95 by the 2050z session): all duplicate-key
groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a fresh whole-mount done-marker walk
(this session, 21:45Z: 3,132 r*.done / 3,027 r*.third.done markers,
3,024 complete rows; 3,597 dup groups matching all prior
snapshots; 70 qualifying groups after excluding every claimed row
through batch 25). Cheapest six rows by partner gate node count
among groups whose only complete-lane-ledger member (gate 4/4
node-exact AND third A/B pair-identical at a common cap,
re-verified from raw files this session per partner) is the
partner and which have far (non-host-era, row > 544) unmeasured
members. Host-era rows (<= 544) are excluded per the 1515z map
convention. This claim is published strictly BEFORE the batch-26
measurement starts (claim-before-measure). Partners are already
measured by completed lanes; the expected partner ledgers below
were re-read this session from the lane outputs on the knowledge
mount and are pinned verbatim (4-pass gate agreement and third
A/B pair identity re-verified per partner this session).

All six groups are exactly-2-member (exact string key match on
the pinned worklist, integer keys beyond 2^53 compared as strings
only per the 1731z erratum). All six row classes are UNSTAGED (no
lane directory exists for any of classes
34138/8394/30026/31388/13952/21387, machine-checked this session),
so these rows are genuine far-future lane obligations.

NOTE (disclosed): r54104's row class 21387 is the same unstaged
class as batch 22's r54074 (published by the 2050z session), but a
different dup group and partner lane (r2124, 215th-class23966 vs
r2015, 205th-class14338) — disclosed to prevent class-level double
counting.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r17006 | r1584 | 1153202979600335104:16777216 | 519328 | 84 | 34138 | 15453 (170th) |
| r13336 | r1788 | 1152921504606912512:266244 | 302175 | 86 | 8394 | 11641 (174th) |
| r19965 | r1591 | 1153203048303034624:16777216 | 519938 | 86 | 30026 | 15453 (170th) |
| r20741 | r1074 | 1152921505143721984:1081344 | 903169 | 80 | 31388 | 30565 (160th) |
| r49025 | r1536 | 1152921504615366656:33554434 | 479105 | 90 | 13952 | 14743 (169th) |
| r54104 | r2124 | 1157425104236318720:268435456 | 687388 | 105 | 21387 | 23966 (215th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from
the partner lane outputs:

- r17006 (partner r1584, 170th-class15453 lane):
  gate `84,0,15000000,2,5833289`;
  third `5,84,84,2,6815027,3762448,1153202979600335104,16777216,clean,quads=95670,ttOverwrites=2624453,memoPower=22`
- r13336 (partner r1788, 174th-class11641 lane):
  gate `86,0,15000000,1,5835808`;
  third `5,86,86,1,6831329,3639893,1152921504606912512,266244,clean,quads=95670,ttOverwrites=2640736,memoPower=22`
- r19965 (partner r1591, 170th-class15453 lane):
  gate `86,0,15000000,1,5954043`;
  third `5,86,86,1,6941782,3710611,1153203048303034624,16777216,clean,quads=95670,ttOverwrites=2750047,memoPower=22`
- r20741 (partner r1074, 160th-class30565 lane):
  gate `80,0,15000000,1,5990996`;
  third `5,80,80,1,6841006,3928131,1152921505143721984,1081344,clean,quads=95670,ttOverwrites=2650565,memoPower=22`
- r49025 (partner r1536, 169th-class14743 lane):
  gate `90,0,15000000,2,6014969`;
  third `5,90,90,2,6965302,3793243,1152921504615366656,33554434,clean,quads=95670,ttOverwrites=2773527,memoPower=22`
- r54104 (partner r2124, 215th-class23966 lane):
  gate `105,0,15000000,2,6122922`;
  third `5,105,105,2,7154219,3844355,1157425104236318720,268435456,clean,quads=95670,ttOverwrites=2961334,memoPower=22`

r13336, r19965, and r20741 are expected WIN-form (result=1,
matching their WIN-form partners r1788, r1591, r1074); the other
three are expected LOSS-form (result=2). Caps match the partners'
caps (15M/15M). Measurement design identical to the series: gate =
4 independent fresh-cold passes @15M node-exact on replay fields
4-8; third = pinned third_impl.js A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). HARDENED and RESUME-SAFE. Any
mismatch is logged as PINHZ26_CONFLICT (finding), any WIN/LOSS
disagreement is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
