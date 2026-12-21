# Session log: n11 1016 stage-1 census re-derivation second-host re-execution (2020z)

Session: 2026-12-09, ~20:07-20:20Z, long-lane scheduled session (mount
unreachable; repo-side work only, GitHub-connector fetch/push). Second host
= the Vibe upgraded sandbox (Python 3.12.14, bash/coreutils/jq).

## 1. Target selection (~20:07Z)

Main head was the 2015z SHV addendum fixup (29b4d886, this session's own
earlier publication). The ranks 3-5 lane work is mount-bound and the 1850z
F1/F2/F3 manifest regeneration is chain-owner-waiting, so the highest-value
repo-side item was the newest unverified publication: the 1955z stage-1
census re-derivation kit (bb302536, 19:55:32Z, published by the parallel
session ~30 minutes earlier). It is fully re-runnable from 32 pinned public
inputs, and its conclusions feed every stage-2 decision.

## 2. Staging, zero-transcription (~20:08-20:12Z)

The 32 inputs live in six published kits (1445Z census d2d2b3b0; 20261207
ledger 0b45c708; 5746 closeout preverify 575aa542; 1850Z closeout 1bca2b2c
+ C2-C6 state at bb302536; 1810Z queue-drain b1818757 + ADDENDUM 3ebbd426;
1815Z delta c8876500); repo paths were located with GitHub code search.
Fetching in three batches made each run_typescript return >100 KB, so the
platform saved each tool-result JSON to the sandbox; `jq -j` then extracted
each `resource.text` byte-exactly (the same zero-transcription method the
1950z kit established; here generalized to 33 files including a 49,702-byte
parser). sha256 verification at staging: 33/33 OK against the 1955z README
input table + its MANIFEST parser pin; the two published output blobs were
also re-fetched and re-hashed (2/2 MATCH). The CRLF inputs kept their \r\n
(no write_file in the path), and the two SHV-F1 no-trailing-LF blobs matched
their content pins.

## 3. Re-execution (~20:13Z)

`python3 scripts/stage1_rederive.py --input input --output out/runN`:

- run1: exit 0, stderr `OK=159 BAD=0` (13 bytes, the parser's progress
  line), last report line `STAGE1_REDERIVE_OK=159 STAGE1_REDERIVE_BAD=0`,
  report.txt sha256 507e504b..., stage1-summary.csv sha256 b59e1210...;
- run2: identical in every respect;
- cmp: run1 == run2 (both outputs), AND run1 == the published 1955z blobs
  (both outputs), so the re-execution reproduces the published kit
  byte-for-byte.

The parser's internal S0 re-verified all input pins at run time, so the
159 OK checks include a second, independent pin audit.

## 4. Findings

- REEXEC_OK: no defects found. The 1955z kit is exactly reproducible on a
  second host from its public inputs alone; no transcription incidents
  occurred at all under the zero-transcription staging path (vs the two
  hand-transcription incidents the 1955z session itself disclosed and the
  one in the 2015z ranks35 session earlier today).
- Method note: the batched-fetch -> saved tool-result JSON -> jq -j path
  is confirmed to scale to ~60 KB single files and 33-file batches, and to
  preserve CRLF and missing-trailing-LF forms byte-exactly. It should be
  the default staging method for future second-host kits.

## 5. Epistemic state

No verdict is consumed anywhere; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping, not distance. **11x11 empty board:
UNKNOWN.** check.py/build.py not run (no repo checkout; standing
convention disclosure).
