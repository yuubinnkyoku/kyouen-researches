successfully downloaded text file (SHA: 5d9c6971c614645d0200f7a36b269a927b419b45)# n11 34197 lane closeout preverify (06:25Z, queue complete 56/56): ALL PASS, 4 rows INDEF at the 30M cap

Owner-side closeout re-verification of the 34197 lane (mount
`_n11-217th-class34197-lane/output/`). The lane driver finished its
queue at 06:12:49Z Dec-9 (LANE34197_DONE; 56/56 rows processed).
This session is the lane owner (4-lane reclaim claim 1dd81a4d,
relaunch 06:00Z; the queue completed under this session's driver).
The verification is a read-only from-scratch re-derivation adapted
from the 14161 preverify (same checks; INDET-gate handling added):
nothing is written to the lane dir, every verdict is re-derived
from the raw replays, no exploration is re-run. Precedents:
n11-34197-inflight-preverify-0220z-20261209 (third-party, 0220Z),
n11-14161-inflight-preverify-0045z-20261209 + this 14161 closeout
edition.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
34197) are UNKNOWN at all times. No verdict is consumed by this
preverify; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: PREVERIFY_OK=171, PREVERIFY_BAD=0 (2 runs byte-identical)

Snapshot: 741 files bounded at ~06:21Z; 56 gate-done rows, 56
third-done rows, 0 pending (worklist probe_order 3004-3059, the
class-34197 segment of the pinned probe-worklist
`202992f5434aeeaa...`).

- **Gate rows (56 = 8W/46L/2I)**: every resolved `.done` verdict
  re-derived from its 4/4 pp replays at the done cap (54/54 PASS);
  the 2 INDET gates (r3005, r3024) verified as 4/4 runlimit
  node-exact at BOTH the 15M escalation cap and the 30M done cap,
  marker `indef` (2/2 PASS).
- **Third rows (56 = 6W/46L/4I)**: every resolved third row
  re-derived from its A/B raws - pair node-identical (fields
  1-8,10-, wall excluded), verdict/nodes equal to the third.done
  marker, status clean, nodes < cap, facts equal to the worklist
  (52/52 PASS). The 4 INDEF thirds (r3005, r3006, r3024, r3029)
  verified as A-side runlimit:cap at every A cap (15M and 30M),
  marker `indef`.
- **Two-impl agreement: 52/52** resolved-third rows (gate verdict ==
  third verdict on every row). 0 conflicts.
- **Two-impl OPEN rows (4, honest disclosure)**:
  - r3005, r3024: gate INDET @30M AND third INDEF @30M. Fully
    unresolved at the protocol cap.
  - r3006: gate WIN(1) @25,812,344 @30M (4/4 node-exact) but third
    INDEF @30M.
  - r3029: gate WIN(1) @29,892,243 @30M (4/4 node-exact) but third
    INDEF @30M.
  High-cap batteries for these rows are chain-owner decisions; no
  verdict is consumed here.
- **Lane log**: START lines for worklist rows, all key/legal agree
  with the pinned worklist; LANE34197_DONE 06:12:49 recorded.
- **Hash manifest**: sha256 of all 457 consumed files recorded
  (output/hashes-manifest.txt); snapshot listing in
  output/snapshot.txt.

## Cross-class dupkey partners (4 groups, machine-derived)

- r3054 == r1174 (34263): closed node-exact in the 0545Z census
  (gate LOSS(2) @2,853,238 + third @3,244,254 both sides); this
  preverify re-derives the 34197 side consistent.
- r3013 == r659 (16513): closed node-exact (gate+third) in the
  0545Z census (WIN(1) @6,674,221 + third @7,828,962); consistent
  here.
- r3014 == r696 (16513): r3014 freshly measured WIN(1) @10,959,714
  + third @13,066,851 pair-identical; r696 is ledger-measured WIN(1)
  @10,959,714 (143rd-asm-16513) - gate node-exact; r696 shares its
  key with r703==r21137 (a gate-only group in the 0545Z census), so
  this group's census adjudication belongs to the census lane.
