# cohort C manifest-repo audit — restart addendum 7 (0255Z, 2026-12-14, long-term lane)

Same-session continuation of the addendum-5/6 kits (commits
18be5a0f / 55b1251a). Runner unchanged (addendum-3 runner4.js, BASE
path constant only). This stretch closed idx 152-154 and recorded
two more FINDING C7-class instances plus a runner edge case.

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## Session progress (idx 152 -> 154)

- **3 scopes closed**: **55 rows = 52 OK + 1 OK-EMPTY + 2 MISMATCH
  (both manifest self-pins) + 0 MISSING**.
- idx 152 (ag2q-evenchar-direction-coverage-20261129): 21 OK + 1
  MISMATCH — **FINDING C7-class instance #3**: manifest self-pin
  (pin 51fa64fc... vs actual 5c8e37e1...; commits 412c81a1 /
  a6289e25, both 2026-11-29T08:18-08:20Z, wrong-at-publish).
  Owner action: remove/annotate the self-row.
- idx 153 (ag2q-evenchar-hyperoval-section-20261129): 17 OK + 1
  OK-EMPTY + 1 MISMATCH — **FINDING C7-class instance #4 with a
  twist**: the manifest lists `MANIFEST-sha256.txt` **twice** — row 1
  with the empty-string sha256 (OK-EMPTY) and row 19 with a real
  self-pin 8119d988... (MISMATCH by self-referential impossibility).
  All 17 content rows OK. Owner action: dedupe/annotate.
- idx 154: 14 OK.

## RUNNER-EDGE-1 (runner v4 edge case, documented for v5)

The published runner's per-row state keys rows by path; a manifest
that lists the same path twice with distinct pins (idx 153) makes
the second row invisible to the resume loop (key collision), so the
scope can never finalize on its own. idx 153 was closed **manually**:
row 19 verified by direct fetch + sha256 (recorded in the rows
file with a note; closure field in the JSON marks it manual). No
other scope in the worklist is affected. A future runner v5 should
key rows by (path, pin) instead of path.

## Files

- `output/audit-rows-idx152-154.jsonl` — per-scope final results
  (3 scopes; idx 153 includes the manual-closure note).
- `output/state-cohortc-v2-0255z.txt` — done idx list (122), heavy
  list (33), partial idx 155 (2/21). This is the resume point.
- Runner: byte-identical to addendum-3's `scripts/runner4.js`.

## Cumulative cohort C v2 state

done 122/309 scopes, 33 heavy deferred, idx 155 partial 2/21.
Cumulative MISMATCH: FINDING C7 (idx 100) + idx 150 + idx 152 + idx
153 self-pins (all owner-action; FINDING C8 repaired in-session).
Cumulative MISSING: 23 (FINDING C2) + 0. Variants A/B/C all resolved.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild from `output/state-cohortc-v2-0255z.txt` (or
live sandbox `/home/user/n11audit5/`), resume at idx 155 row 3/21,
then idx 156+. Watch for duplicate-path manifest rows (RUNNER-EDGE-1):
close manually if the key collision blocks finalize. Heavy kits
after the light pass.
