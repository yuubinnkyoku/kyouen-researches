# n11 pin-horizon forward side kit, batch 19 (2010z, 2026-12-14)

Nineteenth batch of the 1530z pin-horizon series (kits 2aa7bc5a,
23739adc, 18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8
8437110dc + 8f428802d, batch 9 3fcd7e1d + 074cbf8c, batch 10
2f75d82c + b3d100af, batch 11 e155d8c1 + 355789fa, batch 12
c5001185 + 50f339b7, batch 13 orphan-reclaim 31c54de6 + 1ee1bc095,
batch 14 3aba5468 + 2679e2eac, batch 15 b37646f9 + 71df48d6,
batch 16 6f5cfb0bc + 8a4a431cc; batch 17 claimed by the 1915z
session, claim 912e540db; batch 18 claimed by the 1930z session,
claim 34f05b78c). Early discharge of seven cheap future pin
obligations across six groups.

SELECTION BASIS (disclosed): identical to batches 12-18 — the
obligation set was RE-DERIVED this session from primary sources (all
duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608, crossed against a full index of measured-row ledgers: a
whole-mount done-marker walk `r<N>.done` / `r<N>.esc.done` /
`r<N>.third.done` over all lane outputs and side-measurement banks,
20:17-20:21Z, 6,899 marker files). Cheapest six groups by partner
gate node count among groups whose only complete-lane-ledger member
(gate 4/4 node-exact AND third A/B pair-identical at a common cap)
is the partner and which have far (non-host-era, row > 544)
unmeasured members, after batches 1-18. Host-era rows (<= 544) are
excluded per the 1515z map convention. Snapshot at the claim: 3,597
dup groups (matching the 1930z batch-18 snapshot), 113 qualifying
groups / 121 far unmeasured rows before claim exclusions, 96
qualifying groups / 100 far unmeasured rows after excluding the
batch 17/18 claimed rows:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r19101 | r710 | 1153202980137205760:32768 | 546669 | 86 | 16457 | 31600 (150th) |
| r43320 | r1647 | 1153203117022773248:16384 | 539493 | 80 | 15964 | 16008 (171st) |
| r52844 | r1903 | 1152921504606847012:544 | 427100 | 95 | 12528 | 14338 (205th) |
| r36059 | r2150 | 1157425104234483712:268435456 | 750897 | 101 | 23337 | 23966 (215th) |
| r53988 | r2042 | 1161928704130027520:16 | 731871 | 108 | 23737 | 22637 (210th) |
| r42089 | r2260 | 1152923737989842944:128 | 219806 | 92 | 6168 | 6203 (173rd) |
| r55470 | r2260 | 1152923737989842944:128 | 219806 | 92 | 6197 | 6203 (173rd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): the
r2260 group (key `1152923737989842944:128`) is exactly-3-MEMBER —
partner r2260 (173rd-class6203 lane, complete gate+third ledger)
plus TWO unmeasured members r42089 and r55470, BOTH discharged in
this batch. This closes the group completely in one batch (batch-15
r718 precedent, claim 5eded3952: both members carry the identical
expected ledger, so closing now is strictly cheaper than leaving an
open obligation). The other five groups are exactly-2-member. All
group memberships re-derived this session by exact string grep on
the pinned worklist; all seven row classes are UNSTAGED (no lane
directory exists for any of classes
16457/15964/12528/23337/23737/6168/6197, machine-checked this
session).

## Result (PINHZ19_OK, 0 conflicts)

All seven rows measured 20:34:31-20:43:14Z by the 2010z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 7 rows; verifier
checks BAD=0, two runs byte-identical):

- r19101: gate 4/4 node-exact `86,0,15000000,1,4307987`; third pair
  result=1 nodes=4983248 secondary=2720610 ttOverwrites=908059 —
  identical to r710 (150th-class31600 lane). WIN-form, matching its
  WIN-form partner.
- r43320: gate 4/4 node-exact `80,0,15000000,2,4333666`; third pair
  result=2 nodes=4970839 secondary=2751813 ttOverwrites=914060 —
  identical to r1647 (171st-class16008 lane)
- r52844: gate 4/4 node-exact `95,0,15000000,2,4343376`; third pair
  result=2 nodes=5062461 secondary=2773485 ttOverwrites=983585 —
  identical to r1903 (205th-class14338 lane)
- r36059: gate 4/4 node-exact `101,0,15000000,2,4378513`; third
  pair result=2 nodes=5081829 secondary=2770756 ttOverwrites=994248
  — identical to r2150 (215th-class23966 lane)
- r53988: gate 4/4 node-exact `108,0,15000000,2,4405568`; third
  pair result=2 nodes=5119941 secondary=2772463
  ttOverwrites=1027154 — identical to r2042 (210th-class22637 lane)
- r42089: gate 4/4 node-exact `92,0,15000000,2,4458041`; third pair
  result=2 nodes=5129617 secondary=2898167 ttOverwrites=1029702 —
  identical to r2260 (173rd-class6203 lane)
- r55470: gate 4/4 node-exact `92,0,15000000,2,4458041`; third pair
  result=2 nodes=5129617 secondary=2898167 ttOverwrites=1029702 —
  identical to r2260 and to r42089 (3-member group fully closed,
  all contexts node-exact)

Six rows are LOSS-form (result=2) and r19101 is WIN-form (result=1),
each matching its partner's form. No WIN/LOSS conflict, no node
mismatch, PINHZ19_CONFLICT count 0. Effect on the re-derived
obligation ledger (cumulative with batches 1-18): the r2260
3-member group becomes FULLY cross-checked (3 measured members, all
contexts node-exact) and five exactly-2-member groups become fully
cross-checked. Under this session's re-derivation snapshot (96
qualifying groups / 100 far unmeasured rows after batch 17/18
exclusions), the remaining count drops by 7 rows (93) and 6 groups
(90). Next cheapest after this batch (same snapshot): r20952==r755
(gate 4,504,100), r3777==r1494 (4,511,925), r44499==r1810
(4,520,930), r16042==r1018 (4,550,758).

## Provenance

The measurement was executed by this session per its claim log
(commit 18eff961, published 20:33Z, strictly before PINHZ19_START
20:34:31Z; claim-before-measure holds). `output/` is a byte-exact
copy of the durable bank
`_n11-pinhorizon19-side-2010z-20261214-bank` on the knowledge mount;
the driver copy
`_n11-pinhorizon19-side-2010z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz19.sh`.
`input/` files are re-derived this session from the pinned worklist
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws; r42089 and r55470 share the r2260 witness and
the same worklist group file). One resume-safe re-run was performed
after completion (all seven rows SKIP, no append loss, no
re-measurement); the re-run tail is disclosed in the verifier's S6
hygiene check. The driver was derived from the batch-16 driver by
scripted substitution with the pre-launch stale-token grep
(BANK/WORK/SRC path constants, banner, row labels) clean and the
header comment rewritten for batch 19.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ19_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
