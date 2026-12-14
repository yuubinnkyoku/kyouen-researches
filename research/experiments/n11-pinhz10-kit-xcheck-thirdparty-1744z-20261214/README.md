# n11 pin-horizon batch-10 kit third-party xcheck (1744z, 2026-12-14)

Third-party xcheck of the 1808z session's batch-10 kit
`research/experiments/n11-pinhorizon10-side-1808z-20261214/`
(kit commits 2f75d82c8 + b3d100af7; measurement claim 46db306af
18:20:14Z). Claim: fd9e6f17 (this session, claim-before-work).
All scopes PASS, **zero findings**. This closes the xcheck
coverage of the pin-horizon series: every published kit
(batches 1-10) is now third-party xchecked.

## Verdict: XCHECKPINHZ10KIT_OK, FINDINGS=0

| scope | result |
|-------|--------|
| X-BANK | XCHECKPINHZ10BANK_OK checks=493 BAD=0, 2 runs byte-identical (`output/bank10-run1.txt`, `output/bank10-run2.txt`) |
| X-RECOVERY | wrong-bank incident recovery independently verified: batch-9 durable bank byte-identical to the published batch-9 kit output/ (79/79 cmp); batch-10 bank contains zero batch-9 rows |
| X-DRIVER-DIFF | shipped pre-fix driver variant differs from the shipped driver ONLY in the BANK path constant (line 23), exactly as disclosed |
| X-TRANSPORT | 79/79 shared output files byte-exact (git blob SHA-1 vs durable bank); additions only verify-run1/2.txt (`output/transport-log.txt`) |
| X-INPUT | kit input CSVs, worklist-line members, and partner witnesses re-derived and byte-verified against the pinned worklist (202992f5...) and partner lane raws (inside the 493 checks, X7) |
| X-MANIFEST | 103/103 pins well-formed (64 hex) and all re-hash PASS |
| X-KIT | published verify_pinhz10.py re-run 2x: PINHZ10_OK checks=437 BAD=0, byte-identical, and byte-exact vs published output/verify-run1/2.txt (`output/xkit-run1.txt`, `output/xkit-run2.txt`) |
| X-CLAIM | all six rows re-derived from the claim pins and matched against bank raws, kit tables, and partner lane raws (X1/X2/X3 of the bank script) |

## WIN-form row (series first)

r9030 (partner r1613, 170th-class15453 lane) is WIN-form
(result=1): claim pin `88,0,15000000,1,2985233`, third
result=1 nodes=3434613, matching the WIN-form partner r1613
node-exactly. The xcheck verifies the result=1 values at four
independent layers: claim pin, gate raws (4 passes), third A/B
pair, and the partner lane originals. Per the standing epistemic
rule, result=1 is a per-row df-pn gate result, NOT a board
verdict; no verdict is consumed here.

## Disclosed two-invocation log shape (verified)

The 1808z session disclosed that the first driver invocation
(18:20:57Z) ran with the batch-9 BANK path constant and stopped at
the 300s bash budget mid-r48495-third; the recovered bank holds
the first invocation's r48495 gate raws and the resume's third
pair. The xcheck enforces the disclosed shape: single
PINHZ10_START marker, r48495 START twice with both gate log lines
identical modulo timestamp, resume SKIP x5 + final resume-safe
SKIP x6, two PINHZ10_DONE blocks, zero conflict tokens.

## Reproduction

`python3 scripts/xcheck_pinhz10bank_1744z.py` — self-contained
against the knowledge mount (both banks + pinned worklist +
partner lanes) and the fetched kit input/; prints
`XCHECKPINHZ10BANK_OK checks=493 BAD=0`. Two consecutive runs are
byte-identical.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure). Scheduled task; user's
computer not reachable.
