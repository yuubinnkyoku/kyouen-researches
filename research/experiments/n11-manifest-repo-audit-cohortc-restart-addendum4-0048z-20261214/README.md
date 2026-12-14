# cohort C manifest-repo audit — restart addendum 4 (0048Z, 2026-12-14, long-term lane)

Same-session continuation of the 0035z addendum-3 kit (commit
a1fded02): after publishing idx 76-102, the runner continued to idx
113 before session close. Runner and variant verifier are unchanged
(published in addendum 3 / addendum 1).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only.**

## Session progress (idx 103 -> 113)

- **9 scopes closed** (idx 104, 105, 107, 108, 109, 110, 111, 112,
  113): **143 rows = 141 OK + 2 PIN-ANNOTATED-NOT-REPUBLISHED +
  0 MISMATCH + 0 MISSING**.
- **2 new heavy deferrals** (adoption `.cache` manifests): idx 103
  (twentieth-ladder-top-k01-adoption), idx 106 (twenty-first-ladder-
  top-k01-adoption). cc-heavy now has 31 entries.
- The 2 PIN-ANNOTATED rows (idx 109/110, twentyfifth-remainder k09/k10
  reescalation kits) are manifest rows whose annotation says the file
  is pinned but not republished in the kit — machine-reclassified,
  not defects.
- idx 114 (twentyfifth-remainder-k14 reescalation) is partial at 5/17
  rows (per-row state persisted; resumable with 0 wasted fetches).

## Files

- `output/audit-rows-idx103-113.jsonl` — per-scope final results (9
  scopes, allRows per pin).
- `output/state-cohortc-v2-0105z.txt` — done idx list (83 entries),
  heavy list (31), partial idx 114. This is the resume point.
- Runner: byte-identical to addendum-3's `scripts/runner4.js` (BASE
  `/home/user/n11audit4`). No logic changes this stretch.

## Cumulative cohort C v2 state

done 83/309 scopes, 31 heavy deferred, idx 114 partial 5/17.
Cumulative MISMATCH: 1 (FINDING C7, idx 100 manifest self-pin,
addendum 3). Cumulative MISSING: 23 (FINDING C2, 2145z session) + 0
this session. FINDING C6 variant rows: all 95 resolved (addendum 3).

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild from `output/state-cohortc-v2-0105z.txt` (or
live sandbox `/home/user/n11audit4/`), resume at idx 114 row 6/17,
then idx 115+. Variant-re-verify any scope closing at 100%
UNPARSED/MISSING. Heavy kits after the light pass.
