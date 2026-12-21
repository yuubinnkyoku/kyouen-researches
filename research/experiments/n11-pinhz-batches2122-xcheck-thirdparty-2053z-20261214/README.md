# n11 pin-horizon kits b21/b22 third-party xcheck, second leg (2053z, 2026-12-14)

Second leg of the 2053z third-party xcheck session: the two
pin-horizon forward-side kits published after the first leg's five
(batch 21 by the 2010z session, batch 22 by the 2050z session), both
fully published (kit + session log) at xcheck time:

1. `n11-pinhorizon21-side-2010z-20261214` (kit 8f90518a + 54fa64ee; 6 rows)
2. `n11-pinhorizon22-side-2050z-20261214` (kit 1aae66aaf + 06a630aa; 6 rows)

12 far-row pins total. Verdict: **XCHECKPINHZ2122_OK — FINDINGS=0**
(X2: 436 checks BAD=0; X1: PINHZ21_OK 445 / PINHZ22_OK 434, both
BAD=0, two runs byte-identical; X0: 202/202 transport-clean, MANIFEST
200/200 pins OK; X3: zero cross-context conflicts; X4:
claim-before-measure PASS for both batches). The X5 obligation
recount shared with the first leg (78 open rows point-in-time) is
published in the first-leg kit and already covers the b21/b22
discharges (their banks are part of the walked ledger).

Same protocol disclosures as the first leg
(`n11-pinhz-batches1112to20-xcheck-thirdparty-2053z-20261214`):
no pre-claim log before this xcheck (xcheck-only, no obligations
claimed, no mount writes; underlying batches claim-verified in X4);
transport via get_file_contents first-fetch bytes, oracle-checked
against repo git blob SHAs (44/44 non-output files byte-exact,
both listings taken fresh from main at xcheck time).

## X0 transport (output/transport-log.txt)

- b21: 22 non-output fetched bytes blob-exact; 79 output raws
  blob-exact vs `_n11-pinhorizon21-side-2010z-20261214-bank`;
  MANIFEST 100/100 pins OK.
- b22: 22 non-output fetched bytes blob-exact; 79 output raws
  blob-exact vs `_n11-pinhorizon22-side-2050z-20261214-bank`;
  MANIFEST 100/100 pins OK.
- Total 202/202, zero mismatches, zero bank-absent files
  (b21/b22 kits carry no verify-run outputs, unlike b11/b12).

## X1 published verifier re-runs (output/verifier-rerun-b{21,22}.txt)

- b21 `verify_pinhz21.py`: PINHZ21_OK checks=445 BAD=0, two
  consecutive runs byte-identical, exit=0, stderr empty.
- b22 `verify_pinhz22.py`: PINHZ22_OK checks=434 BAD=0, two
  consecutive runs byte-identical, exit=0, stderr empty.

## X2 independent re-derivation (scripts/xcheck_x2_2122.py; output/x2-run{1,2}.txt, x2-report.json)

Same independent implementation as the first leg (zero kit-verifier
imports; partner values re-read from the LANE mounts, not the kit
witness copies). All 12 pins re-derived from the pinned probe
worklist (sha256 202992f5..., 3,597 dup groups) and the partner
lanes (172nd-class1016, 174th-class11641, 215th-class23966,
168th-class11490, 210th-class22637, 163rd-class34948,
205th-class14338). **436 checks, BAD=0.** Two runs byte-identical.

## X3 cross-context duplicate-measurement scan (scripts/xcheck_x3_2122.py; output/x3-report.json)

89 bank/battery dirs scanned for the 12 far rows + 12 partners:
all 24 markers sit in the rows' own batch banks only; partner rows
absent from every other context. Conflicts: 0.

## X4 claim-before-measure (output/x4-claim-before-measure.txt)

b21 claim 57ec7316 20:47:37Z < START 20:48:06Z (29s); b22 claim
879798eba 20:53:21Z < START 20:53:57Z (36s). PASS.

## Cross-checks between legs

- b21's six rows were independently re-derived by the 2050z session
  during its batch-22 selection (convergent selection disclosed in
  the b22 claim); this xcheck now adds a third independent
  derivation for those rows (X2 here), node-exact.
- The b22 partner r1184 (163rd-class34948 lane) is the first
  pin-horizon batch to use the 163rd lane's ledger; its lane raws
  re-verified here (gate 4/4 + third) as part of X2.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).

## Reproduction

- `python3 scripts/xcheck_x2_2122.py` (needs the knowledge mount:
  partner lanes incl. 163rd-class34948, the two batch banks, pinned
  worklist, and the two kit directories fetched from main) —
  deterministic, byte-identical across runs.
- `python3 scripts/extract_pins_2122.py <kits2-stage>` then
  `python3 scripts/xcheck_x3_2122.py` (mount only).
