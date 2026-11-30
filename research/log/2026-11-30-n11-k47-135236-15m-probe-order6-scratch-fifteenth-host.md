# n11 k47 (probe_order 6) s5 135236 15M pre-adoption scratch — FIFTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the second
previously-unpublished class-5343 worklist candidate:
probe_order 6, s5 index 135236, key `1171516445255794696:0`,
legal 95, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`6,135236,1171516445255794696,0,95,5343,46,4,59,4`).
Same non-commit pre-adoption scratch format as k43..k46.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
the k42..k45 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured after this host published `e1960f6a...` (the k46
probe_order 5 scratch).  At measurement time no k47 row had been
published by any host.

## Probe row and input

- worklist row: `6,135236,1171516445255794696,0,95,5343,46,4,59,4`.
- input csv `target,0,5,1171516445255794696,0,95,0,0,0,0,0`
  sha256 `493e0a58f74e898ef33f83838dddfd6e246efd2767e27fc12c80129c4da4be8a`.

## Gate measurement (fifteenth-host binary `53a85ace...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,95,0,15000000,1,13483540,<wall>,1171516445255794696,0`
— **WIN(1), nodes 13,483,540 = 89.9% of budget**, wall_s
28/28/28/27 (raw variants `5a700a03`x2/`c0e7c96e`x2; node fields
identical).  Runner: **GATE-PASS `95,15000000,1,13483540`**
(2-pass determinism, expected pinned from this host's own 4-pass
measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,95,95,1,16098654,8465953,<wall>,...clean,quads=95670,ttOverwrites=11904350,memoPower=22`
— **WIN(1), nodes 16,098,654, expansions 8,465,953, legal 95 == 95
clean**, pair node-identical (wall 46.27/46.70 s).  Two
independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k46 (owner-pending; k46 = this host's probe_order 5 scratch)
+ this row.  Measured with the calibrated fifteenth-host offline
measurer (k36..k40 union calibration + k39/k40 frames ALL PASS,
re-run this session).  Per-step k42..k46 frames match the published
k42..k45 hypothetical deltas plus the k46 scratch log.  For this
row:

- **owner union of s5 135236 = [3750, 3751, 5343, 28899]**
  (co-owners OFF-LADDER).
- class 3750: cost 110->109, direct 52->51.
- class 3751: cost 111->110, **direct 60->60 non-drop**.
- class 28899: cost 116->115, direct 62->61.
- **class 5343: cost 41->40, direct 21->20** — would be the SIXTH
  consecutive hypothetical class-5343 WIN (k42..k47), all
  owner-pending; direct frontier still far from closure.
- hypothetical cache (this host's serialization)
  `2ad5f248...` (6,955 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3750, 3751, 28899 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidates: probe_order 7 = s5 140489
`1171516445255794704:0` legal 85, probe_order 8 = s5 142299
`1747977197559218176:0` legal 91 (both measured by this host in
companion logs).  Re-fetch latest main before any further step
(hourly parallel runs).  Gate invocation `--exact-replay=<csv>`;
runner at kit `scripts/gate_runner.sh`.  Working tree
`/home/user/lane74/` may be lost to env reset; all pins needed are
in the published logs.
