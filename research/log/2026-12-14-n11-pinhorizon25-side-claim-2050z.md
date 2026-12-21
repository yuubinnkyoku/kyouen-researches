# Claim (2050z): pin-horizon forward side batch 25 - r40487==r2148, r20826==r751, r3627==r2468, r31795==r821, r3646==r2580, r21015==r754

Twenty-fifth batch of the 1530z pin-horizon series. Early discharge of
six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633 through batch 23
claim f6d5f4255 by this 2050z session, batch 24 claim by the 2010z
session): all duplicate-key groups of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against this session's mount ledger walk
(20:33-20:41Z, 3,100 measured rows, 3,597 dup groups, 100 qualifying
groups / 107 open rows). Cheapest six rows by partner gate node count
among groups whose only complete-lane-ledger member (gate 4/4
node-exact AND third A/B pair-identical at a common cap, re-verified
from raw files this session per partner) is the partner and which
have far (non-host-era, row > 544) unmeasured members, after
excluding all rows claimed through batch 24 (batch 24 rows via the
2010z claim; this session's independent re-derivation converged on
the identical batch-24 selection before seeing that claim, a
further two-context confirmation disclosed here). Host-era rows
(<= 544) are excluded per the 1515z map convention. This claim is
published strictly BEFORE the batch-25 measurement starts
(claim-before-measure).

All six groups are exactly-2-member (exact string key match on the
pinned worklist, integer keys beyond 2^53 compared as strings only
per the 1731z erratum). All six row classes are UNSTAGED (no lane
directory exists for any of classes
23034/31893/9211/15180/9211/31894, machine-checked this session;
note r3627 and r3646 share row class 9211, and r21015 shares class
31894 with batch 23's r20991), so these rows are genuine far-future
lane obligations. The six unmeasured rows were re-confirmed absent
from the 20:41Z ledger index and from all mount banks/lanes at
claim time.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r40487 | r2148 | 1157425104234221568:270532608 | 743685 | 103 | 23034 | 23966 (215th) |
| r20826 | r751 | 1152921505714143232:69206016 | 924791 | 80 | 31893 | 31600 (150th) |
| r3627 | r2468 | 8070450600967405568:65536 | 199188 | 88 | 9211 | 6239 (221st) |
| r31795 | r821 | 1152921642045800448:580 | 511156 | 79 | 15180 | 16901 (153rd) |
| r3646 | r2580 | 6052837967905423360:65536 | 297342 | 82 | 9211 | 8247 (222nd) |
| r21015 | r754 | 1152921538966586368:2214592512 | 924794 | 88 | 31894 | 31600 (150th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from the
partner lane outputs:

- r40487 (partner r2148, 215th-class23966 lane):
  gate `103,0,15000000,2,5629378`;
  third `5,103,103,2,6521465,3564300,1157425104234221568,270532608,clean,quads=95670,ttOverwrites=2333546,memoPower=22`
- r20826 (partner r751, 150th-class31600 lane):
  gate `80,0,15000000,1,5668075`;
  third `5,80,80,1,6490792,3785377,1152921505714143232,69206016,clean,quads=95670,ttOverwrites=2303253,memoPower=22`
- r3627 (partner r2468, 221st-class6239 lane):
  gate `88,0,15000000,1,5718584`;
  third `5,88,88,1,6631506,3768225,8070450600967405568,65536,clean,quads=95670,ttOverwrites=2443033,memoPower=22`
- r31795 (partner r821, 153rd-class16901 lane):
  gate `79,0,15000000,2,5727256`;
  third `5,79,79,2,6588498,3796922,1152921642045800448,580,clean,quads=95670,ttOverwrites=2402130,memoPower=22`
- r3646 (partner r2580, 222nd-class8247 lane):
  gate `82,0,15000000,2,5747889`;
  third `5,82,82,2,6672304,3708937,6052837967905423360,65536,clean,quads=95670,ttOverwrites=2483372,memoPower=22`
- r21015 (partner r754, 150th-class31600 lane):
  gate `88,0,15000000,1,5822601`;
  third `5,88,88,1,6809167,3618816,1152921538966586368,2214592512,clean,quads=95670,ttOverwrites=2618059,memoPower=22`

r20826, r3627, and r21015 are expected WIN-form (result=1, matching
their WIN-form partners r751, r2468, r754); the other three rows are
expected LOSS-form (result=2). Caps match the partners' caps
(15M/15M). Measurement design identical to the series: gate = 4
independent fresh-cold passes @15M node-exact on replay fields 4-8;
third = pinned third_impl.js A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). HARDENED and RESUME-SAFE. Any mismatch is
logged as PINHZ25_CONFLICT (finding), any WIN/LOSS disagreement is a
finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
