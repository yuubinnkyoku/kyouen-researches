# Claim (1808z): pin-horizon forward side batch 13 - r40548==r2052, r21289==r1666, r40264==r2130, r32205==r1850, r18382==r2228, r7845==r1304

Thirteenth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation introduced in batch 12 (claim 5b95f633): all
duplicate-key groups of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
Cheapest six by partner gate node count among groups with exactly
one lane-measured member and far (non-host-era, row > 544)
unmeasured members, after batches 1-12. NOTE (disclosed): the
r1850 group (key 1152921504606847024:1040) has THREE members —
partner r1850 (measured) plus two unmeasured rows r32205 and
r44101; this batch discharges r32205 only, leaving r44101 as an
open obligation in the same group (its expected ledger is identical
to r32205's partner values). Host-era rows (<= 544) are excluded per
the 1515z map convention. This claim is published strictly BEFORE
the batch-13 measurement starts (claim-before-measure). Partners are
already measured by completed lanes; the expected partner ledgers
below were re-read this session from the lane outputs on the
knowledge mount and are pinned verbatim.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r40548 | r2052 | 1152921504675004416:33555456 | 732425 | 103 | 23962 | 22637 (210th) |
| r21289 | r1666 | 1154047404513705984:68723671040 | 540388 | 86 | 33071 | 16008 (171st) |
| r40264 | r2130 | 1152991873352073216:1090519040 | 706323 | 104 | 21857 | 23966 (215th) |
| r32205 | r1850 | 1152921504606847024:1040 | 435049 | 83 | 12692 | 14295 (199th) |
| r18382 | r2228 | 1153484454560268320:2129920 | 144958 | 98 | 14497 | 6203 (173rd) |
| r7845 | r1304 | 1152921779484819456:1040 | 274117 | 90 | 11735 | 8956 (165th) |

Five groups are exactly-2-member; the r1850 group is 3-member
(r1850 measured + r32205 + r44101 unmeasured; only r32205 is
discharged here). Expected gate (replay fields 4-8, 4/4 node-exact
@15M) and third (fields 3-8,10- @15M, A/B pair-identical), pinned
verbatim from the partner lane outputs:

- r40548 (partner r2052, 210th-class22637 lane):
  gate `103,0,15000000,2,3398871`;
  third `5,103,103,2,3895067,2157619,1152921504675004416,33555456,clean,quads=95670,ttOverwrites=246964,memoPower=22`
- r21289 (partner r1666, 171st-class16008 lane):
  gate `86,0,15000000,1,3463676`;
  third `5,86,86,1,4014609,2137290,1154047404513705984,68723671040,clean,quads=95670,ttOverwrites=296547,memoPower=22`
- r40264 (partner r2130, 215th-class23966 lane):
  gate `104,0,15000000,2,3478306`;
  third `5,104,104,2,3971342,2283532,1152991873352073216,1090519040,clean,quads=95670,ttOverwrites=276837,memoPower=22`
- r32205 (partner r1850, 199th-class14295 lane):
  gate `83,0,15000000,2,3489732`;
  third `5,83,83,2,3968630,2299380,1152921504606847024,1040,clean,quads=95670,ttOverwrites=278015,memoPower=22`
- r18382 (partner r2228, 173rd-class6203 lane):
  gate `98,0,15000000,2,3499677`;
  third `5,98,98,2,3997186,2324991,1153484454560268320,2129920,clean,quads=95670,ttOverwrites=281977,memoPower=22`
- r7845 (partner r1304, 165th-class8956 lane):
  gate `90,0,15000000,2,3532407`;
  third `5,90,90,2,4054790,2276813,1152921779484819456,1040,clean,quads=95670,ttOverwrites=319965,memoPower=22`

r21289 is expected WIN-form (result=1, matching its WIN-form partner
r1666); the other five are expected LOSS-form (result=2). Caps match
the partners' caps (15M/15M). Measurement design identical to the
series: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). HARDENED and
RESUME-SAFE. Any mismatch is logged as PINHZ13_CONFLICT (finding),
any WIN/LOSS disagreement is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
