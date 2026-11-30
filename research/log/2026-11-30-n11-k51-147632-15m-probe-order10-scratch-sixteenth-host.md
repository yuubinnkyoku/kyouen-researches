# n11 k51 (probe_order 10) s5 147632 15M pre-adoption scratch â SIXTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the sixth
previously-unpublished class-5343 worklist candidate:
probe_order 10, s5 index 147632, key `1171516445255796736:0`,
legal 90, row verbatim from the published k41 415129 premeasure
worklist (pin `a01c404a...`, line
`10,147632,1171516445255796736,0,90,5343,46,4,59,4`).
Same non-commit pre-adoption scratch format as k43..k50.  NOTHING
here adopts a row, consumes a verdict, or claims a board outcome;
k42..k50 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured in the same sixteenth-host session as the k50 scratch,
at HEAD `2519e1ceb6afb093e3d8621f2a95e4b42853bdb3` (confirmed
still latest main immediately before this push, no parallel
k50/k51 publication found).  At measurement time no k51 row had
been published by any host.

## Probe row and input

- worklist row: `10,147632,1171516445255796736,0,90,5343,46,4,59,4`.
- input csv `target,0,5,1171516445255796736,0,90,0,0,0,0,0`
  sha256 `316329c5efc60178390c1dd1fb158fe2c3c2eb956e71b5e14f5ee713889a270c`.

## Gate measurement (sixteenth-host binary `7d561dbd...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,90,0,15000000,1,12424953,<wall>,1171516445255796736,0`
â **WIN(1), nodes 12,424,953 = 82.8% of budget**, wall_s 29/28/28/28,
**3/4 raw byte-identical `cd858b2f`, one `5dacef7f` (wall_s 29)
â wall straddle disclosed** (k16 precedent).  Runner:
**GATE-PASS `90,15000000,1,12424953`** (2-pass determinism,
expected pinned from this host's own 4-pass measurement).

## third_impl.js pair (independent implementation)

Both `third,r0,5,90,90,1,14720948,7467201,<wall>,1171516445255796736,0,clean,quads=95670,ttOverwrites=10526644,memoPower=22`
â **WIN(1), nodes 14,720,948, expansions 7,467,201, legal 90 == 90
clean**, pair node-identical (wall 49.24/48.13 s).  Tw

independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN `c49c0eb1...` + hypothetical WIN rows
k42..k50 (owner-pending) + this row; measured with the calibrated
sixteenth-host offline measurer (k46-step direct frames
52/64/22/58 reproduced byte-exactly against the published values).
For this row:

- **owner union of s5 147632 = [4006, 4007, 5343, 27601]**
  (co-owners OFF-LADDER).
- class 4006: cost 105->104, direct 48->47.
- class 4007: cost 111->110, direct 70->70 non-drop.
- class 27601: cost 115->114, direct 60->59.
- **class 5343: cost 37->36, direct 17->16** â would be the TENTH
  consecutive hypothetical class-5343 WIN (k42..k51), all
  owner-pending.
- hypothetical cache (this host's serialization, chain end)
  `bc2da539...` (6,959 rows).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 4006, 4007, 27601 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  WIN rows must
NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Next class-5343 candidates (k41 pm worklist, full keys confirmed):
probe_order 11 = s5 151960 `1171516445255798784:0` legal 81,
probe_order 12 = s5 156182 `1171516445255802880:0` legal 87.
A hypothetical s51-chain refresh run on this host predicts
post-k51 probe_order 9 = s5 198223 `1171516720133701632:0`
legal 80 (owner-pending, hypothetical only; the run used the
k41 refresh script byte-cloned with only the CACHE path and
expected-sha regions changed, cache `bc2da539...`, all five
published input pins verified).  Re-fetch latest main before any
further step (hourly parallel runs).  Gate invocation
`--exact-replay=<csv>`; runner `gate_runner.sh` sha
`2f69483d...`, third_impl.js sha `08ea958f...`.  Host
differences vs the fifteenth host (`53a85ace...`): gate binary
`7d561dbd...`, k18 calibration raw `de5c4ec8` with wall_s 6 vs
published wall_s 5 (k16 precedent), and the wall straddles
disclosed in the k50 log and above.  Working tree
`/home/user/lane75/` may be lost to env reset; all pins needed
are in the published logs.
