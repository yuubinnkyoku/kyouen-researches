# n11 471057 WIN witness xcheck (0157z, 2026-12-26): cross-host fresh-cold reproduction

Fresh-cold re-measurement of key 471057 (class 14497's first WIN
witness, published by the 0010z host at 01:38:21Z in the 14497
battery STOP_AT_WIN closure 6fd26551) on a second host (the 0100z
session host), following the 13170 (321936) / 14204 (199727) WIN
xcheck precedent.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing here changes that.
- **Verdicts are NOT consumed.** The WIN(1) row remains
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's alone. This xcheck is a determinism record, not an
  adjudication.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Setup

- Key: 471057 = 1188950301659365376:134217730, legal expected 92
  (keys-14497.txt row verified).
- Engines: jsreplay.js (sha256 845856175d3c...) / third_impl.js
  (08ea958ff59c...) copied byte-identical from the published
  14693 kit (same engine pins as every u62-band kit; verified by
  the measure script's sha_pin gate).
- Protocol: measure_one (14497-kit per-key pattern) - legal
  probe, gate 4 fresh-cold passes @15M, third A/B pair at the
  resolving cap. Fresh-cold: no cache, no resume, empty raw dir.
- Run window: 01:52:57Z - 01:57:02Z (wall ~4 min, host otherwise
  idle).

## Result: 8/8 MATCH, node-exact WIN reproduction

| field | xcheck (this host) | published (0010z host) | match |
|---|---|---|---|
| gate pp1-pp4 | 15M, 7,792,260, result 1 (4/4 node-exact) | 15M, 7,792,260, result 1 | MATCH |
| third A | 9,148,614 (inner 4,897,436), result 1, clean, ttOv 4,954,315 | same | MATCH |
| third B | 9,148,614 (inner 4,897,436), result 1, clean, ttOv 4,954,315 | same | MATCH |
| third pair | A/B pair-identical (all fields except wallS) | same | MATCH |
| legal | derived 92 = expected 92 | 92 | MATCH |
| done | capres=15000000 res15=1 | capres=15000000 res15=1 | MATCH |

Only wall times differ (xcheck 29.72/28.90 s vs published
61.99/62.10 s for third A/B; the 0010z host was running its
closure pipeline concurrently). All node counts, results, tt
counts and quads are identical.

**The class-14497 WIN witness 471057 WIN(1) @15M is reproduced
node-exact on a second host.** Together with 13170 (321936) and
14204 (199727), this is the third u62-band WIN witness
independently reproduced cross-host.

## Files

- output/raw/{done,gate,third,legal}-471057.txt - this host's
  fresh-cold raws (per-key 5-file convention, slice = run log)
- output/pub-{done,gate,third,legal}-471057.txt - the published
  14497-kit raws fetched from main (comparison baseline)
- output/compare.txt - field-by-field comparison record (8/8 MATCH)
- output/xcheck-run.log - the run log (ONE_START .. ONE_END)
- output/raw/stop-first-win.txt - the STOP_AT_WIN marker written
  by the measure script (expected; informational here)
- scripts/ - jsreplay.js, third_impl.js (engine pins), the
  per-key measure script (14497-kit pattern, unchanged protocol)
