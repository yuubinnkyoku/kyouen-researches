# n11 k50 (probe_order 9) s5 144019 15M pre-adoption scratch â SIXTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the fifth
previously-unpublished class-5343 worklist candidate:
probe_order 9, s5 index 144019, key `1171516445255794720:0`,
legal 86, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`9,144019,1171516445255794720,0,86,5343,46,4,59,3`).
Same non-commit pre-adoption scratch format as k43..k49.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
k42..k49 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured at HEAD `2519e1ceb6afb093e3d8621f2a95e4b42853bdb3`
(K1454 renumbering tip; confirmed still latest main immediately
before this push, no parallel k50/k51 publication found).  At
measurement time no k50 row had been published by any host.

## Probe row and input

- worklist row: `9,144019,1171516445255794720,0,86,5343,46,4,59,3`.
- input csv `target,0,5,1171516445255794720,0,86,0,0,0,0,0`
  sha256 `57d26666de50eef29c2e50f077ada80d88757aa4abce258a8b4ed4f05defa262`.

## Gate measurement (sixteenth-host binary `7d561dbd...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,86,0,15000000,1,8882182,20,1171516445255794720,0`
â **WIN(1), nodes 8,882,182 = 59.2% of budget**, wall_s 20/19/20/20,
**3/4 raw byte-identical `2c661eae`, one `05572cdb` (wall_s 19)
â wall straddle disclosed** (k16 precedent).  Runner:
**GATE-PASS `86,15000000,1,8882182`** (2-pass determinism,
expected pinned from this host's own 4-pass measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,86,86,1,10450160,5497907,<wall>,1171516445255794720,0,clean,quads=95670,ttOverwrites=6255856,memoPower=22`
â **WIN(1), nodes 10,450,160, expansions 5,497,907, legal 86 == 86
clean**, pair node-identical (wall 35.13/35.49 s).  Two
independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k49 (owner-pending) + this row; measured with the calibrated
sixteenth-host offline measurer (its k46-step owner union
[3643,3644,5343,28525] and direct frames 52/64/22.58 reproduce the
published k46 values exactly).  For this row:

- **owner union of s5 144019 = [3941, 5343, 13880]**
  (co-owners OFF-LADDER).
- class 3941: cost 102->101, direct 49->48.
- class 13880: cost 62->61, direct 61->60.
- **class 5343: cost 38->37, direct 18->17** â would be the NINTH
  consecutive hypothetical class-5343 WIN (k42..k50), all
  owner-pending.
- hypothetical cache (this host's serialization, chain end)
  `4b8af76b...` (6,958 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3941, 13880 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidates (k41 pm worklist, full keys now
confirmed from the published worklist pin `a01c404a...`):
probe_order 11 = s5 151960 `1171516445255798784:0` legal 81,
probe_order 12 = s5 156182 `1171516445255802880:0` legal 87.
A hypothetical s51-chain refresh run on this host additionally
predicts post-k51 probe_order 9 = s5 198223
`1171516720133701632:0` legal 80 (owner-pending, hypothetical
only).  Re-fetch latest main before any further step (hourly
parallel runs).  Gate invocation `--exact-replay=<csv>`; runner
`gate_runner.sh` sha `2f69483d...`, third_impl.js sha
`08ea958f...`.  Host differences vs the fifteenth host
(`53a85ace...`): gate binary `7d561dbd...`, k18 calibration raw
`de5c4ec8` with wall_s 6 vs published wall_s 5 (wall straddle,
k16 precedent), and the k50 wall straddle above.  Working tree
`/home/user/lane75/` may be lost to env reset; all pins needed
are in the published logs.
