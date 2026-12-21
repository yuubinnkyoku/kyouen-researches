# n11 r2558 dup-pin side measurement (2026-12-14 1330z, 1230z session addendum)

Early discharge of the measured backward dup pin of the staged-but-
unstarted class-8247 lane (`_n11-222nd-class8247-lane`, staged
2026-12-13 08:30Z): **r2558 == r1415** (class 5160; identical key
1153485897669279744:0, legal 86, s5_index 193608 — pinned-worklist
lines 2559/1416, verified both directions). The partner r1415 was
measured by the 167th-class5160 lane; this kit measures the
unmeasured r2558 at the SAME caps and reproduces r1415's ledger
exactly, before the lane ever runs (r2464 precedent, same session;
third independent confirmation happens when the lane measures
r2558 in due order, r2312 precedent).

Claim published BEFORE measurement start:
`research/log/2026-12-14-n11-r2558-duppin-side-measure-claim-1330z.md`
(commit c9ca912e). The published measurement is the second run of
the driver; the first run (13:17-13:21Z) produced identical values
but its log carried a stale R2464 banner from the template, so the
driver label was fixed and the full battery re-run fresh-cold
(13:21:54-13:25:49Z). Both runs' raws agree; only the clean run is
published.

## Result (all machine-checked)

- gate: 4 independent fresh-cold passes @15M, **4/4 node-exact,
  fields 4-8 = `86,0,15000000,1,4318696`** — identical to r1415's
  ledger (WIN(1) @4,318,696 @15M).
- third: pinned third_impl.js A/B pair @15M, **node-identical on
  fields 1-8,10- (wallS excluded), result=1 nodes=5,010,375**,
  secondary 2,788,918, clean, ttOverwrites=938,372, quads=95670,
  memoPower=22 — identical to r1415's third raw (cross-row witness
  included in `input/`, all fields identical modulo row id).
- **WIN/LOSS conflict: 0.** The r2558==r1415 dup group is
  FULLY-VERIFIED (two-implementation, two-context). The class-8247
  lane's future lane-side measurement of r2558 must reproduce these
  values; its staging README already lists this pin.

## Files

- `input/r2558.input.csv` — the 11-field measurement input derived
  from the pinned worklist.
- `input/worklist-lines-r1415-r2558.txt` — pinned-worklist header +
  lines 1416/2559 (dup-key witness, both directions).
- `input/r1415.third.A.15000000.witness` — r1415's third raw from
  the 167th-class5160 lane (cross-row ledger witness).
- `output/` — measure.log, gate 4-pass raws (+empty .err), third
  A/B raws, done markers, gate fields file.
- `scripts/measure_r2558.sh` — the measurement driver (hardened:
  empty/short/corrupt output is a HARD ERROR, never INDET; pin
  checks at run time).
- `scripts/verify_r2558_duppin.py` — self-contained verifier.
  **R2558DUPPIN_OK checks=75 BAD=0, run twice byte-identical.**

## Reproduction

```
bash scripts/measure_r2558.sh     # ~4 min, 1 process, nice 19
python3 scripts/verify_r2558_duppin.py <kit-dir>   # expect OK BAD=0
```

Pins: bin/host_bin 36542394eb3f7ab0..., third/third_impl.js
08ea958f..., worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
(re-verified at run time by the driver).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result=1 is a
per-row df-pn gate result for one specific probe position, not a
board verdict; nodes are df-pn ledger counts, not distances; both
rows remain adoption-pending scratch; verdicts NOT consumed;
WIN/LOSS adjudication is chain-owner only. The 8247 lane's other
pins (r2560==r2499 mutual unmeasured, r2580==r3646 forward
unmeasured) are NOT touched by this kit. check.py / build.py not
run (no repo checkout in sandbox; n11-lane convention). User's
computer unreachable (scheduled task run).
