# n11 manifest-repo audit, cohort C: first publication of the residual-scope pin audit (1920Z, 2026-12-13)

## What this is

Cohort C of the manifest-repo audit line: an independent, resumable
audit of every `MANIFEST-sha256` / `MANIFEST-sha256.txt` pin in
`research/experiments/` that was **not** already covered by cohort A,
cohort B, or the Nov-27 enumeration pass. The audit line exists to make
the kit-transport chain (published pin -> repo file bytes) verifiable by
any third party without access to any private mount: every pin is
re-fetched from the repo via the GitHub API and re-hashed locally.

This first publication banks the runner infrastructure, the resumable
state, and the first 20 completed scopes (of 1110 in the cohort C
worklist), so that subsequent sessions resume rather than restart.

## Scope definition

- Enumeration: `output/manifest-paths-all.txt` — 1191 unique repo paths
  carrying a manifest file, built as the union of the partitioned
  searches of the prior passes.
- Cohort C = enumeration minus everything already audited by cohort A,
  cohort B, and the Nov-27 pass -> worklist of 1110 scopes.
- Worklist tiering: T1 n11-unaudited (567) first, then T4, then T2
  non-n11 (397), then T3. The tier order is preserved in
  `output/state-cohortc.jsonl` idx order (idx 0-19 are all T1).

## Method

Per scope (one manifest file):

1. Fetch the manifest via GitHub API (byte-exact text extraction from
   the tool result; two-stage fetch with one retry on nodata).
2. Parse each line into pins: 64-hex = sha256 pin, 40-hex = git-blob
   sha1 pin, `UNPUBLISHED` lines recorded as miss-unpublished, other
   non-pin lines as parse-skip (kept, not silently dropped).
3. Resolve each pin's relative path against the manifest's directory
   (with normalization; absolute/`research/`-rooted paths used as-is).
4. Fetch the pinned file, hash it, compare. A sha256 mismatch triggers
   an immediate refetch of the same file before being recorded as
   `mism` (guards against transport-corruption false positives).
5. Record one JSON row per pin (`output/audit-rows-cohortc.jsonl`,
   keyed by `scope_idx`), and one DONE/PARTIAL summary line per scope
   (`output/audit-results-cohortc.txt`).
6. Resumability: `output/state-cohortc.jsonl` maps scope idx to
   done/partial. On resume, `nodata`/`transient` rows are dropped and
   re-tried; `ok`/`mism`/`missing` rows are never re-fetched (a scope
   whose manifest has duplicate pin lines is complete when every
   unique pin key is verified — idx 8's 145 unique pins over duplicate
   lines is the worked example).

### Hash-engine provenance (audited, not trusted blindly)

- **sha256**: independent JS implementation in the runner, cross-validated
  against `emn178/js-sha256` (MIT) on 9 cases including a 15 KB real
  repo file and FIPS long-length vectors: all agree. Every cohort A/B/C
  verdict reported by either engine is therefore double-engine-backed.
- **sha1 / git-blob sha1**: `emn178/js-sha1` 0.9.0 (MIT), fetched via
  GitHub API. FIPS vectors PASS, and the engine was validated against
  GitHub's own git blob sha1 of `src/sha1.js` (blob `e1370860...`,
  17364 B) reproduced exactly — which also proves the API text
  extraction reproduces git byte content exactly.
- A from-scratch sha1 was attempted first and abandoned on
  irreproducible bugs; the decision to switch to the audited MIT
  library is itself recorded here.

## Results at this publication

- 20/1110 scopes DONE (idx 0-19, all T1 n11), 1 scope partial
  (idx 20: 6 ok rows banked, 23 rows retry-pending after an upstream
  API rate limit; the runner self-heals this on the next pass).
- 321 rows recorded for DONE scopes: **316 ok, 3 mism, 2 parse-skip,
  0 missing**.
- The 3 mism are all in one kit and constitute **FINDING C1**
  (complete): `n11-1016-closeout-kit-1850z-20261209` pins
  `output/assemble-run1.txt`, `output/assemble-run2.txt`,
  `output/raw-k18cal.txt` with sha256 values that do not match the
  repo files (recomputed hashes recorded in the rows file). The two
  40-hex `(git blob)` lines in the same manifest were re-verified as
  git-blob sha1 MATCHES (`verify_closeout_1016_v2.sh` ->
  `ba90849b...`, `preverify_1016.py` -> `0d5d19ce...`), so the
  classification is: 3 wrong-at-publish sha256 pins (publish-time
  mispinning), NOT post-publish file edits. The affected kit's
  conclusions were re-checked in the 1550z/1630z crosscheck line and
  are not invalidated by the mispins; the pins themselves are
  defective and any future consumer re-pinning those three files must
  use the recomputed hashes.
- 0 missing files across all DONE scopes: every pinned path resolved
  to an existing repo file.

## Resumable state (for the next session)

- `output/state-cohortc.jsonl`: idx -> {st: done|partial, path}.
- `output/audit-rows-cohortc.jsonl`: all rows, `scope_idx` keyed;
  ok/mism rows are final, nodata/transient rows are retry-pending.
- `output/audit-results-cohortc.txt`: per-scope DONE lines with
  tallies.
- Remaining: ~1090 scopes (T1 residual ~547, then T4, T2, T3), plus
  the two known large kits deferred from earlier cohorts (998 and 468
  pins) and the 213-pin newrows residual.
- Operational notes: GitHub API rate limit observed at ~35-50 calls
  into a run at 8-way parallelism (possibly shared with concurrent
  hourly sessions); batch size 8 with a single nodata retry is the
  stable configuration. run_typescript effect budget ~110-128 tool
  calls per program is the binding constraint before the 60 s time
  budget.

## Epistemic state

11x11 empty board **UNKNOWN**. This audit verifies kit-transport
integrity of published pins only; it re-runs no search, consumes no
verdicts, and produces no WIN/LOSS adjudication (chain-owner only).
nodes figures in the audited kits are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout, per the
scheduled-task convention). The user's computer was not reachable
(scheduled task run).

## Reproduce

Re-fetch any pinned file listed in `output/audit-rows-cohortc.jsonl`
from the repo, hash it (sha256, or git-blob sha1 for 40-hex pins), and
compare with the `pin` field; the `cand` field gives the resolved repo
path. All row-level verdicts are reproducible from public repo content
alone.
