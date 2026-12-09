# n11 1016 stage-1 census re-derivation kit: second-host re-execution (2020z, 2026-12-09)

Second-host (non-mount) RE-EXECUTION of the 1955z independent re-derivation
kit (`n11-1016-stage1-census-rederive-1955z-20261209`, commit bb302536):
the published parser `scripts/stage1_rederive.py` was re-run twice from the
32 sha-pinned public inputs, re-staged byte-exactly from main by a
zero-transcription path (batched GitHub-connector fetch -> saved tool-result
JSON -> `jq -j` byte-exact extraction; the 1815Z CRLF lesson's `write_file`
normalization path is never touched, and no file content passes through
the assistant).

## Results (identical to the published run)

- run1 and run2: exit 0, stderr `OK=159 BAD=0` (13 bytes, identical)
- last report line both runs: `STAGE1_REDERIVE_OK=159 STAGE1_REDERIVE_BAD=0`
- output/report.txt: sha256
  `507e504b22570039647dc79cceec8d243319ecf6b14b8b8b0a1f52fb83006c88`
  -- byte-identical between runs AND byte-identical to the published blob
- output/stage1-summary.csv: sha256
  `b59e121000628a80cad788910b7a3f04791572e10f094b39e443ccd6c7abe186`
  -- same, byte-identical both ways

So the stage-1 census chain numbers (baseline 1445Z 2163/2028/677/2840/2645/
50/50/49; mid 1815Z 2202/2069/674/2876/2681/51/51/49; stage-1 1850Z
2241/2108/674/2915/2720/52/52/49; the 12/12 pre-registered expectations
cross-check; the r2182 gate pin `2 26230967 30000000` node-exact and the
third form pin) are now confirmed by three independent exercises: the
mount-side closeout (1850Z kit), the 1955z independent re-derivation (new
parser), and this re-execution of that parser on a second host.

## Staging (zero-transcription)

All 32 inputs + the parser were fetched from main (bb302536) in three
batched connector reads whose tool-result JSON (>100 KB each) the platform
saved to the sandbox; `jq -j` extracted each `resource.text` field
byte-exactly. `output/input-pins-verified.txt` records the staging sha256
checks: 33/33 staged files OK (32 inputs + parser pin `8b2c57db...`) plus
the two published output blobs re-hashed at staging (2/2 MATCH). CRLF
inputs (class-planner.csv 36,521 B, closeout-queue.csv 19,026 B) kept
their \r\n through extraction; the SHV-F1 no-trailing-LF public blobs
(raw-k18cal.txt, assemble-run1.txt) matched their content pins, so the
1850Z manifest defect class is not triggered by this staging path. The
parser's internal S0 block re-verified every pin again at run time (its
159 checks include them).

Runtime: Python 3.12.14, a few seconds per run, no network, no worklist,
no mount state. `output/reexec-console.txt` is the run transcript;
`output/determinism-check.txt` is this host's own determinism record
(identical values to the 1955z kit's own).

## Epistemic status

11x11 empty board: UNKNOWN. No verdict is consumed anywhere; WIN/LOSS
adjudication is chain-owner only; every row remains adoption-pending
scratch; nodes are df-pn bookkeeping, not game-theoretic depth. check.py /
build.py not run (no repo checkout; standing convention disclosure). The
user's computer (mount) was unreachable this session (scheduled task).
