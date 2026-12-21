# Claim (2010z): pin-horizon forward side batch 19 - r19101==r710, r43320==r1647, r52844==r1903, r36059==r2150, r53988==r2042, r42089==r2260, r55470==r2260

Nineteenth batch of the 1530z pin-horizon series. Early discharge of
seven cheap future pin obligations across six groups, continuing the
primary-source re-derivation protocol (batch 12 claim 5b95f633,
batch 13 claim a02af213e, batch 14 claim d3436822e, batch 15/16/17
claims by the 1915z session, batch 18 claim 34f05b78c by the 1930z
session): all duplicate-key groups of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers on
the knowledge mount. This session walked the whole mount for
done-markers (`r<N>.done`, `r<N>.esc.done`, `r<N>.third.done`,
20:17-20:21Z, 6,899 marker files, all `_n11*` and bank directories)
and re-derived the obligation set from scratch: 3,597 dup groups
(string keys, matching the 1930z batch-18 snapshot), 113 qualifying
groups / 121 far unmeasured rows before claim exclusions, 96
qualifying groups / 100 far unmeasured rows after excluding the
batch 17 (r16510/r5721/r16820/r23954/r48476/r18695) and batch 18
(r54530/r12016/r54242/r14400/r7569/r18015) claimed rows. Cheapest
six groups by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap, re-verified from raw files this
session per partner) is the partner and which have far
(non-host-era, row > 544) unmeasured members. Host-era rows
(<= 544) are excluded per the 1515z map convention. This claim is
published strictly BEFORE the batch-19 measurement starts
(claim-before-measure). Partners are already measured by completed
lanes; the expected partner ledgers below were re-read this session
from the lane outputs on the knowledge mount and are pinned
verbatim.

GROUP DISCLOSURE: the r2260 group is exactly-3-member (r2260
complete lane ledger + r42089 + r55470 both unmeasured). BOTH
unmeasured members are discharged here, closing the group in one
batch (batch-15 r718 precedent, claim 5eded3952): both members carry
the identical expected partner ledger, so closing the group now is
strictly cheaper than leaving a one-row obligation behind. The other
five groups are exactly-2-member (verified by exact string grep on
the pinned worklist this session). All seven row classes are
UNSTAGED (no lane directory exists for any of classes
16457/15964/12528/23337/23737/6168/6197, machine-checked this
session), so these rows are genuine far-future lane obligations.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r19101 | r710 | 1153202980137205760:32768 | 546669 | 86 | 16457 | 31600 (150th) |
| r43320 | r1647 | 1153203117022773248:16384 | 539493 | 80 | 15964 | 16008 (171st) |
| r52844 | r1903 | 1152921504606847012:544 | 427100 | 95 | 12528 | 14338 (205th) |
| r36059 | r2150 | 1157425104234483712:268435456 | 750897 | 101 | 23337 | 23966 (215th) |
| r53988 | r2042 | 1161928704130027520:16 | 731871 | 108 | 23737 | 22637 (210th) |
| r42089 | r2260 | 1152923737989842944:128 | 219806 | 92 | 6168 | 6203 (173rd) |
| r55470 | r2260 | 1152923737989842944:128 | 219806 | 92 | 6197 | 6203 (173rd) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r19101 (partner r710, 150th-class31600 lane):
  gate `86,0,15000000,1,4307987`;
  third `5,86,86,1,4983248,2720610,1153202980137205760,32768,clean,quads=95670,ttOverwrites=908059,memoPower=22`
- r43320 (partner r1647, 171st-class16008 lane):
  gate `80,0,15000000,2,4333666`;
  third `5,80,80,2,4970839,2751813,1153203117022773248,16384,clean,quads=95670,ttOverwrites=914060,memoPower=22`
- r52844 (partner r1903, 205th-class14338 lane):
  gate `95,0,15000000,2,4343376`;
  third `5,95,95,2,5062461,2773485,1152921504606847012,544,clean,quads=95670,ttOverwrites=983585,memoPower=22`
- r36059 (partner r2150, 215th-class23966 lane):
  gate `101,0,15000000,2,4378513`;
  third `5,101,101,2,5081829,2770756,1157425104234483712,268435456,clean,quads=95670,ttOverwrites=994248,memoPower=22`
- r53988 (partner r2042, 210th-class22637 lane):
  gate `108,0,15000000,2,4405568`;
  third `5,108,108,2,5119941,2772463,1161928704130027520,16,clean,quads=95670,ttOverwrites=1027154,memoPower=22`
- r42089 (partner r2260, 173rd-class6203 lane):
  gate `92,0,15000000,2,4458041`;
  third `5,92,92,2,5129617,2898167,1152923737989842944,128,clean,quads=95670,ttOverwrites=1029702,memoPower=22`
- r55470 (partner r2260, 173rd-class6203 lane): identical expected
  ledger to r42089 (same dup group, same partner).

r19101 is expected WIN-form (result=1, matching its WIN-form partner
r710); the other six rows are expected LOSS-form (result=2). Caps
match the partners' caps (15M/15M). Measurement design identical to
the series: gate = 4 independent fresh-cold passes @15M node-exact
on replay fields 4-8; third = pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). HARDENED and
RESUME-SAFE. Any mismatch is logged as PINHZ19_CONFLICT (finding),
any WIN/LOSS disagreement is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
