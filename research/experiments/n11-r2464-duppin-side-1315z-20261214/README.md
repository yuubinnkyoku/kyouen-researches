# n11 r2464 dup-pin side measurement (2026-12-14 1315z, 1230z session addendum)

Early discharge of the single backward dup pin of the staged-but-
unstarted class-6239 lane (`_n11-221st-class6239-lane`, staged
2026-12-13 08:30Z): **r2464 == r1430** (class 5160; identical key
1153485622791372800:128, legal 84, s5_index 193748 — pinned-worklist
lines 2465/1431, verified both directions). The partner r1430 was
measured by the 167th-class5160 lane; this kit measures the
unmeasured r2464 at the SAME caps and reproduces r1430's ledger
exactly, before the lane ever runs. Third independent confirmation
happens when the lane measures r2464 in due order (r2312 precedent;
same method as the r7026/r7027 side kits of this session).

Claim published BEFORE measurement start:
`research/log/2026-12-14-n11-r2464-duppin-side-measure-claim-1315z.md`
(commit ce0d115d).

## Result (all machine-checked)

- gate: 4 independent fresh-cold passes @15M, **4/4 node-exact,
  fields 4-8 = `84,0,15000000,1,3826299`** — identical to r1430's
  ledger (WIN(1) @3,826,299 @15M).
- third: pinned third_impl.js A/B pair @15M, **node-identical on
  fields 1-8,10- (wallS excluded), result=1 nodes=4,445,847**,
  secondary 2,400,744, clean, ttOverwrites=526,125, quads=95670,
  memoPower=22 — identical to r1430's third raw (cross-row witness
  included in `input/`, all fields identical modulo row id).
- **WIN/LOSS conflict: 0.** The r2464==r1430 dup group is
  FULLY-VERIFIED (two-implementation, two-context). The class-6239
  lane's future lane-side measurement of r2464 must reproduce these
  values; its staging README already lists this pin.

## Files

- `input/r2464.input.csv` — the 11-field measurement input derived
  from the pinned worklist.
- `input/worklist-lines-r1430-r2464.txt` — pinned-worklist header +
  lines 1431/2465 (dup-key witness, both directions).
- `input/r1430.third.A.15000000.witness` — r1430's third raw from
  the 167th-class5160 lane (cross-row ledger witness).
- `output/` — measure.log, gate 4-pass raws (+empty .err), third
  A/B raws, done markers, gate fields file.
- `scripts/measure_r2464.sh` — the measurement driver (hardened:
  empty/short/corrupt output is a HARD ERROR, never INDET; pin
  checks at run time).
- `scripts/verify_r2464_duppin.py` — self-contained verifier.
  **R2464DUPPIN_OK checks=45 BAD=0, run twice byte-identical.**

## Reproduction

```
bash scripts/measure_r2464.sh     # ~2-3 min, 1 process, nice 19
python3 scripts/verify_r2464_duppin.py <kit-dir>   # expect OK BAD=0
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
WIN/LOSS adjudication is chain-owner only. The two forward pins of
the class-6239 lane (r2468==r3627, r2499==r2560, both partners
unmeasured) are NOT touched by this kit. check.py / build.py not
run (no repo checkout in sandbox; n11-lane convention). User's
computer unreachable (scheduled task run).
