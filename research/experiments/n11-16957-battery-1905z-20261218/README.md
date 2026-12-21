# n11 class-16957 battery (1905z, 2026-12-18): the next unclaimed r6 fail-closed
# queue head 16957@51 has a WIN cost child -- key 507434 (1152921504606879744:10304)
# is WIN(1) by the full two-implementation protocol (gate 4/4 fresh-cold node-exact
# @10,434,129 nodes @15M cap; third A/B pair-identical WIN @12,447,490, clean) --
# so under measurement adoption class 16957 is excluded_now and the r6 fail-closed
# queue head moves to 15601@54 (5473 is claimed by the 1855z session); battery
# halted 2/51 per stop-at-first-WIN (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The rows below are measured engine facts
  (two independent implementations, node-exact). The CLASS-level statement
  ("16957 excluded_now") is a PROJECTION conditional on the chain owner
  adopting these measurements as a verdict source. WIN/LOSS adjudication is
  chain-owner only.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 16957 (viable_rank
4 under ifadopted_r6/r6w, unknown_now 51, groups_served 3) -- the next
UNCLAIMED r6 fail-closed queue head after 5343 and 13342 (both excluded_now
under measurement adoption via fully two-impl-confirmed WIN children, kits
n11-5343-battery-1730z / n11-13342-battery-1745z) and 5473 (claimed by the
1855z session, commit 0516280c). Targets published by
`n11-next-bracket-r6-worklist-1700z-20261218`
(next-bracket-children-r6-u56.csv, sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
CRLF; byte-verified this session). Claim pushed before the battery
(2026-12-18-1905z-16957-battery-claim.md, commit 11f7780e).

Protocol unchanged from the 1745z 13342 kit (same session, same engines,
same environment):

- gate: `jsreplay.js` (sha256 845856175d3c793a...), 4 fresh-cold passes
  @15M node budget, node-exact on replay fields;
- third: `third_impl.js` (sha256 08ea958ff59c3234...), A/B pair at the
  resolving cap, node-identical (wallS excluded);
- k18cal bracket before AND after the battery: gate pin
  `88,0,15000000,2,2794769` (2 passes each, node-exact) and third pin
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- ALL
  reproduced byte-exactly (`output/raw/raw-k18cal-*.txt`, START and END).

## The results (`output/costchild-verdict-16957.csv`)

- **key 507434 = 1152921504606879744:10304, legal 94 (probe-verified):
  WIN(1)** -- gate 4/4 fresh-cold passes node-exact @**10,434,129** nodes
  (15M cap, wall 53-56 s per pass); third A/B pair-identical WIN
  @**12,447,490** nodes (clean, ttOverwrites=8,253,186).
- key 511103 = 1152921504606879744:2116, legal 83: LOSS(2) -- gate 4/4
  node-exact @450,875; third A/B pair-identical @519,811 (clean).
- **Class-level projection (adoption-pending)**: class 16957 has a WIN cost
  child -> excluded_now under measurement adoption. It cannot close as free
  regardless of the other 49 children (each serves only 16957), so the
  battery is halted at 2/51 per stop-at-first-WIN. The r6 fail-closed queue
  head moves to **15601@54** (5473 in flight with the 1855z session; then the
  56-band; 8816@55 only under r6, excluded under r6w).
- Partial state of key 533768 (1152921504606879744:18496, legal 88
  probe-verified), the 3rd key in worklist priority order: gate pp1-pp3 all
  WIN(1) @6,231,983 node-exact; pp4 and third not run (halted). Disclosed
  as-is in `output/raw/`; a resumed battery would finish the protocol, but
  the class-level halt makes it moot for 16957.

## Integrity notes

- Engine sha pins enforced in-driver (fail-closed, `measure_16957.sh`).
- All raw transcripts append-only and published in `output/raw/`: k18cal
  START+END (gate+third), gate passes (511103 pp1-4, 507434 pp1-4, 533768
  pp1-3), third runs (511103 A/B, 507434 A/B), legal probes, done markers.
  wallS fields differ between passes by design.
- Resume-safe driver (`scripts/measure_16957.sh`): per-key done markers,
  slice wall budget, foreground invocation. The remaining 49 worklist keys
  stay unmeasured in every published source; they have no frontier value
  while 16957 is excluded.

## Files

- `scripts/measure_16957.sh` -- resume-safe battery driver (adapted from the
  published 1745z `measure_13342.sh`; same protocol and pins, 51 targets).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- the pinned engines
  (byte-identical to the lane pins, sha-checked in-driver).
- `input/keys-16957.txt` -- the 51 targets (s5_index, key, legal) from the
  published r6 worklist, in worklist priority order.
- `output/costchild-verdict-16957.csv` -- the 2 fully-verified rows.
- `output/raw/` -- all transcripts.

## Reproduce

```sh
bash scripts/measure_16957.sh [budget_seconds]   # resume-safe slices
node scripts/third_impl.js --lo=1152921504606879744 --hi=10304 --stones=5 \
  --legal=94 --row=507434 --cap=15000000 --memo-power=22   # the WIN child
```
