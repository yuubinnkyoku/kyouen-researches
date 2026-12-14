# Claim (2010z): pin-horizon forward side batch 24 - r22674==r1578, r54435==r2149, r46456==r743, r8558==r1669, r54504==r2022, r9793==r760

Twenty-fourth batch of the 1530z pin-horizon series. Early
discharge of six more cheap future pin obligations, continuing
the primary-source re-derivation protocol (batch 12 claim 5b95f633
through batch 20 claim 0dc4b63a9, batch 19/21 by this 2010z
session, batch 22/23 by the 2050z session, batch 17 orphan-reclaim
published by this session): all duplicate-key groups of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against this session's whole-mount done-marker
index (20:17-20:21Z walk, 6,899 marker files; candidate pool
re-derived 20:32Z, 96 qualifying groups / 100 far unmeasured rows
after batch 17-20 exclusions). Cheapest six rows by partner gate
node count among groups whose only complete-lane-ledger member
(gate 4/4 node-exact AND third A/B pair-identical at a common cap,
re-verified from raw files this session per partner) is the
partner and which have far (non-host-era, row > 544) unmeasured
members, after excluding ALL claimed rows through batch 23 (batch
21 claim 57ec7316, batch 22 claim 879798eba, batch 23 claim
f6d5f42550). Host-era rows (<= 544) are excluded per the 1515z map
convention. This claim is published strictly BEFORE the batch-24
measurement starts (claim-before-measure). Partners are already
measured by completed lanes; the expected partner ledgers below
were re-read this session from the lane outputs on the knowledge
mount and are pinned verbatim (4-pass gate agreement and third A/B
pair identity re-verified per partner this session).

All six groups are exactly-2-member (exact string key match on
the pinned worklist, integer keys beyond 2^53 compared as strings
only per the 1731z erratum). All six row classes are UNSTAGED (no
lane directory exists for any of classes
34812/23283/31603/30583/22095/6166, machine-checked this session),
so these rows are genuine far-future lane obligations.

NOTE (disclosed): r54435's row class 23283 is the same unstaged
class as batch 23's r54408 (claimed by the 2050z session, in
measurement), but a different dup group and partner lane
(r2149, 215th-class23966 vs r2036, 210th-class22637) — disclosed
to prevent class-level double counting.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r22674 | r1578 | 1153202979583561984:16777216 | 518724 | 82 | 34812 | 15453 (170th) |
| r54435 | r2149 | 1157425104234221696:268435456 | 749592 | 110 | 23283 | 23966 (215th) |
| r46456 | r743 | 1152921507307978752:32768 | 922913 | 80 | 31603 | 31600 (150th) |
| r8558 | r1669 | 1153202979583819776:1064960 | 540560 | 86 | 30583 | 16008 (171st) |
| r54504 | r2022 | 1152921504877383680:16 | 712715 | 103 | 22095 | 22637 (210th) |
| r9793 | r760 | 1152925919833292800:128 | 219586 | 86 | 6166 | 10968 (153rd) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from
the partner lane outputs:

- r22674 (partner r1578, 170th-class15453 lane):
  gate `82,0,15000000,2,5342188`;
  third `5,82,82,2,6210000,3424881,1153202979583561984,16777216,clean,quads=95670,ttOverwrites=2027737,memoPower=22`
- r54435 (partner r2149, 215th-class23966 lane):
  gate `110,0,15000000,2,5374574`;
  third `5,110,110,2,6281385,3366776,1157425104234221696,268435456,clean,quads=95670,ttOverwrites=2098640,memoPower=22`
- r46456 (partner r743, 150th-class31600 lane):
  gate `80,0,15000000,1,5380894`;
  third `5,80,80,1,6224979,3464085,1152921507307978752,32768,clean,quads=95670,ttOverwrites=2042544,memoPower=22`
- r8558 (partner r1669, 171st-class16008 lane):
  gate `86,0,15000000,1,5508262`;
  third `5,86,86,1,6392886,3617515,1153202979583819776,1064960,clean,quads=95670,ttOverwrites=2209325,memoPower=22`
- r54504 (partner r2022, 210th-class22637 lane):
  gate `103,0,15000000,2,5551392`;
  third `5,103,103,2,6459131,3461084,1152921504877383680,16,clean,quads=95670,ttOverwrites=2271350,memoPower=22`
- r9793 (partner r760, 153rd-class10968 lane):
  gate `86,0,15000000,2,5593896`;
  third `5,86,86,2,6440694,3632245,1152925919833292800,128,clean,quads=95670,ttOverwrites=2256892,memoPower=22`

r46456 and r8558 are expected WIN-form (result=1, matching their
WIN-form partners r743 and r1669); the other four are expected
LOSS-form (result=2). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). HARDENED and RESUME-SAFE. Any mismatch
is logged as PINHZ24_CONFLICT (finding), any WIN/LOSS disagreement
is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
