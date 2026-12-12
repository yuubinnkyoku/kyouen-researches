# n11-19299-forward-valuepins-0835z-20261212

Forward value-pin kit for the three forward rows of lane 19299
(`_n11-181st-class19299-lane`, 58/58 rows completed 2026-12-12 08:26:49Z,
LANE19299_DONE observed by this session; verdicts unconsumed, all rows
adoption-pending, WIN/LOSS adjudication reserved to the chain owner).

## Purpose

The last three rows of the lane 19299 worklist are *forward* rows: their
positions coincide with rows that will appear as OB-d obligations of the
future lanes 20418 / 20423 / 20417 (classes staged in the 182nd/183rd
staging). This kit pins their battery values so those future lanes can
discharge the obligations by citation instead of re-running ~20M-node
batteries.

## Pins (all @ budget/cap 15000000, stones=5)

| row | key (key_lo:key_hi) | legal | gate (result nodes budget) | third (result nodes cap) | partner | class | s5_index |
|-----|--------------------|-------|---------------------------|--------------------------|---------|-------|----------|
| r6832 | 1153062242095203328:67633152 | 100 | 2 5752841 15000000 | 2 6767729 15000000 | r8232 | 20418 | 645311 |
| r6837 | 1152921643119542272:67109376 | 98 | 2 5494263 15000000 | 2 6297139 15000000 | r6936 | 20423 | 645316 |
| r6838 | 1152921643119542272:66048 | 100 | 2 5873953 15000000 | 2 6805505 15000000 | r6876 | 20417 | 645318 |

Partner key/legal/s5_index matched against the staged worklist
(r8232: s5_index 645311, r6936: 645316, r6876: 645318; key and legal
identical on both sides, 19299 side and staged side).

## Contents

- `input/` — 24 raw files copied verbatim from the lane 19299 output
  directory: per row, 4 gate part-pair raws (`r*.15000000.pp{1..4}.out`),
  gate `.done`, third A/B raws, third `.done`.
- `scripts/verify_forward_pins.py` — deterministic verifier. Checks per
  row: gate `.done` == pin; all 4 gate pp raws node-exact against the pin
  (legal, budget, result, nodes, key); third `.done` == pin with
  pair-identical marker; third A and B raws identical on every field
  except wallS. Exit 0 iff all pass.
- `output/` — verifier transcripts.
- `MANIFEST-sha256.txt` — self-excluding sha256 manifest.

## Verification status

- Verifier run 1 and run 2 in the working container: byte-identical
  output `FORWARD19299PINS_OK=3 BAD=0`, sha256
  `052d13e35983e8bbb0047a94a112e3f01caed01e9a2a4a34930b73ec2e5ca057`.
- Self-contained rerun from a fresh copy of the kit: PASS.
- Transcripts in `output/`.

## Incident disclosure (r6838 third B raw)

During the 2026-12-12 ~08:25Z duplicate-driver incident (see Addendum 2
of `research/log/2026-12-12-n11-19299-lane-launch-claim-0715z.md`), the
original `r6838.third.B.15000000` raw was truncated to 0 bytes by the
duplicate driver's last node launch (the original driver had already
completed its A/B pair comparison and written the `third.done` marker at
08:26:12Z). The B raw in this kit is a **regenerated copy**: re-run with
the pinned `third_impl.js` (sha256 08ea958f...), producing
`third,6838,5,100,100,2,6805505,3742095,19.62,...` — node-identical to A
on every field except wallS (A: 21.13, regen B: 19.62). The wallS of the
lost original is not recoverable; the pinned values (result, nodes, cap)
are unaffected because they are cross-anchored by the surviving A raw,
the `third.done` marker written before the truncation, and the lane log
line. The verifier holds the regenerated B to the same standard as A,
so this kit passes only because the pinned values genuinely reproduce.

## Epistemic status

11x11 empty-board outcome remains UNKNOWN. Nothing in this kit consumes
verdicts or adjudicates WIN/LOSS. Gate/third results here are battery
values (result code 2 at the given node counts under the stated budget),
recorded for obligation discharge only.
