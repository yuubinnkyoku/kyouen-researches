# n11 pin-horizon forward side kit, batch 16 (1915z, 2026-12-14)

Sixteenth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa, batch 12 c5001185 + 50f339b7, batch 13 orphan-reclaim
31c54de6 + 1ee1bc095, batch 14 3aba5468 + 2679e2eac, batch 15
b37646f9 + 71df48d6; batch 7 reclaim by 1744z, claim 765beff53). Early
discharge of six more cheap future pin obligations.

SELECTION BASIS (disclosed): identical to batches 12-15 — the
obligation set was RE-DERIVED this session from primary sources (all
duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608, crossed against a full index of measured-row ledgers: all
lane outputs + all side-measurement banks on the knowledge mount).
Cheapest rows by partner gate node count among groups whose only
complete-lane-ledger member (gate 4/4 node-exact AND third A/B
pair-identical at a common cap) is the partner and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-15.
Host-era rows (<= 544) are excluded per the 1515z map convention.
Re-derivation snapshot at claim time: 129 qualifying groups / 137
far unmeasured rows (UP from 126/134 at the end of batch 15:
parallel sessions completed new lanes — including the
160th-class30565 lane — which qualified NEW groups; the r1029 and
r1065 groups below are the two newly-qualified cheapest
obligations):

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r19133 | r1029 | 1153202980120428544:1081344 | 552626 | 82 | 16457 | 30565 (160th) |
| r52025 | r1065 | 1152921505143718016:1081344 | 903040 | 81 | 30563 | 30565 (160th) |
| r10122 | r785 | 1224979098644791296:274877906945 | 386265 | 80 | 11905 | 10968 (153rd) |
| r30042 | r2136 | 1157429502280732672:268435456 | 721481 | 99 | 22309 | 23966 (215th) |
| r40281 | r2076 | 1152921504673956096:66560 | 706341 | 103 | 21857 | 23960 (212th) |
| r15916 | r1015 | 1152921504607928320:67110912 | 810374 | 84 | 26884 | 25835 (156th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups are exactly-2-member (partner with complete lane ledger +
one far unmeasured row, discharged here). All group memberships
re-derived this session by exact string grep on the pinned worklist.
NOTE (disclosed): the two newly-qualified partners r1029/r1065
(160th-class30565 lane) solved with markedly fewer gate nodes
(546,705 / 791,879, ttOverwrites=0) than the profile of batches
1-15; their lane ledgers are complete (gate 4/4 node-exact + third
A/B pair-identical, re-verified from raw files this session) and the
dup-pin obligation is unchanged.

## Result (PINHZ16_OK, 0 conflicts)

All six rows measured 20:09:27-20:13:51Z by the 1915z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
checks BAD=0, two runs byte-identical):

- r19133: gate 4/4 node-exact `82,0,15000000,2,546705`; third pair
  result=2 nodes=630003 secondary=342125 ttOverwrites=0 — identical
  to r1029 (160th-class30565 lane)
- r52025: gate 4/4 node-exact `81,0,15000000,2,791879`; third pair
  result=2 nodes=915860 secondary=486031 ttOverwrites=0 — identical
  to r1065 (160th-class30565 lane)
- r10122: gate 4/4 node-exact `80,0,15000000,2,3729012`; third pair
  result=2 nodes=4283557 secondary=2439955 ttOverwrites=448749 — identical
  to r785 (153rd-class10968 lane)
- r30042: gate 4/4 node-exact `99,0,15000000,2,3731651`; third pair
  result=2 nodes=4288270 secondary=2396934 ttOverwrites=433447 — identical
  to r2136 (215th-class23966 lane)
- r40281: gate 4/4 node-exact `103,0,15000000,2,3770298`; third pair
  result=2 nodes=4319368 secondary=2415520 ttOverwrites=445806 — identical
  to r2076 (212th-class23960 lane)
- r15916: gate 4/4 node-exact `84,0,15000000,1,3862740`; third pair
  result=1 nodes=4486637 secondary=2403071 ttOverwrites=556029 — identical
  to r1015 (156th-class25835 lane)

Five rows are LOSS-form (result=2); r15916 is WIN-form (result=1),
matching its WIN-form partner r1015. No WIN/LOSS conflict, no node
mismatch. Effect on the dup-audit ledger (cumulative with batches
1-15): six exactly-2-member groups become fully cross-checked. Under
the re-derivation criteria (129 qualifying groups / 137 far
unmeasured rows at claim time), the remaining count drops by 6 rows
and 6 groups.

## Provenance

The measurement was executed by this session per its claim log
(commit 7ad8320c0, published 20:09Z, strictly before PINHZ16_START
20:09:27Z; claim-before-measure holds). `output/` is a byte-exact
copy of the durable bank
`_n11-pinhorizon16-side-1915z-20261214-bank` on the knowledge mount;
the driver copy
`_n11-pinhorizon16-side-1915z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz16.sh`.
`input/` files are re-derived this session from the pinned worklist
(exact string grep, 1731z erratum) and the partner lane raws
(witnesses are byte-exact copies of the partner third.A raws). One
resume-safe re-run was performed after completion (all six rows
SKIP, no append loss, no re-measurement, 20:13:58Z); the re-run tail
is disclosed in the verifier's S6 hygiene check. The driver was
derived from the batch-13 reclaim driver by scripted substitution
with the pre-launch stale-token grep (BANK/WORK path constants,
banner, row labels, header comment) clean.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ16_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
