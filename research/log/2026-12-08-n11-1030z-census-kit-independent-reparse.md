# 2026-12-08 n11 1030Z census kit: independent re-parse ALL PASS (10:37Z session)

Session: 2026-12-08 ~10:37Z long-term-lane session (independent of the
publishing ~10:06Z session; same method as the 225th-kit re-parse
f35cb459 and the 6040-kit re-parse 68689353).

## What was verified (all machine-checked, from the staging mount
`_coverage-census-20261208-1030z/` and the published MANIFEST pins)

1. **Published-file pin check: 15/15 exact.** All 15 files published in
   `research/experiments/n11-coverage-census-midflight-1030z-20261208/`
   (README, 5 snapshot parts, 5 outputs, 3 scripts, determinism-check)
   match the published MANIFEST-sha256 pins byte-exact on the staging
   mount.
2. **Snapshot reconstruction: byte-exact.** Concatenation of the 5
   line-aligned parts reproduces the gather's full
   raw-done-snapshot.txt (cmp clean).
3. **Clean-dir pinned-script re-run: 5/5 outputs sha256-exact.** Both
   pinned scripts (dupkey_ledger_v2.py f935090d..., class_planner.py
   1c2b071d...) were copied into a fresh working dir with ONLY the
   published inputs (5 snapshot parts + 2 ledger-measured-rows parts +
   pinned probe-worklist 202992f5... + results-170th-kit.md +
   results-180th-shv.md) and re-run. All 5 outputs are sha256-exact
   against the published pins: class-planner.csv 7c6e3f79...,
   closed-groups.csv 97dcbe59..., closeout-queue.csv 799daa0e...,
   key-secured-gain.txt cc3dc6e3..., ledger-v2-report.txt 2d349b37...
4. **Determinism: second full re-run byte-identical** (all 5 outputs
   cmp-clean against the first re-run).
5. **Console headline reproduction:** worklist rows 63,758 (pin
   asserted); raw gate rows 1,433 / raw third rows 1,295 / ledger
   coverage rows 1,259; same-row gate true conflicts 0; dup groups
   3,597; closed 14, PASS node-exact 14, FAIL 0; measured keys 1,954
   of 59,962; closeout queue head 22637(1) > 11641(12) > 25835(18) >
   14743(21) > 15453(31) > 23966(31) > 16008(33) > 34912(34) >
   14171(40) > 5160(44) > 14161(47) > 5746(48)... — all identical to
   the published README.

## Notes

- One re-run subtlety recorded for future re-parsers: the scripts read
  the chunked `*.partNofM` files by glob, NOT the joined files; a
  clean dir must carry the parts as published (a first attempt with
  joined files parsed only 6 gate rows and was discarded before any
  comparison).
- The re-run outputs are NOT republished (sha256-identical to the
  published kit files; zero new information, same convention as the
  225th-kit re-parse).
- The kit's repair-invariance claim (torn 1st gather vs repaired
  snapshot producing byte-identical outputs) was NOT re-executed here;
  the torn intermediate is not published. The published repaired
  snapshot's pipeline is what was verified above.

## Epistemic state

Standard 11x11 empty board UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention).
