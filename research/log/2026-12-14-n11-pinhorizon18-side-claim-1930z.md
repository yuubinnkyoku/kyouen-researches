# Claim (1930z): pin-horizon forward side batch 18 - r54530==r2132, r12016==r1007, r54242==r2165, r14400==r1793, r7569==r1292, r18015==r1514

Eighteenth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633, batch 13 claim
a02af213e, batch 14 claim d3436822e, batch 15/16/17 claims by the
1915z session): all duplicate-key groups of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
This session re-dumped the mount ledger with the published dumper
convention (batch 12-17 protocol; r<N>.done + r<N>.esc.done +
r<N>.third.done, _n11* dirs only, 2,995 dirs walked 19:51-20:16Z,
3,079 rows with measurements vs 2,886 at the 1515z audit snapshot)
and re-derived the obligation set from scratch: 3,597 dup groups, 309
groups with a complete member, 114 open obligation rows after
excluding the batch 15/16/17 claimed rows (excluded by claim commits:
batch 15 r29658/r53767/r7852/r28318/r54536/r41116, batch 16
r19133/r52025/r10122/r30042/r40281/r15916, batch 17
r16510/r5721/r16820/r23954/r48476/r18695). Cheapest six rows by
partner gate node count among groups whose only complete-lane-ledger
member (gate 4/4 node-exact AND third A/B pair-identical at a common
cap) is the partner and which have far (non-host-era, row > 544)
unmeasured members. Host-era rows (<= 544) are excluded per the 1515z
map convention. This claim is published strictly BEFORE the batch-18
measurement starts (claim-before-measure). Partners are already
measured by completed lanes; the expected partner ledgers below were
re-read this session from the lane outputs on the knowledge mount and
are pinned verbatim (4-pass gate agreement and third A/B pair
identity re-verified per partner this session).

All six groups are exactly-2-member (exact string grep on the pinned
worklist, integer keys beyond 2^53 compared as strings only per the
1731z erratum). All six row classes are UNSTAGED (no lane directory
exists for any of classes 22095/26565/23965/14204/5995/12200,
machine-checked this session), so these rows are genuine far-future
lane obligations.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r54530 | r2132 | 1157425104234222080:268435456 | 714250 | 110 | 22095 | 23966 (215th) |
| r12016 | r1007 | 1152921573326458880:8 | 809985 | 82 | 26565 | 25835 (156th) |
| r54242 | r2165 | 1157425104234221570:268435456 | 763392 | 107 | 23965 | 23966 (215th) |
| r14400 | r1793 | 1152921504606912544:4100 | 349582 | 94 | 14204 | 11641 (174th) |
| r7569 | r1292 | 1153484729438175232:1040 | 199064 | 82 | 5995 | 8956 (165th) |
| r18015 | r1514 | 1152921504615235584:33554435 | 350036 | 96 | 12200 | 14743 (169th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r54530 (partner r2132, 215th-class23966 lane):
  gate `110,0,15000000,2,4082754`;
  third `5,110,110,2,4714152,2585721,1157425104234222080,268435456,clean,quads=95670,ttOverwrites=701722,memoPower=22`
- r12016 (partner r1007, 156th-class25835 lane):
  gate `82,0,15000000,1,4121324`;
  third `5,82,82,1,4785229,2538779,1152921573326458880,8,clean,quads=95670,ttOverwrites=762202,memoPower=22`
- r54242 (partner r2165, 215th-class23966 lane):
  gate `107,0,15000000,2,4253373`;
  third `5,107,107,2,4953952,2684160,1157425104234221570,268435456,clean,quads=95670,ttOverwrites=888205,memoPower=22`
- r14400 (partner r1793, 174th-class11641 lane):
  gate `94,0,15000000,2,4278323`;
  third `5,94,94,2,4995118,2700217,1152921504606912544,4100,clean,quads=95670,ttOverwrites=936395,memoPower=22`
- r7569 (partner r1292, 165th-class8956 lane):
  gate `82,0,15000000,1,4296620`;
  third `5,82,82,1,4902153,2868943,1153484729438175232,1040,clean,quads=95670,ttOverwrites=848808,memoPower=22`
- r18015 (partner r1514, 169th-class14743 lane):
  gate `96,0,15000000,2,4299041`;
  third `5,96,96,2,5003428,2697935,1152921504615235584,33554435,clean,quads=95670,ttOverwrites=926633,memoPower=22`

r12016 and r7569 are expected WIN-form (result=1, matching their
WIN-form partners r1007 and r1292); the other four are expected
LOSS-form (result=2). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields 1-8,10-
(wallS excluded). HARDENED and RESUME-SAFE. Any mismatch is logged as
PINHZ18_CONFLICT (finding), any WIN/LOSS disagreement is a finding,
never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
