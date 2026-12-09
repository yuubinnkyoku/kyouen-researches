# 2026-12-09 n11 1016 stage-1 census re-derivation: second-host re-execution (2020z)

Session: long-lane scheduled run, ~20:07-20:20Z. Mount unreachable
(scheduled task); repo-side work only via the GitHub connector. Kit:
`research/experiments/n11-1016-stage1-census-rederive-second-host-reexec-2020z-20261209/`
(this commit). Target: the 1955z independent re-derivation kit (bb302536,
published by the parallel session ~30 min earlier), fully re-runnable from
32 sha-pinned public inputs; its conclusions feed every stage-2 decision
and it had not yet been re-executed anywhere.

## Result: byte-for-byte reproduction, zero defects

- Staging (zero-transcription): the 32 inputs (from the 1445Z census,
  20261207 ledger, 5746 preverify, 1850Z closeout, 1810Z queue-drain +
  ADDENDUM, and 1815Z delta kits, at their pinned commits) plus the parser
  were fetched in three batched connector reads (>100 KB each) whose
  tool-result JSON the platform saved to the sandbox; `jq -j` extracted
  every `resource.text` byte-exactly. Staging pin check: **33/33 OK**
  (32 inputs + parser `8b2c57db...`); the two published output blobs also
  re-hashed 2/2 MATCH. CRLF inputs (class-planner.csv, closeout-queue.csv)
  kept \r\n; the SHV-F1 no-trailing-LF blobs matched their content pins;
  no file content passed through the assistant (no hand transcription, so
  none of today's three transcription incidents could recur).
- Re-execution x2 (Python 3.12.14, seconds per run): both runs exit 0 with
  `STAGE1_REDERIVE_OK=159 STAGE1_REDERIVE_BAD=0` (stderr is the parser's
  progress line, 13 bytes, identical). report.txt sha256
  `507e504b...` and stage1-summary.csv sha256 `b59e1210...` are
  **byte-identical between runs AND to the published 1955z blobs** (cmp).
  The parser's internal S0 re-verified all 32 input pins at run time, so
  the 159 OKs include a second independent pin audit.

Consequence: the stage-1 census chain (1445Z baseline
2163/2028/677/2840/2645/50/50/49; 1815Z mid 2202/2069/674/2876/2681/51/51/
49; 1850Z stage-1 2241/2108/674/2915/2720/52/52/49; the 12/12
pre-registered expectations; the r2182 gate pin `2 26230967 30000000`
node-exact, third pin form-level) is now confirmed by three independent
exercises: the mount-side closeout, the 1955z re-derivation, and this
re-execution on a second host.

## Method note

The batched-fetch -> saved tool-result JSON -> jq -j staging path
(generalized from the 1950z kit's 21-file version to 33 files including a
49,702-byte parser) preserved CRLF and missing-trailing-LF forms exactly.
It should be the default staging method for future second-host kits.

## Epistemic state

No verdict consumed; WIN/LOSS adjudication chain-owner only; all rows
adoption-pending scratch; nodes are df-pn bookkeeping. **11x11 empty
board: UNKNOWN.** check.py/build.py not run (no repo checkout; standing
convention disclosure). Mount was unreachable (scheduled task); the
mount-side 9001/11426/11779 lane work is untouched by this kit.

## Next resume points

- 1955z kit's F1-F3 provenance findings remain for the chain owner;
  this re-execution found no new defects (the manifest pins are consistent
  with the public blobs along this staging path).
- mount session: 9001 closeout at LANE9001_DONE (ranks35 verifier x2,
  then 11426 -> 11779 in queue order); census collection and drain_check
  on the next planner; 13 forward-dup obligations open; r2182 third-INDET
  external battery.
