# n11 pin-horizon forward side kit, batch 24 (2010z, 2026-12-14)

Twenty-fourth batch of the 1530z pin-horizon series (kits 2aa7bc5a,
23739adc, 18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8
8437110dc + 8f428802d, batch 9 3fcd7e1d + 074cbf8c, batch 10
2f75d82c + b3d100af, batch 11 e155d8c1 + 355789fa, batch 12
c5001185 + 50f339b7, batch 13 orphan-reclaim 31c54de6 + 1ee1bc095,
batch 14 3aba5468 + 2679e2eac, batch 15 b37646f9 + 71df48d6,
batch 16 6f5cfb0bc + 8a4a431cc; batch 17 orphan-reclaim a58f38601 +
1f78c3dce, batch 19 b5443658 + 08b7663c and batch 21 8f90518a +
54fa64ee by this 2010z session; batch 18 by the 1930z session;
batch 20 by the 1930z session; batch 22 kit 1aae66aaf + 061a630aa
and batch 23 claim f6d5f42550 by the 2050z session). Early
discharge of six cheap future pin obligations across six
exactly-2-member groups.

SELECTION BASIS (disclosed): identical to batches 12-23 — the
obligation set was RE-DERIVED this session from primary sources
(all duplicate-key groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608, crossed against this session's whole-mount done-marker
index (20:17-20:21Z walk, 6,899 marker files; candidate pool
re-derived 20:32Z, 96 qualifying groups / 100 far unmeasured rows
after batch 17-20 exclusions)). Cheapest six groups by partner
gate node count among groups whose only complete-lane-ledger
member (gate 4/4 node-exact AND third A/B pair-identical at a
common cap, re-verified from raw files this session per partner)
is the partner and which have far (non-host-era, row > 544)
unmeasured members, after excluding ALL claimed rows through
batch 23 (claims 57ec7316, 879798eba, f6d5f42550). Host-era rows
(<= 544) are excluded per the 1515z map convention:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r22674 | r1578 | 1153202979583561984:16777216 | 518724 | 82 | 34812 | 15453 (170th) |
| r54435 | r2149 | 1157425104234221696:268435456 | 749592 | 110 | 23283 | 23966 (215th) |
| r46456 | r743 | 1152921507307978752:32768 | 922913 | 80 | 31603 | 31600 (150th) |
| r8558 | r1669 | 1153202979583819776:1064960 | 540560 | 86 | 30583 | 16008 (171st) |
| r54504 | r2022 | 1152921504877383680:16 | 712715 | 103 | 22095 | 22637 (210th) |
| r9793 | r760 | 1152925919833292800:128 | 219586 | 86 | 6166 | 10968 (153rd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups exactly-2-member (exact string key match on the pinned
worklist lines shipped in input/); each is fully closed by this
batch. r54435's row class 23283 is the same unstaged class as
batch 23's r54408 (claimed by the 2050z session, in measurement),
but a different dup group and partner lane (r2149, 215th-class23966
vs r2036, 210th-class22637) — disclosed to prevent class-level
double counting. All six row classes
(34812/23283/31603/30583/22095/6166) are UNSTAGED (no lane
directory exists, machine-checked this session).

## LOG SHAPE (disclosed)

The driver was killed by an execution-environment reset after
r54435's gate completed (21:14:36Z) and resumed at 21:19:48Z.
Consequently `output/measure.log` contains a mid-run SKIP line
(r22674 at 21:19:48) BEFORE the first PINHZ24_DONE, a duplicate
START and gate line for r54435 (its four completed gate passes
were skipped on disk and the gate line re-logged by the resume
pass), and two PINHZ24_DONE lines (measurement pass + final
resume pass). Every duplicate reports identical values. The log
is append-only, shipped byte-exact, never edited. The verifier's
S6 is adapted to this disclosed shape (single PINHZ24_START
banner, zero bad tokens log-wide, each row's last SKIP strictly
after its THIRD_PARTNER_MATCH, post-done tail only SKIP/DONE).

## Result (PINHZ24_OK, 0 conflicts)

All six rows measured 21:12:27-21:26:37Z by this session (mid-run
resume at 21:19:48Z disclosed above; final resume pass 21:27:36Z)
and every value reproduced the partner ledger node-exactly
(in-driver GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6
rows; verifier checks BAD=0, two runs byte-identical):

- r22674: gate 4/4 node-exact `82,0,15000000,2,5342188`; third
  pair result=2 nodes=6210000 secondary=3424881
  ttOverwrites=2027737 — identical to r1578 (170th-class15453 lane)
- r54435: gate 4/4 node-exact `110,0,15000000,2,5374574`; third
  pair result=2 nodes=6281385 secondary=3366776
  ttOverwrites=2098640 — identical to r2149 (215th-class23966 lane)
- r46456: gate 4/4 node-exact `80,0,15000000,1,5380894`; third
  pair result=1 nodes=6224979 secondary=3464085
  ttOverwrites=2042544 — identical to r743 (150th-class31600
  lane). WIN-form, matching its WIN-form partner.
- r8558: gate 4/4 node-exact `86,0,15000000,1,5508262`; third
  pair result=1 nodes=6392886 secondary=3617515
  ttOverwrites=2209325 — identical to r1669 (171st-class16008
  lane). WIN-form, matching its WIN-form partner.
- r54504: gate 4/4 node-exact `103,0,15000000,2,5551392`; third
  pair result=2 nodes=6459131 secondary=3461084
  ttOverwrites=2271350 — identical to r2022 (210th-class22637 lane)
- r9793: gate 4/4 node-exact `86,0,15000000,2,5593896`; third
  pair result=2 nodes=6440694 secondary=3632245
  ttOverwrites=2256892 — identical to r760 (153rd-class10968 lane)

Four rows are LOSS-form (result=2) and two WIN-form (result=1),
each matching its partner's form. No WIN/LOSS conflict, no node
mismatch, PINHZ24_CONFLICT count 0. Effect on the re-derived
obligation ledger (cumulative with batches 1-23): six exactly-
2-member groups become fully cross-checked.

## Provenance

The measurement was executed by this session per its claim log
(commit 83b21a1d, published 21:12Z, strictly before PINHZ24_START
21:12:27Z; claim-before-measure holds). `output/` is a byte-exact
copy of the durable bank
`_n11-pinhorizon24-side-2010z-20261214-bank` on the knowledge mount;
the driver copy sits next to the bank and is shipped here as
`scripts/measure_pinhz24.sh` (byte-identical to the executed
driver). `input/` files are re-derived this session from the
pinned worklist and the partner lane raws (witnesses are byte-exact
copies of the partner third.A raws). The driver was derived from
the batch-21 driver by scripted substitution with the pre-launch
stale-token grep (BANK/WORK/SRC path constants, banner, row
labels, claim reference) clean and the header comment rewritten
for batch 24. The executed driver is byte-identical to the shipped
`scripts/measure_pinhz24.sh` (re-derived from the published
batch-21 driver after an environment reset; the bank on the
knowledge mount survived the reset, and the resume-safe design
recovered without re-measuring any completed pass). One final
resume pass was performed after completion (all six rows SKIP, no
append loss, no re-measurement); the re-run tail is disclosed in
the verifier's S6 hygiene check.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ24_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
