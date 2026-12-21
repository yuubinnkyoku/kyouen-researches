# Claim (1930z): pin-horizon forward side batch 20 - r20952==r755, r3777==r1494, r44499==r1810, r16042==r1018, r20760==r741, r52518==r2053

Twentieth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633 through batch 19
claim by the 2010z session). Selection basis: the obligation set was
re-derived this session from primary sources -- the knowledge-mount
measurement ledger re-dumped with the published dumper convention
(r<N>.done + r<N>.esc.done + r<N>.third.done, _n11* dirs only,
2,995 dirs walked 19:51-20:16Z, 3,079 rows with measurements) crossed
against all duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608). Cheapest six rows by partner gate node count among groups
whose only complete-lane-ledger member (gate 4/4 node-exact AND third
A/B pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after excluding all
claimed rows through batch 19 (batch 15 r29658/r53767/r7852/r28318/
r54536/r41116, batch 16 r19133/r52025/r10122/r30042/r40281/r15916,
batch 17 r16510/r5721/r16820/r23954/r48476/r18695, batch 18
r54530/r12016/r54242/r14400/r7569/r18015, batch 19
r19101/r43320/r52844/r36059/r53988/r42089/r55470 -- excluded by
their claim commits). Host-era rows (<= 544) are excluded per the
1515z map convention. This claim is published strictly BEFORE the
batch-20 measurement starts (claim-before-measure). Partners are
already measured by completed lanes; the expected partner ledgers
below were re-read this session from the lane outputs on the
knowledge mount and are pinned verbatim (4-pass gate agreement and
third A/B pair identity re-verified per partner this session).

All six groups are exactly-2-member (exact string grep on the pinned
worklist, integer keys beyond 2^53 compared as strings only per the
1731z erratum). All six row classes are UNSTAGED (no lane directory
exists for any of classes 31896/11602/11399/26886/31388/23961,
machine-checked this session), so these rows are genuine far-future
lane obligations.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r20952 | r755 | 1152921538967633920:2214592512 | 924795 | 86 | 31896 | 31600 (150th) |
| r3777 | r1494 | 1154047404513755136:65537 | 401827 | 76 | 11602 | 11490 (168th) |
| r44499 | r1810 | 1152991873351090176:4100 | 398621 | 89 | 11399 | 11641 (174th) |
| r16042 | r1018 | 1152921504607928320:68719478784 | 810377 | 88 | 26886 | 25835 (156th) |
| r20760 | r741 | 1152921505160499200:32768 | 920881 | 88 | 31388 | 31600 (150th) |
| r52518 | r2053 | 1152921504675004416:16778240 | 732426 | 104 | 23961 | 22637 (210th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r20952 (partner r755, 150th-class31600 lane):
  gate `86,0,15000000,1,4504100`;
  third `5,86,86,1,5178446,2886466,1152921538967633920,2214592512,clean,quads=95670,ttOverwrites=1071615,memoPower=22`
- r3777 (partner r1494, 168th-class11490 lane):
  gate `76,0,15000000,2,4511925`;
  third `5,76,76,2,5166579,2996604,1154047404513755136,65537,clean,quads=95670,ttOverwrites=1074436,memoPower=22`
- r44499 (partner r1810, 174th-class11641 lane):
  gate `89,0,15000000,2,4520930`;
  third `5,89,89,2,5214543,2888212,1152991873351090176,4100,clean,quads=95670,ttOverwrites=1109506,memoPower=22`
- r16042 (partner r1018, 156th-class25835 lane):
  gate `88,0,15000000,1,4550758`;
  third `5,88,88,1,5322940,2801576,1152921504607928320,68719478784,clean,quads=95670,ttOverwrites=1199608,memoPower=22`
- r20760 (partner r741, 150th-class31600 lane):
  gate `88,0,15000000,2,4552030`;
  third `5,88,88,2,5328993,3000570,1152921505160499200,32768,clean,quads=95670,ttOverwrites=1205240,memoPower=22`
- r52518 (partner r2053, 210th-class22637 lane):
  gate `104,0,15000000,2,4553364`;
  third `5,104,104,2,5402533,2989541,1152921504675004416,16778240,clean,quads=95670,ttOverwrites=1272878,memoPower=22`

r20952 and r16042 are expected WIN-form (result=1, matching their
WIN-form partners r755 and r1018); the other four are expected
LOSS-form (result=2). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields 1-8,10-
(wallS excluded). HARDENED and RESUME-SAFE. Any mismatch is logged as
PINHZ20_CONFLICT (finding), any WIN/LOSS disagreement is a finding,
never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
