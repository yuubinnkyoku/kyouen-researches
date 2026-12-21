# n11-11779-completion-repo-rerun-0350z-20261212

Repo-only reproduction of the published class-11779 lane completion kit
(commit 182e16e4,
`research/experiments/n11-11779-lane-completion-0330z-20261212/`).

## Purpose

Prove that the published completion kit is **self-contained for independent
verification**: a third party with only the published repo files can
reconstruct the lane's primary raws and reproduce every published verification
artifact byte-exactly, without access to any private sandbox state.

## What is re-derived, and from what

The only input not carried inside this rerun kit is the 224KB lane-output
gather (`input/lane-output-gather-11779.txt` in the completion kit, sha256
`ce769fc67aef7e053b1dedcb163e4ada9a3e5321f481bcfe7b99e7788e16b9be`), read
from the completion kit and pin-verified before use (same optional-external-
input-by-pin convention as the 11426 third-party kit). Every other input is
carried in this kit and sha256-pinned against the completion kit's own
MANIFEST.

Stages (all in `scripts/repo_rerun_11779.py`, pure stdlib, deterministic):

- **R0** pin verification of the 10 carried files + the external gather.
- **R1** unpack the gather into a temp reconstruction (721 files); re-gather
  and byte-compare with the published gather (round-trip byte-exact,
  223,995 bytes).
- **R2** reconstruct `rows7899-7957-facts.txt` (a lane-INPUT file the gather
  does not carry) from the published results CSV alone (row,key,legal).
- **R3** re-derive the published results CSV **field-by-field for all 59
  rows** from the reconstructed raws: gate pp1-4 node-exactness (4 passes
  identical), key/legal/cap/verdict/nodes, `.done`, third A and B
  (result/nodes/key), third A/B pair-identity, `.third.done`. This is an
  independent third re-implementation of the assembler measurement over the
  FULL row set (the obligations script covers only the 6 dup rows). The
  re-derived CSV is byte-identical to the published one.
- **R4** re-run the two published verification scripts against the
  reconstruction with ONLY the hardcoded `LANE` path constant adapted (one
  exact string replacement, asserted to occur exactly once in each script);
  each script run twice; outputs byte-compared with the published verify
  logs.

## Results (machine-checked, this session)

- `REPO_RERUN_11779_OK=24 BAD=0`, exit 0, run1 == run2 byte-identical
  (sha256 `7c2edb6657d0e473099909f12a1b8b5216966ee57b483e8e6e21f77b05ed8fb8`).
- R1: 721/721 files unpacked, gather round-trip byte-exact.
- R3: 59/59 rows, all 10 CSV fields + `.done`/`.third.done` match;
  re-derived CSV == published results CSV byte-exact.
- R4: obligations rerun == published `obligations-run1.log` byte-exact
  (3,178 chars, OK=50 BAD=0 PENDING=0, exit 0 both runs); census rerun ==
  published `census-run1.log` byte-exact (2,113 chars, OK=33 BAD=0, exit 0
  both runs); both deterministic (run1==run2).

## Files

- `scripts/repo_rerun_11779.py` -- the rerun verifier (R0-R4).
- `scripts/published/` -- byte-exact copies of the two published scripts
  (obligations, census), as re-run by R4.
- `input/` -- byte-exact copies of the published kit inputs (obligations CSV,
  corrected queue-drain expectations, stage-4 census expectations) plus the
  published results CSV (`results-gate-11779.published.csv`).
- `verify-published/` -- byte-exact copies of the four published verify logs.
- `output/` -- rerun-run1.log / rerun-run2.log (full R0-R4 reports),
  obligations-rerun{1,2}.log, census-rerun{1,2}.log,
  results-rederivation-11779.csv (the R3 re-derivation).
- `MANIFEST-sha256` -- sha256 of every file above.

## Reproduce

```sh
python3 scripts/repo_rerun_11779.py \
  research/experiments/n11-11779-lane-completion-0330z-20261212/input/lane-output-gather-11779.txt
```

(from a checkout root; the single argument is the gather, pin-checked).

## Epistemic status

This rerun verifies the published kit's self-containedness and the
consistency of its published artifacts. It does NOT consume verdicts: the
59/59 LOSS(2) results remain adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive duty; nodes are df-pn ledger counts, not
distances. **The 11x11 empty board remains UNKNOWN.** check.py/build.py were
not run (no repo checkout; per standing convention).
