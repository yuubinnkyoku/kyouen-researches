# Claim (1915z): pin-horizon forward side batch 17 - r16510==r1646, r5721==r1491, r16820==r1641, r23954==r959, r48476==r2068, r18695==r2183

Seventeenth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation introduced in batch 12 (claim 5b95f633): all
duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
Cheapest six by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-16.
Host-era rows (<= 544) are excluded per the 1515z map convention.

RE-DERIVATION SNAPSHOT (disclosed): re-derived this session after
the batch-16 publication (kit 6f5cfb0bc + 8a4a431cc). Current
count: 122 qualifying groups / 130 far unmeasured rows (129/137 at
the batch-16 claim minus the 6 discharged there, minus one further
group/row change from parallel-session activity). This claim is
published strictly BEFORE the batch-17 measurement starts
(claim-before-measure). Partners are already measured by completed
lanes; the expected partner ledgers below were re-read this session
from the lane outputs on the knowledge mount and are pinned
verbatim.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r16510 | r1646 | 1153203048303296512:16384 | 539445 | 80 | 30255 | 16008 (171st) |
| r5721 | r1491 | 1154047404513755136:65 | 401824 | 88 | 11598 | 11490 (168th) |
| r16820 | r1641 | 1153202979600596992:16384 | 539060 | 84 | 32892 | 16008 (171st) |
| r23954 | r959 | 1152921573594759168:1040 | 754614 | 87 | 23777 | 23482 (154th) |
| r48476 | r2068 | 1153062242162311168:66560 | 656735 | 93 | 20080 | 23960 (212th) |
| r18695 | r2183 | 1297071877054791680:10 | 49179 | 98 | 14767 | 1016 (172nd) |

All six groups are exactly-2-member (verified by exact string grep on
the pinned worklist this session). Expected gate (replay fields 4-8,
4/4 node-exact @15M) and third (fields 3-8,10- @15M, A/B
pair-identical), pinned verbatim from the partner lane outputs:

- r16510 (partner r1646, 171st-class16008 lane):
  gate `80,0,15000000,1,3933301`;
  third `5,80,80,1,4498009,2541053,1153203048303296512,16384,clean,quads=95670,ttOverwrites=570658,memoPower=22`
- r5721 (partner r1491, 168th-class11490 lane):
  gate `88,0,15000000,2,3952442`;
  third `5,88,88,2,4482609,2555599,1154047404513755136,65,clean,quads=95670,ttOverwrites=562404,memoPower=22`
- r16820 (partner r1641, 171st-class16008 lane):
  gate `84,0,15000000,2,3972992`;
  third `5,84,84,2,4596850,2548016,1153202979600596992,16384,clean,quads=95670,ttOverwrites=639287,memoPower=22`
- r23954 (partner r959, 154th-class23482 lane):
  gate `87,0,15000000,2,3994293`;
  third `5,87,87,2,4533755,2698688,1152921573594759168,1040,clean,quads=95670,ttOverwrites=585549,memoPower=22`
- r48476 (partner r2068, 212th-class23960 lane):
  gate `93,0,15000000,2,4027981`;
  third `5,93,93,2,4583828,2647468,1153062242162311168,66560,clean,quads=95670,ttOverwrites=620372,memoPower=22`
- r18695 (partner r2183, 172nd-class1016 lane):
  gate `98,0,15000000,2,4032800`;
  third `5,98,98,2,4627637,2610752,1297071877054791680,10,clean,quads=95670,ttOverwrites=649760,memoPower=22`

r16510 is expected WIN-form (result=1, matching its WIN-form partner
r1646); the other five are expected LOSS-form (result=2). NOTE
(disclosed): r23954's partner r959 was measured by the
154th-class23482 lane, which is also the source lane of the pinned
worklist itself; its ledger is complete (gate 4/4 node-exact + third
A/B pair-identical, re-verified from raw files this session). Caps
match the partners' caps (15M/15M). Measurement design identical to
the series: gate = 4 independent fresh-cold passes @15M node-exact
on replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). HARDENED and
RESUME-SAFE. Any mismatch is logged as PINHZ17_CONFLICT (finding),
any WIN/LOSS disagreement is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).