# Claim (2050z): pin-horizon forward side batch 23 - r63269==r1796, r20991==r1044, r31036==r850, r9383==r1186, r56398==r2021, r54408==r2036

Twenty-third batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633 through batch 18 claim
34f05b78c, batch 19/21 by the 2010z session, batch 20 by the 1930z
session, batch 22 claim 879798eba + kit by this 2050z session):
all duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against this session's fresh mount ledger walk
(20:33-20:41Z, 3,100 measured rows, 3,597 dup groups, 100 qualifying
groups / 107 open rows after excluding the batch 17/18/19/20 claimed
rows). Cheapest six rows by partner gate node count among groups
whose only complete-lane-ledger member (gate 4/4 node-exact AND
third A/B pair-identical at a common cap, re-verified from raw files
this session per partner) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after excluding all
claimed rows through batch 22 (batch 21 rows via claim 57ec7316d,
batch 22 rows via claim 879798eba). Host-era rows (<= 544) are
excluded per the 1515z map convention. This claim is published
strictly BEFORE the batch-23 measurement starts
(claim-before-measure). Partners are already measured by completed
lanes; the expected partner ledgers below were re-read this session
from the lane outputs on the knowledge mount and are pinned verbatim
(4-pass gate agreement and third A/B pair identity re-verified per
partner this session).

All six groups are exactly-2-member (exact string key match on the
pinned worklist, integer keys beyond 2^53 compared as strings only
per the 1731z erratum). All six row classes are UNSTAGED (no lane
directory exists for any of classes
10297/31894/16872/9478/21934/23283, machine-checked this session),
so these rows are genuine far-future lane obligations.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r63269 | r1796 | 1152921504606920704:4100 | 360638 | 93 | 10297 | 11641 (174th) |
| r20991 | r1044 | 1152923772349579265:134217728 | 887233 | 90 | 31894 | 30565 (160th) |
| r31036 | r850 | 1152922054362791936:288 | 560444 | 83 | 16872 | 16901 (153rd) |
| r9383 | r1186 | 5764607523034235905:70368744177664 | 228198 | 94 | 9478 | 34948 (163rd) |
| r56398 | r2021 | 1152921504875286530:16 | 707420 | 105 | 21934 | 22637 (210th) |
| r54408 | r2036 | 1152930300968308736:16 | 731381 | 108 | 23283 | 22637 (210th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r63269 (partner r1796, 174th-class11641 lane):
  gate `93,0,15000000,2,5004061`;
  third `5,93,93,2,5821437,3154415,1152921504606920704,4100,clean,quads=95670,ttOverwrites=1656289,memoPower=22`
- r20991 (partner r1044, 160th-class30565 lane):
  gate `90,0,15000000,1,5052378`;
  third `5,90,90,1,5877013,3224038,1152923772349579265,134217728,clean,quads=95670,ttOverwrites=1709402,memoPower=22`
- r31036 (partner r850, 153rd-class16901 lane):
  gate `83,0,15000000,2,5193883`;
  third `5,83,83,2,5982489,3416901,1152922054362791936,288,clean,quads=95670,ttOverwrites=1814163,memoPower=22`
- r9383 (partner r1186, 163rd-class34948 lane):
  gate `94,0,15000000,2,5194528`;
  third `5,94,94,2,6066267,3330676,5764607523034235905,70368744177664,clean,quads=95670,ttOverwrites=1889855,memoPower=22`
- r56398 (partner r2021, 210th-class22637 lane):
  gate `105,0,15000000,2,5263762`;
  third `5,105,105,2,6096851,3297559,1152921504875286530,16,clean,quads=95670,ttOverwrites=1918907,memoPower=22`
- r54408 (partner r2036, 210th-class22637 lane):
  gate `108,0,15000000,2,5310572`;
  third `5,108,108,2,6295899,3299737,1152930300968308736,16,clean,quads=95670,ttOverwrites=2112377,memoPower=22`

r20991 is expected WIN-form (result=1, matching its WIN-form partner
r1044); the other five rows are expected LOSS-form (result=2). Caps
match the partners' caps (15M/15M). Measurement design identical to
the series: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). HARDENED and
RESUME-SAFE. Any mismatch is logged as PINHZ23_CONFLICT (finding),
any WIN/LOSS disagreement is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
