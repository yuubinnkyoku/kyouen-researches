# n11 k52 (probe_order 11) s5 151960 15M pre-adoption scratch — SIXTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the seventh
previously-unpublished class-5343 worklist candidate:
probe_order 11, s5 index 151960, key `1171516445255798784:0`,
legal 81, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`11,151960,1171516445255798784,0,81,5343,46,4,59,4`).
Same non-commit pre-adoption scratch format as k43..k51.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
k42..k51 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured in the same sixteenth-host session as the published k50/k51
scratches, immediately after their publication (commits
`56f1bc26` + em-dash encoding fix `88e253e4`).  Re-fetched latest
main before this push.  At measurement time no k52 row had been
published by any host.

## Probe row and input

- worklist row: `11,151960,1171516445255798784,0,81,5343,46,4,59,4`.
- input csv `target,0,5,1171516445255798784,0,81,0,0,0,0,0`
  sha256 `d8cd78cdc862d4ec457e91f1aaf326531b9cf61c452add560d9bfff7be43b726`.

## Gate measurement (sixteenth-host binary `7d561dbd...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,81,0,15000000,1,4994213,11,1171516445255798784,0`
— **WIN(1), nodes 4,994,213 = 33.3% of budget**, wall_s 11/11/11/11,
**4/4 raw byte-identical `32cdefd2`** (no wall straddle).  Runner:
**GATE-PASS `81,15000000,1,4994213`** (2-pass determinism,
expected pinned from this host's own 4-pass measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,81,81,1,5888866,3147152,<wall>,1171516445255798784,0,clean,quads=95670,ttOverwrites=1718525,memoPower=22`
— **WIN(1), nodes 5,888,866, expansions 3,147,152, legal 81 == 81
clean**, pair node-identical (wall 19.44/19.99 s).  Two
independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k51 (owner-pending) + this row; measured with the calibrated
sixteenth-host offline measurer (k46-step direct frames
52/64/22.58 reproduced byte-exactly against the published values).
For this row:

- **owner union of s5 151960 = [4103, 4104, 5343, 28139]**
  (co-owners OFF-LADDER).
- class 4103: cost 105->104, direct 50->49.
- class 4104: cost 103->102, direct 65->65 non-drop.
- class 28139: cost 105->104, direct 54->53.
- **class 5343: cost 36->35, direct 16->15** — would be the ELEVENTH
  consecutive hypothetical class-5343 WIN (k42..k52), all
  owner-pending.
- hypothetical cache (this host's serialization, chain end)
  `16318bd3...` (6,961 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 4103, 4104, 28139 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidates (k41 pm worklist pin `a01c404a...`):
probe_order 12 = s5 156182 `1171516445255802880:0` legal 87
(measured in the same session, separate log),
probe_order 13 = s5 160350 `1171516445255811072:0` legal 88,
probe_order 14 = s5 167491 `1171516445255860224:0` legal 78.
Re-fetch latest main before any further step (hourly parallel
runs).  Gate invocation `--exact-replay=<csv>`; runner
`gate_runner.sh` sha `2f69483d...`, third_impl.js sha
`08ea958f...`.  Host differences vs the fifteenth host
(`53a85ace...`): gate binary `7d561dbd...`, k18 calibration raw
`de5c4ec8` with wall_s 6 vs published wall_s 5 (k16 precedent), and
the wall straddles disclosed in the k50/k51 logs.  Working tree
`/home/user/lane75/` may be lost to env reset; all pins needed
are in the published logs.
