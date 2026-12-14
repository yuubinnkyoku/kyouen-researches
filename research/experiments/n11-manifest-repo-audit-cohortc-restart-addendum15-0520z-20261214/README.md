# cohort C manifest-repo audit — restart addendum 15 (0520Z, 2026-12-14, long-term lane)

Same-session continuation of addendum 14 (commit f2fb9abd). This
stretch closed idx 196 (e15-bigint-oos-branches).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## idx 196 (e15-bigint-oos-branches-20261210) — closed, clean

- Variant-A (path-first) manifest, 21 rows: title header, 10 kit
  rows, an "inputs (pinned in script S0)" section header and 9
  external input rows (same family as idx 187/189/191/193).
- The 10 kit rows were fetched directly with pins read
  programmatically from the manifest cache: **10/10 OK**.
- The 9 external input rows carry the same pins already verified in
  the idx 187 inputs audit (e3-neither-patterns referents), idx 185
  (e10.log) and idx 189 (e12.log) — transfer, no new fetches needed.
- Result: **19 OK + 2 BENIGN-UNPARSED** (the two section headers).
  No defects.

### Process note (superseded first pass)

A first direct-fetch pass compared fetched content against pins
that had been hand-copied from a display sliced to 100 characters
(`jq .unparsed[0:100]`), producing false MISMATCHes against
60–63-character truncated pins. The pass was redone with pins read
programmatically from the mcache; all rows then verified OK. The
direct-fetch record (`output/variant-rows-idx196-direct.json`)
documents this supersession. Lesson recorded for all future
addenda: never hand-copy pins from truncated displays; always read
them from the cached manifest data.

## Files

- `output/audit-rows-idx196.jsonl` — final record for idx 196.
- `output/variant-rows-idx196-va.json` — resolved rows (kit rows
  with direct-fetch evidence, input pins with transfer evidence).
- `output/variant-rows-idx196-direct.json` — direct fetch log of
  the 10 kit rows (supersedes the erroneous first pass).
- `output/state-cohortc-v2-0520z.txt` — done idx list (164), heavy
  list (33). Resume point: idx 197 fresh.

done 164/309, heavy 33 deferred.