- **r3058 == r1175 (34263): NEW closed-dup-group candidate.** Both
  sides measured node-exact on BOTH implementations, independently
  by two different lane drivers: gate LOSS(2) @2,875,877 @15M 4/4
  node-exact and third LOSS(2) @3,298,421 @15M pair-identical on
  r3058 (34197 lane, this session) and identically on r1175 (162nd
  class-34263 lane raws on this mount, verified during this
  closeout). Candidate for the next coverage census edition.

## Context

- Lane history: 217th prep (Dec-8), driver generations 02:50 /
  04:18 / 04:56 (deadline stops) / 05:59 (this session's 4-lane
  relaunch per claim 1dd81a4d); queue complete 06:12:49 under the
  post-reclaim driver (last rows r3058/r3059 closed by it:
  r3058 LOSS(2) @2,875,877 + third @3,298,421; r3059 WIN(1)
  @7,171,339 + third @8,554,313, both pair-identical).
- The 0545Z coverage census (kit
  n11-coverage-census-0545z-42-row-secured-20261209, commit d619b3f8)
  measured class 34197 at 55/56 keys (remaining_keys=1, closeout
  queue rank 1). With r3058/r3059 now closed, all 56 rows carry
  done+third markers: class 34197 is a row-secured candidate for the
  next census edition (this preverify is the lane-side evidence;
  census adjudication belongs to the census lane).
- 30M gate escalation rows: r3005, r3006, r3007, r3024, r3029,
  r3045, r3053 (resolved: r3006, r3007, r3029, r3045, r3053;
  INDET: r3005, r3024).

## Files

- `preverify_34197.py` - snapshot-bounded from-scratch verifier
  (adapted from preverify_14161.py; sha256 `99f366d4dec9753e...`).
- `output/preverify-output.txt` - full closeout run output,
  PREVERIFY_OK=171 PREVERIFY_BAD=0 (run 1; run 2 byte-identical,
  sha256 `8fb8b4112d6c804a...` both).
- `output/snapshot.txt` - bounded dir listing (741 entries).
- `output/hashes-manifest.txt` - sha256 of all 457 consumed files.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run).

## Erratum (2026-12-09 ~06:40Z session, appended after publication)

The "Two-impl OPEN rows" disclosure above implied that no external
resolution existed for the 4 INDEF rows; that was wrong at publication
time - all four rows were already resolved by published high-cap
batteries (the 232nd/233rd on 2026-12-08, the 248th/249th at 02:23 /
02:44Z, all hours before this kit):

- r3005: two-impl LOSS(2) @100M - gate 4/4 node-exact LOSS(2)
  @41,580,593 + third A/B node-identical LOSS(2) @49,313,183 clean
  (232nd host kit,
  n11-indef100m-battery-class34197-r3005-two-hundred-thirty-second-host).
- r3006: two-impl WIN(1) - gate WIN(1) @25,812,344 @30M + third A/B
  node-identical WIN(1) @30,500,189 @60M clean (233rd host kit,
  n11-third60m-battery-r3006-two-hundred-thirty-third-host).
- r3024: two-impl WIN(1) @100M - gate 4/4 node-exact WIN(1)
  @31,775,130 + third A/B node-identical WIN(1) @37,968,773 clean
  (249th host kit, log 2026-12-09-n11-r3024-indef100m-249th-kit.md).
- r3029: two-impl WIN(1) - gate WIN(1) @29,892,243 @30M + third A/B
  node-identical WIN(1) @35,618,404 @60M clean (248th host kit,
  n11-r3029-third60m-battery-two-hundred-forty-eighth-host).

The lane-side statements above (runlimit:cap at the 30M protocol cap,
INDEF markers in the lane dir) remain correct as lane-protocol
records. Corrected closeout state: 56/56 rows carry decisive two-impl
agreement (52 within the lane 30M protocol + 4 via the external
batteries); the class-34197 two-impl OPEN set is EMPTY. The preverify
result itself (PREVERIFY_OK=171 / BAD=0, 2 runs byte-identical) is
unchanged. No verdict is consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only.
