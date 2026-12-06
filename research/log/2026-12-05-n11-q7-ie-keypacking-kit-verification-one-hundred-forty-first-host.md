# 2026-12-05 n11 q7 IE key-packing 139th-kit verification and payload-defect repair (141st host, kit 2)

Session log, 141st host, audit-only kit 2. HEAD at session start:
`d8480712`; kit 1 of this session (q6 s19 census perms 1..3) landed as
`6d78d09f` during the session. Parallel-lane state observed: the 140th host
kit 1 (q7 IE m=20 via checkpointed/split runner) had landed at 22:44-22:46Z.

## What was done

The 139th host kit 2 verified the q=7 all-full IE key-packing fix
(979102fc) on a second host, but this session found its published payload
incomplete and closed that, plus added third-host re-executions.

- Fetched the full 139th kit payload from main via the GitHub connector
  (17 files: README + 12 output + 4 scripts); all fetch-verified against
  their git blob sha1s. The README Files table lists `MANIFEST-sha256` and
  `output/second-host-verification.txt`; **neither exists on main**. The
  kit's own driver crashes at gate [0] (`FileNotFoundError`) as published.
- Reconstructed the manifest offline from the published payload alone, per
  the 139th driver's own exclusion spec (all kit files except the manifest
  and the verification capture): 17 entries. First reconstruction (16
  entries, README omitted) passes the driver only in a README-less
  directory; the correct in-place reconstruction includes README.md.
- Re-ran the 139th driver with the reconstructed manifest: **ALL GATES
  PASS**, twice, byte-identical (md5 `5bb0b5d743e395b9e9e823398c484551`,
  18 s per run). The reconstruction is pushable into the 139th kit dir as
  its missing `MANIFEST-sha256`, repairing the kit in place.
- Independently re-executed on this host (node, 1 core):
  repaired script m=15..19 (12.2 / 27.9 / 58.3 / 118.8 / 233.5 s; m=19
  N=530787099713037432, NC=16) and published pre-fix script m=17..19
  (54.4 / 113.4 / 215.9 s). All 8 records equal the published
  `orders_all.jsonl` records and the 139th kit artifacts (`ms` excluded).
- Reproduced the 139th kit's F1 live from the original experiment
  directory on main (`four-row-q7-allfull-bonferroni-20261205/scripts/orders_allfull.js`,
  blob `5b2b73fb`): rc=1, `ReferenceError: POW is not defined` at m=8.
- Re-checked the m=20 cross-values from the original directory: fixed
  N=2222301771651513197 (transfer-matrix K1715), broken-keypacking
  N=2220111863420387084 (Bonferroni violator, subsets_used 2241 < 3606).

## Findings

- **P1 payload defect of the 139th kit 2**: missing `MANIFEST-sha256` and
  `output/second-host-verification.txt` on main; the published kit was not
  re-runnable as-is. Payload bytes themselves are intact (17/17 blob pins
  match).
- **P2 offline repair**: the 17-entry manifest reconstruction makes the
  139th driver pass in place; shipped as
  `output/driver-rerun/reconstructed-MANIFEST-sha256`.
- **P3 third-host concordance**: m=15..19 repaired and m=17..19 pre-fix all
  reproduce the published records; the NC<=16 / m<=19 safety claim of
  979102fc is now verified at its boundary cell (m=19, NC=16) on three
  concordant hosts (139th kit, this kit, and the publishing host's own
  records).
- **P4/P5**: F1 (published fixed script not executable) reproduces from the
  primary record; m=20 cross-values re-confirmed from the original
  directory.

## Kit

`research/experiments/n11-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host/`:
README, MANIFEST-sha256 (13 payload files),
`output/driver-rerun/` (driver_run1.txt, reconstructed-MANIFEST-sha256),
`output/rerun/` (repaired_m15..19, prefix_m17..19, broken_m8.log),
`scripts/verify-q7-ie-keypacking-kit-verification-one-hundred-forty-first-host.py`.
Verification gates [0]-[8] all PASS; two runs byte-identical (md5
`f3b93a0cfb87835e5e8852c02f805750`); a tampered payload byte flips [0.1],
[2.2], [3.1], [3.2] to FAIL with rc=1.

## Disclosed limitations

- `second-host-verification.txt` of the 139th kit cannot be reconstructed
  from the payload (it was a driver-output capture); this kit's
  `driver_run1.txt` is the equivalent capture on a third host, not a
  resurrection of the 139th host's own output.
- The reconstructed manifest is byte-exact for the current main state of
  the 139th kit directory; any later change there requires a rebuild.
- m=20 IE re-execution remains with the 140th host kit 1 (checkpointed
  runner); this kit cross-checks values only.
- No game-theoretic measurement; the IE experiment counts walls, not
  verdicts.

## Epistemic statement

The standard 11x11 empty board is UNKNOWN. 19 roots; two-stone root {60,27};
third move {100,108}; every closure class (12643, 13758, 14103, 16513
included) is UNKNOWN at all times. No verdict is consumed. All rows are
adoption-pending scratch. WIN/LOSS rulings await the chain owner. nodes/wall_s
are df-pn bookkeeping. This kit audits reproducibility and another host
kit's completeness only; it makes no game-theoretic claim.

## Addendum (same session, post-push audit)

- **Manifest-presence audit of the recent host kits**: checked
  `MANIFEST-sha256` existence on main for all 30 host-kit directories of the
  131st-142nd era visible in the experiments listing (the GitHub directory
  listing caps at 1000 entries; the 140th kit 1 was checked separately via
  its commit). 29/30 have their manifest; the only missing one is the known
  139th kit 2 defect (P1). The defect is isolated, not systemic.
- **Publication hygiene note**: the kit landed in three commits
  (`7efb63f5`, then fixups `2def0b74` and `1e1ac190`). The fetch-back blob
  verification caught two transcription corruptions introduced between the
  locally tested files and the pushed payload: an extraneous `run_js`
  helper in the verify script (+102 bytes) and a one-character hash typo in
  the shipped `reconstructed-MANIFEST-sha256` (`592a9d0` for `592d9d0` in
  the orders_all_published.jsonl entry). Both were re-pushed byte-exact;
  the final state is blob-verified for all 15 files. Lesson recorded for
  future hosts: never transcribe payload content by hand - generate the
  push payload programmatically, and verify the blob sha of every file
  after push (computing the blob sha in-pipeline before push, as done in
  fixup `1e1ac190`, removes the residual risk).

Generated by Mistral Vibe.
