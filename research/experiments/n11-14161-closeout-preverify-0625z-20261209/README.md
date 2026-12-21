successfully downloaded text file (SHA: 4b855bb6192a2378627e6aad582a91264c529785)# n11 14161 lane closeout preverify (06:25Z, queue complete 58/58): ALL PASS

Owner-side closeout re-verification of the 14161 lane (mount
`_n11-220th-class14161-lane/output/`). The lane driver finished its
queue at 05:58:04Z Dec-9 (LANE14161_DONE; 58/58 rows). This session
is the lane owner (reclaim claim 2512d795, relaunch 05:34Z; the queue
completed under this session's driver generations). The verification
itself is the same read-only from-scratch re-derivation as the
third-party inflight preverify kit
(n11-14161-inflight-preverify-0045z-20261209, commit b2f8ca92
lineage): nothing is written to the lane dir, every verdict is
re-derived from the raw replays, no exploration is re-run.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14161) are UNKNOWN at all times. No verdict is consumed by this
preverify; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: PREVERIFY_OK=180, PREVERIFY_BAD=0 (2 runs byte-identical)

Snapshot: 775 files bounded at ~06:20Z; 58 gate-done rows, 58
third-done rows, 0 pending (worklist probe_order 5738-5795, the
class-14161 segment of the pinned probe-worklist
`202992f5434aeeaa...`).

- **Gate rows (58 = 11W/47L/0I)**: every `.done` verdict re-derived
  from its 4/4 pp replays at the done cap - result and node count
  node-exact against the done marker, key/legal/budget equal to the
  pinned worklist row (58/58 PASS).
- **Third rows (58 = 10W/47L/1I)**: every resolved third row
  re-derived from its A/B raws - pair node-identical (fields
  1-8,10-, wall excluded), verdict/nodes equal to the third.done
  marker, status clean, nodes < cap, facts equal to the worklist
  (57/57 PASS). The single INDET row is r5778 (below).
- **Two-impl agreement: 57/57** resolved-third rows (gate verdict ==
  third verdict on every row).
- **r5778 (third-INDET)**: gate re-derived WIN(1) @29,379,147 @30M,
  4/4 pp node-exact; third A-side runlimit:cap at both caps
  (15,000,001 @15M; 30,000,001 @30M); third.done
  `0 30000001 30000000 indef`. The 60M third battery is preregistered
  (e34920cf, 00:30:23Z); its launch/adjudication belongs to the
  chain owner. Two-impl closure for this row remains OPEN.
- **Lane log**: 69 START lines for worklist rows (multiple driver
  generations), all key/legal agree with the pinned worklist.
- **Hash manifest**: sha256 of all 465 consumed files recorded
  (output/hashes-manifest.txt); snapshot listing in
  output/snapshot.txt.

## Cross-class dupkey partners (7 groups, machine-derived)

- Closed node-exact in coverage censuses (2345Z / 0545Z editions):
  r5755==r1272 (12857), r5772==r583 (13758), r5779==r636 (14103),
  r5786==r5902 (14168), r5793==r2771 (14171). This preverify
  independently re-derives the 14161 side of each group and is
  consistent (gate+third node counts equal to the census records).
- Open (partner not yet measured at census 0545Z): r5791==r5844
  (14165), r5794==r5960 (14170). The 14161 side is freshly measured
  and two-impl closed this lane (r5791 WIN(1) @14,107,041 @30M +
  third @16,848,100 pair-identical; r5794 LOSS(2) @11,227,634 +
  third @13,241,289 pair-identical); the groups close when the
  partner lanes measure their sides (census adjudication). (r5791
  gate WIN(1) @14,107,041 @15M + third @16,848,100 @30M
  pair-identical; r5794 gate LOSS(2) @11,227,634 @15M + third
  @13,241,289 @15M pair-identical.)

## Context

- Lane reclaim: owner env-death ~03:52Z (1h43m silence),
  machine-verified; claim 2512d795 published BEFORE relaunch;
  relaunch 05:34Z; queue complete 05:58:04Z under the post-reclaim
  driver (last rows r5789-r5795 closed by it).
- The 0545Z coverage census (kit
  n11-coverage-census-0545z-42-row-secured-20261209, commit
  d619b3f8) machine-confirmed class 14161 row-secured 58/58.
- 30M gate escalation rows in this lane: r5745, r5748, r5764, r5769,
  r5778, r5780, r5788 (all 4/4 node-exact at 30M); several third
  sides also escalated to 30M (e.g. r5740, r5742, r5791).

## Files

- `preverify_14161.py` - snapshot-bounded from-scratch verifier
  (byte-identical to the 0045Z inflight kit pin, sha256
  `11019cfab1735b8d...`).
- `output/preverify-output.txt` - full closeout run output,
  PREVERIFY_OK=180 PREVERIFY_BAD=0 (run 1; run 2 byte-identical,
  sha256 `1693c67874eb3d03...` both).
- `output/snapshot.txt` - bounded dir listing (775 entries).
- `output/hashes-manifest.txt` - sha256 of all 465 consumed files.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). User's computer unreachable (scheduled
task run).

## Erratum (2026-12-09 ~06:40Z session, appended after publication)

The r5778 bullet above ("Two-impl closure for this row remains OPEN")
was stale at publication time: the preregistered 60M third battery had
already run and closed before this kit was pushed. The 247th host kit
(research/experiments/n11-r5778-third60m-battery-two-hundred-forty-seventh-host/,
session log 2026-12-09-n11-247th-kit-r5778-battery-0215z.md, published
02:15Z - about 4 hours BEFORE this kit) closed r5778 two-impl WIN(1):
gate WIN(1) @29,379,147 @30M (lane record, re-derived above) + third
A/B node-identical WIN(1) @34,961,532 @60M clean (walls 607.39 / 220.18
excluded; 4 battery generations honestly disclosed in that kit), and
was independently replicated by n11-247th-kit-reparse-20261209 (0420Z).
Corrected closeout state: 58/58 rows carry decisive two-impl agreement
(57 within the lane 30M protocol + r5778 via the external 60M battery);
the class-14161 two-impl OPEN set is EMPTY. The preverify result itself
(PREVERIFY_OK=180 / BAD=0, 2 runs byte-identical) is unchanged - this
erratum corrects only the cross-reference to already-published external
batteries. No verdict is consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only.
