# n11 pin-horizon forward side kit, batch 14 (1915z, 2026-12-14)

Fourteenth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa, batch 12 c5001185 + 50f339b7; batch 13 claimed by
the 1808z session, claim a02af213e; batch 7 reclaim by 1744z, claim
765beff53). Early discharge of six more cheap future pin obligations.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources — all duplicate-key groups of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
Cheapest six by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-13
(batch-13 rows excluded as measured via the batch-13 bank).
Host-era rows (<= 544) are excluded per the 1515z map convention:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r30315 | r2759 | 1152922604118474784:70368744177666 | 473576 | 82 | 13804 | 14171 (218th) |
| r44101 | r1850 | 1152921504606847024:1040 | 435049 | 83 | 12718 | 14295 (199th) |
| r30812 | r2125 | 1157425108529188864:268435456 | 690739 | 101 | 21470 | 23966 (215th) |
| r27706 | r1862 | 1152921538966585376:1040 | 472087 | 83 | 13724 | 14295 (199th) |
| r52561 | r2162 | 1157425104234221572:268435456 | 763380 | 103 | 23961 | 23966 (215th) |
| r30513 | r2231 | 1153484454560276480:2129920 | 157537 | 91 | 4255 | 6203 (173rd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): the r2759
group (key `1152922604118474784:70368744177666`) is exactly-3-MEMBER:
r585 (143rd gate lane battery, GATE-ONLY ledger — 4/4 node-exact
WIN(1) @3,172,022 @15M, no third files — whose value already equals
the partner gate node-exactly), r2759 (218th-class14171 lane,
complete gate+third ledger, the pinned partner), and r30315
(unmeasured, discharged here). The r1850 group (key
`1152921504606847024:1040`) is exactly-3-MEMBER: partner r1850
(199th-class14295 lane), r32205 (measured node-exactly in batch 13,
bank `n11-pinhorizon13-side-1808z`), and r44101 (unmeasured,
discharged here; the open member disclosed by the batch-13 claim).
The other four groups are exactly-2-member. All group memberships
re-derived this session by exact string grep on the pinned worklist.

## Result (PINHZ14_OK, 0 conflicts)

All six rows measured 19:29:21-19:37:00Z by the 1915z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
checks BAD=0, two runs byte-identical):

- r30315: gate 4/4 node-exact `82,0,15000000,1,3172022`; third pair
  result=1 nodes=3628170 secondary=2069241 ttOverwrites=160768 — identical
  to r2759 (218th-class14171 lane), and to the r585 gate-battery value
  (third context for this 3-member group)
- r44101: gate 4/4 node-exact `83,0,15000000,2,3489732`; third pair
  result=2 nodes=3968630 secondary=2299380 ttOverwrites=278015 — identical
  to r1850 (199th-class14295 lane) and to batch-13 r32205
- r30812: gate 4/4 node-exact `101,0,15000000,2,3570379`; third pair
  result=2 nodes=4095553 secondary=2335309 ttOverwrites=325859 — identical
  to r2125 (215th-class23966 lane)
- r27706: gate 4/4 node-exact `83,0,15000000,2,3613779`; third pair
  result=2 nodes=4126393 secondary=2363456 ttOverwrites=356084 — identical
  to r1862 (199th-class14295 lane)
- r52561: gate 4/4 node-exact `103,0,15000000,2,3631290`; third pair
  result=2 nodes=4166669 secondary=2348820 ttOverwrites=365491 — identical
  to r2162 (215th-class23966 lane)
- r30513: gate 4/4 node-exact `91,0,15000000,2,3684110`; third pair
  result=2 nodes=4191523 secondary=2419665 ttOverwrites=375985 — identical
  to r2231 (173rd-class6203 lane)

Five rows are LOSS-form (result=2); r30315 is WIN-form (result=1),
matching its WIN-form partner r2759 (and the r585 battery value). No
WIN/LOSS conflict, no node mismatch. Effect on the dup-audit ledger
(cumulative with batches 1-13): six more "partial" dup groups lose
their last unmeasured member; the two 3-member groups (r2759, r1850)
become FULLY cross-checked (3 measured members each, all contexts
node-exact), and four exactly-2-member groups become fully
cross-checked. Under the re-derivation criteria of this session (137
qualifying groups / 146 far unmeasured rows before this batch), the
remaining count drops by 6 rows (140) and 6 groups (131).

## Provenance

The measurement was executed by this session per its claim log
(commit d3436822e, published 19:28Z, strictly before PINHZ14_START
19:29:21Z; claim-before-measure holds) and completed at 19:37:00Z
(PINHZ14_DONE 6 rows). `output/` is a byte-exact copy of the durable
bank `_n11-pinhorizon14-side-1915z-20261214-bank` on the knowledge
mount (79 files); the driver copy
`_n11-pinhorizon14-side-1915z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz14.sh`.
`input/` files are re-derived this session from the pinned worklist
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws). One resume-safe re-run was performed after
completion (19:37:14-19:37:15Z, all six rows SKIP, no append loss,
no re-measurement); the re-run tail is disclosed in the verifier's
S6 hygiene check. The driver was created fresh (not sed-reused) with
the pre-launch stale-token grep (BANK/WORK/SRC path constants and
row labels) clean; the only grep hit was the intentional disclosure
comment mentioning r32205.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ14_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
