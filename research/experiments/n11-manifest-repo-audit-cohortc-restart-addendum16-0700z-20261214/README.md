# cohort C manifest-repo audit — restart addendum 16 (0700Z, 2026-12-14, long-term lane)

Same-hour continuation of addendum 15 (commit 634d3e2c, idx 196).
This stretch closed idx 197-219 (23 scopes): done 164 -> 187/309,
heavy 33 unchanged. Resume point: idx 220 fresh.

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## Scope closures

- idx 197 (e15-outofscope-judgment-20261210): 385 rows = 129 OK
  (direct fetch, incl. all 14 data/* rows) + 8 EXTERNAL-INPUT-
  RESOLVED-OK (transfer from idx 185/187/189/196 audits, identical
  pins: branches_110.txt, e10.log, e3_analysis.log, e3_search-1/2/3/5,
  e12.log) + 245 UNPARSED (244 benign prose/annotation + 1 malformed
  pin row) + 3 DUP-UNPARSED-TEXT. **MANUAL-CLOSURE (RUNNER-EDGE-3)**.
- idx 198-214, 217-219: clean closures, all rows OK (6-21 rows each),
  0 MISMATCH / 0 MISSING.
- idx 215/216 (e2-quartet-partner-orbits + reexec): **VARIANT-E**
  (new manifest format variant: `<path> sha256=<pin>` path-first with
  literal `sha256=` prefix; standard parser records 100% UNPARSED).
  Variant re-verification: idx 215 4/4 OK; idx 216 4 OK + 2 MISMATCH
  -> repaired (see FINDING C8-class #5).
- idx 205/207/211: kit-wide MISMATCH -> repaired (C8-class #2/#3/#4),
  see below.

## FINDINGS this session

- **FINDING C12 (new class, idx 197)**: the e15-outofscope-judgment
  manifest pins e3_search-4.log with a **65-hex-character pin**
  (stray `e` inserted after position 9): manifest
  `afe250a64ea5e3104...` vs true pin `afe250a64a5e3104...` (verified
  by direct e3-referent fetch in the idx 187 inputs audit, reused
  idx 196). Wrong-at-publish; row unparsable by the standard parser.
  Owner action: repin the e3_search-4.log line in both
  MANIFEST-sha256.txt and MANIFEST.txt of the kit.
- **FINDING C8-class #2 (idx 205, repaired)**: e2-collision-census-
  20261209 — all 6 content rows MISMATCH; sha256(fetched+"\n")==pin
  held 6/6 (trailing-newline transport loss at publish, commits
  00d231af/b16cea3d, kit untouched since). Repair commit **38df1227**
  (6 files, newline restored, pre-push hash gate 6/6); re-audit 6/6 OK.
- **FINDING C8-class #3 + C9-class #13 (idx 207, repaired)**:
  e2-master-equation-branches-20261209 — 13 rows MISMATCH; 12 satisfy
  PLUS-NEWLINE (repair commit **cbcf910a**, re-audit 12/12 OK);
  README.md pin 536ee5fd matches **no** transform of the published
  bytes (wrong-at-publish, C9-class #13). After newline restore the
  README's deterministic sha256 is 4f3032d970a4cd72a2b236414edf1345
  e1db7eefaf0e9948a377c5157d4760af — owner action: repin the README
  row in the kit manifest to 4f3032d9...
- **FINDING C8-class #4 (idx 211, repaired)**: e2-partner-spectrum-
  20261209 — 5 rows MISMATCH, all PLUS-NEWLINE. Repair commit
  **7bbd7174** (5 files); re-audit 5/5 OK.
- **FINDING C8-class #5, tail-truncation variant (idx 216, repaired)**:
  e2-quartet-partner-orbits-second-host-reexec — published run1/run2
  logs were 63,943-byte line-boundary-truncated prefixes of the
  pinned 72,618-byte content (publish-transport tail loss). The kit's
  own pin-verified determinism-check.txt documents run1 == run2 ==
  published, sha256 69acc224...; the intended content is unambiguous
  (the original kit's pin-verified full log). Repair commit **16a972f1**
  (run1/run2 restored byte-exact); re-audit 2/2 OK.
- **RUNNER-EDGE-3 (new, idx 197)**: literal duplicate text rows in a
  manifest ("unchanged." x3, "amendments are unchanged." x2) cap the
  recorded rows at distinct-key count (382 < 385), so the runner can
  never finalize. Manual closure per idx-153 precedent. Future runner:
  count distinct keys, or push duplicate-marker rows.
- **RUNNER-EDGE-4 (root-caused this session, fixed in runner6/7)**:
  the single-file per-row state (cc-rows/<id>.json) silently resets
  when it crosses the ~64KB read_file truncation cutoff (JSON.parse
  fails -> st re-initialized). Two resets observed at ~72KB and ~89KB
  (~270 and ~350 verified rows lost; all idempotently re-derived).
  runner6 adds retrying reads that throw instead of silently
  returning null; runner7 additionally stores state in 80-row
  chunks (each well under 64KB).

## New tooling (scripts/)

- `runner6.js` — runner5 + retrying rd() (4 attempts, throws
  RUNNER6-RD-UNREADABLE instead of silently re-initializing state;
  optional files pass allowMissing=true).
- `runner7.js` — runner6 + chunked per-row state (CHUNK=80:
  cc-rows/<id>.json + <id>-c2.json, -c3.json, ...), eliminating the
  64KB truncation reset class.
- `supervisor.js` / `supervisor2.js` — batch wrappers: pre/post-batch
  state integrity checks, union-merge restore on detected resets,
  done-list protection. supervisor2 is chunk-aware (runner7).

## Files

- `output/audit-rows-idx197.jsonl` — idx 197 final record, one row
  per line (header line + 382 row lines).
- `output/audit-rows-idx198-219.jsonl` — one compact final record
  per scope, idx 198-219.
- `output/state-cohortc-v2-0700z.txt` — done idx list (187) + heavy
  manifest-path list (33). Resume point: idx 220.

done 187/309, heavy 33 deferred.
