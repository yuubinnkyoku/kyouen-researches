# Claim (2010z): pin-horizon forward side batch 21 - r56685==r2186, r11440==r1834, r54020==r2155, r5603==r1480, r11366==r1807, r13027==r2191

Twenty-first batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633 through batch 18
claim 34f05b78c, batch 19 claim 18eff961 by this session, batch 20
claim 0dc4b63a9 by the 1930z session): all duplicate-key groups of
the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers on
the knowledge mount (this session's whole-mount done-marker walk
20:17-20:21Z, 6,899 marker files, re-checked against the
batch 17/18/19/20 banks created after the walk; no new lane
directories appeared). Cheapest six groups by partner gate node
count among groups whose only complete-lane-ledger member (gate 4/4
node-exact AND third A/B pair-identical at a common cap, re-verified
from raw files this session per partner) is the partner and which
have far (non-host-era, row > 544) unmeasured members, after batches
1-20. Host-era rows (<= 544) are excluded per the 1515z map
convention. This claim is published strictly BEFORE the batch-21
measurement starts (claim-before-measure). Partners are already
measured by completed lanes; the expected partner ledgers below
were re-read this session from the lane outputs on the knowledge
mount and are pinned verbatim.

All six groups are exactly-2-member (exact string grep on the pinned
worklist this session). All six row classes are UNSTAGED (no lane
directory exists for any of classes
1026/13880/23737/11123/11247/7486, machine-checked this session), so
these rows are genuine far-future lane obligations. NOTE: r54020's
row class 23737 is the same unstaged class as batch 19's r53988
(different dup group, different partner lane); both remain
legitimate unstaged obligations.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r56685 | r2186 | 1152921513331163136:0 | 49182 | 101 | 1026 | 1016 (172nd) |
| r11440 | r1834 | 1170953495302373408:1099511627776 | 405126 | 82 | 13880 | 11641 (174th) |
| r54020 | r2155 | 1157425104234352640:268435456 | 759427 | 104 | 23737 | 23966 (215th) |
| r5603 | r1480 | 1225260642341027840:0 | 391144 | 82 | 11123 | 11490 (168th) |
| r11366 | r1807 | 1170953495302438912:1099511627776 | 395193 | 82 | 11247 | 11641 (174th) |
| r13027 | r2191 | 1152921779619135488:0 | 49187 | 86 | 7486 | 1016 (172nd) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r56685 (partner r2186, 172nd-class1016 lane):
  gate `101,0,15000000,2,4558224`;
  third `5,101,101,2,5343906,2909431,1152921513331163136,0,clean,quads=95670,ttOverwrites=1218547,memoPower=22`
- r11440 (partner r1834, 174th-class11641 lane):
  gate `82,0,15000000,1,4562567`;
  third `5,82,82,1,5255205,2937499,1170953495302373408,1099511627776,clean,quads=95670,ttOverwrites=1144340,memoPower=22`
- r54020 (partner r2155, 215th-class23966 lane):
  gate `104,0,15000000,2,4584153`;
  third `5,104,104,2,5322297,2904693,1157425104234352640,268435456,clean,quads=95670,ttOverwrites=1196643,memoPower=22`
- r5603 (partner r1480, 168th-class11490 lane):
  gate `82,0,15000000,1,4658327`;
  third `5,82,82,1,5356769,3058514,1225260642341027840,0,clean,quads=95670,ttOverwrites=1235717,memoPower=22`
- r11366 (partner r1807, 174th-class11641 lane):
  gate `82,0,15000000,1,4661922`;
  third `5,82,82,1,5423291,2928881,1170953495302438912,1099511627776,clean,quads=95670,ttOverwrites=1290011,memoPower=22`
- r13027 (partner r2191, 172nd-class1016 lane):
  gate `86,0,15000000,2,4707540`;
  third `5,86,86,2,5474818,3027582,1152921779619135488,0,clean,quads=95670,ttOverwrites=1338204,memoPower=22`

r11440, r5603 and r11366 are expected WIN-form (result=1, matching
their WIN-form partners r1834/r1480/r1807); the other three rows are
expected LOSS-form (result=2). Caps match the partners' caps
(15M/15M). Measurement design identical to the series: gate = 4
independent fresh-cold passes @15M node-exact on replay fields 4-8;
third = pinned third_impl.js A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). HARDENED and RESUME-SAFE. Any mismatch is
logged as PINHZ21_CONFLICT (finding), any WIN/LOSS disagreement is a
finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
