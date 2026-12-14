# n11 pin-horizon forward side kit, batch 17 (1915z claim, 2010z orphan-reclaim, 2026-12-14)

Seventeenth batch of the 1530z pin-horizon series (kits 2aa7bc5a,
23739adc, 18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8
8437110dc + 8f428802d, batch 9 3fcd7e1d + 074cbf8c, batch 10
2f75d82c + b3d100af, batch 11 e155d8c1 + 355789fa, batch 12
c5001185 + 50f339b7, batch 13 orphan-reclaim 31c54de6 + 1ee1bc095,
batch 14 3aba5468 + 2679e2eac, batch 15 b37646f9 + 71df48d6,
batch 16 6f5cfb0bc + 8a4a431cc). Early discharge of six cheap
future pin obligations across six exactly-2-member groups.

ORPHAN-RECLAIM PROVENANCE (disclosed): the measurement was
executed by the 1915z session per its claim (commit 912e540db,
published 20:17:47Z, strictly before PINHZ17_START 20:18:05Z;
claim-before-measure holds). The 1915z session's kit publication
was still pending ~70 minutes after PINHZ17_DONE 20:26:02Z, past
the 45-minute orphan threshold, so the 2010z session reclaimed
publication per the batch-13 orphan-reclaim precedent (kit
31c54de6 + 1ee1bc095). The bank
`_n11-pinhorizon17-side-1915z-20261214-bank` and driver on the
knowledge mount were copied byte-exact; the reclaiming session
re-verified every value against the claim (gate 4-pass
node-exactness re-checked per pass with wall_s excluded, third
A/B pair identity, done markers, partner witness agreement)
before publishing. No measurement was re-run and no log line was
edited.

SELECTION BASIS (disclosed in the claim): the obligation set was
re-derived by the 1915z session from primary sources (all
duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608, crossed against a full index of measured-row ledgers).
Cheapest six groups by partner gate node count among groups whose
only complete-lane-ledger member is the partner and which have far
(non-host-era, row > 544) unmeasured members, after batches 1-16.
Snapshot at the claim: 122 qualifying groups / 130 far unmeasured
rows:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r16510 | r1646 | 1153203048303296512:16384 | 539445 | 80 | 30255 | 16008 (171st) |
| r5721 | r1491 | 1154047404513755136:65 | 401824 | 88 | 11598 | 11490 (168th) |
| r16820 | r1641 | 1153202979600596992:16384 | 539060 | 84 | 32892 | 16008 (171st) |
| r23954 | r959 | 1152921573594759168:1040 | 754614 | 87 | 23777 | 23482 (154th) |
| r48476 | r2068 | 1153062242162311168:66560 | 656735 | 93 | 20080 | 23960 (212th) |
| r18695 | r2183 | 1297071877054791680:10 | 49179 | 98 | 14767 | 1016 (172nd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups exactly-2-member (exact string key match on the pinned
worklist lines shipped in input/); each is fully closed by this
batch. All six row classes (30255/11598/32892/23777/20080/14767)
are UNSTAGED (no lane directory exists, machine-checked by the
claiming session). NOTE (disclosed in the claim): r23954's partner
r959 was measured by the 154th-class23482 lane, which is also the
source lane of the pinned worklist itself; its ledger is complete.

## LOG SHAPE (disclosed)

The 1915z driver was interrupted and resumed twice mid-run
(environment mortality; the same resume-safe design as the whole
series). Consequently `output/measure.log` contains two mid-run
SKIP blocks (r16510 at 20:20:42; the 20:25:23 block SKIPping
r16510-r48476) BEFORE the first PINHZ17_DONE, a duplicate START
line for r5721 and r18695, and a duplicate gate line for r18695
(re-logged by the resume pass after its completed gate passes
were skipped on disk). Every duplicate reports identical values.
The log is append-only, shipped byte-exact, never edited. The
verifier's S6 is adapted to this disclosed shape (single
PINHZ17_START banner, zero bad tokens log-wide, post-done tail
only SKIP/DONE, each row's last SKIP strictly after its
THIRD_PARTNER_MATCH).

## Result (PINHZ17_OK, 0 conflicts)

All six rows measured 20:18:05-20:25:53Z by the 1915z session
(final resume re-run 20:26:02Z: all six SKIP, zero loss) and every
value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows;
verifier checks BAD=0, two runs byte-identical):

- r16510: gate 4/4 node-exact `80,0,15000000,1,3933301`; third
  pair result=1 nodes=4498009 secondary=2541053
  ttOverwrites=570658 — identical to r1646 (171st-class16008
  lane). WIN-form, matching its WIN-form partner.
- r5721: gate 4/4 node-exact `88,0,15000000,2,3952442`; third
  pair result=2 nodes=4482609 secondary=2555599
  ttOverwrites=562404 — identical to r1491 (168th-class11490 lane)
- r16820: gate 4/4 node-exact `84,0,15000000,2,3972992`; third
  pair result=2 nodes=4596850 secondary=2548016
  ttOverwrites=639287 — identical to r1641 (171st-class16008 lane)
- r23954: gate 4/4 node-exact `87,0,15000000,2,3994293`; third
  pair result=2 nodes=4533755 secondary=2698688
  ttOverwrites=585549 — identical to r959 (154th-class23482 lane)
- r48476: gate 4/4 node-exact `93,0,15000000,2,4027981`; third
  pair result=2 nodes=4583828 secondary=2647468
  ttOverwrites=620372 — identical to r2068 (212th-class23960 lane)
- r18695: gate 4/4 node-exact `98,0,15000000,2,4032800`; third
  pair result=2 nodes=4627637 secondary=2610752
  ttOverwrites=649760 — identical to r2183 (172nd-class1016 lane)

Five rows are LOSS-form (result=2) and r16510 is WIN-form
(result=1), each matching its partner's form. No WIN/LOSS
conflict, no node mismatch, PINHZ17_CONFLICT count 0. Effect on
the obligation ledger: six exactly-2-member groups become fully
cross-checked (cumulative with batches 1-16; the claiming
session's snapshot was 122 qualifying groups / 130 far unmeasured
rows, dropping by 6 rows and 6 groups).

## Provenance

`output/` is a byte-exact copy of the durable bank
`_n11-pinhorizon17-side-1915z-20261214-bank` on the knowledge
mount (measured by the 1915z session); the driver copy
`_n11-pinhorizon17-side-1915z-20261214-bank-measure.sh` sits next
to the bank and is shipped here as `scripts/measure_pinhz17.sh`.
`input/` files were re-derived by the reclaiming session from
the pinned worklist (sha256 re-verified
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws). The kit was assembled, verified and
published by the 2010z session as an orphan-reclaim; the
reclaiming session performed no measurement of its own.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the
driver is resume-safe (completed rows/passes/sides skipped). Any
mismatch would be logged as PINHZ17_CONFLICT (finding); none
occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
