# n11 pin-horizon forward side kit, batch 13 (1808z measured; orphan-reclaim published by 1915z, 2026-12-14)

Thirteenth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa, batch 12 c5001185 + 50f339b7, batch 14
3aba5468 + 2679e2eac, batch 15 b37646f9 + 71df48d6; batch 7 reclaim
by 1744z, claim 765beff53). Early discharge of six more cheap future
pin obligations, claimed by the 1808z session (claim a02af213e).

ORPHAN-RECLAIM PROVENANCE (disclosed): the 1808z session published
the claim (commit a02af213e, 19:04:29Z, strictly before PINHZ13_START
19:04:56Z; claim-before-measure holds) and completed the full
measurement (PINHZ13_DONE 19:10:59Z, 6/6 GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH, 0 conflicts, all raws durable in the bank
`_n11-pinhorizon13-side-1808z-20261214-bank` on the knowledge mount),
but died before publishing the kit. With no kit publication for more
than 45 minutes after DONE, the 1915z session reclaimed the finished
bank and publishes this kit. Before publication the reclaim session
independently re-verified every raw against BOTH the claim-pinned
expected ledgers AND the partner lane outputs on the knowledge mount
(139-check pre-publication audit: gate 4/4 node-exact per row, third
A/B pair-identical, field-by-field partner agreement, group
memberships re-derived by exact string grep; BAD=0). The raws in
`output/` are the 1808z bank files untouched (byte-exact copy,
including the original measure.log).

SELECTION BASIS (disclosed, per the claim): identical to batch 12 —
the obligation set was re-derived by the 1808z session from primary
sources (all duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608, crossed against a full index of measured-row ledgers: all
lane outputs + all side-measurement banks on the knowledge mount).
Cheapest six by partner gate node count among groups with exactly
one lane-measured member and far (non-host-era, row > 544)
unmeasured members, after batches 1-12. Host-era rows (<= 544) are
excluded per the 1515z map convention:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r40548 | r2052 | 1152921504675004416:33555456 | 732425 | 103 | 23962 | 22637 (210th) |
| r21289 | r1666 | 1154047404513705984:68723671040 | 540388 | 86 | 33071 | 16008 (171st) |
| r40264 | r2130 | 1152991873352073216:1090519040 | 706323 | 104 | 21857 | 23966 (215th) |
| r32205 | r1850 | 1152921504606847024:1040 | 435049 | 83 | 12692 | 14295 (199th) |
| r18382 | r2228 | 1153484454560268320:2129920 | 144958 | 98 | 14497 | 6203 (173rd) |
| r7845 | r1304 | 1152921779484819456:1040 | 274117 | 90 | 11735 | 8956 (165th) |

GROUP STRUCTURE (disclosed in the claim, enforced by the verifier
S1): the r1850 group (key `1152921504606847024:1040`) is
exactly-3-MEMBER — partner r1850 (199th-class14295 lane, complete
gate+third ledger) plus unmeasured members r32205 and r44101; this
batch discharges r32205 only, leaving r44101 as an open obligation
in the same group (its expected ledger is identical to r32205's
partner values). r44101 was subsequently discharged by batch 14
(kit 3aba5468 + 2679e2eac), so the group is now fully cross-checked
across all three members. The other five groups are exactly-2-member.
All group memberships re-derived by exact string grep on the pinned
worklist.

## Result (PINHZ13_OK, 0 conflicts)

All six rows measured 19:04:56-19:10:59Z by the 1808z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
checks BAD=0, two runs byte-identical):

- r40548: gate 4/4 node-exact `103,0,15000000,2,3398871`; third pair
  result=2 nodes=3895067 secondary=2157619 ttOverwrites=246964 — identical
  to r2052 (210th-class22637 lane)
- r21289: gate 4/4 node-exact `86,0,15000000,1,3463676`; third pair
  result=1 nodes=4014609 secondary=2137290 ttOverwrites=296547 — identical
  to r1666 (171st-class16008 lane); WIN-form, matching its WIN-form
  partner
- r40264: gate 4/4 node-exact `104,0,15000000,2,3478306`; third pair
  result=2 nodes=3971342 secondary=2283532 ttOverwrites=276837 — identical
  to r2130 (215th-class23966 lane)
- r32205: gate 4/4 node-exact `83,0,15000000,2,3489732`; third pair
  result=2 nodes=3968630 secondary=2299380 ttOverwrites=278015 — identical
  to r1850 (199th-class14295 lane)
- r18382: gate 4/4 node-exact `98,0,15000000,2,3499677`; third pair
  result=2 nodes=3997186 secondary=2324991 ttOverwrites=281977 — identical
  to r2228 (173rd-class6203 lane)
- r7845: gate 4/4 node-exact `90,0,15000000,2,3532407`; third pair
  result=2 nodes=4054790 secondary=2276813 ttOverwrites=319965 — identical
  to r1304 (165th-class8956 lane)

Five rows are LOSS-form (result=2); r21289 is WIN-form (result=1),
matching its WIN-form partner r1666. No WIN/LOSS conflict, no node
mismatch. Effect on the dup-audit ledger (cumulative with batches
1-12): five exactly-2-member groups and one member of the 3-member
r1850 group become cross-checked (the group itself completed later
by batch 14).

## Provenance

The measurement was executed by the 1808z session per its claim log
(commit a02af213e, published 19:04:29Z, strictly before PINHZ13_START
19:04:56Z; claim-before-measure holds). `output/` is a byte-exact
copy of the durable bank
`_n11-pinhorizon13-side-1808z-20261214-bank` on the knowledge mount.
The 1808z driver was NOT persisted to the mount; the driver shipped
here (`scripts/measure_pinhz13.sh`) is a RECONSTRUCTION by the
reclaiming 1915z session from the batch-12/14/15 driver template
with the batch-13 rows and the claim-pinned ledgers (stale-token
grep clean). The reconstruction was re-run once against the finished
bank after completion: every row SKIPped (resume-safe), nothing
re-measured, no append loss; the re-run tail (six SKIP lines + a
second PINHZ13_DONE) is disclosed in the verifier's S6 hygiene
check. `input/` files are re-derived by the reclaim session from the
pinned worklist (exact string grep, 1731z erratum) and the partner
lane raws (witnesses are byte-exact copies of the partner third.A
raws).

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ13_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN. check.py/build.py not run (no repo checkout,
standing disclosure).
