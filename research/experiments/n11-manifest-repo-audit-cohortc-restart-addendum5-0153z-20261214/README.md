# cohort C manifest-repo audit — restart addendum 5 (0153Z, 2026-12-14, long-term lane)

Same-protocol continuation of the cohort C v2 manifest-repo audit
(addenda 1-4; latest state: commit 0e98fa00, done 83/309, heavy 31,
idx 114 partial 5/17). The sandbox was reset again before this
session, so the runner environment was rebuilt from published state
only: runner4.js + variant-verify.js (addendum 3, byte-exact),
sha256.js + cohortc-v2-worklist.tsv (2024z restart kit, byte-exact),
cc-done/cc-heavy from state-cohortc-v2-0105z.txt. The only runner
change is the BASE path constant (/home/user/n11audit5); zero logic
changes. idx 114's 5 persisted rows were lost with the sandbox and
were re-fetched idempotently (17/17 OK on closure).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts, not
win/loss distance.**

## Session progress (idx 114 -> 136)

- **21 scopes closed** (idx 114-120, 121, 122, 123, 124, 126, 127,
  128, 129, 130, 131, 133, 134, 135, 136): **316 rows = 315 OK + 1
  PIN-ANNOTATED-NOT-REPUBLISHED + 0 MISMATCH + 0 MISSING**.
- The twentyfifth-remainder k14-k20 reescalation kits (idx 114-120)
  all close at 17/17 OK; the twentyfourth/twentysecond/twentythird
  kits of this stretch are likewise transport-clean.
- The 1 PIN-ANNOTATED row (idx 121, twentyfourth-remainder-k05-15m
  reescalation) is a manifest row whose annotation says the file is
  pinned but not republished in the kit — machine-reclassified, not
  a defect (same class as idx 109/110 in addendum 4).
- **2 new heavy deferrals** (adoption .cache manifests): idx 125
  (twentysecond-ladder-top-k02-adoption), idx 132
  (twentythird-ladder-top-k02-adoption). cc-heavy now has 33 entries.
- idx 137 (twentythird-remainder-k03-win-cppgate) is partial at 6/20
  rows (per-row state persisted; resumable with 0 wasted fetches).

## Files

- `output/audit-rows-idx114-136.jsonl` — per-scope final results (21
  scopes, allRows per pin).
- `output/state-cohortc-v2-0153z.txt` — done idx list (104 entries),
  heavy list (33), partial idx 137. This is the resume point.
- Runner: byte-identical to addendum-3's `scripts/runner4.js` (BASE
  path constant only). No logic changes this stretch.

## Cumulative cohort C v2 state

done 104/309 scopes, 33 heavy deferred, idx 137 partial 6/20.
Cumulative MISMATCH: 1 (FINDING C7, idx 100 manifest self-pin,
addendum 3). Cumulative MISSING: 23 (FINDING C2, 2145z session) + 0
this session. FINDING C6 variant rows: all 95 resolved (addendum 3).

## Epistemic state

11x11 empty board UNKNOWN (unchanged). No verdict consumed; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Resume

Next session: rebuild from `output/state-cohortc-v2-0153z.txt` (or
live sandbox `/home/user/n11audit5/`), resume at idx 137 row 7/20,
then idx 138+. Variant-re-verify any scope closing at 100%
UNPARSED/MISSING. Heavy kits after the light pass.
