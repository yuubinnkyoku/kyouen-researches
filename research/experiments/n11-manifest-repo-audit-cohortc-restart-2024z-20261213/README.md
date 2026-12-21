# n11 cohort C manifest-repo audit restart kit (2026-12-13, 2024z): v2 worklist rebuild after sandbox environment reset + 4-entry re-audit (0 MISMATCH) + FINDING C2 re-confirmation

Third-party audit of MANIFEST-sha256 pins for the "cohort C" kit set
(manifest kits dated 2026-11-28..2026-12-11). This kit is a RESTART: the
previous audit segment (same day, pre-20:05Z) reached 88/328 entries of its
worklist (all 0 MISMATCH) inside a sandbox that was then wiped by an
execution-environment reset, destroying all local audit state (runner,
worklist, per-entry results). This kit documents the rebuild and the
re-audit from scratch.

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no verdicts;
all rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes are df-pn ledger counts, not win/loss distance.**

## What was rebuilt (v2)

- **Worklist**: re-enumerated via GitHub code search
  (`filename:MANIFEST-sha256.txt`, 533 manifests repo-wide) filtered to kit
  dates 20261128..20261211: **309 manifests (n11-prefixed 142 + other
  167)**. The lost v1 worklist had 328 entries; the v1 enumeration method
  is unrecoverable, so v2 (self-consistent, documented above) is now the
  authoritative list. Delta vs v1 is recorded as an enumeration-method
  difference, not a repo change.
- **SHA-256 engine** (pure JS, `scripts/sha256.js`): re-verified against
  (a) the NIST 448-bit FIPS vector, and (b) three published repo files
  whose pins were previously fetch-back-verified (cohort B audit kit
  README/session-log/output) - all byte-exact.
- **Runner** (`scripts/runner.js`): per-part persisted, resumable; hardens
  all fixes discovered this day (done-skip past heavy holes, immediate
  rate-limit abort to avoid burning quota, part-file reconcile on resume,
  subdir path-relocation fallback, MSLResource response shape).

## Re-audit results (entries 0-3 of v2 worklist, at repo HEAD ~20:0xZ)

- idx 0 n11-11426-crossread-instrument-postrestart-revalidation-0455z: 6/6 OK
- idx 1 n11-11426-reclaim-claim-0500z: 1/1 OK
- idx 2 n11-11426-reclaim-claim-2310z: 1/1 OK
- idx 3 n11-14161-closeout-kit-reparse-0650z: 4 OK + 7 MISSING (api-* and
  kit-pins.txt lane-side staging files, not republished; published pins all
  match) - re-confirms FINDING C2 from the 1949z session (same kit, same
  result).

**0 MISMATCH in all re-audited entries.**

## Findings carried from the lost segment (documented, per-row data lost)

- **FINDING C3 (new, pre-reset)**: adoption-reaudit kits (k10-415098,
  k11-415099, 2026-11-29) pin files by lane-layout logical paths
  (`closure-classes.csv`, `per-root-coverage.csv`, `refresh-*.py`,
  `refresh-summary.json`, `measurer-*.py`, `battery-external-*.py`,
  `census-deltas-*.json`, `tamper-battery-stdout.log`); the actual repo
  files live under `scripts/`, `output/`, `reaudit/scripts/`,
  `reaudit/output/`. All pins matched at their real locations
  (OK-RELOCATED, 16 rows, 0 MISMATCH). The v2 runner resolves this
  automatically.
- **Pre-reset segment progress**: 88/328 entries audited with 0 MISMATCH
  (through idx ~104 of v1 numbering, 17 heavy deferred). Per-row evidence
  for that segment was destroyed by the environment reset; the 0-MISMATCH
  fact is recorded from the session's summary state and must be re-derived
  by the v2 re-audit before it can be cited as audited.
- **MISSING reconciliation (pre-reset, analytical)**: the 30 MISSING rows
  at v1 idx 0004/0006/0011 were api-*/kit-pins.txt lane-side transfer
  artifacts (documented-external); one v1 idx 0050 MISSING row was
  re-classified PIN-ANNOTATED-NOT-REPUBLISHED (manifest-line annotation).

## Files

- `scripts/sha256.js`, `scripts/runner.js` - rebuilt audit engine (as run).
- `output/audit-results-cohortc-restart.txt` - full per-row results (4 entries).
- `output/cohortc-v2-worklist.tsv` - 309-entry v2 worklist.
- `output/summary-cohortc-restart.txt` - aggregate counts.
- `MANIFEST-sha256` - pins of all files in this kit.

Resume: run the runner against the v2 worklist from idx 4 (state: 4 done).
