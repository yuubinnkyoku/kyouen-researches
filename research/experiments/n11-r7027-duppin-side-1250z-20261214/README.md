# r7027 dup-pin side measurement (r7027==r351 backward pin discovered + discharged) — 2026-12-14 1250z

A worklist-structural dup census run by this session (1230z) found
that class 5842 (rows 7014-7072, 59 rows, lane not staged) has
exactly 3 rows with duplicate keys elsewhere in the pinned probe
worklist:

- r7026 == r2328 (class 4137) — discharged the same day by the 1230z
  side kit (`n11-r7026-duppin-side-1230z-20261214`, commit fd621400).
- r7038 == r2380 (class 4725) — forward pin, documented in
  `pincheck_4725_completion.sh`, arms when the running lane4725
  measures r2380.
- **r7027 == r351 (class 5830) — present in NO pincheck script or
  dup ledger on main (searched r7027 / r351 / the key; the 12-09
  dup-ledger closure covers only the 14165/14170 family).** This kit
  documents the discovery and discharges the pin early.

r351 was measured by the 78th host (2026-12-03, log
`research/log/2026-12-03-n11-class5830-wl351-wl356-six-win-rows-seventy-eighth-host.md`):
**WIN(1), gate 10,602,098 nodes (4/4 fresh-cold @15M), third pair
12,400,367 / 12,400,367 clean @15M (ttOverwrites 8,206,063)**,
cross-reset node-exact on both sides of an infra sandbox reset,
chain row `s5verdict,1729945206864740352,128,5,1,10602098`,
extension pin
b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087.
r7027 (worklist line 7028: s5_index 153617, key
1729945206864740352:128, legal 92 — identical to r351's line 352) was
unmeasured. Claim published before the measurement:
`research/log/2026-12-14-n11-r7027-duppin-side-measure-claim-1250z.md`
(commit fd8167b3).

## Result: pin DISCHARGED, dup pair fully verified

- **gate**: 4 independent fresh-cold passes @15M, 4/4 node-exact,
  fields 4-8 = `92,0,15000000,1,10602098` — **identical to r351's
  published ledger values, node-for-node** (result=1 @10,602,098).
- **third**: pinned third_impl.js A/B pair @15M, node-identical on
  fields 1-8,10- (wallS excluded), result=1 @12,400,367 —
  **identical to r351's third pair including ttOverwrites=8,206,063
  and the clean marker** (secondary count 6,762,508, quads=95670,
  memoPower=22).
- Zero WIN/LOSS conflicts, zero node mismatches, on both
  implementations, in a different measurement context (side kit on a
  different host class, 2026-12-14, vs the 78th host, 2026-12-03,
  which itself verified cross-reset determinism for this exact row).
  The r7027==r351 dup group is **FULLY-VERIFIED** at the
  r5947==r597 standard, and the future class-5842 lane's pincheck
  now has a complete, pre-verified obligation set: r7026 (discharged,
  1230z kit), r7027 (discharged, this kit), r7038 (arms with
  lane4725's r2380 measurement).

## Protocol

Identical to the lane protocol at the same caps and to the r7026
side measurement: `scripts/measure_r7027.sh` (disclosed, hardened):
gate `host_bin --n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<input> --exact-replay-budget=15000000` x4
fresh-cold; third `node third_impl.js --lo=1729945206864740352
--hi=128 --stones=5 --legal=92 --row=7027 --cap=15000000` x2 (A/B).
nice -n 19, 1 concurrent process, foreground (this environment kills
background processes at shell exit — r7026 launch incident lesson).
**Hardening: empty, short, or corrupt output is a HARD ERROR
(exit 1), never an INDET or escalation trigger** (1215z r2325
lesson). The input CSV is derived from the pinned probe worklist.

## Verification

`scripts/verify_r7027_duppin.py <kit-dir>`: self-contained
re-derivation from the kit's own files (no lane mount, no network):
S0 presence, S1 dup-key identity from the pinned worklist lines
(both directions, s5_index equality, input-CSV bytes), S2 gate
4-pass node-exactness + key-in-replay-line + empty stderr +
agreement with the r351 ledger constants, S3 ledger agreement, S4
third pair identity + all ledger fields incl. ttOverwrites, S5
marker consistency, S6 measurement-log hygiene (pin prefixes, no
HARD_ERROR/FINDING/NOT_NODE_EXACT/PAIR_MISMATCH tokens), S7 driver
disclosure sanity.
**R7027DUPPIN_OK checks=71 BAD=0, two runs byte-identical**
(`output/verify-run1.txt`, `output/verify-run2.txt`).

## Files

- `input/r7027.input.csv` — worklist-derived engine input.
- `input/worklist-lines-r351-r7027.txt` — the two pinned
  probe-worklist lines verbatim (header + r351 + r7027).
- `output/` — r7027 raws (4 gate .out + .err, third A/B, done
  markers, gate fields file, measure.log) + verifier twins.
- `scripts/` — the measurement driver and the verifier.

## Pins

- gate engine `host_bin` sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
- third impl `third_impl.js` sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (r351 line 352, r7027 line 7028)
- r351 ledger source: the 78th host log (path above), chain row
  `s5verdict,1729945206864740352,128,5,1,10602098`, extension pin
  b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087

All re-verified immediately before the measurement (claim log).

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). result=1 here is a
per-row df-pn gate result for one specific probe position, not a
board verdict; nodes are df-pn ledger counts, not distances; both
rows remain adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. The class-5842 lane, when staged,
will still measure r7027 lane-side in due order; that future
measurement must reproduce the same values (r2312 precedent), and
the lane's pincheck should include all three class-5842 pins.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention). User's computer unreachable (scheduled task run).
