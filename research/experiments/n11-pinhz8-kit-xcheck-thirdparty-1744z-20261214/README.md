# n11 pin-horizon batch-8 kit third-party xcheck (1744z, 2026-12-14)

Third-party xcheck of the 1731z session's batch-8 kit
`research/experiments/n11-pinhorizon8-side-1731z-20261214/`
(kit commits 8437110d + 8f428802; measurement claim d7019977;
group erratum 83cf1608). Claim: 9cce3b7b (this session,
claim-before-work). All scopes PASS with **2 FINDINGS**
(integrity-metadata only, zero data impact, zero measurement
anomalies).

## Verdict: XCHECKPINHZ8KIT_OK, FINDINGS=2

| scope | result |
|-------|--------|
| X-BANK | XCHECKPINHZ8BANK_OK checks=416 BAD=0, 2 runs byte-identical (`output/bank8-run1.txt`, `output/bank8-run2.txt`) |
| X-TRANSPORT | 79/79 shared output files byte-exact (git blob SHA-1 vs durable bank); additions only verify-run1/2.txt; kit scripts byte-identical to bank copies (`output/transport-log.txt`) |
| X-INPUT | kit input CSVs, worklist-line members, and partner witnesses re-derived and byte-verified against the pinned worklist (202992f5...) and partner lane raws (inside the 416 checks, X7) |
| X-MANIFEST | 101/101 well-formed pins re-hash PASS; 1 malformed pin (FINDING F1) |
| X-KIT | published verify_pinhz8.py re-run 2x: PINHZ8_OK checks=433 BAD=0, byte-identical, and byte-exact vs published output/verify-run1/2.txt (`output/xkit-run1.txt`, `output/xkit-run2.txt`) |
| X-CLAIM | all six rows re-derived from the claim pins and matched against bank raws, kit tables, and partner lane raws (X1/X2/X3 of the bank script) |

## Independent verification content (X-BANK, self-written code, zero import from the owner's verifier)

Per row (r52541/r44406/r40470/r31277/r40447/r54221): gate 4
independent passes node-exact on replay fields 4-8 with empty .err
and `# replay_done`; gate.fields4-8 file and claim pin agreement;
third A/B pair identity on fields 1-8,10- (wallS excluded) with
claim pin agreement; partner lane re-read (r964/r939/r962 154th,
r2092 212th, r893 153rd, r2035 210th): partner gate node-exact and
equal to the batch row's gate, partner third ledger equal to the
batch row's third ledger modulo row id (cross-row witness
agreement); exactly-2-member group re-derivation by exact string
grep on the pinned worklist for all six groups, including the
erratum-affected r962+r54221 group (key 1157425104234217474) and
the separate r66+r960 group (key ...473, legal 80) whose awk
collapse caused the original claim DOC error; claim (17:47:28Z) <
PINHZ8_START (17:48:11Z) ordering; log hygiene: single START per
row, GATE/THIRD_PARTNER_MATCH 6/6, zero conflict tokens, SKIP tail
+ second PINHZ8_DONE; kit input CSV format and worklist member
fields; witness files byte-exact vs partner lane third.A raws.

## FINDINGS (disclosed verbatim)

- **F1 (malformed MANIFEST pin, integrity-metadata only)**: the
  published `MANIFEST-sha256` README.md pin is 47 hex chars, not
  64: `f01d7775e6e0cb9afb73de3f6839d2919d82d0214ccf92c`. It is
  exactly the true README sha256
  (`cd9e13fc4883c311` + the 47 chars above) with its first 17 hex
  chars lost. 101/102 pins are well-formed and all re-hash PASS
  (no stale pins). The pin as published cannot be machine-matched;
  the README bytes themselves are independently confirmed correct
  by the git blob SHA-1 listing (c12f7cbe...) and by re-fetch. No
  data impact; the measurement, bank, and all other kit files are
  unaffected.
- **F2 (verifier scope gap, undetectability of F1)**: the published
  verify_pinhz8.py S0 checks file PRESENCE only and never re-hashes
  MANIFEST pins, which is why PINHZ8_OK checks=433 BAD=0 passes
  despite F1. Recommendation (already the stated lesson of the
  1545z stale-pin finding and implemented in the 1744z batch-7
  verifier): every series verifier should re-hash all MANIFEST
  pins as part of S0.

Zero findings on measurement content: no PINHZ_CONFLICT, no
node mismatch, no pair mismatch, no hygiene anomaly (single START
per row, clean SKIP tail — contrast the batch-6 mount-append
anomaly and the batch-7 reclaim double-start incident, neither
present here).

## Reproduction

`python3 scripts/xcheck_pinhz8bank_1744z.py` — self-contained
against the knowledge mount (bank + pinned worklist + partner
lanes) and the fetched kit input/; prints
`XCHECKPINHZ8BANK_OK checks=416 BAD=0`. Two consecutive runs are
byte-identical.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure). Scheduled task; user's
computer not reachable.
