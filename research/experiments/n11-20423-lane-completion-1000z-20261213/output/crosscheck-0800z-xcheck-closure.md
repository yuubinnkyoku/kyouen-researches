# 20423 owner-vs-0800z-xcheck CSV byte-identity closure (2026-12-13 ~10:30Z)

Closes the OPEN item of the 0800z third-party xcheck kit
(`research/experiments/n11-20423-completion-xcheck-thirdparty-0800z-20261213/`),
i.e. the 20417-pattern final step: byte-identity of the owner-side
completion CSV against the third-party re-derivation CSV.

## Finding: BYTE-IDENTICAL (git blob sha1 equality)

- Owner-side (this kit, 1000z session):
  `output/results-gate-20423.csv`, 4960 bytes, header + 58 rows,
  sha256 2643582e75e081f3a4f20e0a9d219aa992846a745a6ad102c9d11c29aaa5393a,
  git blob sha1 a87beea5a97a2bc96fcd1c8280e3a6f154e4ba1b
  (computed locally: { printf 'blob %d\0' $(wc -c < f); cat f; } | sha1sum).
- 0800z xcheck kit: `output/results-gate-20423.csv`, 4960 bytes,
  git blob sha1 a87beea5a97a2bc96fcd1c8280e3a6f154e4ba1b
  (from the repo tree listing of that kit's output/ directory;
  the directory-listing sha field is the git blob sha1).
- Equal blob sha1 => byte-identical content, machine-verified on both
  sides without transferring the file body.

## Significance

The two CSVs were produced by two independent assembler adaptations
(this kit's pinned owner-side assembler vs the 0800z kit's NEW
assemble_lane20423_xcheck.py) from the same lane raws. Byte-identical
output is the strongest form of the 20417-pattern final step: the
58/58 agreement reported by the 0800z kit is now equality at the
artifact level, not just per-field agreement.

## Epistemic status

Standard 11x11 empty board remains UNKNOWN. No verdict consumed;
result=1/2 rows are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). Scheduled task; user's computer not reachable.
