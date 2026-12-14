# n11 pin-horizon forward side kit, batch 15 (1915z, 2026-12-14)

Fifteenth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa, batch 12 c5001185 + 50f339b7, batch 14
3aba5468 + 2679e2eac; batch 13 claimed by the 1808z session, claim
a02af213e; batch 7 reclaim by 1744z, claim 765beff53). Early discharge
of six more cheap future pin obligations.

SELECTION BASIS (disclosed): identical to batch 14 — the obligation
set was RE-DERIVED this session from primary sources (all
duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608, crossed against a full index of measured-row ledgers: all
lane outputs + all side-measurement banks on the knowledge mount).
Cheapest rows by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-14.
Host-era rows (<= 544) are excluded per the 1515z map convention:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r29658 | r718 | 1152921505428930560:32768 | 740458 | 84 | 22925 | 31600 (150th) |
| r53767 | r718 | 1152921505428930560:32768 | 740458 | 84 | 23102 | 31600 (150th) |
| r7852 | r1844 | 1152921504606912544:1040 | 349968 | 90 | 11735 | 14295 (199th) |
| r28318 | r1229 | 1152921504606848001:87960930222080 | 962469 | 82 | 34906 | 34948 (163rd) |
| r54536 | r2078 | 1152921504673957888:66560 | 714461 | 108 | 22095 | 23960 (212th) |
| r41116 | r2188 | 1152921539100966912:0 | 49184 | 93 | 1030 | 1016 (172nd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): the r718
group (key `1152921505428930560:32768`) is exactly-3-MEMBER — partner
r718 (150th-class31600 lane, complete gate+third ledger) plus TWO
unmeasured members r29658 and r53767, BOTH discharged in this batch.
This closes the group completely in one batch (the batch-13/14
precedent discharged one member per batch; both members here carry
the identical expected ledger, so closing now is strictly cheaper
than leaving an open obligation). The other four groups are
exactly-2-member. All group memberships re-derived this session by
exact string grep on the pinned worklist.

## Result (PINHZ15_OK, 0 conflicts)

All six rows measured 19:43:38-19:51:52Z by the 1915z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
checks BAD=0, two runs byte-identical):

- r29658: gate 4/4 node-exact `84,0,15000000,2,3700113`; third pair
  result=2 nodes=4241120 secondary=2408033 ttOverwrites=403949 — identical
  to r718 (150th-class31600 lane)
- r53767: gate 4/4 node-exact `84,0,15000000,2,3700113`; third pair
  result=2 nodes=4241120 secondary=2408033 ttOverwrites=403949 — identical
  to r718 and to r29658 (3-member group fully closed, all contexts
  node-exact)
- r7852: gate 4/4 node-exact `90,0,15000000,2,3703170`; third pair
  result=2 nodes=4266101 secondary=2358889 ttOverwrites=435723 — identical
  to r1844 (199th-class14295 lane)
- r28318: gate 4/4 node-exact `82,0,15000000,2,3714495`; third pair
  result=2 nodes=4246152 secondary=2466623 ttOverwrites=394139 — identical
  to r1229 (163rd-class34948 lane)
- r54536: gate 4/4 node-exact `108,0,15000000,2,3714548`; third pair
  result=2 nodes=4257094 secondary=2387174 ttOverwrites=411444 — identical
  to r2078 (212th-class23960 lane)
- r41116: gate 4/4 node-exact `93,0,15000000,2,3719976`; third pair
  result=2 nodes=4242849 secondary=2436491 ttOverwrites=410497 — identical
  to r2188 (172nd-class1016 lane)

All six rows are LOSS-form (result=2), matching their LOSS-form
partners. No WIN/LOSS conflict, no node mismatch. Effect on the
dup-audit ledger (cumulative with batches 1-14): the r718 3-member
group becomes FULLY cross-checked (3 measured members, all contexts
node-exact) and four exactly-2-member groups become fully
cross-checked. Under the re-derivation criteria (137 qualifying
groups / 146 far unmeasured rows before batch 14), the remaining
count drops by 6 more rows (134) and 5 more groups (126).

## Provenance

The measurement was executed by this session per its claim log
(commit 5eded3952, published 19:42Z, strictly before PINHZ15_START
19:43:38Z; claim-before-measure holds). `output/` is a byte-exact
copy of the durable bank
`_n11-pinhorizon15-side-1915z-20261214-bank` on the knowledge mount;
the driver copy
`_n11-pinhorizon15-side-1915z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz15.sh`.
`input/` files are re-derived this session from the pinned worklist
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws; r29658 and r53767 share the r718 witness and
the same worklist group file). One resume-safe re-run was performed
after completion (all six rows SKIP, no append loss, no
re-measurement); the re-run tail is disclosed in the verifier's S6
hygiene check. The driver was derived from the batch-14 driver by
scripted substitution with the pre-launch stale-token grep
(BANK/WORK/SRC path constants, banner, row labels) clean and the
header comment rewritten for batch 15.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ15_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
