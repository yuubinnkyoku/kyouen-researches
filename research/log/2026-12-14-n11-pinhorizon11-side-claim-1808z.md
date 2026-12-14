# Claim (1808z): pin-horizon forward side batch 11 - r43783==r897, r35301==r877, r15161==r1670, r20678==r1072, r8060==r1866, r30029==r940

Eleventh batch of the 1530z pin-horizon series. Early discharge of six
more cheap future pin obligations from the 1515z dup-audit pin-horizon
decomposition (kit 454bcc55 / addendum 49d56e5a), selected as the
next-cheapest by partner gate node count among the not-yet-discharged
obligations (after batches 1-10 the 220-row obligation map is at 164
undischarged). This claim is published strictly BEFORE the batch-11
measurement starts (claim-before-measure). Each target row is the
UNMEASURED member of an exactly-2-member duplicate-key group of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`),
re-derived this session by exact string grep (per the 1731z
awk-precision erratum 83cf1608: integer keys beyond 2^53 are compared
as strings only). Partners are already measured by completed lanes;
the expected partner ledgers below were re-read this session from the
lane outputs on the knowledge mount and are pinned verbatim.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r43783 | r897 | 1152924322105393152:32 | 652702 | 83 | 19752 | 19749 (153rd) |
| r35301 | r877 | 1152922123082137608:32 | 588603 | 86 | 19721 | 19749 (153rd) |
| r15161 | r1670 | 1153202979583819776:16640 | 540634 | 80 | 16831 | 16008 (171st) |
| r20678 | r1072 | 1152921505143717889:1081344 | 903143 | 84 | 31065 | 30565 (160th) |
| r8060 | r1866 | 1188950301692919808:268435458 | 479976 | 90 | 13995 | 14295 (199th) |
| r30029 | r940 | 1152921573595021312:16 | 720942 | 86 | 22309 | 23482 (154th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r43783 (partner r897, 153rd-class19749 lane):
  gate `83,0,15000000,2,3010888`;
  third `5,83,83,2,3396714,2043545,1152924322105393152,32,clean,quads=95670,ttOverwrites=111186,memoPower=22`
- r35301 (partner r877, 153rd-class19749 lane):
  gate `86,0,15000000,2,3017043`;
  third `5,86,86,2,3439391,1966922,1152922123082137608,32,clean,quads=95670,ttOverwrites=114211,memoPower=22`
- r15161 (partner r1670, 171st-class16008 lane):
  gate `80,0,15000000,2,3021439`;
  third `5,80,80,2,3425194,2005469,1153202979583819776,16640,clean,quads=95670,ttOverwrites=113178,memoPower=22`
- r20678 (partner r1072, 160th-class30565 lane):
  gate `84,0,15000000,1,3033994`;
  third `5,84,84,1,3514485,1884007,1152921505143717889,1081344,clean,quads=95670,ttOverwrites=127735,memoPower=22`
- r8060 (partner r1866, 199th-class14295 lane):
  gate `90,0,15000000,2,3049614`;
  third `5,90,90,2,3475927,1977177,1188950301692919808,268435458,clean,quads=95670,ttOverwrites=112318,memoPower=22`
- r30029 (partner r940, 154th-class23482 lane):
  gate `86,0,15000000,2,3076858`;
  third `5,86,86,2,3511361,1990816,1152921573595021312,16,clean,quads=95670,ttOverwrites=132509,memoPower=22`

r20678 is expected WIN-form (result=1, matching its WIN-form partner
r1072); the other five are expected LOSS-form (result=2). Caps match
the partners' caps (15M/15M). Measurement design identical to the
series: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). HARDENED and
RESUME-SAFE. Any mismatch is logged as PINHZ11_CONFLICT (finding), any
WIN/LOSS disagreement is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
