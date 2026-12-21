# Claim (1915z): pin-horizon forward side batch 14 - r30315==r2759, r44101==r1850, r30812==r2125, r27706==r1862, r52561==r2162, r30513==r2231

Fourteenth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation introduced in batch 12 (claim 5b95f633) and continued in
batch 13 (claim a02af213e): all duplicate-key groups of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
Cheapest six by partner gate node count among groups whose only
complete-lane-ledger member is the partner (gate 4/4 node-exact AND
third A/B pair-identical at a common cap) and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-13
(batch-13 rows r40548/r21289/r40264/r32205/r18382/r7845 excluded as
measured via the batch-13 bank). Host-era rows (<= 544) are excluded
per the 1515z map convention. This claim is published strictly BEFORE
the batch-14 measurement starts (claim-before-measure). Partners are
already measured by completed lanes; the expected partner ledgers
below were re-read this session from the lane outputs on the
knowledge mount and are pinned verbatim.

Group-structure disclosures (both 3-member groups):

- The r2759 group (key `1152922604118474784:70368744177666`) has
  THREE members: r585 (143rd gate lane, GATE-ONLY ledger: 4/4
  node-exact WIN(1) @3,172,022 @15M, no third files - the 143rd lane
  was a gate battery), r2759 (218th-class14171 lane, complete gate+third
  ledger, pinned below as partner), and r30315 (unmeasured). The two
  existing gate contexts agree node-exactly; r30315's measurement adds
  a third independent gate context plus a second third-implementation
  context for this group.
- The r1850 group (key `1152921504606847024:1040`) has THREE members:
  partner r1850 (199th-class14295 lane), r32205 (measured in batch 13,
  bank `n11-pinhorizon13-side-1808z`, node-exact vs r1850), and
  r44101 (unmeasured, discharged here). Expected ledger identical to
  r32205's partner values (as disclosed in the batch-13 claim).

The other four groups are exactly-2-member.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r30315 | r2759 | 1152922604118474784:70368744177666 | 473576 | 82 | 13804 | 14171 (218th) |
| r44101 | r1850 | 1152921504606847024:1040 | 435049 | 83 | 12718 | 14295 (199th) |
| r30812 | r2125 | 1157425108529188864:268435456 | 690739 | 101 | 21470 | 23966 (215th) |
| r27706 | r1862 | 1152921538966585376:1040 | 472087 | 83 | 13724 | 14295 (199th) |
| r52561 | r2162 | 1157425104234221572:268435456 | 763380 | 103 | 23961 | 23966 (215th) |
| r30513 | r2231 | 1153484454560276480:2129920 | 157537 | 91 | 4255 | 6203 (173rd) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs (re-read from raws this session, 4-pass agreement
and third pair identity re-verified per partner):

- r30315 (partner r2759, 218th-class14171 lane):
  gate `82,0,15000000,1,3172022`;
  third `5,82,82,1,3628170,2069241,1152922604118474784,70368744177666,clean,quads=95670,ttOverwrites=160768,memoPower=22`
- r44101 (partner r1850, 199th-class14295 lane):
  gate `83,0,15000000,2,3489732`;
  third `5,83,83,2,3968630,2299380,1152921504606847024,1040,clean,quads=95670,ttOverwrites=278015,memoPower=22`
- r30812 (partner r2125, 215th-class23966 lane):
  gate `101,0,15000000,2,3570379`;
  third `5,101,101,2,4095553,2335309,1157425108529188864,268435456,clean,quads=95670,ttOverwrites=325859,memoPower=22`
- r27706 (partner r1862, 199th-class14295 lane):
  gate `83,0,15000000,2,3613779`;
  third `5,83,83,2,4126393,2363456,1152921538966585376,1040,clean,quads=95670,ttOverwrites=356084,memoPower=22`
- r52561 (partner r2162, 215th-class23966 lane):
  gate `103,0,15000000,2,3631290`;
  third `5,103,103,2,4166669,2348820,1157425104234221572,268435456,clean,quads=95670,ttOverwrites=365491,memoPower=22`
- r30513 (partner r2231, 173rd-class6203 lane):
  gate `91,0,15000000,2,3684110`;
  third `5,91,91,2,4191523,2419665,1153484454560276480,2129920,clean,quads=95670,ttOverwrites=375985,memoPower=22`

r30315 is expected WIN-form (result=1, matching its WIN-form partner
r2759 and the r585 gate battery value); the other five are expected
LOSS-form (result=2). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields 1-8,10-
(wallS excluded). HARDENED and RESUME-SAFE. Any mismatch is logged as
PINHZ14_CONFLICT (finding), any WIN/LOSS disagreement is a finding,
never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
