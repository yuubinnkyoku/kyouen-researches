# n11 class-13342 battery (1745z, 2026-12-18): the r6 fail-closed queue head
# 13342@50 has THREE WIN cost children -- keys 460210 (1152921505680588832:67108866),
# 460213 (1152921505680588832:68719476738) and 460202 (1152921505680588832:70368744177666)
# are each WIN(1) by the full two-implementation protocol (gate 4/4 fresh-cold
# node-exact @15M; third A/B pair-identical WIN, clean) -- so under measurement
# adoption class 13342 is excluded_now and the r6 fail-closed queue head moves
# to 5473/16957@51; battery halted per stop-at-first-WIN (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The rows below are measured engine facts
  (two independent implementations, node-exact). The CLASS-level statement
  ("13342 excluded_now") is a PROJECTION conditional on the chain owner
  adopting these measurements as a verdict source. WIN/LOSS adjudication is
  chain-owner only.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of (a) the two 2-class dual-service keys of the published
r6 worklist (priorities 1-2, the worklist's own "measure these first") and
(b) the unknown cost children of class 13342 (viable_rank 2 under
ifadopted_r6, the queue head after the 1730z session's 5343 WIN child).
Targets published by `n11-next-bracket-r6-worklist-1700z-20261218`
(next-bracket-children-r6-u56.csv, sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38,
CRLF; byte-verified this session). Claim pushed before the battery
(2026-12-18-1745z-13342-battery-claim.md, commit c15c3a50).

Protocol unchanged from the 1730z 5343 kit:

- gate: `jsreplay.js` (sha256 845856175d3c793a...), 4 fresh-cold passes @15M
  node budget, node-exact on replay fields;
- third: `third_impl.js` (sha256 08ea958ff59c3234...), A/B pair at the
  resolving cap, node-identical on fields 1-8,10- (wallS excluded);
- k18cal bracket before AND after the battery: gate pin
  `88,0,15000000,2,2794769` (2 passes each, node-exact) and third pin
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- ALL
  reproduced byte-exactly (`output/raw/raw-k18cal-*.txt`, START and END).

## The results (`output/costchild-verdict-13342.csv`)

Class 13342 (each key serves only 13342; stop-at-first-WIN):

- **key 460210 = 1152921505680588832:67108866, legal 92: WIN(1)** -- gate
  4/4 node-exact @6,337,187 nodes; third A/B pair-identical WIN @7,454,927
  (clean, ttOverwrites=3,261,483).
- **key 460213 = 1152921505680588832:68719476738, legal 94: WIN(1)** -- gate
  4/4 @3,647,854; third A/B pair-identical WIN @4,222,030 (clean).
- **key 460202 = 1152921505680588832:70368744177666, legal 76: WIN(1)** --
  gate 4/4 @2,894,029; third A/B pair-identical WIN @3,303,321 (clean).
- key 460203 = 1152921505680588832:6, legal 99: LOSS(2) -- gate 4/4
  @5,638,736; third A/B pair-identical @6,604,302 (clean).

**Class-level projection (adoption-pending)**: class 13342 has WIN cost
children (three, independently two-impl confirmed) -> excluded_now under
measurement adoption. It cannot close as free regardless of the remaining
children, so the battery is halted per stop-at-first-WIN. The r6
fail-closed queue head moves to **5473/16957@51** (then 15601@54, then the
56-band; 8816@55 only under r6, excluded under r6w).

Dual-service keys (worklist priority 1-2, no stop rule):

- **key 116023 = 1153484729438176257:0, legal 90: LOSS(2)** -- gate 4/4
  node-exact @5,362,059; third A/B pair-identical @6,266,158 (clean,
  ttOverwrites=2,082,870). Serves classes 3392 + 6547: each banks 1/56
  toward free closure; NO exclusion (blast radius realized = 0).
- **key 800305 = 1161928703862767616:65536, legal 80: LOSS(2)** -- gate 4/4
  @3,443,175; third A/B pair-identical @3,939,681 (clean). Serves classes
  25487 + 26776: each banks 1/56; NO exclusion.

## Mid-session environment reset (disclosed, evidence preserved)

The sandbox was reset mid-session AFTER the first measurement window
(17:41-18:39Z) had completed 16 keys (2 dual LOSS + 12 class-13342 LOSS +
2 class-13342 WIN + 1 partial WIN). The local raw transcripts of that
window were lost (known hazard; the 1600z lesson is to publish BEFORE the
reset -- this session published the class-determining raw within ~5 min of
re-measuring it). Recovery:

- The class-determining WIN keys (460210, 460213, 460202), both dual keys
  (116023, 800305) and 460203 were RE-MEASURED from scratch after the reset
  (k18cal re-pinned first). Every re-measured row reproduced the pre-reset
  observed values NODE-EXACTLY (e.g. 460210 gate 6,337,187 / third
  7,454,927 / ttOverwrites 3,261,483; 116023 gate 5,362,059 / third
  6,266,158) -- an unplanned but genuine fresh-cold cross-check across an
  environment rebuild.
- The 11 pre-reset LOSS rows whose transcripts were lost are disclosed in
  `output/prereset-lost-transcript-disclosure.md` and are NOT published as
  verdict rows. The class determination does not depend on them.

## Integrity notes

- Engine sha pins enforced in-driver (fail-closed, `measure_13342.sh`).
- All raw transcripts append-only and published in `output/raw/`: k18cal
  START+END (gate+third), gate passes, third runs, legal probes, done
  markers. wallS fields differ between passes by design.
- Resume-safe driver (`scripts/measure_13342.sh`): per-key done markers,
  slice wall budget, foreground invocation (host kills background
  processes between tool calls). The remaining 46 worklist keys stay
  unmeasured in every published source; a future session can resume from
  the done markers (the class-level halt makes that moot for 13342 unless
  cross-check material is wanted).

## Files

- `scripts/measure_13342.sh` -- resume-safe battery driver (adapted from the
  published 1730z `measure_5343.sh`; same protocol and pins, 52 targets,
  re-measurement-first ordering after the reset).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- the pinned engines
  (byte-identical to the lane pins, sha-checked in-driver).
- `input/keys-13342.txt` -- 52 targets (s5_index, key, legal) from the
  published r6 worklist (2 dual-service + 50 class-13342 keys).
- `output/costchild-verdict-13342.csv` -- the 6 fully-verified rows.
- `output/prereset-lost-transcript-disclosure.md` -- the 11 lost-transcript
  pre-reset LOSS observations.
- `output/raw/` -- all transcripts (k18cal START/END, gate passes, third
  runs, legal probes, done markers).

## Reproduce

```sh
bash scripts/measure_13342.sh [budget_seconds]   # resume-safe slices
node scripts/third_impl.js --lo=1152921505680588832 --hi=67108866 --stones=5 \
  --legal=92 --row=460210 --cap=15000000 --memo-power=22   # the first WIN
```
