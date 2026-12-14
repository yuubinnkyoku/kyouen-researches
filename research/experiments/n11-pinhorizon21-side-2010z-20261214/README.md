# n11 pin-horizon forward side kit, batch 21 (2010z, 2026-12-14)

Twenty-first batch of the 1530z pin-horizon series (kits 2aa7bc5a,
23739adc, 18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8
8437110dc + 8f428802d, batch 9 3fcd7e1d + 074cbf8c, batch 10
2f75d82c + b3d100af, batch 11 e155d8c1 + 355789fa, batch 12
c5001185 + 50f339b7, batch 13 orphan-reclaim 31c54de6 + 1ee1bc095,
batch 14 3aba5468 + 2679e2eac, batch 15 b37646f9 + 71df48d6,
batch 16 6f5cfb0bc + 8a4a431cc; batch 17 claimed by the 1915z
session, claim 912e540db; batch 18 claimed by the 1930z session,
claim 34f05b78c; batch 19 published by the 2010z session,
b5443658 + 08b7663c; batch 20 claimed by the 1930z session,
claim 0dc4b63a9). Early discharge of six cheap future pin
obligations across six groups.

SELECTION BASIS (disclosed): identical to batches 12-20 — the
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
unmeasured members, after batches 1-20. Host-era rows (<= 544) are
excluded per the 1515z map convention. Snapshot at the claim: 3,597
dup groups, 96 qualifying groups / 100 far unmeasured rows after
batch 17-20 exclusions:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r56685 | r2186 | 1152921513331163136:0 | 49182 | 101 | 1026 | 1016 (172nd) |
| r11440 | r1834 | 1170953495302373408:1099511627776 | 405126 | 82 | 13880 | 11641 (174th) |
| r54020 | r2155 | 1157425104234352640:268435456 | 759427 | 104 | 23737 | 23966 (215th) |
| r5603 | r1480 | 1225260642341027840:0 | 391144 | 82 | 11123 | 11490 (168th) |
| r11366 | r1807 | 1170953495302438912:1099511627776 | 395193 | 82 | 11247 | 11641 (174th) |
| r13027 | r2191 | 1152921779619135488:0 | 49187 | 86 | 7486 | 1016 (172nd) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): all six
groups are exactly-2-member (partner + one unmeasured row each);
each is fully closed by this batch. r54020's row class 23737 is the
same unstaged class as batch 19's r53988, but a different dup group
and partner lane (r2155, 215th-class23966 vs r2042, 210th-class22637)
— disclosed to prevent class-level double counting. All group
memberships re-derived this session by exact string grep on the
pinned worklist; all six row classes are UNSTAGED (no lane
directory exists for any of classes 1026/13880/23737/11123/11247/
7486, machine-checked this session).

## INCIDENT DISCLOSURE (measurement log shape — read first)

The 2010z session misdiagnosed its own running driver as dead
(the bash tool's per-call PID namespace does not show background
processes, so `ps` showed nothing), and relaunched. Between
20:49:00Z and 20:53:39Z up to three driver processes ran
concurrently against the same bank. Consequences, all visible in
`output/measure.log` and none affecting any measured value:

- r56685 and r11440 have duplicate (r56685: triplicate-partial)
  START/gate/third log lines from the concurrent drivers. Every
  duplicate line reports the identical values; the raws on disk
  were overwritten deterministically (single-line writes) and both
  rows verify 4/4 node-exact and A/B pair-identical against the
  partner ledger.
- To stop the extra drivers, the session created dummy
  `.done`/`.third.done` markers for the four then-unmeasured rows
  (r54020/r5603/r11366/r13027), producing four `SKIP (done)` log
  lines at 20:53:38-39Z that PRECEDE those rows' real measurements.
  Three `PINHZ21_DONE (6 rows)` lines were emitted (one per
  driver exit). The dummy markers and any partial raws were then
  deleted, and a single continuation driver re-measured the four
  rows for real (20:56:05Z onward), followed by one final resume
  pass that SKIPs all six rows.
