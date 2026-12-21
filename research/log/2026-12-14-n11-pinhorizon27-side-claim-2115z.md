# Claim (2115z): pin-horizon forward side batch 27 - r32003==r1865, r7552==r1839, r16666==r726, r34027==r990, r10856==r2241, r56434==r2131

Twenty-seventh batch of the 1530z pin-horizon series. Early discharge
of six more cheap future pin obligations, continuing the primary-source
re-derivation protocol (batch 12 claim 5b95f633 through batch 24 claim
83b21a1d by the 2010z session, batch 23 claim f6d5f42550 + batch 25
claim a37e670f9 by the 2050z session, batch 26 claim 80c946879 by the
2010z session): all duplicate-key groups of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against this session's own mount ledger walk
(21:13-21:18Z, 6,461 marker files under _n11* dirs only: 3,219 plain
r<N>.done + 3,070 r<N>.third.done + 13 r<N>.esc.done + 159
r<N>.gate.fields4-8; non-_n11* markers are already covered by _n11*
ledgers per the 2050z walk note). 3,597 dup groups (matching every
prior snapshot), 55 qualifying groups / 59 open far unmeasured rows
after excluding ALL claimed rows through batch 26 (batch 12-26 claim
rows plus the 1530z side rows and batches 9/10/11). Cheapest six rows
by partner gate node count among groups whose only
complete-lane-ledger member (decisive gate AND third A/B
pair-identical at a common cap with verdict agreement, re-verified
from raw files this session per partner: 4-pass gate agreement and
third A/B pair identity re-read from the lane outputs) is the partner
and which have far (non-host-era, row > 544) unmeasured members.
Host-era rows (<= 544) are excluded per the 1515z map convention.
The six partner gate node counts 6,128,500-6,551,305 continue
directly above batch 26's maximum (6,122,922), consistent with the
2010z 21:45Z snapshot's 70 qualifying groups through batch 25 minus
the batch-26 rows. This claim is published strictly BEFORE the
batch-27 measurement starts (claim-before-measure).

SNAPSHOT TIMING (disclosed): this session's ledger walk finished
21:17:57Z, before the batch 24/25/26 side-bank measurements landed
on the mount; all rows claimed by batches 12-26 were excluded by
their claim lists (fetched from main before this claim), so the
snapshot timing does not affect the selection. The six unmeasured
rows were re-confirmed absent from the ledger index at claim time.

All six groups are exactly-2-member (exact string key match on the
pinned worklist, machine-checked this session; integer keys beyond
2^53 compared as strings only per the 1731z erratum). All six row
classes are UNSTAGED (no lane directory exists for any of classes
13949/5995/30445/25809/5087/21934, machine-checked this session),
so these rows are genuine far-future lane obligations.

NOTE (disclosed): r56434's row class 21934 is the same unstaged class
as batch 23's r56398 (published by the 2050z session), but a different
dup group and partner lane (r2131, 215th-class23966 vs r2021,
210th-class22637) — disclosed to prevent class-level double counting.
r32003 and r7552 have partners in the same lane (199th-class14295)
but different dup groups and row classes.

Binaries (source lane `_n11-154th-class23482-lane`, pins re-verified
byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r32003 | r1865 | 1152956688978935840:1040 | 478996 | 87 | 13949 | 14295 (199th) |
| r7552 | r1839 | 1153484454560268320:1040 | 144926 | 90 | 5995 | 14295 (199th) |
| r16666 | r726 | 1152921573879971840:32768 | 901328 | 86 | 30445 | 31600 (150th) |
| r34027 | r990 | 1152921504606982146:8 | 792894 | 81 | 25809 | 25835 (156th) |
| r10856 | r2241 | 1153486687943262208:128 | 191318 | 84 | 5087 | 6203 (173rd) |
| r56434 | r2131 | 1152991873352073216:35433480192 | 709171 | 108 | 21934 | 23966 (215th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from
the partner lane outputs:

- r32003 (partner r1865, 199th-class14295 lane):
  gate `87,0,15000000,2,6128500`;
  third `5,87,87,2,7090111,3912039,1152956688978935840,1040,clean,quads=95670,ttOverwrites=2897883,memoPower=22`
- r7552 (partner r1839, 199th-class14295 lane):
  gate `90,0,15000000,2,6181686`;
  third `5,90,90,2,7252493,4028121,1153484454560268320,1040,clean,quads=95670,ttOverwrites=3059689,memoPower=22`
- r16666 (partner r726, 150th-class31600 lane):
  gate `86,0,15000000,1,6372737`;
  third `5,86,86,1,7396764,4167876,1152921573879971840,32768,clean,quads=95670,ttOverwrites=3203311,memoPower=22`
- r34027 (partner r990, 156th-class25835 lane):
  gate `81,0,15000000,2,6416397`;
  third `5,81,81,2,7522083,4075341,1152921504606982146,8,clean,quads=95670,ttOverwrites=3328452,memoPower=22`
- r10856 (partner r2241, 173rd-class6203 lane):
  gate `84,0,15000000,1,6435328`;
  third `5,84,84,1,7450635,4232127,1153486687943262208,128,clean,quads=95670,ttOverwrites=3257010,memoPower=22`
- r56434 (partner r2131, 215th-class23966 lane):
  gate `108,0,15000000,2,6551305`;
  third `5,108,108,2,7727249,4002388,1152991873352073216,35433480192,clean,quads=95670,ttOverwrites=3533240,memoPower=22`

r16666 and r10856 are expected WIN-form (result=1, matching their
WIN-form partners r726 and r2241); the other four rows are expected
LOSS-form (result=2). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). HARDENED and RESUME-SAFE. Any mismatch
is logged as PINHZ27_CONFLICT (finding), any WIN/LOSS disagreement
is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
