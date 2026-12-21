# n11 pin-horizon batch-9 kit third-party xcheck (1744z, 2026-12-14)

Third-party xcheck of the 1808z session's batch-9 kit
`research/experiments/n11-pinhorizon9-side-1808z-20261214/`
(kit commits 3fcd7e1d + 074cbf8c; measurement claim d1860eda
18:10:22Z). Claim: 892e8e6d (this session, claim-before-work).
All scopes PASS, **zero findings**.

## Verdict: XCHECKPINHZ9KIT_OK, FINDINGS=0

| scope | result |
|-------|--------|
| X-BANK | XCHECKPINHZ9BANK_OK checks=416 BAD=0, 2 runs byte-identical (`output/bank9-run1.txt`, `output/bank9-run2.txt`) |
| X-TRANSPORT | 79/79 shared output files byte-exact (git blob SHA-1 vs durable bank); additions only verify-run1/2.txt; kit driver byte-identical to the knowledge-mount driver copy (`output/transport-log.txt`) |
| X-INPUT | kit input CSVs, worklist-line members, and partner witnesses re-derived and byte-verified against the pinned worklist (202992f5...) and partner lane raws (inside the 416 checks, X7) |
| X-MANIFEST | 102/102 pins well-formed (64 hex) and all re-hash PASS (no batch-8-style malformed pin) |
| X-KIT | published verify_pinhz9.py re-run 2x: PINHZ9_OK checks=434 BAD=0, byte-identical, and byte-exact vs published output/verify-run1/2.txt (`output/xkit-run1.txt`, `output/xkit-run2.txt`) |
| X-CLAIM | all six rows re-derived from the claim pins and matched against bank raws, kit tables, and partner lane raws (X1/X2/X3 of the bank script) |

## Wrong-bank incident absence (per the 1808z disclosure)

The 1808z session disclosed that the batch-10 driver's first
invocation (18:20:57Z) ran with the batch-9 bank path constant
(sed left `pinhorizon9` unmodified) before recovery. The xcheck
verifies the batch-9 durable bank is clean: zero batch-10 row
files (r54440/r56425/r54236/r9030/r44425/r48495), zero PINHZ10
tokens in measure.log, exactly 79 files, single PINHZ9_START, two
PINHZ9_DONE blocks (original + disclosed resume-safe re-run), clean
SKIP tail.

## Independent verification content (X-BANK, self-written code, zero import from the owner's verifier)

Per row (r23916/r56411/r9555/r40586/r30799/r31503): gate 4
independent passes node-exact on replay fields 4-8 with empty .err
and `# replay_done`; gate.fields4-8 file and claim pin agreement;
third A/B pair identity on fields 1-8,10- (wallS excluded) with
claim pin agreement; partner lane re-read (r2134 215th-class23966,
r936/r930 154th-class23482, r2201 172nd-class1016, r2110
212th-class23960, r2013 210th-class22637): partner gate
node-exact and equal to the batch row's gate, partner third ledger
equal to the batch row's third ledger modulo row id; exactly-2-
member group re-derivation by exact string grep on the pinned
worklist for all six groups; claim (18:10:22Z) < PINHZ9_START
(18:11:33Z) ordering; log hygiene: single START per row,
GATE/THIRD_PARTNER_MATCH 6/6, zero conflict tokens, SKIP tail +
second PINHZ9_DONE; kit input CSV format and worklist member
fields; witness files byte-exact vs partner lane third.A raws.

## Reproduction

`python3 scripts/xcheck_pinhz9bank_1744z.py` — self-contained
against the knowledge mount (bank + pinned worklist + partner
lanes) and the fetched kit input/; prints
`XCHECKPINHZ9BANK_OK checks=416 BAD=0`. Two consecutive runs are
byte-identical.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure). Scheduled task; user's
computer not reachable.
