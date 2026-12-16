# n11 r26286 duppin-side battery: third-party xcheck + fresh re-measure (0840z long-lane session, 2026-12-16)

Independent third-party cross-check of the 0910z session's r26286 battery kit
`research/experiments/n11-r26286-duppin-side-0910z-20261216/` (23 files, claim
f1d02e9e 09:27:51Z, bank on mount
`_n11-r26286-duppin-side-0910z-20261216-bank/`). The r26286 measurement closed
the last live post-b33 forward-side obligation (r26286 vs partner r3293,
same-cap 15M qualifying, born with the 185th lane's own r3293 measurement).

Kit: `research/experiments/n11-r26286-battery-xcheck-0840z-20261216/`
(scripts 2 + output 17 + evidence 3 + README + MANIFEST-sha256).

## Results summary (all PASS)

| leg | what was checked | result |
|-----|------------------|--------|
| X0 | fetched kit files sha256 vs kit MANIFEST + output/ transport vs mount bank | 5/5 + 17/17 MATCH, 0 BAD |
| X2 | bank raws vs the r3293 pin, field level | PIN REPRODUCED, 0 deviations |
| X3 | claim ordering | PASS (f1d02e9e 09:27:51Z < START 09:28:10Z) |
| X5 | walk-index-0930z.txt reconstruction + x5_empty_closeout.py rerun 3x | byte-exact reconstruction; X5HARVEST_OK 41/0, logs byte-identical |
| X-REMEASURE | fresh third independent measurement of r26286 | pin reproduced EXACTLY (gate 4/4 node-exact, third pair-identical) |

## X0 — kit file and transport verification

5 fetchable non-output files sha256-verified against the kit MANIFEST
(`evidence/kit-blob-shas.txt`); all 17 kit output files verified
byte-identical to the mount bank via git blob SHA (no fetch needed), and
their MANIFEST sha256 entries re-hashed from the bank copies. The only file
not covered file-by-file is the 336,889-byte walk index — reconstructed
exactly instead (below).

## X2 — pin comparison

Field-level comparison of the bank raws against partner r3293's raws in the
185th lane (independent implementation): gate 4/4 node-exact
`88,0,15000000,2,3694271`; third pair node-identical `2 @4,296,829` with all
internal counters (quads=95670, ttOverwrites=454819, memoPower=22) equal;
done/third.done equal; worklist dup confirmed (key 1154328879490400289:0,
s5 417539, legal 88). Zero deviations, no WIN/LOSS or node conflict
(`evidence/pin-comparison-xcheck.txt`).

## X3 — claim ordering

claim f1d02e9e committed 09:27:51Z ("the ONLY live post-b33 forward-side
obligation", claim-before-measure) < bank measure.log START 09:28:10Z < DONE
09:29:12Z. PASS.

## X5 — walk-index reconstruction and open-set rerun

Their walk-index-0930z.txt was reconstructed byte-exactly from this
session's own 09:16Z walk (published in the 0840z X5-harvest addendum) plus
the 2 bank markers: 6,690 lines, sha256 `59f37e45...` == their MANIFEST entry
exactly (`evidence/walk-index-reconstruction.txt`). Their
x5_empty_closeout.py (byte-unmodified) was then run 3x against the
reconstruction: `X5HARVEST_OK checks=41 BAD=0`, all three runs byte-identical
to their published x5empty_run1.log (sha256 `f96f7e58...`). Post-battery
forward-side open set: **EMPTY**.

## X-REMEASURE — third independent measurement

A fresh-cold re-measurement of r26286 (binaries byte-identical to the lane
originals, pins verified; scratch bank, the 0910z mount bank never touched)
reproduced the pin exactly in 55s: gate 4/4 node-exact
`88,0,15000000,2,3694271` -> `2 3694271 15000000`; third pair node-identical
`2 4296829 15000000 pair-identical` with identical internal counters. The
r3293 pin has now been reproduced at three independent vantages (lane r3293,
0910z bank r26286, this re-measure), zero deviation across all
(`output/remeasure/`, 14 files, same shape as the bank).

## Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** result=2 is a per-row df-pn
  gate result (LOSS-form), NOT a board verdict. Verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
- Post-b33 pin-horizon forward-side obligation set: EMPTY (open groups 0,
  far rows 0, qualifying 0, exclusions 0). New forward obligations are born
  only by future first measurements (r1717 mechanism).
- check.py/build.py not run (no repo checkout; n11-lane convention). PC
  unreachable (scheduled task); mount used read-only (the 0910z bank was
  never touched; the re-measure wrote to a scratch dir only).