- No log line was ever edited or removed; the log is append-only
  and shipped byte-exact. The verifier's S6 is adapted to this
  disclosed shape: zero bad tokens anywhere in the whole log, each
  row's last SKIP (done) strictly after its THIRD_PARTNER_MATCH,
  and the final seven log lines being the six SKIP lines in driver
  order followed by PINHZ21_DONE. `PINHZ21_START` appears exactly
  once (the driver's grep guard suppressed later banners).

## Result (PINHZ21_OK, 0 conflicts)

All six rows measured (first pass 20:48:06-20:53:39Z for r56685/
r11440, continuation pass 20:56:05-21:01:07Z for r54020/r5603/
r11366/r13027, final resume pass 21:01:50Z) and every value reproduced the partner ledger
node-exactly (in-driver GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH
on all 6 rows; verifier checks BAD=0, two runs byte-identical):

- r56685: gate 4/4 node-exact `101,0,15000000,2,4558224`; third
  pair result=2 nodes=5343906 secondary=2909431
  ttOverwrites=1218547 — identical to r2186 (172nd-class1016 lane)
- r11440: gate 4/4 node-exact `82,0,15000000,1,4562567`; third
  pair result=1 nodes=5255205 secondary=2937499
  ttOverwrites=1144340 — identical to r1834 (174th-class11641
  lane). WIN-form, matching its WIN-form partner.
- r54020: gate 4/4 node-exact `104,0,15000000,2,4584153`; third
  pair result=2 nodes=5322297 secondary=2904693
  ttOverwrites=1196643 — identical to r2155 (215th-class23966 lane)
- r5603: gate 4/4 node-exact `82,0,15000000,1,4658327`; third
  pair result=1 nodes=5356769 secondary=3058514
  ttOverwrites=1235717 — identical to r1480 (168th-class11490
  lane). WIN-form, matching its WIN-form partner.
- r11366: gate 4/4 node-exact `82,0,15000000,1,4661922`; third
  pair result=1 nodes=5423291 secondary=2928881
  ttOverwrites=1290011 — identical to r1807 (174th-class11641
  lane). WIN-form, matching its WIN-form partner.
- r13027: gate 4/4 node-exact `86,0,15000000,2,4707540`; third
  pair result=2 nodes=5474818 secondary=3027582
  ttOverwrites=1338204 — identical to r2191 (172nd-class1016 lane)

Three rows are WIN-form (result=1) and three LOSS-form (result=2),
each matching its partner's form. No WIN/LOSS conflict, no node
mismatch, PINHZ21_CONFLICT count 0. Effect on the re-derived
obligation ledger (cumulative with batches 1-20): six exactly-
2-member groups become fully cross-checked. Under this session's
re-derivation snapshot (96 qualifying groups / 100 far unmeasured
rows after batch 17-20 exclusions), the remaining count drops by
6 rows (94) and 6 groups (90).

## Provenance

The measurement was executed by this session per its claim log
(commit 57ec7316, published 20:47Z, strictly before PINHZ21_START
20:48:06Z; claim-before-measure holds). `output/` is a byte-exact
copy of the durable bank
`_n11-pinhorizon21-side-20261214-bank` on the knowledge mount; the
driver copy sits next to the bank and is shipped here as
`scripts/measure_pinhz21.sh`. `input/` files are re-derived this
session from the pinned worklist and the partner lane raws
(witnesses are byte-exact copies of the partner third.A raws).
The driver was derived from the batch-19 driver by scripted
substitution with the pre-launch stale-token grep (BANK/WORK/SRC
path constants, banner, row labels) clean and the header comment
rewritten for batch 21. The full incident window is disclosed
above; the shipped log is the untouched append-only original.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<input.csv>
--exact-replay-budget=15000000`, single-threaded nice-19); third =
pinned `third_impl.js` A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
Empty/short/corrupt output is a HARD ERROR (never INDET); the driver
is resume-safe (completed rows/passes/sides skipped). Any mismatch
would be logged as PINHZ21_CONFLICT (finding); none occurred.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
