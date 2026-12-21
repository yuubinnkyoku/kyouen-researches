# n11-11598-battery-0625z-20261219 - class-11598 cost-child battery kit

Long-lane (11x11 weak-solve) session 0625z, 2026-12-19. Direct df-pn
measurement of the r6 fail-closed queue item class 11598 (viable_rank 24,
unknown_now 57, groups_served 4, lo=1152921504606912512, hi=65), the next
unclaimed item after 10056 (0530z, WIN child -> excluded projection).
Claim-before-battery: `research/claims/2026-12-19-0625z-11598-battery-claim.md`
(commits 7e474d7f -> fa352795 -> 4eb5892c; the two fixups removed an em-dash
mojibake hazard and repaired a single-byte transcription corruption in the
third_impl.js sha line, both caught by fetch-back byte-diff and re-verified).

## Result (adoption-pending projection)

- **WIN child found: key 404247 (`1152921504606912512:68719476801`, legal
  100) WIN(1) two-impl** - gate 4/4 fresh-cold node-exact all result 1
  @12,497,643 nodes @15M; third A/B pair-identical WIN @14,744,615
  (ttOverwrites=10,550,311, clean). Stop-at-first-WIN halt at 12/57 keys.
  **-> class 11598 excluded_now under measurement adoption** (12th
  consecutive queue-head WIN child; adjudication chain-owner only).
- 11 LOSS(2) two-impl keys, including the **dual-service key 404254
  (`1152921504606912512:65601`, serves 11598 + 11602) measured FIRST as an
  independent cross-check of the 2330z class-11602 battery's published row:
  gate @6,883,082 and third A/B pair-identical @8,000,165 both node-exact
  matches, no WIN/LOSS conflict** (the cross-check was run twice - before and
  after the sandbox reset - both node-exact).
- k18cal bracket START and END both byte-exact against the lane pins:
  gate `88,0,15000000,2,2794769` (2 passes each bracket), third
  `third,k18cal,5,88,88,2,3206199,1825665` with ttOverwrites=66792.
- Verdict CSV: `output/costchild-verdict-11598.csv` (12 rows, 0 gate/third
  mismatches, 0 pair mismatches; builder run twice, byte-identical).

## Session incident (disclosed): sandbox reset lost 3.5 unpublished keys

Mid-battery the host reset the execution environment. Lost (never
published, treated as unmeasured): k18cal START + dual-key cross-check +
keys 404200/404221/404243 (LOSS two-impl) + 404248 legal probe, ~25 minutes
of compute. The battery restarted from key 1 with engines and worklist
re-staged from the published 0530z kits (sha-verified:
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
Lesson applied: raw state is now published to main at every checkpoint
(checkpoint 1 at 5/57 keys, fetch-back verified 20/20 blob shas), so a reset
loses at most one slice.

## Protocol (n11 lane convention, unchanged)

- gate: 4 fresh-cold passes @15M node budget, node-exact on replay fields
  (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap, node-identical
  on fields 1-8,10- (wallS excluded); third INDET at the gate's resolving
  cap -> A30/B30 escalation @30M (mechanical; not triggered in this battery).
- STOP_AT_WIN=1 only (1910z lesson); the stop-at-first-WIN exit bypasses the
  driver's k18cal END block, so the END bracket was run manually
  (2315z/2330z/0530z lesson) - both brackets byte-exact.
- Primary engine: jsreplay.js, the published node-exact Node.js replica of
  the cpp exact-replay path (native host bin 36542394eb3f7ab0 unavailable in
  this sandbox, no C/C++ compiler); third engine: third_impl.js, byte-exact
  to the lane pin. Both staged from the published 0530z kits and
  sha256-verified before any measurement.

## Files

- `scripts/measure_11598.sh` - driver (13080 template, K11598 markers,
  NKEYS=57, dual key first, resume-safe per-pass skip greps, reset note).
- `scripts/build_verdict_11598.py` - verdict builder (deterministic).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines.
- `input/keys-11598.txt` - 57 keys in u57 priority order (dual key 404254
  first), regenerated from the published u57 worklist CSV.
- `input/gate-*.csv` - per-key gate inputs (12 keys reached).
- `output/raw/` - append-only raw transcripts, per-key done markers, legal
  probes, k18cal brackets, stop-first-win marker.
- `output/costchild-verdict-11598.csv` - verdict table.
- `MANIFEST-sha1.txt` - git blob shas of every kit file.

## Epistemic state

11x11 empty board: **UNKNOWN** (unchanged). Verdicts are NOT consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. The remaining 45 unmeasured class-11598 keys stay worklist targets
(the WIN child already excludes the class under measurement adoption).
check.py / build.py not run (no repo checkout; n11-lane convention). PC
unreachable (scheduled task).
