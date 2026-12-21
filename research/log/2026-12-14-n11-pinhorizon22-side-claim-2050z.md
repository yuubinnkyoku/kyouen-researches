# Claim (2050z): pin-horizon forward side batch 22 - r31459==r2120, r30783==r2016, r49556==r1797, r9319==r1184, r54074==r2015, r28794==r1917

Twenty-second batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633 through batch 18 claim
34f05b78c, batch 19/21 claims by the 2010z session, batch 20 claim
0dc4b63a9 by the 1930z session): all duplicate-key groups of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers on the
knowledge mount. This session walked the mount for done-markers
(`r<N>.done`, `r<N>.esc.done`, `r<N>.third.done`, 20:33-20:41Z: 6,242
marker files under `_n11*` dirs plus 75 markers in non-`_n11*` dirs,
all of whose rows were already in the `_n11*` ledger; 3,100 distinct
rows with measurements) and re-derived the obligation set from
scratch: 3,597 dup groups (string keys, matching the 1930z batch-18
and 2010z batch-19 snapshots), 100 qualifying groups / 107 open far
unmeasured rows after excluding the batch 17/18/19/20 claimed rows
(excluded by claim commits). Cheapest six rows by partner gate node
count among groups whose only complete-lane-ledger member (gate 4/4
node-exact AND third A/B pair-identical at a common cap, re-verified
from raw files this session per partner) is the partner and which
have far (non-host-era, row > 544) unmeasured members. Host-era rows
(<= 544) are excluded per the 1515z map convention.

SELECTION CONVERGENCE DISCLOSED: this session's independent
re-derivation completed BEFORE the 2010z batch-21 claim (57ec7316d,
20:47:37Z) was visible, and its six cheapest rows were IDENTICAL to
the batch-21 rows (r56685/r11440/r54020/r5603/r11366/r13027, partner
gate nodes 4,558,224-4,707,540) -- a two-context confirmation of the
selection basis from two independent ledger walks. This session yields
batch 21 to the earlier claim and claims the NEXT six cheapest rows
(partner gate nodes 4,793,605-4,948,713). The batch-21 rows are
excluded here by their claim commit.

ERRATUM NEAR-MISS DISCLOSED: an ad-hoc group-size check with
`awk -v lo=...` numeric comparison re-hit the 1731z awk-precision
erratum live (it spuriously matched 4 worklist rows whose lo values
differ from the key only in digits beyond 2^53 precision). Caught by
cross-checking against the exact-string-key group table; every group
size below was re-verified by exact string key comparison only.

This claim is published strictly BEFORE the batch-22 measurement
starts (claim-before-measure). Partners are already measured by
completed lanes; the expected partner ledgers below were re-read this
session from the lane outputs on the knowledge mount and are pinned
verbatim (4-pass gate agreement and third A/B pair identity
re-verified per partner this session).

All six groups are exactly-2-member (exact string key match on the
pinned worklist, integer keys beyond 2^53 compared as strings only
per the 1731z erratum). All six row classes are UNSTAGED (no lane
directory exists for any of classes
20175/21470/10355/6518/21387/13708, machine-checked this session), so
these rows are genuine far-future lane obligations.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r31459 | r2120 | 1157425241673175040:268435456 | 605303 | 97 | 20175 | 23966 (215th) |
| r30783 | r2016 | 1152921504875286784:16 | 689198 | 97 | 21470 | 22637 (210th) |
| r49556 | r1797 | 1152921504606928896:4100 | 364048 | 91 | 10355 | 11641 (174th) |
| r9319 | r1184 | 3458764513820541953:70368744177664 | 119745 | 94 | 6518 | 34948 (163rd) |
| r54074 | r2015 | 1152921504875287040:16 | 685766 | 106 | 21387 | 22637 (210th) |
| r28794 | r1917 | 1152921538966585376:544 | 472284 | 88 | 13708 | 14338 (205th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r31459 (partner r2120, 215th-class23966 lane):
  gate `97,0,15000000,2,4793605`;
  third `5,97,97,2,5502047,3111994,1157425241673175040,268435456,clean,quads=95670,ttOverwrites=1359771,memoPower=22`
- r30783 (partner r2016, 210th-class22637 lane):
  gate `97,0,15000000,2,4799170`;
  third `5,97,97,2,5556866,3092834,1152921504875286784,16,clean,quads=95670,ttOverwrites=1407727,memoPower=22`
- r49556 (partner r1797, 174th-class11641 lane):
  gate `91,0,15000000,2,4812101`;
  third `5,91,91,2,5587964,3042721,1152921504606928896,4100,clean,quads=95670,ttOverwrites=1439901,memoPower=22`
- r9319 (partner r1184, 163rd-class34948 lane):
  gate `94,0,15000000,2,4893862`;
  third `5,94,94,2,5767001,3181444,3458764513820541953,70368744177664,clean,quads=95670,ttOverwrites=1599262,memoPower=22`
- r54074 (partner r2015, 210th-class22637 lane):
  gate `106,0,15000000,2,4897983`;
  third `5,106,106,2,5702443,3083402,1152921504875287040,16,clean,quads=95670,ttOverwrites=1540735,memoPower=22`
- r28794 (partner r1917, 205th-class14338 lane):
  gate `88,0,15000000,2,4948713`;
  third `5,88,88,2,5708334,3157915,1152921538966585376,544,clean,quads=95670,ttOverwrites=1553663,memoPower=22`

All six rows are expected LOSS-form (result=2, matching their
LOSS-form partners). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third = pinned
third_impl.js A/B pair @15M node-identical on fields 1-8,10- (wallS
excluded). HARDENED and RESUME-SAFE. Any mismatch is logged as
PINHZ22_CONFLICT (finding), any WIN/LOSS disagreement is a finding,
never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
