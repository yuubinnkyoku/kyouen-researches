# n11 class-5473 battery (1855z, 2026-12-18): the r6 fail-closed queue head
# 5473@51 has a WIN cost child -- key 203529 (1152921504606847008:1168,
# legal 76, worklist priority 13) is WIN(1) by the full two-implementation
# protocol (gate 4/4 fresh-cold node-exact @5,004,259 nodes @15M cap; third
# A/B pair-identical WIN @5,717,892, clean) -- so under measurement adoption
# class 5473 is excluded_now; battery halted per stop-at-first-WIN
# (long-lane). Concurrent-lane state at publish time: 16957 was also
# excluded by the 1905z session (WIN child 507434), 15601 is claimed by the
# 1910z session and 3392 by the 1925z session (both in flight)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The rows below are measured engine facts
  (two independent implementations, node-exact). The CLASS-level statement
  ("5473 excluded_now") is a PROJECTION conditional on the chain owner
  adopting these measurements as a verdict source. WIN/LOSS adjudication is
  chain-owner only.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 5473 (viable_rank
3 under ifadopted_r6/r6w, unknown_now 51, groups_served 3) -- the r6
fail-closed queue head after the 1730z 5343 WIN child (key 199719) and the
1745z 13342 WIN children (keys 460210/460213/460202). The 1745z claim
(c15c3a502d) explicitly deferred 5473/16957@51 to a parallel session; this
session claimed 5473 before the battery
(`research/claims/2026-12-18-1855z-5473-battery-claim.md`, commit 0516280c).

Targets: all 51 serving keys of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218/output/next-bracket-children-r6-u56.csv`,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
CRLF; byte-verified this session). All 51 are 5473-exclusive (serves_count
1 each; worklist priorities 3..1069; mean legal 84.3), key-disjoint from
the 1745z 13342 battery and from 16957 (key-set intersection = 0, verified
against the same worklist). Measured in worklist priority order.

Protocol unchanged from the 1730z/1745z kits:

- gate: `jsreplay.js` (sha256 845856175d3c793a...), 4 fresh-cold passes @15M
  node budget, node-exact on replay fields;
- third: `third_impl.js` (sha256 08ea958ff59c3234...), A/B pair at the
  resolving cap, node-identical on fields 1-8,10- (wallS excluded);
- k18cal bracket before AND after the battery: gate pin
  `88,0,15000000,2,2794769` (2 passes each, node-exact) and third pin
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- ALL
  reproduced byte-exactly (`output/raw/raw-k18cal-*.txt`, START and END).

## The results (`output/costchild-verdict-5473.csv`)

7 of 51 keys measured (worklist priority order), all two-impl confirmed:

- **key 203529 = 1152921504606847008:1168, legal 76: WIN(1)** -- gate 4/4
  node-exact @5,004,259 nodes; third A/B pair-identical WIN @5,717,892
  (clean, ttOverwrites=1,565,353).
- key 203520 = 1152921504606846977:1168, legal 88: LOSS(2) -- gate 4/4
  @2,865,539; third A/B pair-identical @3,252,123 (clean).
- key 203521 = 1152921504606846978:1168, legal 92: LOSS(2) -- gate 4/4
  @3,530,882; third A/B pair-identical @4,025,506 (clean).
- key 203522 = 1152921504606846980:1168, legal 87: LOSS(2) -- gate 4/4
  @4,461,674; third A/B pair-identical @5,111,770 (clean).
- key 203504 = 1152921504606846984:1168, legal 91: LOSS(2) -- gate 4/4
  @2,486,526; third A/B pair-identical @2,825,279 (clean).
- key 203506 = 1152921504606846992:1168, legal 91: LOSS(2) -- gate 4/4
  @2,018,368; third A/B pair-identical @2,272,099 (clean).
- key 203533 = 1152921504606849024:1168, legal 89: LOSS(2) -- gate 4/4
  @6,874,017; third A/B pair-identical @7,908,354 (clean). Measured
  in-flight after the WIN was already confirmed (the driver slice did not
  interrupt a started key); published as banked cross-check data.

**Class-level projection (adoption-pending)**: class 5473 has a WIN cost
child -> excluded_now under measurement adoption. It cannot close as free
regardless of the remaining 44 children, so the battery is halted per
stop-at-first-WIN. At claim time the next queue head was 16957@51; while
this battery ran, the concurrent 1905z session measured 16957 and found a
WIN child (507434, kit n11-16957-battery-1905z-20261218), so 16957 is also
excluded_now and the next unclaimed fail-closed targets are the 56-band
classes (15601@54 was claimed by the 1910z session and 3392 by the 1925z
session, both in flight at publish time).

Cross-lane accounting after this kit (all adoption-pending projections):
queue heads 5343 (1730z WIN child 199719), 13342 (1745z WIN children
460210/460213/460202), 5473 (this kit, WIN child 203529) and 16957 (1905z
WIN child 507434) are all excluded_now; the 1745z dual-service keys
116023/800305 were LOSS, so 3392/6547/25487/26776 each bank 1/56 toward
free closure.

## Integrity notes

- Engine sha pins enforced in-driver (fail-closed, `measure_5473.sh`).
- Audit `output/audit-log.txt` (A1-A7, all PASS): engine pins; k18cal
  START+END brackets byte-exact against the lane pins; per-key gate 4/4
  node-exact; third A/B node-identical (wallS excluded); legal probe
  derived == worklist expected 7/7 (fail-closed); two-impl verdict
  agreement 7/7; done markers 7/7.
- All raw transcripts append-only and published in `output/raw/`: k18cal
  START+END (gate+third), gate passes, third runs, legal probes, done
  markers. wallS fields differ between passes by design.
- Resume-safe driver (`scripts/measure_5473.sh`): per-key done markers,
  slice wall budget, foreground invocation (host kills background
  processes between tool calls). The remaining 44 worklist keys stay
  unmeasured in every published source; a future session can resume from
  the done markers (the class-level halt makes that moot for 5473 unless
  cross-check material is wanted).
- The WIN key 203529 is unknown in every published r6 source by
  construction (the 1700z worklist kit audited all 1,201 u56 keys as
  unknown across cache/receipts/ledger/residual5/head), and key-disjoint
  from the concurrent 1745z 13342 battery, so it is a genuinely new
  measurement, not a reproduction of a published row.

## Files

- `scripts/measure_5473.sh` -- resume-safe battery driver (adapted from the
  published 1745z `measure_13342.sh`; same protocol and pins, 51 targets).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- the pinned engines
  (byte-identical to the lane pins, sha-checked in-driver).
- `input/keys-5473.txt` -- 51 targets (s5_index, key, legal) from the
  published r6 worklist.
- `input/gate-*.csv`, `input/k18.csv` -- the exact-replay input rows used
  by the driver (regenerated deterministically per key).
- `output/costchild-verdict-5473.csv` -- the 7 fully-verified rows.
- `output/audit-log.txt` -- A1-A7 audit, all PASS.
- `output/raw/` -- all transcripts (k18cal START/END, gate passes, third
  runs, legal probes, done markers).

## Reproduce

```sh
bash scripts/measure_5473.sh [budget_seconds]   # resume-safe slices
node scripts/third_impl.js --lo=1152921504606847008 --hi=1168 --stones=5 \
  --legal=76 --row=203529 --cap=15000000 --memo-power=22   # the WIN child
```
