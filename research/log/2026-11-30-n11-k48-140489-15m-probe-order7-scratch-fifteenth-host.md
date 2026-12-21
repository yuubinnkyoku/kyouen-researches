# n11 k48 (probe_order 7) s5 140489 15M pre-adoption scratch — FIFTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the third
previously-unpublished class-5343 worklist candidate:
probe_order 7, s5 index 140489, key `1171516445255794704:0`,
legal 85, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`7,140489,1171516445255794704,0,85,5343,46,4,59,4`).
Same non-commit pre-adoption scratch format as k43..k47.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
k42..k45 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured after this host published `e1960f6a...` (k46 scratch);
the k47 scratch was measured in the same session (companion log).
At measurement time no k48 row had been published by any host.

## Probe row and input

- worklist row: `7,140489,1171516445255794704,0,85,5343,46,4,59,4`.
- input csv `target,0,5,1171516445255794704,0,85,0,0,0,0,0`
  sha256 `3aaf4e1b6ddb69c2ca4cf184bc3ed4d77e32666242d0e43df68bb957bd3f0bb1`.

## Gate measurement (fifteenth-host binary `53a85ace...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,85,0,15000000,1,5270340,10,1171516445255794704,0`
— **WIN(1), nodes 5,270,340 = 35.1% of budget**, wall_s 10/11/11/10,
**4/4 raw byte-identical `96808765`** (no wall straddle; k39-style
clean determinism).  Runner: **GATE-PASS `85,15000000,1,5270340`**
(2-pass determinism, expected pinned from this host's own 4-pass
measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,85,85,1,6247727,3349810,<wall>,...clean,quads=95670,ttOverwrites=2067756,memoPower=22`
— **WIN(1), nodes 6,247,727, expansions 3,349,810, legal 85 == 85
clean**, pair node-identical (wall 17.74/17.48 s).  Two
independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k47 (owner-pending) + this row; measured with the calibrated
fifteenth-host offline measurer.  For this row:

- **owner union of s5 140489 = [3855, 3856, 5343, 29193]**
  (co-owners OFF-LADDER).
- class 3855: cost 106->105, direct 49->48.
- class 3856: cost 108->107, **direct 51->51 non-drop**.
- class 29193: cost 109->108, direct 59->58.
- **class 5343: cost 40->39, direct 20->19** — would be the SEVENTH
  consecutive hypothetical class-5343 WIN (k42..k48), all
  owner-pending.
- hypothetical cache (this host's serialization) `8b5cc452...`
  (6,956 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3855, 3856, 29193 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidate: probe_order 8 = s5 142299
`1747977197559218176:0` legal 91 (measured by this host in the
companion k49 log).  Re-fetch latest main before any further step
(hourly parallel runs).  Gate invocation `--exact-replay=<csv>`;
runner at kit `scripts/gate_runner.sh`.  Working tree
`/home/user/lane74/` may be lost to env reset.
