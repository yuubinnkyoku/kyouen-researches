# n11 k49 (probe_order 8) s5 142299 15M pre-adoption scratch — FIFTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the fourth
previously-unpublished class-5343 worklist candidate:
probe_order 8, s5 index 142299, key `1747977197559218176:0`,
legal 91, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`8,142299,1747977197559218176,0,91,5343,46,4,59,4`).
Same non-commit pre-adoption scratch format as k43..k48.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
k42..k45 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured in the same session as the k47/k48 scratches (this host's
k46 scratch was published as `e1960f6a...`).  At measurement time
no k49 row had been published by any host.

## Probe row and input

- worklist row: `8,142299,1747977197559218176,0,91,5343,46,4,59,4`.
- input csv `target,0,5,1747977197559218176,0,91,0,0,0,0,0`
  sha256 `47ce8cf9aeafdbc07e75b9a52431a3f2e100655a1c2ab68ae27de3411f28fee6`.

## Gate measurement (fifteenth-host binary `53a85ace...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,91,0,15000000,1,7319605,14,1747977197559218176,0`
— **WIN(1), nodes 7,319,605 = 48.8% of budget**, wall_s 14/15/14/15,
**4/4 raw byte-identical `07c5e97f`** (no wall straddle).  Runner:
**GATE-PASS `91,15000000,1,7319605`** (2-pass determinism,
expected pinned from this host's own 4-pass measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,91,91,1,8663677,4539319,<wall>,...clean,quads=95670,ttOverwrites=4469413,memoPower=22`
— **WIN(1), nodes 8,663,677, expansions 4,539,319, legal 91 == 91
clean**, pair node-identical (wall 24.91/24.65 s).  Two
independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k48 (owner-pending) + this row; measured with the calibrated
fifteenth-host offline measurer.  For this row:

- **owner union of s5 142299 = [3891, 3896, 5343, 5372]**
  (co-owners OFF-LADDER).
- class 3891: cost 105->104, **direct 41->41 non-drop**.
- class 3896: cost 115->114, direct 62->61.
- class 5372: cost 110->109, direct 60->59.
- **class 5343: cost 39->38, direct 19->18** — would be the EIGHTH
  consecutive hypothetical class-5343 WIN (k42..k49), all
  owner-pending.
- hypothetical cache (this host's serialization, chain end)
  `c9beeba9...` (6,957 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3891, 3896, 5372 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidates (k41 pm worklist): probe_order 9 =
s5 144019 `1171516445255794720:0` legal 86 (membership_class_count
3), probe_order 10 = s5 147632 `1171516445255796736:0` legal 90.
Re-fetch latest main before any further step (hourly parallel
runs).  Gate invocation `--exact-replay=<csv>`; runner at kit
`scripts/gate_runner.sh`.  Working tree `/home/user/lane74/` may
be lost to env reset; all pins needed are in the published logs.
