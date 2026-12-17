# X1: 3x rerun byte-identical record (2305z kit)

Command (per run): `scripts/runall.sh <dir>` = for n in 5 13 19 22 23 24 25:
`node --max-old-space-size=800 scripts/census.js n <dir>/census-n<n>.json`

Three full runs (run1, run2, run3) on the final script
(census.js with candThresh refactor + sample stride 500), Node v22.23.5.
Published output/ files == run1. sha256 of each census output:

| n  | sha256 (identical across run1/run2/run3) |
|----|-------------------------------------------|
| 5  | 6d5bab36786ffb7f40e83451f8794ea6d766a6355515d7c774ee7268acac7103 |
| 13 | 7803bf584a5b6b817159f7184634b631d6f783ccd37d14fdab5b3d9f82630a93 |
| 19 | a1e1f7f69a35d3af118604700a2e77aa732ef8ac7b2b3a07448d71bccbb6addd |
| 22 | 60398b528b1fc03aa35a23369df9b5951dd0945fac161f0318a4191281f45d15 |
| 23 | 71f8594fd5347793e91e52d721b8c147b9ccfa91f319a64b0e8ad186cb80c5bb |
| 24 | 80a8d6f46f4512090188f38ed6bc4a8e19734cac7c065e47e62a70684bb84c81 |
| 25 | 0c5df4ce4165c317ce6b96e4980619558bb52f3bae8d9fe06294747c995435f8 |

All 7 boards x 3 runs byte-identical (21/21). check-anchors.json and
rc-verify.json regenerated from run1 outputs: allPass=true both.

Timing (stdout only, not part of outputs): full 7-board run ~63-65 s
wall; n=25 alone ~17 s (pass1 ~5.3 s, BigInt64Array sort ~2.9 s,
pass2+aggregate ~12 s). cgroup memory limit ~1.04 GB; peak RSS ~400 MB
at n=25 (BigInt64Array of 45,559,800 candidates' upper bound).
