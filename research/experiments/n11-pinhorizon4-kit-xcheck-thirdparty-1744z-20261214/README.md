# n11 pin-horizon batch-4 kit third-party xcheck (1744z, 2026-12-14)

Independent third-party verification of the 1615z pin-horizon forward
side batch-4 kit `research/experiments/n11-pinhorizon-side-1615z-20261214/`
(orphan-reclaim publication by the 1645z session, commit 0b1639c87,
16:49:17Z). Claim: commit 5759c694 (17:57Z, claim-before-xcheck). This
was the only kit of the pin-horizon series without a third-party xcheck
(batches 1-3: cdf314d2; batch 5: fa7de47ea; batch 6: 908074bab).

## Result: XCHECKPINHZ4KIT_OK checks=176 BAD=0, FINDINGS 0

Two consecutive runs byte-identical (stdout and stderr; stderr empty).

### X0 transport (85/85 + 66/66)

Every published kit file was fetched back from main and written to a
staging copy; `sha256sum` verified all 85 MANIFEST-sha256 pins (the 20
zero-byte `.err` files cannot be fetched via the API and were created
locally as empty files; their pins are the empty-file sha256 and the
published listing shows size 0). All 66 durable-bank files
(`_n11-pinhorizon-side-1615z-20261214-bank`) are byte-identical
(`cmp`) to the published `output/` copies: the published raws are a
faithful copy of the primary evidence. Details: `output/transport-report.txt`.

### X1 published verifier rerun

`python3 scripts/verify_pinhz4.py <kit>` rerun twice against the
transport-verified staging copy: `PINHZ4_OK checks=330 BAD=0` both
times, byte-identical to each other and to the published
`output/verify-run1.txt` / `verify-run2.txt`, stderr empty
(`output/verify-rerun1.txt`, `output/verify-rerun2.txt`).

### X2-X6 independent re-derivation (zero import, 176 checks)

`scripts/xcheck_pinhz4kit_1744z.py` re-implements every check from
primary sources; nothing is imported from the kit:

- X2: pinned worklist (sha256 `202992f5...` re-verified) dup groups
  re-derived by string-exact lo:hi comparison — all five groups
  exactly-2-member, legal and s5_index match the claim table; input
  CSVs and worklist-line files verbatim.
- X3: gate 4-pass node-exactness on replay fields 4-8 per row; third
  A/B pair identity on fields 1-8,10- (wallS excluded); `.done` /
  `third.done` bookkeeping; all 20 `.err` files zero bytes; gate and
  third results agree per row.
- X4: partner lane raws re-read from the knowledge mount this session
  (r759 153rd-class10968, r1615 170th-class15453, r1341
  165th-class8956, r1062 160th-class30565, r929 154th-class23482):
  partner gates 4/4 node-exact and equal to the kit rows; partner
  third A/B pair-identical and full-field equal to the kit rows
  (fields 3-8,10-); claim-pinned expected ledgers (1f1f2565) all
  match; `input/` witnesses byte-equal to the partner third.A raws;
  partner `.done` bookkeeping consistent.
- X5: claim-before-measure ordering: claim 1f1f2565 (15:51:31Z) <
  PINHZ4_START (15:56:52Z); orphan-reclaim ordering: PINHZ4_DONE
  (16:03:14Z) < kit publication 0b1639c8 (16:49:17Z).
- X6: measure.log hygiene: exact block structure (PINHZ4_START with
  fleet pins, 5x5 per-row lines in claim order, PINHZ4_DONE last,
  27 lines), zero CONFLICT / HARD_ERROR / CORRUPT / DEADLINE_STOP
  lines, no extra re-scan blocks (unlike the batch-6 FINDING),
  byte-identical to the bank copy; README result table agrees with
  the raws.

## FINDINGS: none

The orphan-reclaim provenance disclosure in the kit README is fully
consistent with what this xcheck could verify: the measurement
predates the owner-container death, the raws on the mount are the
primary evidence, and the non-recoverable driver script (disclosed as
absent) is not needed to verify the record. The 1645z session's
XCHECKPINHZ4BANK_OK (130 checks) conclusion is independently
reproduced at the kit level.

## Self-disclosure

One bug in the xcheck script was found and fixed before publication:
the measure.log line-count formula initially omitted the PINHZ4_DONE
line (26 vs 27), producing a false BAD on a correct log; no false PASS
occurred at any point. The published script is the fixed version; both
published runs are from the fixed version.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
