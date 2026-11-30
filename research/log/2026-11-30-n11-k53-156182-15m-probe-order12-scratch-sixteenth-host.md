# n11 k53 (probe_order 12) s5 156182 15M pre-adoption scratch — SIXTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the eighth
previously-unpublished class-5343 worklist candidate:
probe_order 12, s5 index 156182, key `1171516445255802880:0`,
legal 87, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`12,156182,1171516445255802880,0,87,5343,46,4,59,4`).
Same non-commit pre-adoption scratch format as k43..k52.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
k42..k52 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured in the same sixteenth-host session as the k50/k51/k52
scratches (k50/k51 already published, commits `56f1bc26` +
`88e253e4`).  Re-fetched latest main before this push.  At
measurement time no k53 row had been published by any host.

## Probe row and input

- worklist row: `12,156182,1171516445255802880,0,87,5343,46,4,59,4`.
- input csv `target,0,5,1171516445255802880,0,87,0,0,0,0,0`
  sha256 `72799af6218b8df6451c3e2a952697aed02bed683baed709605020600c934be3`.

## Gate measurement (sixteenth-host binary `7d561dbd...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,87,0,15000000,1,8317071,<wall>,1171516445255802880,0`
— **WIN(1), nodes 8,317,071 = 55.4% of budget**, wall_s 20/19/20/19,
**2/4 raw `22787725` (wall_s 20) + 2/4 raw `2326b262` (wall_s 19)
— wall straddle disclosed** (k16 precedent; node fields identical).
Runner: **GATE-PASS `87,15000000,1,8317071`** (2-pass determinism,
expected pinned from this host's own 4-pass measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,87,87,1,9770722,5298362,<wall>,1171516445255802880,0,clean,quads=95670,ttOverwrites=5576421,memoPower=22`
— **WIN(1), nodes 9,770,722, expansions 5,298,362, legal 87 == 87
clean**, pair node-identical (wall 32.41/34.38 s).  Tw

independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k52 (owner-pending) + this row; measured with the calibrated
sixteenth-host offline measurer (k46-step direct frames
52/64/22/58 reproduced byte-exactly against the published values).
For this row:

- **owner union of s5 156182 = [4198, 4199, 5343, 28575]**
  (co-owners OFF-LADDER).
- class 4198: cost 101->100, direct 48->47.
- class 4199: cost 106->105, direct 62->62 non-drop.
- class 28575: cost 116->115, direct 61->60.
- **class 5343: cost 35->34, direct 15->14** — would be the TWELFTH
  consecutive hypothetical class-5343 WIN (k42..k53), all
  owner-pending.
- hypothetical cache (this host's serialization, chain end)
  `c7f90498...` (6,962 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 4198, 4199, 28575 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidates (k41 pm worklist pin `a01c404a...`):
probe_order 13 = s5 160350 `1171516445255811072:0` legal 88,
probe_order 14 = s5 167491 `1171516445255860224:0` legal 78.
Re-fetch latest main before any further step (hourly parallel
runs).  Gate invocation `--exact-replay=<csv>`; runner
`gate_runner.sh` sha `2f69483d...`, third_impl.js sha
`08ea958f...`.  Host differences vs the fifteenth host
(`53a85ace...`): gate binary
`7d561dbd...`, k18 calibration raw `de5c4ec8` with wall_s 6 vs
published wall_s 5 (k16 precedent), and
the wall straddles disclosed in the k50/k51 logs and above.
Working tree `/home/user/lane75/` may be lost to env reset; all
pins needed are in the published logs.
